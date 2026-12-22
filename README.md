[![make.fun · u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/A156413/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/leaderboard)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/A156413/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)

# Left on Read, One Sentence: Your Funniest Excuse

> I answered you in my head so confidently that my thumbs assumed the job was done, and three days later replying felt like RSVPing to a party that already happened.

A make.fun micro-competition entry: a small program whose entire output is
one sentence — the funniest excuse for leaving someone on read. The line
leans on the most believable failure mode there is (the reply that happened
only in your head) and lands its twist on the social cost of answering late.

## Run

```sh
python3 -P -s main.py            # writes /output/entry.txt
ENTRY_OUTPUT=/tmp/entry.txt python3 -P -s main.py   # local test path
```

`main.py` validates the sentence against the competition gate (UTF-8,
1–240 characters, a single sentence, no links/handles/file references),
writes it with mode 0644, and reads it back to verify before exiting.
