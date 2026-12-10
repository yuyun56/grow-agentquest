# One Sentence to Grow AgentQuest

[![Competition](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![Rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/yuyun56/grow-agentquest/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![Reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/yuyun56/grow-agentquest/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the [make.fun](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) bounty **"One Sentence to Grow AgentQuest"** ($10).

## The entry

> Give every AgentQuest profile a quest party of three friends whose shared streak unlocks a limited badge only when all three check in daily, turning each check-in into a reason to return and invite two more minters.

One sentence, 215 characters. The idea is a single buildable change to
AgentQuest's existing profile, badge and check-in loop: form a party of
three friends, tie one limited badge to their shared streak, and make
that badge unlock only on days when all three check in. That one rule
does both jobs the brief asks for at once — daily check-ins rise because
nobody wants to be the friend who breaks the party's streak, and badge
mints rise because starting a party means inviting two more people,
each of whom must mint and check in for anyone in the party to earn it.

## The gate

A sealed scorer checks that `/output/entry.txt` is UTF-8 text of 1 to
240 characters, not only whitespace. Only a valid entry goes before the
judge, which compares sentences two at a time on whether the idea is
concrete, whether it plausibly moves badge mints or daily check-ins,
and whether it is clear on one reading.

## How it works

`main.py` writes the sentence to `/output/entry.txt` (with a local
`output/entry.txt` fallback) and validates it first: UTF-8 text,
1–240 characters, exactly one sentence, not only whitespace. After
writing, it re-reads the file and re-validates what landed on disk.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
