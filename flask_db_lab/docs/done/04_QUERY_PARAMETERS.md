# Challenge 4: Query parameters

A query parameter is extra information after `?` in a URL. Here, `q` will
filter the timeline by text in an event's date or description.

## 1. Read the search term

After completing [challenge 3](03_JSON_DATA.md), add `request` to your Flask
import in `app.py`. Keep the other imports you already use:

```python
from flask import Flask, abort, jsonify, render_template, request
```

Replace the body of your existing home-route function with:

```python
query = request.args.get("q", "").strip()
filtered_events = [
    event for event in EVENTS
    if query.casefold() in event["when"].casefold()
    or query.casefold() in event["what"].casefold()
]
return render_template("index.html", events=filtered_events, query=query)
```

Keep the existing `@app.route("/")` decorator and function name. `strip()`
removes surrounding spaces, and `casefold()` makes matching case-insensitive.
An empty query matches every event. The original list is not changed.

## 2. Add a search form

In `templates\index.html`, put this between the introductory paragraph and
the `<ol>`:

```html
<form method="get" action="{{ url_for('home') }}">
  <label for="q">Search events</label>
  <input id="q" name="q" value="{{ query }}">
  <button type="submit">Search</button>
  <a href="{{ url_for('home') }}">Clear</a>
</form>
```

A GET form puts `q` in the URL; Jinja
escapes the displayed query automatically.

Optionally, put this inside the event loop, just before `{% endfor %}`, to
show feedback when nothing matches:

```html
{% else %}
  <li>No events found.</li>
```

## 3. Try it

With the app running, visit <http://127.0.0.1:5000/?q=roman>. You should see
the two Roman Empire events. Try `ROMAN`, a date such as `1969`, and a term
that matches nothing. Clear the search to see all events again.

This searches the raw descriptions, including any HTML tags in your original
data. The API and individual-event routes are unchanged.

**Next:** [A form](05_ADD_EVENT_FORM.md).
