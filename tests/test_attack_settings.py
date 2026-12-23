"""Run with: python -m unittest discover -s tests -v (standard library only)."""
import operator
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
COMMITMENTS = {'sn-percent-attack-soldiers', 'sn-percent-attack-air', 'sn-percent-attack-boats'}
COMPARATORS = {'==': operator.eq, '>=': operator.ge, '>': operator.gt,
               '<=': operator.le, '<': operator.lt}


def forms(text):
    tokens = re.findall(r';[^\n]*|"(?:\\.|[^"\\])*"|\(|\)|[^\s();]+', text)
    stack, result = [], []
    for token in tokens:
        if token.startswith(';'):
            continue
        if token == '(':
            stack.append([])
        elif token == ')':
            node = stack.pop()
            (stack[-1] if stack else result).append(node)
        elif stack:
            stack[-1].append(token)
    assert not stack
    return result


class SettingsState:
    def __init__(self, profile='AGGRESSIVE', mode='LAND', age=3, spare=8, ready=True, kind='NORM',
                 core=True, overwhelm=False):
        self.goals = {'openingstyle': 'STYLE-' + profile, 'special-map': mode,
                      'aready': 'YES' if ready else 'NO', 'attacktype': kind,
                      'ground-release-state': 'GROUND-READY' if spare >= 8 else 'GROUND-GATHERING',
                      'tl3-mobile-core-ready': 'YES' if core else 'NO',
                      'attack-overwhelm': 'YES' if overwhelm else 'NO',
                      'land-attack-policy': 'YES' if mode == 'LAND' and age >= 3 else 'NO'}
        self.age, self.spare, self.attacking = age, spare, 0
        self.sn = dict.fromkeys(COMMITMENTS, 37)
        self.actions = []

    def value(self, token):
        return {'tech-level-1': 1, 'tech-level-2': 2, 'tech-level-3': 3, 'tech-level-4': 4,
                'land-wave-rush': 8}.get(
            token, int(token) if re.fullmatch(r'-?\d+', token) else token)

    def fact(self, node):
        op, *args = node
        if op == 'true':
            return True
        if op == 'goal':
            # A KeyError here means a script reads a goal these tests do not supply yet.
            return self.goals[args[0]] == args[1]
        if op == 'not':
            return not self.fact(args[0])
        if op in ('and', 'or'):
            return (all if op == 'and' else any)(self.fact(n) for n in args)
        if op == 'current-age':
            left, comparator, right = self.age, args[0], self.value(args[1])
        elif op == 'defend-soldier-count':
            left, comparator, right = self.spare, args[0], self.value(args[1])
        elif op == 'attack-soldier-count':
            left, comparator, right = self.attacking, args[0], self.value(args[1])
        elif op == 'strategic-number':
            left, comparator, right = self.sn[args[0]], args[1], self.value(args[2])
        else:
            raise AssertionError('Unexpected setting fact: ' + str(node))
        return COMPARATORS[comparator](left, right)

    def run(self):
        for rule in forms((ROOT / 'groups.per').read_text()):
            self.assert_rule(rule)
            split = rule.index('=>')
            if all(self.fact(n) for n in rule[1:split]):
                for action in rule[split + 1:]:
                    self.actions.append(action)
                    self.sn[action[1]] = self.value(action[2])

    @staticmethod
    def assert_rule(rule):
        assert rule[0] == 'defrule'
        for action in rule[rule.index('=>') + 1:]:
            assert action[0] == 'set-strategic-number' and action[1] in COMMITMENTS


class AttackSettingsTests(unittest.TestCase):
    def test_personality_commitments_across_maps(self):
        for profile, percent in [('RUSH', 100), ('AGGRESSIVE', 75), ('DEFENSIVE', 50)]:
            for mode in ('LAND', 'HYBRID', 'WATER', 'ASTEROID'):
                for spare in (0, 7, 8, 30):
                    s = SettingsState(profile=profile, mode=mode, spare=spare)
                    s.run()
                    ground = (100 if spare >= 8 else 0) if mode == 'WATER' else percent
                    boats = 100 if mode in ('WATER', 'HYBRID') else percent
                    self.assertEqual(s.sn, {'sn-percent-attack-soldiers': ground,
                                           'sn-percent-attack-air': percent,
                                           'sn-percent-attack-boats': boats})

    def test_tl4_and_overwhelming_strength_commit_everything(self):
        for profile in ('RUSH', 'AGGRESSIVE', 'DEFENSIVE'):
            for mode in ('LAND', 'HYBRID', 'WATER', 'ASTEROID'):
                for spare in (0, 8):
                    for options in ({'age': 4}, {'age': 3, 'overwhelm': True}):
                        s = SettingsState(profile=profile, mode=mode, spare=spare, **options)
                        s.run()
                        ground = 0 if mode == 'WATER' and spare < 8 else 100
                        self.assertEqual(s.sn, {'sn-percent-attack-soldiers': ground,
                                               'sn-percent-attack-air': 100,
                                               'sn-percent-attack-boats': 100})

    def test_missing_tl3_core_holds_ground_and_air_but_not_the_fleet(self):
        for overwhelm in (False, True):
            s = SettingsState(mode='WATER', spare=30, core=False, overwhelm=overwhelm)
            s.run()
            self.assertEqual(s.sn, {'sn-percent-attack-soldiers': 0,
                                   'sn-percent-attack-air': 0,
                                   'sn-percent-attack-boats': 100})

    def test_land_reinforcements_stay_home_once_the_wave_is_out(self):
        for age in (3, 4):
            s = SettingsState(mode='LAND', age=age, spare=30)
            s.run()
            committed = s.sn['sn-percent-attack-soldiers']
            s.goals['aready'] = 'NO'
            s.run()
            self.assertEqual(s.sn['sn-percent-attack-soldiers'], committed)
            s.attacking = 16
            s.run()
            self.assertEqual(s.sn['sn-percent-attack-soldiers'], 0)
            s.goals['aready'] = 'YES'
            s.run()
            self.assertEqual(s.sn['sn-percent-attack-soldiers'], committed)

    def test_no_repeated_commitment_after_launch_consumes_readiness(self):
        s = SettingsState(mode='WATER', spare=7)
        s.run()
        s.goals['aready'] = 'NO'
        s.actions = []
        s.run()
        self.assertEqual(s.actions, [])

    def test_early_age_and_tsa_keep_their_existing_behavior(self):
        s = SettingsState(mode='WATER', age=2, spare=0)
        s.run()
        self.assertEqual(set(s.sn.values()), {75})
        for spare in (0, 8):
            s = SettingsState(mode='WATER', spare=spare, kind='TSA')
            s.run()
            self.assertEqual(s.sn['sn-percent-attack-soldiers'], 100 if spare >= 8 else 0)
            self.assertEqual(s.sn['sn-percent-attack-air'], 37)
            self.assertEqual(s.sn['sn-percent-attack-boats'], 37)

    def test_groups_owns_ready_attack_commitments_except_early_launches(self):
        # TL1/TL2 launches send every ground soldier, whatever the personality percentage.
        early_ages = []
        for path in ROOT.glob('*.per'):
            if path.name in ('groups.per', 'wonder-kill.per', 'wonder-rush.per'):
                continue  # The owner, and the separate special-mode controllers.
            for rule in forms(path.read_text()):
                if rule[0] != 'defrule' or ['goal', 'aready', 'YES'] not in rule:
                    continue
                commitments = [n for n in rule if n[0] == 'set-strategic-number'
                               and n[1] in COMMITMENTS]
                if not commitments:
                    continue
                self.assertEqual(path.name, 'attack.per', rule)
                self.assertIn(['attack-now'], rule)
                self.assertEqual(commitments,
                                 [['set-strategic-number', 'sn-percent-attack-soldiers', '100']])
                early_ages += [n[2] for n in rule if n[:2] == ['current-age', '==']]
        self.assertEqual(sorted(early_ages), ['tech-level-1', 'tech-level-2'])

    def test_include_is_immediately_before_ordinary_execution(self):
        attack = forms((ROOT / 'attack.per').read_text())
        include = ['load', '"/Computer Prototype/groups"']
        self.assertEqual(attack.count(include), 1)
        next_rule = attack[attack.index(include) + 1]
        self.assertIn(['goal', 'attacktype', 'NORM'], next_rule)
        self.assertIn(['current-age', '==', 'tech-level-1'], next_rule)
        self.assertIn(['attack-now'], next_rule)

    def test_settings_module_stays_within_engine_rule_budget(self):
        def nodes(node):
            return 1 + sum(nodes(n) for n in node[1:] if isinstance(n, list))
        for rule in forms((ROOT / 'groups.per').read_text()):
            SettingsState.assert_rule(rule)
            self.assertLessEqual(sum(nodes(n) for n in rule[1:] if isinstance(n, list)), 16)


if __name__ == '__main__':
    unittest.main()
