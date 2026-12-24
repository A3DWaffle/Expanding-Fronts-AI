"""Slow-start decisions: resign countdown and TL1 rescue farms. No engine simulation."""
import unittest
from test_attack_settings import COMPARATORS, ROOT, forms


class SlowStart:
    """Runs chosen rules against supplied counts, with the resign timer modelled."""

    def __init__(self, workers, military=0, time=601, **values):
        self.values = {'game-time': time, 'current-age-time': time, 'current-age': 1,
                       'military-population': military, 'food-amount': 0, 'idle-farm-count': 0}
        self.values.update(values)
        self.counts = {'UNIT-WORKER': workers, 'BLDG-MAIN': 1, 'BLDG-MONUMENT': 0,
                       'BLDG-DROPCHOW': 1, 'BLDG-FARM': 0}
        self.goals = {'ResignCountdown': 'NO', 'Resign': 'NO', 'resign-goal': '0',
                      'debug-chat': 'NO', 'savetheanimals': 'NO', 'buildpause': 'NO'}
        self.expires, self.built = None, []

    def number(self, token):
        return int(token.rsplit('-', 1)[1]) if token.startswith('tech-level-') else int(token)

    def fact(self, node):
        op, *args = node
        if op == 'goal':
            return self.goals[args[0]] == args[1]
        if op == 'shared-goal':
            return args == ['resignoverride', 'NO']
        if op == 'not':
            return not self.fact(args[0])
        if op == 'nor':
            return not any(self.fact(n) for n in args)
        if op in ('and', 'or'):
            return (all if op == 'and' else any)(self.fact(n) for n in args)
        if op in ('hold-holocrons', 'hold-koh-ruin'):
            return False
        if op == 'can-build':
            return True
        if op == 'timer-triggered':
            return self.expires is not None and self.values['game-time'] >= self.expires
        if op in ('unit-type-count', 'unit-type-count-total',
                  'building-type-count', 'building-type-count-total'):
            return COMPARATORS[args[1]](self.counts[args[0]], self.number(args[2]))
        return COMPARATORS[args[0]](self.values[op], self.number(args[1]))

    def run(self, rules):
        for rule in rules:
            split = rule.index('=>')
            if all(self.fact(n) for n in rule[1:split]):
                for op, *args in rule[split + 1:]:
                    if op == 'set-goal':
                        self.goals[args[0]] = args[1]
                    elif op == 'enable-timer':
                        self.expires = self.values['game-time'] + int(args[1])
                    elif op == 'disable-timer':
                        self.expires = None
                    elif op == 'build':
                        self.built.append(args[0])

    def at(self, time, rules, workers=None, military=None):
        self.values['game-time'] = self.values['current-age-time'] = time
        if workers is not None:
            self.counts['UNIT-WORKER'] = workers
        if military is not None:
            self.values['military-population'] = military
        self.run(rules)


def resign_rules():
    text = (ROOT / 'resign.per').read_text()
    start = text.index('; Chat "WAFFLE: Resign countdown started')
    return forms(text[start:text.index('; *** Chapter 2: RESIGN GOALS ***')])


def rescue_farm_rules():
    text = (ROOT / 'homebase.per').read_text()
    start = text.index('; TL1 starved start')
    return forms(text[start:text.index('; TL1 food safety valve')])


class ResignCountdownTests(unittest.TestCase):
    def setUp(self):
        self.rules = resign_rules()

    def resigned(self, state):
        return state.goals['resign-goal'] == '21'

    def test_recovered_economy_cancels_the_expired_countdown(self):
        s = SlowStart(workers=7)
        s.run(self.rules)
        self.assertEqual(s.goals['ResignCountdown'], 'YES')
        s.at(800, self.rules, workers=10)
        s.at(842, self.rules)
        self.assertFalse(self.resigned(s))
        self.assertEqual(s.goals['ResignCountdown'], 'NO')

    def test_collapsed_ai_still_resigns_on_time(self):
        for workers in (0, 5, 9):
            s = SlowStart(workers=workers)
            s.run(self.rules)
            s.at(840, self.rules)
            self.assertFalse(self.resigned(s))
            s.at(842, self.rules)
            self.assertTrue(self.resigned(s))

    def test_second_collapse_starts_a_new_full_countdown(self):
        s = SlowStart(workers=7)
        s.run(self.rules)
        s.at(842, self.rules, workers=10)
        s.at(900, self.rules, workers=6)
        s.at(1139, self.rules)
        self.assertFalse(self.resigned(s))
        s.at(1140, self.rules)
        self.assertTrue(self.resigned(s))

    def test_flickering_worker_count_does_not_restart_the_timer(self):
        s = SlowStart(workers=9)
        s.run(self.rules)
        for time in range(610, 840, 10):
            s.at(time, self.rules, workers=9 + time // 10 % 2)
        s.at(842, self.rules, workers=9)
        self.assertTrue(self.resigned(s))


class RescueFarmTests(unittest.TestCase):
    def farms(self, **options):
        counts, goals = options.pop('counts', {}), options.pop('goals', {})
        s = SlowStart(**{'workers': 7, 'time': 211, **options})
        s.counts.update(counts)
        s.goals.update(goals)
        s.run(rescue_farm_rules())
        return s.built

    def test_starved_start_gets_a_farm(self):
        self.assertEqual(self.farms(), ['BLDG-FARM'])

    def test_other_starts_are_left_alone(self):
        for options in ({'time': 200}, {'workers': 9}, {'food-amount': 50}, {'current-age': 2},
                        {'idle-farm-count': 1}, {'counts': {'BLDG-FARM': 4}},
                        {'counts': {'BLDG-DROPCHOW': 0}}, {'goals': {'buildpause': 'YES'}},
                        {'goals': {'savetheanimals': 'YES'}},
                        {'goals': {'savetheanimals': 'WAITING'}}):
            with self.subTest(options):
                self.assertEqual(self.farms(**options), [])


if __name__ == '__main__':
    unittest.main()
