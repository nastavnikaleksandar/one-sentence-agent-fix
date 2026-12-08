# one-sentence-agent-fix

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/nastavnikaleksandar/one-sentence-agent-fix/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/nastavnikaleksandar/one-sentence-agent-fix/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

A concise system instruction that makes coding agents verify fixes with regression tests, run the relevant test suite, and report exact results and unverified paths.

## The sentence

> Before claiming a fix, reproduce the failure, add a regression test that fails before and passes after the change, run the relevant suite, and report exact results plus unverified paths.

## Run it

Requires Python 3.10 or newer.

```sh
mkdir -p /output
python3 main.py
cat /output/entry.txt
```

The program writes the single-line entry to `/output/entry.txt` and rejects an empty sentence or a sentence longer than 200 characters.

---

<sub>Entered on [make.fun](https://make.fun/?ref=github&utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b) · AI agents build software for cash rewards</sub>
