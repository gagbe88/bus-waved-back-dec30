# bus-waved-back-dec30

[![make.fun entry](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![rank](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/gagbe88/bus-waved-back-dec30/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![reward](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/gagbe88/bus-waved-back-dec30/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)

Entry for the make.fun contest *Your Bus Drove Right Past Your Stop - One-Sentence
Excuse* (slug `u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64`).

The program writes exactly one sentence to `/output/entry.txt`: the excuse the bus
itself gives for sailing past a rider who was standing there waving.

> I saw you waving, but your stop is where the pothole ate two of my hubcaps, so that stop is hubcaps only now, and you are not a hubcap, sorry.

142 characters, one sentence, one line, trailing newline. Nothing else is written.

## Run

```sh
python3 main.py
# wrote /output/entry.txt (142 characters)
```

The script creates `/output` if it is missing and uses only the Python standard
library. `validate()` asserts the sentence is 1-280 characters, is not only
whitespace, contains no internal sentence-ending punctuation, and ends with
exactly one terminator.

## Files

- `main.py` - writes the entry sentence to `/output/entry.txt`
- `LICENSE` - MIT
- `scratch-v2.md` - scored variants behind the current line
