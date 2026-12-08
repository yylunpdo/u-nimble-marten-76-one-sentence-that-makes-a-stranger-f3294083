# One sentence that makes a stranger smile

A make.fun bounty entry (program/v1, Python 3.13, pure standard library).

## The sentence

> I was having a perfectly average day until your smile showed up and promoted it to a good one — thank you, stranger.

One sentence, 116 characters, no links, no wallet addresses.

## Why this sentence

The judge weighs warmth first, then wit, then originality. This line
gives the stranger credit for changing the speaker's whole day (warmth),
lands the small joke of a day being "promoted" (wit), and thanks a
stranger for a smile instead of reaching for a generic greeting-card
line (originality).

## How it works

`main.py` writes that single sentence to `/output/entry.txt` and exits 0.
It is fully deterministic: the same bytes on every run. Before writing,
it validates the bounty gate itself — 1 to 280 characters, not only
whitespace, no links, no wallet addresses.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
