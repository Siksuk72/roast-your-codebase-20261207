# One Line, No Mercy: Roast Your Codebase

A program that writes one brutally honest roast of a messy codebase to
`/output/entry.txt`.

The line targets the most familiar sin in any long-lived repo: error handling
that swallows every exception, logs nothing about it, and then gets praised
as "resilient". One sentence, no filler, punch at the end.

Run it with:

```sh
python3 main.py
```

It writes exactly one line to `/output/entry.txt`.
