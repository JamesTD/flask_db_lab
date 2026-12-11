# Challenge 1: A JSON API

An API lets another program request your data. In this challenge, Flask will
return the timeline as JSON rather than as an HTML page.

## Before you start

Complete step 8 of [the Flask guide](FLASK_GUIDE.md). Your `app.py` should have
an `EVENTS` list and your home route should pass it to the template. Run the
commands below in PowerShell from the project folder with your virtual
environment activated.

## 1. Add the route

In `app.py`, add `jsonify` to the existing Flask import:

```python
from flask import Flask, jsonify, render_template
```

Add this route below your existing home route:

```python
@app.route("/api/events")
def api_events():
    return jsonify(EVENTS)
```

`jsonify` converts the list of dictionaries into JSON and gives the response
the `application/json` content type. It does not change `EVENTS`.

## 2. Try it

Start the app if it isn't already running:

```powershell
flask --app app run --debug
```

Visit <http://127.0.0.1:5000/api/events>. You should see an array of 17
objects, each with `when` and `what` fields. The first description contains
literal `<i>` tags because JSON is data, not a rendered HTML page.

In a second PowerShell terminal, you can also inspect the response:

```powershell
Invoke-RestMethod http://127.0.0.1:5000/api/events
```

The original page at <http://127.0.0.1:5000/> should still work.

**Next:** [Dynamic routes](02_DYNAMIC_ROUTES.md).
