# Challenge 2: Dynamic routes

A dynamic route takes part of the URL and passes it to a Python function.
You'll use it to display one timeline event at a time.

## 1. Add the route

After completing [challenge 1](01_JSON_API.md), add `abort` to your Flask
import in `app.py`:

```python
from flask import Flask, abort, jsonify, render_template
```

Add this route below the existing routes:

```python
@app.route("/event/<int:index>")
def event_detail(index):
    if index >= len(EVENTS):
        abort(404)
    return render_template("event.html", event=EVENTS[index])
```

`<int:index>` matches a non-negative integer and gives it to the function as
`index`. Python lists start at zero, so `0` is the first event. `abort(404)`
returns a "not found" response instead of trying to access an invalid index.
Negative and non-integer URLs do not match this route and also return 404.

## 2. Create the page

Create `templates\event.html`:

```html
{% extends "base.html" %}

{% block title %}{{ event.when }} | A Timeline of Human History{% endblock %}

{% block content %}
  <h1>{{ event.when }}</h1>
  <p>{{ event.what | safe }}</p>
  <a href="{{ url_for('home') }}">Back to timeline</a>
{% endblock %}
```

This uses `templates\base.html` from step 9 of [the Flask guide](FLASK_GUIDE.md),
which supplies the `<head>`, stylesheet link, and `<main>` element. If you
skipped step 9, create `base.html` first.

`home` is the name of the home-route function in `app.py`. As in the original guide, use
`safe` here only while every description comes from your own trusted data.
Challenge 5 removes it before accepting user input.

## 3. Try it

With `flask --app app run --debug` running, visit:

- <http://127.0.0.1:5000/event/0> for the first event.
- <http://127.0.0.1:5000/event/16> for the last of the original 17 events.
- <http://127.0.0.1:5000/event/999> for a 404 response.

Event indexes are positions in the list, not permanent identifiers: inserting
or reordering entries changes which event an address refers to.

**Next:** [Move the data out of code](03_JSON_DATA.md).
