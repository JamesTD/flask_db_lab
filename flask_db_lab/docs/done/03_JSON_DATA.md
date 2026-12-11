# Challenge 3: Move the data into JSON

Storing the timeline in `events.json` separates the data from your Flask
routes. The app will read the file once when it starts.

## 1. Export your current events

After completing [challenge 2](02_DYNAMIC_ROUTES.md), activate your virtual
environment and run this from the project folder in PowerShell:

```powershell
python -c "import json; from pathlib import Path; from app import EVENTS; Path('events.json').write_text(json.dumps(EVENTS, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')"
```

This creates `events.json` alongside `app.py` from your existing list. It
overwrites that file if it already exists, so check it first if you have one.
Open the file and confirm it contains all 17 events. JSON uses double quotes
and does not permit comments or trailing commas.

## 2. Load the file at startup

At the top of `app.py`, add these imports:

```python
import json
from pathlib import Path
```

Replace the entire `EVENTS = [...]` assignment, but not your routes, with:

```python
events_path = Path(__file__).resolve().parent / "events.json"
with events_path.open(encoding="utf-8") as events_file:
    EVENTS = json.load(events_file)
```

The path is based on `app.py`, so it works even if the app is started from a
different directory. `json.load` converts the JSON array back to a Python list
of dictionaries. The existing routes can continue to use `EVENTS`.

## 3. Try it

Restart `flask --app app run --debug`, then check the timeline, `/api/events`,
and `/event/0`. They should show the same data as before.

Try editing a description in `events.json` and restart the app to see the
change. The file is read at startup; editing it does not necessarily reload
the development server. If startup fails, check the terminal for a missing
file or invalid JSON.

**Next:** [Query parameters](04_QUERY_PARAMETERS.md).
