---
name: sleep-seven
description: "Seven nights, each between 0 and 14 hours, and the summary cannot say enough when the median is under 7. Use when reviewing a sleep log or a week of bedtimes."
license: MIT
---

# Seven nights

Exactly seven nights. Hours are in range. Do not call it enough if the median is under 7.

This is for People looking at a week of sleep before calling it enough. The script is the gate. Fix the draft until `pass` is true. Do not send, post, file, or submit it.

## Ask for

Enter the seven nights.

Do not invent numbers, names, dates, or quotes. If an input is missing, ask for it.

## Draft

Use this shape. The file `examples/input.json` is a passing example.

```json
{
  "summary": "Short week. Bedtime drifted past midnight.",
  "nights": [
    {
      "hours": 6,
      "bedtime": "00:30"
    },
    {
      "hours": 6.5,
      "bedtime": "00:10"
    },
    {
      "hours": 7,
      "bedtime": "23:40"
    },
    {
      "hours": 6,
      "bedtime": "01:00"
    },
    {
      "hours": 5.5,
      "bedtime": "01:20"
    },
    {
      "hours": 8,
      "bedtime": "23:00"
    },
    {
      "hours": 6,
      "bedtime": "00:00"
    }
  ]
}
```

## Check

From this skill directory:

```bash
python scripts/check.py check input.json
```

Read `pass` and `violations`. If `pass` is false, change the draft and run the script again. Do not delete a violation to make it pass.

## Show this, then stop

Show the median and the summary.

Ask: Ship it, or change it?
