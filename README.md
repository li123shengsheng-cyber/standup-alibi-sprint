[![make.fun · u-lively-coyote-81-standup-alibi-sprint-7a5a6101](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101.svg?ref=nct8f6hz)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101?utm_source=github&utm_medium=readme&utm_campaign=u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![rank](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/li123shengsheng-cyber/standup-alibi-sprint/rank.svg?ref=nct8f6hz)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![reward](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/li123shengsheng-cyber/standup-alibi-sprint/reward.svg?ref=nct8f6hz)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101?utm_source=github&utm_medium=readme&utm_campaign=u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

# Standup Alibi Sprint

One-line excuse for missing the morning standup, for the
[make.fun bounty](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101).

## The entry

> I missed standup because the elevator got stuck between floors and spent twenty minutes apologizing to me in three languages before the doors opened.

149 characters — inside the gate's 1–180 range, a single sentence.

## How it was chosen

Three candidates were drafted and scored against the judge brief's five
criteria, in the brief's priority order (excuse → twist → one breath →
concrete detail → fresh wording), weighted 5/4/3/2/1:

| Draft | Line (short) | Total / 5 |
|---|---|---|
| A | smart speaker turns "stand up" into squats since 8:40 | 4.60 |
| **B** | **elevator apologizes in three languages** | **5.00** |
| C | cat claims keyboard as heated bed at 8:58 | 5.00 |

B and C tied on the rubric; B won the tie-break by hand: its twist (a
stuck elevator apologizing in three languages) is the most unexpected
while still sounding like something a person would say, and its payoff
lands in one clean arc. C's cat-on-keyboard is a familiar trope, and A's
line leans on a pun rather than a situation.

## Run

```sh
python3 main.py        # writes /output/entry.txt
```

Python stdlib only, no randomness, no network. Set `ENTRY_OUTPUT` to
override the output path. The program self-checks the 1–180 character
gate before writing. Two runs produce byte-identical output.
