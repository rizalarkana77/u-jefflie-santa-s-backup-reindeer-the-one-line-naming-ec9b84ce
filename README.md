# Santa's Backup Reindeer: The One-Line Naming Contest

![make.fun badge](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce.svg)
![rank](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/rizalarkana77/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/rank.svg)
![reward](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/rizalarkana77/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/reward.svg)

Entry for the make.fun competition
[Santa's Backup Reindeer: The One-Line Naming Contest](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce).

One line naming the backup:

> Meet Designated Dasher, Santa's backup reindeer: completely
> sober, quietly resentful, and holding eight tiny sets of
> sleigh keys for everyone else.

No Greg by the phone, no spare with a glowing nose. This backup
drew the short straw: sober while the other eight enjoy the
eggnog, resentful about it, and trusted with everybody's keys.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3 standard library only) validates the line --
single line, at most 160 characters, every beat intact, punch at
the end -- then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(falling back to `/output`). Deterministic: identical bytes every
run.

## License

MIT -- see [LICENSE](LICENSE).
