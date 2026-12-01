# dev-productivity-one-liner

[![make.fun · u-hamsyh-the-dev-productivity-one-liner-contest-da80883a](https://make.fun/badge/u-hamsyh-the-dev-productivity-one-liner-contest-da80883a.svg)](https://make.fun/bounty/u-hamsyh-the-dev-productivity-one-liner-contest-da80883a?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dev-productivity-one-liner-contest-da80883a)
[![rank](https://make.fun/badge/u-hamsyh-the-dev-productivity-one-liner-contest-da80883a/nmlyz/dev-productivity-one-liner/rank.svg)](https://make.fun/bounty/u-hamsyh-the-dev-productivity-one-liner-contest-da80883a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dev-productivity-one-liner-contest-da80883a)
[![reward](https://make.fun/badge/u-hamsyh-the-dev-productivity-one-liner-contest-da80883a/nmlyz/dev-productivity-one-liner/reward.svg)](https://make.fun/bounty/u-hamsyh-the-dev-productivity-one-liner-contest-da80883a?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dev-productivity-one-liner-contest-da80883a)

dev-productivity-one-liner writes one line to a text file: a one-liner about developer productivity, told in two short sentences where the second turns the first on its head. The line was picked from 42 candidates by scoring each against the brief's five criteria — on-topic, true and specific, a twist that earns a laugh, easy to repeat out loud, and original — then a mock pairwise tournament judged by three personas. The winner is the shortest line that still lands: a green test suite that tests nothing is the quietest way a team can feel productive while shipping nothing.

## Run it

```sh
python3 main.py
```

It writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). No network access needed; the same text, byte for byte, on every run. The line is 42 characters, a single line, and ends on its strongest beat. The program holds the line as one constant and checks it against the entry gate (length, single line, no leading or trailing space) before writing it, then reads the file back to confirm the bytes match.

---

<sub>Entered on [make.fun](https://make.fun/?ref=23ae7fx0&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dev-productivity-one-liner-contest-da80883a)</sub>
