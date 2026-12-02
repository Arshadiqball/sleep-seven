# sleep-seven

People looking at a week of sleep before calling it enough.

Exactly seven nights. Hours are in range. Do not call it enough if the median is under 7.

The script is the gate. Claude drafts. The script accepts or rejects. Nothing is sent.

## Install

```bash
npx skills add Arshadiqball/sleep-seven
```

Manual:

```bash
cp -r skills/sleep-seven ~/.claude/skills/sleep-seven
```

## Command

```bash
python skills/sleep-seven/scripts/check.py check skills/sleep-seven/examples/input.json
```

## Test

```bash
python -m unittest discover -s tests -v
```

Python 3.11 or newer. The standard library is enough.

## What it does not do

It does not send, post, submit, or log into an account. The last step is a question: ship it, or change it?
