# Changelog

Last verified: November 13, 2026. Latest behavior is summarized by the November 13 update below.

## 2026-12-24 - Slow starts no longer resign or starve

- User: "I was practicing against moderate when the AI resigned." Replay (Tiny Pasaana, Moderate, a recent release): the AI ordered no workers from 1:15 to 10:22, placed its first farm at 8:00 when the lure window closed, and resigned at 14:05 with about 10 workers. It was never attacked. The 240 s resign countdown started just after 10:00 (9 or fewer workers, 4 or fewer military) and only an army could cancel it.
- resign.per Chapter 1: when the countdown runs out, 10 or more workers now cancel it. A new countdown starts if the workers fall to 9 again. Every other resign condition is unchanged.
- homebase.per Chapter 5: a TL1 AI with under 9 workers and under 50 food after 3:30 builds up to 4 farms once it has a Food Processing Center, without waiting for the lure window, Power Core or Troop Center.
- Test: tests/test_slow_start.py. Not yet playtested in the game.

## 2026-12-05 - Heavy Weapons Factories: 2 outside the artillery lineups

- User: "The AI makes a bit too many Heavy Weapons factory in TL4 when artillery is not a rolled unit ... If they are not Strike/HW or Troop/HW then they really just need 2 factories." and, asked about Mechball: "Include them." The shared factory rule (support-artillery or support-sam) built up to 3 in TL3 and 4 in TL4 for every lineup with AA Mobiles.
- heavy-weapons.per Chapter 1: a new rule-gate check stops at 2 factories unless combat-arm is TROOP/HW, STRIKE/HW or MECHBALL. Those keep 3 in TL3 and 4 in TL4. The single-factory rules (Pummels, Air Cruiser alert, fortress siege hold) are unchanged. AA Mobile packages use air detection, not factory counts, so they are not capped by it. Test: tools/test_hw_factory_cap.py. Backup: tools/hw-factory-backup-2026-12-05.

## 2026-12-05 - Mech Factory shared techs at p1; New Class Modernization

- User (TL4 New Republic screenshots): "Mech factory techs aren't being research properly." and "New Class Moderization also missing". Research ids match Computer Classic (rt-wookiee-mechanics = Technicians).
- mech-factory.per Chapter 2: the shared mech techs (Technicians, Wookiee Ingenuity, Advanced Redesign, Upgraded/Advanced Generator, GN Creature Armor, ZC Phased Pulse) waited for the second TL4 package of a mech line (Hardest 250: 5 Strike, 15 Destroyers or 3 Assault), which a mixed or air lineup losing mechs rarely holds. They now open at the first package (p1: 3 Strike, 8 Destroyers, 2 Assault or 1 Transport Mech). The support-strike/assault-mech/destroyer goals stay on the heavy upgrades.
- airbase.per: New Class Modernization (New Republic, air units +10% HP) needed Attackers at p1, which air lineups on Fighter priority never train. It now needs any Attacker or Fighter (still support-aircraft YES and Shield Modifications). The Attacker p2-p6 packages required it as their "unit upgrade", so every other civ was capped at the first Attacker package; they now pass when it is researched or not available to the civ.
- Test: tools/test_mech_tech_gates.py. Backups: tools/mech-tech-backup-2026-12-05, tools/newclassmod-backup-2026-12-05.

## 2026-12-05 - TL3/TL4 attack with groups; TSA only at the pop cap

- User: "Switch TL4 to attack groups. Use attack groups in TL3/TL4 instead of TSA. Keep TSA only for military pop is too high." Testers saw large armies piling up at home in TL4. Any AI with 120+ population and 40+ military was in TSA mode: a TSA lasts at most 10 min, then rests 5 min, and the early restart needs the pop cap, so armies sat at home between TSAs.
- attack.per Chapter 4: attacktype becomes TSA only at the pop cap (population >= popcap, still 120+ population and 40+ military). Below it, TL3/TL4 use the normal attack-group path (groups.per allocations, ground readiness and strength checks). The TL4 attack timer goes from 720 s back to 540 s (the old comment said 540 behaved better; 720 was chosen because TSA usually took over). The TSA state machine, rest and wonder-kill TSA are unchanged. Test: tools/test_tsa_groups.py. Backup: tools/tsa-groups-backup-2026-12-05.

## 2026-12-05 - Unique-unit lines no longer raise the air alert

- User: "I think the AI is making AA to it's own air ... raising air level ... leading to wasted resources and unneeded AA units." It is not counting its own air. The unique-unit lines (GEOFLYR, JEDIFGT, VWING, AIRSPEEDER) share one count with every unique unit (ER, AI Scripters 2004: 2 Faamba generators also read as 2 Geonosian warriors and 2 Dark Troopers; Ballbarian: uniques read 1/8). So enemy ground uniques (Dark Troopers, Berserkers, Royal Crusaders, Faamba) raised air-regular-level and kept the 300 s air memory alive, which trained AA Troopers, AA Mobiles, Interceptors and extra AA Batteries.
- constants.per: removed the 16 unique-line rules from air-regular-level (levels 1-3) and air-seen-this-pass. Fighter, Bomber, Attacker, Interceptor, Air Cruiser and scenario air lines are unchanged. Chapter 12 (enemyuusighted, any unique unit) still uses these lines. Test: test_detection_memory.py test_unique_lines_do_not_raise_air. Backup: tools/uu-air-backup-2026-12-05.

## 2026-12-05 - Rule style, true tables of contents, audit notes removed (no behaviour change)

- User: "Rewrite all table of contents to be true. Remove the audit notes. Please follow my style of rules." Comments and layout only; every file's code tokens are unchanged.
- Rule style (tools/style_rules.py): every rule now has (defrule and its closing ) at column 0, facts and actions one tab in, => at column 0, and or/and/nor/nand split one child per line with ) on its own line; a not around one of them is split the same way. 34 files changed (mostly one-line (or (a) (b)) facts, plus the indented dip-bully/wonder-rush/tower rules). Comments stay with the line they were on.
- Audit notes: removed the 52 "; Waffle:" review notes and the AUDIT K01 line in military-population(-hard).per. Waffle Guide notes and credits stay. Unused legacy files now say "Not loaded by randomgame" in their PURPOSE line instead.
- Tables of contents (tools/rewrite_toc.py): every heading is "; *** Chapter N: TITLE ***" and every table is rebuilt from the headings actually in the file. Missing chapters were given headings where the section exists (constants, cheats, sn-gather, sn-homebase, sn-soldiers, shipyard, combat-arm, supplement, randomgame, wonder-kill, military-population), duplicate or skipped numbers were renumbered (warboat-island, wonder-rush, attack 3D/3E/4), and listed chapters that do not exist were dropped (fortress 4-6). ground.per and groups.per have no table of contents.

## 2026-12-05 - Release cleanup (no behaviour change)

- User: "We're going to have to do a release soon. So please clean up, organize the code." Comment and whitespace changes only, made by tools/release_cleanup.py from the snapshot in tools/release-cleanup-backup-2026-12-05. Its token check confirms every file's rules are unchanged.
- Formatting: every script now uses CRLF line endings (about 12,000 lines were LF-only, some in mixed files), tab indentation (about 2,800 space-indented lines) and `=>` at column 0 (503 were indented). Trailing whitespace removed.
- Dead code: removed 81 commented-out rules (mostly warboat-island chat kept "to save string slots", old Spaceport taunt replies, the NOTWATER map check), the note above each, and about 200 commented-out debug chat and message lines. Kept: the constants.per archive notes, the commented loads in randomgame.per, the combat-arm lineup example (design notes) and the disabled Jedi rule (reason recorded).
- constants.per: removed 31 unused retired goal and timer constants (the research-tier family, t4-*-ready, researchbundleT2-4, rushwaves, T3firstbuildings, fortress-uu-core-ready, tl2-enemy-stronger, trooper-upgrades-open, enemyT4airsighted, carbon-found, allowlategamecomp, workerpause, t-garbage). This also clears goal id 225, which research-tier-A-TL1 shared with home-defence-seen. raid-* names stay (the raid prototype builder lists them).
- Not touched: military-population(-hard).per (per-civ tables), the unused legacy files that keep their archive slots, and section tables of contents.

## 2026-12-05 - Research Center in TL3; AIR opening Fighter raid

- research-center.per: the first Research Center waited for more than 3 finished CCs, but TL3 builds 3 (2 on WATER), so it, its TL3 techs and the TL3 Airbase for support-aircraft NO lineups never came in TL3. It now builds once 3 CCs are finished (2 on WATER), still after the spine and CCs.
- User: "air openings ... should attack quickly with fighters targeting workers." TL3 targeting already prefers workers off WATER (sn-special-attack-type2 UNIT-WORKER), but the first air group waited for land-wave-rush (8 at 250 pop). sn-soldiers.per: AIR lineups off WATER now send their first TL3 air group at land-core-spare-0 (4 at 250), the same count that releases TL3 air groups in combat-arm.per; once it is out (attack-air-count > 0) later TL3 groups return to 8. New goal fighter-opening (8, the retired secondary-build slot). Test: tools/test_air_raid_opening.py.

## 2026-12-05 - TL3 build order: spine, then 3 CCs, then extras

- User: "The spine should be deciding between 1 mech factory or 2 airbases. Any extra buildings should be done later in the age." The TL3 Mech Factory and Airbase rules each built up to 3 with no CC gate, and 20 of the 43 non-AIR lineups also have support-aircraft YES, so they started Airbases (and Mech Factories) alongside the CCs on reaching TL3.
- mech-factory.per: the 2nd Mech Factory is the spine; the 3rd waits for 3 CCs.
- airbase.per: AIR lineups build 2 Airbases as their spine; the 3rd, and every Airbase for lineups whose spine is a Mech Factory, waits for 3 CCs. TROOP/HW keeps its Heavy Weapons Factory spine.
- tower.per: the non-alert AA Battery shell (3, and 4 on Hard/Hardest) waits for 3 CCs in TL3; the TL3/TL4 rule was split in two (16-node cap on raid- rules). Air-alert batteries and the Air Cruiser response are unchanged.
- war-center.per: the TL3 War Center rule (only when none was built in TL2) waits for 3 CCs.
- WATER builds only 2 CCs in TL3, so none of these wait there (as fortress.per).
- Side effect: Mech/Troop lineups with aircraft count Fighters for TL3 attack readiness, so their first TL3 attack now comes after the CCs and Airbases.
- Not changed: Spaceport (TROOP/HW needs it for its spine), AA turrets (normally built in TL2), the TSA AA rule. Found: the Research Center needs 4 finished CCs, so it is never built in TL3 and the TL3 Airbase rule for lineups without aircraft (which needs one) never fires.

## 2026-12-04 - TL2 extra-Laser rule retired

- The 11-24 rule that let a held Rush/Aggressive TL2 attack train extra Lasers up to land-wave-defensive (16 at 250 pop, normally 8) was lost in the 11-26 troop-center.per rebuild. Retired by user decision rather than restored: a held TL2 attack keeps normal production so TL3 (spine, then 3 CCs) is not delayed. No AI file changed; tools/test_tl2_launch_strength.py now checks the rule stays absent instead of skipping.

## 2026-12-04 - Air groups: full TL4 waves

- Air groups also leave at sn-minimum-air-attack-group-size, which was land-wave-rush (8 at 250 pop, the standard setting), so TL4 aircraft trickled into AA 8 at a time.
- sn-soldiers.per: TL4 air groups now use land-rebuild-rush (16 at 250) as minimum and maximum. TL3 stays at 8: TL3 air caps total at most 14 at 250 pop (6 Fighters + 8 Bombers at p6), so a bigger group would never form. Packages that cannot reach the group size (TL3 p1-p3, TL4 p1-p2) still fly with the ordinary attack-now waves, as before.
- attack.per: the overwhelm air rule only raised the maximum to popcap, which did nothing. While clearly stronger it now sets minimum and maximum to 40 (the engine group limit) once defend-air-count reaches 40, and drops back to land-rebuild-rush below that. defend-air-count was checked in the SWGB executable.

## 2026-12-04 - Attack groups: real wave size and tighter gathering

- Review of the engine attack group against the AI Scripters archive. Groups leave as soon as they reach sn-minimum-attack-group-size; the maximum is ignored unless sn-attack-group-size-randomness is set (Finaldeath; Bari's size tests), and a wiped group re-forms at once. TL3+ LAND/HYBRID groups used land-wave-rush (8 at 250 pop, the standard setting) as the minimum, so attacks trickled in 8 units at a time.
- sn-soldiers.per: TL3+ LAND/HYBRID ground groups now use land-rebuild-rush (16 at 250 pop) as both minimum and maximum. WATER, air and boat groups are unchanged.
- attack.per: the overwhelm rule only raised the maximum to popcap, which did nothing. While clearly stronger (LAND/HYBRID ground lineups, military-population >= 60) the minimum and maximum are now 40, the engine's real group limit; they drop back to land-rebuild-rush below 50.
- init-goals.per sets sn-attack-group-size-randomness 0, sn-attack-separation-time-randomness 0 and sn-attack-group-gather-spacing 10 (Bari's tested value; 0-1 freezes large groups). All three names were checked in the SWGB executables.
- Not changed: attack-now still fires alongside the groups in TL3/TL4 (a groups-only switch waits for tester feedback).

## 2026-12-04 - Siege escort hold

- Tester: attacks "seemed a tad dumb", with Artillery arriving alone. Cause: in TL4 nothing checked what the army was made of before a launch. attack-now sends every idle soldier at its own speed, and the engine attack group (sn-number-attack-groups 1, 8 units at 250 pop) fills with whatever is idle at home, which after a wave is often the Artillery that stayed behind (up to 20 at 250 pop in TL4).
- New goal siege-escort-hold (211), set in attack.per (LAND/HYBRID, TL3+, below the pop cap): YES while Artillery plus Cannons are more than 40% of military-population (33 band rules: 16 Artillery bands, plus the same bands and Cannons alone with 3+ Cannons).
- While it is YES the TL3 and TL4 attack-now launches wait (aready stays YES), the TL3+ rule that turns the engine attack group on waits, and the group is turned off, but only while no group is out (same guard as the 12-03 stranding fix). TSA, raids, the opening, Jedi pulses and WATER are unchanged.
- From the AI Scripters archive: siege does best in TSA, and is picked off at the back of attack-now columns.

## 2026-12-04 - Review of rules switched on by the importantT* retirement

Every rule that needed importantT2/T3/T4research DONE had been dead in normal games since 800c866 removed the setter; retiring the goals on 11-27 switched them all on.
- Fixed: escrow.per's "after TL4 research" rule had no other condition, so it became (true) and escrowed 20% food, 33% carbon, 20% nova and 50% metal from the first pass of TL1. It now needs TL4 and tl4-key-techs.
- Fixed: "keep TL4 escrow high while key research is outstanding" (40/60/65) ran every TL4 pass forever; it now stops at tl4-key-techs.
- New goal tl4-key-techs (209), set in constants.per (all difficulties) once rt-homing-sensors, rt-heavy-fusion-cutter, rt-adv-harvesting, rt-targetting-sensors and rt-optimized-motivator are researched (the original list). The TL4 attack release now reads it instead of listing the techs.
- Kept: the research rules (Jedi Temple, Spaceport, Shipyard, Nova/Ore Fusion Extractor, Beast Training, Kaminoan Refit, People of the Trees) were rebuilt with their own gates; HYBRID TL4 artillery has package-tier gates; the late-game goals only drive late scouting (lategamecannon/ore/master/ac have no readers).
- Left: TL2/TL3 escrow and the TL3 gather split now use their "after research" values from the start of the age (TL3 escrows 30% carbon instead of 40%). The original TL2/TL3 lists depended on personality and the Aggressive TL2 one was misspelled (STYLE-AGRESSIVE) so it never fired.

## 2026-12-04 - TL4 attacks wait for the key TL4 techs again

- Tester: early TL4 aggression was easy to wipe out, then the tester leapfrogged the AI. Cause: the TL4 attack-hold release in attack.per required importantT4research DONE. research.per set that goal once rt-homing-sensors, rt-heavy-fusion-cutter, rt-adv-harvesting, rt-targetting-sensors and rt-optimized-motivator were researched, but the setter was removed in 800c866, and retiring the goal on 11-27 left the rule with no condition. The AI then attacked on its first TL4 pass with its TL3 army.
- The release now requires those five techs directly. The existing fallback (TL4 for 600 s and military-population >= 24) and the Jedi Master release are unchanged.
- Found while checking: retiring importantT2/T3/T4research on 11-27 also switched on other rules that had been dead since 800c866 (late-game research, escrow percentages after age research, the TL3 gather split, HYBRID TL4 artillery, and the lategame cannon/ore/master/Air Cruiser goals). Left as they are pending a decision.

## 2026-12-03 - Air Cruiser high alert

- Tester: Air Cruisers still got a weak AA response. One Air Cruiser already set AIR-ALERT-DANGER (counts read 1:1), but DANGER only adds AA Mobiles for lineups with support-sam YES and MIL_POP_A military, the larger AA Trooper sizes wait for ut-missile-troop-2, and Interceptors are TL4 aircraft lineups only. AIR-ALERT-CRISIS exists but is never set, and every consumer checks DANGER exactly.
- New goal air-cruiser-alert (208) in constants.per: YES while an enemy Air Cruiser is seen, cleared with the 300 s air memory (t-air-counter-memory). DANGER is unchanged. While it is YES (TL3+, every lineup, every map):
  - heavy-weapons.per builds a Heavy Weapons Factory if there is none and trains AA Mobiles up to TL4-aa-mobile-detect-air-alert-danger-p3 (7 at 250 pop), releasing escrow;
  - troop-center.per trains AA Troopers up to TL4-aa-trooper-arm-air-alert-guard-p3 (16 at 250 pop) without the upgrade gate.
- AA Batteries already go to 12 under DANGER (tower.per), unchanged.

## 2026-12-03 - CC production restored; no Fortress before 3 CCs

- Regression from the 12-03 cheat fix: the TL3/TL4 gifts on Hard and Hardest were changed to AND caps (carbon, food and nova all under their caps). The AI spends little nova, so nova sat above its cap (650 in Hardest TL3) and stopped every gift, carbon included; CCs (carbon) stalled until about 30 minutes. Each capped gift is now split into one rule per resource with that resource's cap (metal rides with carbon), so banked nova only stops the nova gift. 26 rules became 78; amounts, timers and other facts are unchanged.
- Fortress before 3 CCs (tester): the first Fortress rule in fortress.per and tower.per had no CC check, and three tower.per rules for up to 3 Fortresses had none (one needed only 2). Every normal-game Fortress build now needs 3 CCs (building-type-count-total BLDG-MAIN >= 3). The first Fortress skips the wait in TL4 and on WATER (only 2 CCs in TL3). Monument Defense (randomgame.per) and wonder modes are unchanged.
- TL3 order stays: second Mech Factory, two Airbases or a Heavy Weapons Factory, then CCs up to 3 (homebase.per, unchanged).

## 2026-12-03 - Fortress hold no longer strands groups; all-out attacks slowed

- fortress-siege-hold (enemy Fortress seen, too little artillery) zeroed sn-number-attack-groups even with a group out, so losing artillery mid-attack stranded the group. It now needs attack-soldier-count <= 0, like the TL3 core and strength holds. Audit of every rule that zeroes attack groups: the regroup hold (entered only once the group is gone) and Defensive TL2 (never attacks) are safe; the TL1 raid recall is a deliberate recall and is unchanged.
- attack-overwhelm (army about 2.5x every enemy's) re-requested an attack every 90 s, reset t-attackgroup-alt over any cooldown, and could start a TSA during the new 5-minute rest. It now repeats every 180 s and waits while a TSA runs (attackTSAhold not EXHAUSTED) or rests (tsa-state 2). Its 100% commitment and lifted group cap are unchanged.

## 2026-12-03 - TEST-PROBE block removed

- Removed the TEST-PROBE block from the end of attack.per (arrow-visibility probes, and a one-shot "freeze and centre" probe that zeroed attack groups and group sizes for one pass between minutes 4 and 15). It used goal ids 7-9 and posted "PROBE:" chat. It was meant for test builds only but shipped in the tester folder. build_release_gamedata.py still strips any future TEST-PROBE blocks. Backup: tools/probe-removal-backup-2026-12-03.

## 2026-12-03 - Attack groups no longer stranded mid-map

- Tester screenshot (TL3): an attack group of Mounted and Troopers stood idle in the middle of the map. The TL3 rule that sets sn-number-attack-groups 0 while tl3-mobile-core-ready is NO had no "no group out" guard. Readiness means a spare Strike Mech at home, so it reads NO once the army launches or its mechs die, and zeroing the groups left the deployed group standing. The air version of this was fixed on 11-23; the land rule was missed.
- That rule and the attack-strength-hold group rule now need attack-soldier-count <= 0. New groups still cannot form during either hold (only one group is allowed at a time). The fortress-siege hold is unchanged.

## 2026-12-03 - Strong home army still attacks during a raid

- Testers: the AI hesitated to attack while its defending group was a good size. The 12-02 home-defence holds (aready NO + 30 s retry, and sn-number-attack-groups 0 in TL3+) fired whenever raid-attack-memory was set, so one raider kept a large army home.
- New goal home-army-strong (204), worked out every pass in the counter-attack section: TL2 = tl2-launch-strength YES and defend-soldier-count >= land-tl2-wave-aggressive; TL3+ = attack-strength-hold NO, tl3-mobile-core-ready YES and defend-soldier-count >= land-rebuild-aggressive (the counter-attack checks). Both holds now need home-army-strong NO. While it is YES, the existing TL3+ group rule restores 1 attack group.

## 2026-12-03 - Hardest TL4 trim and Town Size Attack rest

- Hardest TL4 income, minutes 3-15: base 650c/450f/260n/15m (was 1100/775/450/25); worker bonus 75c/58f/35n/2m at 25+ and 35+ workers only (was 150c/115f/70n/3m at 25/30/35/40/45). Most per 150 s: 800 carbon (was 1850). After 15 min: 325/225/130/8 (was 550/388/225/13). Caps lowered to carbon < 1500, food < 1000, nova < 600 (all must hold) and no gift while a TSA runs (attackTSAhold not EXHAUSTED) or attack-overwhelm is YES. 4 rules (was 7).
- TSA limit and rest (attack.per 5B, new goal tsa-state 203 and timer t-tsa 23): a TSA ends after 10 min (300 s attack cooldown, same as the high-pop end; not on Easiest/Easy, which already end by timer). After any TSA ends, the pop-cap TSA start waits 5 min (not (goal tsa-state 2)). Before, HOLDING-HIGH had no timer at the cap and the pop-cap rule restarted a TSA as soon as one ended. The attack timer, join-ins, human orders and attack-overwhelm can still start one.

## 2026-12-03 - Cheat fixes: AND caps, TL3 research end, Hard TL4 brake

- Hard and Hardest TL3 gifts had their stock caps in an OR list ((or carbon (or food (or nova metal)))), so they paid whenever ANY resource was low, which is almost always. The caps are now AND (carbon, food and nova all under the cap; metal dropped from the cap because the AI banks it). 9 Hard/Hardest TL3 rules changed.
- TL3 research support (Hard and Hardest) lost its end condition when importantT3research was retired, so it paid for all of TL3. It now stops after 15 minutes in TL3.
- Hardest TL3 base income and worker bonuses had no cap at all. They now require carbon < 2400, food < 1400 and nova < 650 (the research-support caps).
- Hard TL4 gets the Hardest 11-25 brake: AND caps (carbon < 3000, food < 2000, nova < 1000), paused while attack-overwhelm is YES, full base + worker bonuses for TL4 minutes 3-15, half base and no worker bonus after 15 minutes. The 30-minute escalation (+350c/+325f/+200n plus two worker packages) is removed.
- Hardest TL4 amounts are unchanged. TL1/TL2 gifts, age-up packages and refunds are unchanged.

## 2026-12-02 - Home defence, counter-attacks and worker hunting (ideas from the Opus Naboo / Wroshyr AIs)

- No launch while the base is attacked: from TL2, an attack the AI decided on itself waits while raid-attack-memory is set (town-under-attack, held ~30 s) and retries in 30 s. Ally join-ins, human orders, a running TSA and attack-overwhelm still go.
- No new group from home defenders: in TL3+, while the base is attacked and no attack group is out, sn-number-attack-groups is 0. The existing TL3+ group rule restores 1 when the base is quiet. Groups already out are not touched (attack-soldier-count == 0 is required).
- Counter-attack: when the base goes quiet after an attack and a strong army is home (TL2: tl2-launch-strength YES and land-tl2-wave-aggressive spare soldiers; TL3+: no strength, fortress or regroup hold, mobile core ready, land-rebuild-aggressive spare soldiers), t-attackgroup-alt is brought forward to 10 s. The normal readiness checks still decide. Not on Easiest/Easy/Moderate or WATER. New goal home-defence-seen (225): 0 quiet, 1 attacked, 2 just went quiet.
- TL4 worker hunting: when no enemy has MIL_POP_A military and we have MIL_POP_B, attack groups target workers instead of threat units or buildings. The threat targets come back on their own when an enemy army reappears.

## 2026-11-25 - Hardest TL4 income: capped, tapered, braked

- Testers report the AI is only overpowered in TL4: unlimited income gives it runaway momentum. Hardest's TL4 timer income had no stock cap (+1100 carbon/+775 food/+450 nova every 150 s, plus worker bonuses) and grew after 30 minutes in TL4.
- Every Hardest TL4 gift now requires carbon < 3000, food < 2000 and nova < 1200 (no banking) and pauses while attack-overwhelm is YES (army about 2.5x every enemy).
- Minutes 3-15 of TL4 keep the full base and worker bonuses; after 15 minutes the base is halved and worker bonuses stop. The 30-minute escalation is removed. TL1-TL3, the age-up packages, refunds and all other difficulties are unchanged.

## 2026-11-25 - Cheat reduction (conservative first step) - ROLLED BACK

- Rolled back the same day after testing: cheats.per is restored to its pre-cut version (catch-up grants and full Hardest amounts are back). The Air Cruiser and heavy-mech targeting changes below are kept. A replacement cheat design is pending.

- Removed the age-behind catch-up grants (Hardest only): +30 food every pass in TL1 after 10 minutes or once any enemy/ally reached TL2, and repeating TL2/TL3 packages (up to +300 carbon/+300 food/+180 nova/+15 ore per timer tick) whenever any enemy or ally was a tech level ahead.
- All remaining Hardest script grants (age-up packages, timer income, worker bonuses, building and turret refunds) are 75% of their previous amounts, rounded. The opening normalization (-500) and the EXTREME custom difficulty are unchanged; Hardest's engine-side resources per tech level are not controlled by the script.
- One visible Air Cruiser now raises the DANGER air alert (it raised GUARD; DANGER needed two). Air Cruisers count 1:1, and GUARD only produced 1-2 AA Mobiles and 4-8 AA Troopers in TL4, which testers found far too weak against them.
- TL4 heavy-mech targeting compared the 8x enemy line count with an unscaled package value, so one heavy mech switched it on. A new TL4-enemy-mech3-x8 constant (8x TL4-mech3-arm-p1) sits beside every definition in both population files.

## 2026-11-25 - x8 scaling for mech, boat and trooper detection

- The mech detection ladder (P2 > 5, P3 > 10, P4 > 20 and the mixed >= 6 pairs) used real-unit numbers on Mech 1-4 lines that read about 8x, so one Strike Mech reached P2 and three reached P4. Mech 1-4 thresholds are now > 47, > 87, > 167 and >= 48 (6+, 11+, 21+ real). Unique lines on the same ladder (Destroyer Droid, Ski Speeder, Gladiator Droid) read 1:1 and keep 5/10/20.
- Boat detection uses the same ladder and is scaled the same way (assumed 8x like other civ-variant lines).
- Trooper memory (visible Lasers/Mounties) now needs 4+ real of one type or 2+ of each for P1 (32/16), and 12+ or 6+ of each for P2 (96/48).

## 2026-11-25 - Air alerts, drop-offs and tech priority

- Air alerts: Fighter/Bomber/Attacker/Interceptor line counts read about 8x per real unit with players-unit-type-count (AI Scripters, Ballbarian/ER), so one Fighter jumped straight to the DANGER alert and the largest AA packages. GUARD now needs 3+ real units (> 23) and DANGER 6+ (> 47); the mixed Fighter+Attacker and Bomber+Attacker checks are scaled the same way. Air Cruiser and unique air lines read 1:1 and are unchanged. Attacker/Interceptor are assumed to share the 8x behaviour.
- Drop-offs: TL2's second Nova Processor now waits until the nearest nova is more than 7 tiles from any drop-off. The TL2+ Carbon Processor rule counted only finished buildings, so it could order another every pass while one was a foundation; it now counts foundations. TL2 is capped at 4 and needs carbon more than 5 tiles away; TL3+ keeps its old reach.
- Tech priority: trooper upgrades (War Center armor 1-3, Stimpacks; Troop Center Laser-3, Lighter Armor, Portable Scanners) wait for a trooper-upgrades-open gate: 90 s into TL3+, a real trooper core (TL3-trooper-core-p2 completed Lasers or Mounties) and, in mech lineups, Light Plating first. Other optional TL3/TL4 techs in the War Center, Troop Center and Research Center wait 90 s into the age. The mech range/damage/plating chain, the AA Trooper upgrade and all TL2 techs are unchanged.

## 2026-11-25 - Closest-first Processors and larger TL1 town

- First Carbon and Food Processors are placed close to the Command Center. AI Scripters testing found the engine puts Processors as close to the maximum search distance as it can, so the fixed 13-tile Carbon limit and the 20-tile Food limit (used on any map with huntables) put the first ones far out even with trees or berries nearby. Both now start tight (Carbon 9, Food 8) and widen one step every 15 s that a first-Processor build was attempted but nothing was placed (Carbon 9-11-13-15-17-19, Food 8-11-14-17-20). Nursery (savetheanimals) distances are unchanged. Later Processors keep their existing distances.
- TL1 town size is 2 tiles larger at each step (16, 18, 20; was 14, 16, 18), and the smallest TL2 town size is 20 (was 18) so it never shrinks when ageing up.

## 2026-11-25 - Scan pulse and grouped air raids

- Lower CPU: the TL3+ attack-strength opponent/band block, attack-overwhelm, TL2 enemy-stronger and TL2 launch-strength rules (146 rules) now recompute on a 2-second scan pulse (timer 21, goal 68) instead of every pass. Their goals keep the last result in between, so decisions lag by at most about 2 s.
- Air raids no longer stream into anti-air. The SWGB-only air group SNs were never set and the AI ran up to 40 engine air groups at the default size, so Fighters launched a few at a time. TL3+ now uses one air attack group no smaller than the TL3 Fighter core (land-wave-rush) and capped at land-rebuild-rush, like ground groups; the cap lifts to popcap while attack-overwhelm is YES. The TL3 core hold still sets air groups to 0 when nothing is deployed.

## 2026-11-24 - TL2 launch strength and larger TL2 waves

- TL2 attacks now wait until the AI's military is at least 1.25x the strongest enemy's (`players-military-population any-enemy`, compared in 47 bands about 10 percent apart, so the effective requirement is 1.25-1.4x). Ally join-ins and human attack orders bypass it. A held attack retries every 30 s, and Rush/Aggressive may train extra Lasers up to land-wave-defensive while held. TL1, including the gremlin harass, is unchanged.
- TL2 Trooper and Mounted targets (every tier) are 1.5x larger in all 80 population/difficulty packages. TL2 Rush/Aggressive wave floors are doubled but capped at the always-reachable army (Troopers plus Mounted at two Lasers per Mountie), so every wave can be built. Knights are not trained in TL1/TL2 and stay out of these numbers. 200 pop: Troopers/Mounted 6/6, waves 5/7 -> 9/9. 250 pop: waves 6/8 -> 12/12.

## 2026-11-23 - Rule-evaluation optimization and economy retask pacing

- Rule-gate chains in fortress.per (16 chains, 176 gate rules) and troop-center.per (11 chains, 86 gate rules) now start each gate with `(goal rule-gate YES)` and check cheap goal/age gates before unit counts and `can-train`. Once a gate fails, the rest of the chain is skipped. Each chain still produces the same YES/NO result.
- Monument/holocron targeting in attack.per checks its strategic number first, so the any-enemy/any-neutral monument scans run only when the value would change.
- One-shot Gaia resource detection (berries, hunt, fish, vents, nova, ore: 17 rules) stops checking after 2 minutes instead of scanning all match on maps that never meet the threshold. Map-marker and HYBRID fallback detection now runs only in the first 8 s; the mode announced as "Final map mode" is final and is no longer rescanned every pass.
- TL3 air raids are no longer pulled home mid-attack. The TL3 hold that zeroes air attack groups now applies only while no air group is out; before, it fired as soon as every Fighter had launched (no spare at home), so raids killed a defender, hovered, and were recalled before hitting workers. The hold still applies at the start of TL3 and after a raid is wiped out.
- Gameplay test: the economy retask cooldown (t-economy) is now 50 s instead of 30 s, following AI Scripters tests that found retasking more often than every 50-60 s wastes walking time. The first switch is still at 30 s.

## 2026-11-13 - Attack audit repairs

- TL3 opens with its completed Fighter/Strike core instead of waiting for optional Trooper upgrades. Rush no longer reapplies that hold or keeps its economy pause after the core is ready.
- Removed obsolete map/lineup checks that could demand ground troops from a Fighter opening. Ground-led attacks retain wave-size checks.
- Incidental ground losses no longer stall TL3 Fighters. Strike-led TL3 and TL4 regrouping remain.

## 2026-11-12 - Startup announcements and worker recovery

- Restored the one-shot personality, main-lineup, and enabled-support announcements. Kept the existing personality/composition choices and random draws.
- Fixed worker-recovery gaps near maximum population or when food is locked in escrow: TL3/TL4 can rebuild a severely depleted workforce up to one quarter of the applicable map/trade worker budget, including queued workers. Existing food escrow may fund replacements; native population space, costs, and completed production buildings still apply.
- Preserved existing resignation rules and dialogue. The tester replay used an earlier/uncertain build, so the exact cause of its missing resignation/weak responses is not confirmed.

## 2026-11-11 - Native script loading repair

- Corrected the TL3 reserve rules in combat-arm.per: AND accepts two operands, so three/four-condition branches now use nested binary expressions.
- Kept the same conditions, actions, thresholds, and rule order. Fixed 40 rules.
- Added logical-arity validation to exports and a regression check covering all 56 modules. Balanced parentheses alone did not detect this error.
- 51 focused/regression tests passed; native fresh-match loading must still be confirmed.

## 2026-11-11 - P5/P6 army and support packages

- Validation: 128 regression tests passed and all 80 population/difficulty tables passed scaling checks. Steam and formally named gamedata_x2 files are synchronized; fresh native-match playtesting remains.
- Added two higher TL3/TL4 package tiers: P5 targets 125% of P4 and P6 targets 150%, rounded up. Zero targets stay zero. TL1/TL2 openings and existing P1-P4 values remain unchanged.
- Expanded main armies, composition support, siege, unique units, and WATER/HYBRID fleets. Support includes Mounted Troopers, Grenadiers, Transport Mechs, Assault/Destroyer support, Bombers, and Jedi Masters. Previously truncated P2/P3 production paths can continue into the higher packages.
- The selected TL3 mobile body can reach the new targets in every lineup: Fighters with aircraft support, Strikes without it. Preserved existing threat detection, support flags, and counter prerequisites. Extra Fighter/Bomber tiers follow the existing main-body requests; Attackers keep their higher-tier production priority.
- Extended the TL3 Mounted ratio checks through the new maximum while retaining two completed Lasers per Mountie and one Mounted order per pass. TL2's ratio range is unchanged.
- Kept all separate civilization population branches and map-specific targets. Queued units count toward the new caps; native resources, unit availability, and the game population cap still control training. No new resource grants or population cheats.

## 2026-11-11 - Code cleanup

- Retained separate civilization population tables for planned civilization-specific tuning. Reverted the shared-table consolidation; the earlier combat-planning and dead-code cleanup remains.
- Consolidated TL3 completed-reserve and queued-production planning in combat-arm; attack and production consume the shared decision. Preserved existing thresholds, unit choices, and production order.
- Removed six unused bookkeeping goals, dead status probes, no-op rules, and empty map metadata branches. No map objects or resource support changed.
- Removed 126 rules and approximately 1,600 source lines. Added regression guards for a single policy owner and the engine's fact limit; compared readiness and queued training requests with the pre-cleanup snapshot.

## 2026-11-11 - Faster TL2 spine and mobile TL3 armies

- War Center + Mech Factory are now the completed TL2 spine for TL3 advancement on every map and personality, in either order. Removed the Spaceport/Temple dependency and the extra two-minute TL2 age-up wait; normal native food/nova costs still apply. First Spaceport and optional early Temple spending move to TL3. TL2 farm prerequisites now follow the new spine.
- TL2 aims for at most two Laser Turrets after the completed spine, with three builders per turret. Removed Defensive's turret-first construction lockdown and all eight/five-builder overrides.
- TL2 mines use one builder, require the completed spine, and stop at two live mines or the two-construction-order budget. Existing mines occupy that budget. This prevents pending construction from creating a mine queue and prevents endless paid replacements during TL2. The existing spendable-carbon buffer remains.
- Shield Generators now wait for a completed Fortress, including the special-mode shield rules. A Fortress foundation does not qualify.
- Defensive and Rush both attempt their TL1 Mounted attack again; removed Defensive's 50/50 opening roll. Existing treaty, attack-memory and recall safeguards remain. The newer TL2/TL3 Laser-to-Mounted ratio is retained.
- TL3 always produces a mobile core: Fighters when aircraft support is YES, Strike Mechs when it is NO. This works in every normal lineup, maintains the population-scaled opening floor and rolling reinforcement reserve, and prioritizes that core over optional Laser/Mounted expansion and upgrades. Bounded Bomber counter priority remains.
- Troopers alone, queued mobile units, or a mobile core already counted in the deployed force cannot authorize a fresh TL3 group. Fighter-based releases bypass ground-troop batch requirements; Strike-based releases keep ground batching. WATER can still launch its fleet while its ground/air core rebuilds. Exact engine group membership and escort behavior still need fresh-match testing.
- No resource grants, new resource cheats, or extra difficulty support were added. Existing cheat-support code and resource-grant actions are unchanged.


This file tracks major public-facing changes to the Expanding Fronts AI scripting project.

## 2026-11-09 - Aggressive can attack first

- Removed Aggressive's TL2 requirement to be attacked before it can launch. It can now initiate attacks using its normal readiness checks.
- Army minimums, batch checks, cooldown, treaty permission, and automatic/manual/scenario holds still apply. Defensive's TL2 attack hold is retained.

## 2026-11-09 - Warships before fishing expansion

- WATER/HYBRID combat-boat requests now run before transports, naval upgrades, and fishing boats. This prevents the early WATER trawler request and fishing expansion from always taking the first available Shipyard opportunity.
- TL2 combat boats no longer require fish to be present. HYBRID can request its first military Shipyard from TL2 without meeting fishing-economy thresholds, while still requiring Carbon Processing, Power, affordability, and the normal construction/raid gates.
- Fishing no longer depends on the legacy fishing/attack turn flag, which could remain stuck after the combat fleet filled its caps or became unavailable.
- Existing fishing and military unit caps remain unchanged. Trawlers can use remaining production when combat boats cannot train or have met their targets; this does not cancel already queued boats or guarantee simultaneous production in separate Shipyards.
- Rule tests cover WATER/HYBRID at TL2-TL4, every personality, no-fish maps, emergency naval AA, fishing fallback, and HYBRID's first Shipyard. Native resource timing, power placement, and fleet movement still require playtesting.

## 2026-11-09 - Laser Troopers before Mounted support

- TL2/TL3 Mounted Trooper orders now require two completed Laser Troopers per Mounted Trooper after the new order. Existing and queued Mounties count toward the limit; queued Lasers do not qualify. Only one Mounted order is requested per scan, and Laser losses pause new Mounties until the ratio is restored.
- Mounted upgrades wait for completed Lasers to satisfy both that ratio and the age/map P2 Laser core. TL3 Mounted-support lineups can train and upgrade their Laser core without requiring Repeater support; their first core tier need not wait for a Strike Mech.
- Removed TL2 rush Laser prerequisites that waited for Mounted counts, making support depend on the Laser core in one direction. Existing unit caps remain, and TL1 scouting/TL4 Mounted packages retain their earlier behavior.
- Seven focused rule tests pass, including queued units, loss recovery, upgrade gates, all map variants, existing package bounds, and affected rule sizes. Native production timing and defensive movement still require playtesting.

## Counter response reliability â€” November 9, 2026

- TL3 mech pressure prioritizes capped Bombers over Fighters, including P3/P4 alerts.
- Added delayed mech estimates on the existing Jedi intelligence clock; published Jedi warnings refill capped Hunter targets.
- Restored a bounded Pummel package for enemy buildings detected within the current town radius. See COUNTER_RESPONSE_NOTES.md for engine limits and validation.

## 2026-11-09

- Shared ground readiness now supplies ordinary batch vetoes, WATER ground commitments, and direct Master pulses. Pending Master requests wait for a proper batch and existing holds; a direct pulse consumes its permission so ordinary ground execution cannot reuse it in the same scan. Fleet/air independence and existing production targets are retained.
- Centralized ordinary ground/air/fleet commitment percentages in `groups.per`, included at their original execution position. Added standard-library regression tests in `tests/` and documented attack-setting ownership. Expanded attack rules retain identical conditions, actions, and order.
- WATER holds undersized ground commitments independently of fleet/air launches and commits ready ground waves together. Removed its continuous compact-town clamp, which fought normal and TSA radius changes every scan. Transport assignment and existing ground production quotas remain unchanged; engine movement and loading still need playtesting.
- TL3/TL4 LAND/HYBRID ground strategies set engine attack-group minimums from their population-scaled committed wave, with a matching larger maximum. Existing launch reserves remain independent; WATER sealift and early raids are unchanged.
- Low/guard Interceptor production follows the Attacker core; DANGER retains emergency priority. AIR lineups can rebuild to their full Attacker target after Fighter cover is satisfied, even with troop sightings. Fighter rules and aircraft target counts are unchanged.
- WATER no longer inherits forced worker, ground, or aircraft targeting preferences. Its attacks retain intelligent targeting and reactions to incoming fire.
- Every WATER personality builds a Spaceport followed by a War Center and completes both before TL3. Defensive's turret-first construction hold does not delay this pair.
- Unmarked maps default to LAND and fall back to HYBRID when fish or aquatic carbon vents are present. Explicit map objects retain priority; WATER and ASTEROID require those objects.
- Source and prototype scripts are synchronized. Script-level targeting, map-detection, and advancement checks pass; fresh-match playtesting remains necessary.

## Unreleased

- Added public repository structure.
- Added README documentation.
- Added `.gitignore`.
- Added prototype `.per` AI script files.
- Added notes explaining the project purpose, status, and file format.

## Notes

This project is currently prototype AI work. Some behavior may still be experimental, incomplete, or undergoing reorganization.
