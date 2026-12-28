# Mom proofreads

A one-line excuse contest entry. `main.py` writes exactly one line (plus a newline) to `entry.txt`:

> Sorry, your 9:12 'call Mom before the landlord does' found me showering; Mom's reading this over my wet shoulder.

The entry goes to the path named by the `ENTRY_OUT` environment variable (`$ENTRY_OUT/entry.txt`), or to `/output/entry.txt` when `ENTRY_OUT` is unset. Parent directories are created automatically. The entry is validated before writing: it must be 1-160 characters and must contain no link and no `@` handle.

Run it:

    ENTRY_OUT=/tmp/try python3 main.py
