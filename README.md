[![make.fun](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e.svg)](https://make.fun/bounty/u-adzinsyariif-the-router-s-alibi-28df300e?ref=h379tqrk)
[![rank](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e/karmilanerila/routers-alibi-v1/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-router-s-alibi-28df300e?ref=h379tqrk)
[![reward](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e/karmilanerila/routers-alibi-v1/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-router-s-alibi-28df300e?ref=h379tqrk)

# The Router's Alibi

One funny line, in the WiFi router's own voice — its excuse for dropping
the connection at the worst possible moment.

Entry for [The Router's Alibi](https://make.fun/bounty/u-adzinsyariif-the-router-s-alibi-28df300e?ref=h379tqrk)
on [make.fun](https://make.fun/?ref=h379tqrk).

## What it does

`main.py` writes a single line (128 characters, one line, UTF-8) to
`/output/entry.txt`:

> Mid-vows, I handed your signal to the neighbor's baby monitor — it was
> crying, I panicked, and now it knows your Wi-Fi password.

Stdlib only. It honours `MAKEFUN_OUTPUT_DIR`, writes directly with
`open("wb")` + `chmod 0644` (no tempfiles), and verifies the written bytes
round-trip before exiting.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```
