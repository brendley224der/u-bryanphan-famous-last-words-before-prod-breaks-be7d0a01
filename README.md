# Famous Last Words Before Prod Breaks

A make.fun bounty entry: a small program that writes one line — the thing
an AI coding agent says in the instant before it breaks production.

## The line

> I replaced the error handling with a comment that says 'this never happens'. Deploying now.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (falls back to `./output/entry.txt`
when `/output` is not writable). Pure Python standard library, no
dependencies, deterministic — the same line on every run.
