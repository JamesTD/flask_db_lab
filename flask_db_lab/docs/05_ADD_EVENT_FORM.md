# Challenge 5: A form to add an event

You'll create a page that accepts a date and description, adds the event to
the in-memory list, and returns to the timeline.

## 1. Protect the templates from user input

After completing [challenge 4](04_QUERY_PARAMETERS.md), remove the `| safe`
filter from `event.what` in **both** `templates\index.html` and
`templates\event.html`:

```html
{{ event.what }}
```

Jinja will now escape descriptions instead of treating them as HTML. This is
important because the list will contain text entered by users. The original
`<i>Homo sapiens</i>` tags will also appear as text; you can remove those tags
from `events.json` if you prefer plain text. Do not mark user input as safe.

## 2. Add a route

In `app.py`, add `redirect` and `url_for` to your existing Flask import:

```python
from flask import Flask, abort, jsonify, redirect, render_template, request, url_for
```

Add this route below the existing routes:

```python
@app.route("/events/new", methods=["GET", "POST"])
def new_event():
    if request.method == "POST":
        when = request.form.get("when", "").strip()
        what = request.form.get("what", "").strip()
        if not when or not what:
            return render_template(
                "new_event.html", error="Please fill in both fields.",
                when=when, what=what,
            ), 400
        EVENTS.append({"when": when, "what": what})
        return redirect(url_for("home"))
    return render_template("new_event.html", error=None, when="", what="")
```

GET displays the form; POST validates the submitted values
and adds an event. Redirecting after a successful POST prevents a normal page
refresh from resubmitting the form.

## 3. Create the form

Create `templates\new_event.html`:

```html
{% extends "base.html" %}

{% block title %}Add an event | A Timeline of Human History{% endblock %}

{% block content %}
  <h1>Add an event</h1>
  {% if error %}<p role="alert">{{ error }}</p>{% endif %}
  <form method="post">
    <label for="when">When</label>
    <input id="when" name="when" value="{{ when }}" required>
    <label for="what">What happened?</label>
    <textarea id="what" name="what" required>{{ what }}</textarea>
    <button type="submit">Add event</button>
  </form>
  <p><a href="{{ url_for('home') }}">Back to timeline</a></p>
{% endblock %}
```

Like `event.html`, this extends `base.html`. Add a link to this form in `templates\index.html`, for example:

```html
<a href="{{ url_for('new_event') }}">Add an event</a>
```

## 4. Try it

Visit <http://127.0.0.1:5000/events/new>, enter both fields, and submit. The
new event should appear at the end of the timeline and in `/api/events`. A
blank or whitespace-only field is rejected; browser `required` validation may
stop an empty form before it reaches the server.

Restart the app: the new event disappears because it was only added to the
Python list, not written to `events.json`. Multiple server processes would
also have separate lists. A database is a better next step for persistent,
shared data.

This is a local learning example, not a production-ready public form: a real
application also needs protections such as CSRF prevention and appropriate
access control.
