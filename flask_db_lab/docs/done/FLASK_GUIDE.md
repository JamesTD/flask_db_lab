# Turning `index.html` into a Flask app

This guide shows how to turn the static timeline page into a small Flask app.
Each step explains **why** you're doing it, so try typing the code yourself
instead of copying and pasting.

By the end, your project will look like this:

```text
cloudfare_lab/
├── .venv/               # your virtual environment (not committed)
├── .gitignore
├── app.py               # the Flask application
├── requirements.txt     # Python dependencies
├── static/
│   └── style.css        # the CSS from index.html
└── templates/
    └── index.html       # the HTML, now a Jinja template
```

All commands below are for **PowerShell on Windows**, run from the project folder.

---

## Step 1: Check Python

```powershell
python --version
```

You need Python 3.9 or newer. If the command isn't found, install Python from
<https://www.python.org/downloads/> and tick **"Add python.exe to PATH"** during setup.

---

## Step 2: Create a virtual environment

A virtual environment (venv) is a separate folder of Python packages just for this
project. It stops this project's packages from clashing with other projects.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Your prompt should now start with `(.venv)`.

> **If activation fails** with an error saying "running scripts is disabled", run this
> once, then try again:
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

Remember to activate the venv **every time** you open a new terminal.

---

## Step 3: Install Flask

```powershell
pip install flask
```

Then record your dependencies so someone else (or future you) can install them:

```powershell
pip freeze > requirements.txt
```

Later, anyone can recreate the environment with `pip install -r requirements.txt`.

---

## Step 4: Add a `.gitignore`

Don't commit the venv to Git. It's large and specific to your machine. Create
`.gitignore` with:

```text
.venv/
__pycache__/
*.pyc
```

---

## Step 5: Write a "Hello" app first

Before you move any HTML, check that Flask works. Create `app.py`:

```python
from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "Hello from Flask!"
```

Run it:

```powershell
flask --app app run --debug
```

Open <http://127.0.0.1:5000> in your browser. You should see the message.

**What's happening:**
- `Flask(__name__)` creates the app. `__name__` tells Flask where to look for the
  `templates/` and `static/` folders.
- `@app.route("/")` is a *decorator*. It tells Flask to call `home()` when someone
  visits `/`.
- `--debug` reloads the server automatically when you save a file and shows helpful
  error pages. Only use it for development.

Press `Ctrl+C` to stop the server.

---

## Step 6: Move the HTML into a template

Flask looks for HTML files in a folder named exactly `templates`.

```powershell
New-Item -ItemType Directory templates
git mv index.html templates\index.html
```

(`git mv` moves the file and keeps its Git history.)

Update `app.py` so it renders the template instead of returning plain text:

```python
from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")
```

Refresh the browser. It should show the full timeline page again, now served by Flask.

---

## Step 7: Move the CSS into a static file

Flask serves files like CSS, images, and JavaScript from a folder named `static`.

1. Create `static\style.css`.
2. Cut everything **between** the `<style>` and `</style>` tags in
   `templates\index.html` and paste it into `style.css`.
3. Replace the whole `<style>...</style>` block with:

   ```html
   <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
   ```

`{{ ... }}` is **Jinja** syntax, Flask's template language. `url_for` builds the correct
URL for you (`/static/style.css`), so you never have to hard-code paths.

Refresh the page. It should look exactly the same as before. If it loses its styling,
check the browser dev tools (F12 → Network tab) for a 404 on `style.css`.

---

## Step 8: Move the timeline data into Python

This is what makes the page dynamic. Right now, all 17 events are hard-coded in the
HTML. Instead, you'll store them as Python data and let the template loop over them.

### 8a. Put the data in `app.py`

Add a list of dictionaries above your route. Here are the first two. Add the rest
yourself:

```python
EVENTS = [
    {
        "when": "~300,000 years ago",
        "what": "The oldest known <i>Homo sapiens</i> fossils date to this time, found in Morocco.",
    },
    {
        "when": "50,000+ years ago",
        "what": "People are living in Australia, the beginning of one of the oldest continuing cultures on Earth.",
    },
    # ...add the remaining events...
]
```

### 8b. Pass the data to the template

```python
@app.route("/")
def home():
    return render_template("index.html", events=EVENTS)
```

Any keyword argument you pass to `render_template` becomes a variable inside the template.

### 8c. Loop over it in the template

Replace all the `<li>` lines inside `<ol>` with a single Jinja `for` loop:

```html
<ol>
  {% for event in events %}
    <li><span class="when">{{ event.when }}</span><span class="what">{{ event.what }}</span></li>
  {% endfor %}
</ol>
```

- `{% ... %}` is for **logic** (loops, ifs).
- `{{ ... }}` is for **output** (printing a value).

### 8d. Something to notice: escaping

Refresh the page. In the first event, you'll see `<i>Homo sapiens</i>` as literal
text instead of italics. That's deliberate.

Jinja **auto-escapes** output. It turns `<` into `&lt;` so that user-supplied text
can't inject HTML or JavaScript into your page (an attack called XSS). This is a
security feature.

Because *you* wrote this data and you trust it, you can mark it as safe:

```html
<span class="what">{{ event.what | safe }}</span>
```

> Only use `| safe` on content you control. Never use it on anything a user typed in.

---

## Step 9 (optional): Template inheritance

Once you have more than one page, you won't want to copy `<head>` into every template.
Jinja lets you put the shared layout in a base template and have each page fill in
blocks.

`templates\base.html`:

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{% block title %}Timeline{% endblock %}</title>
  <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
</head>
<body>
  <main>
    {% block content %}{% endblock %}
  </main>
</body>
</html>
```

Then `templates\index.html` becomes:

```html
{% extends "base.html" %}

{% block title %}A Timeline of Human History{% endblock %}

{% block content %}
  <h1>A Timeline of Human History</h1>
  ...the rest of your page content...
{% endblock %}
```

---

## Challenges to try next

Each of these teaches a new Flask concept. Try them in order:

1. **[A JSON API](01_JSON_API.md).** Add a route at `/api/events` that returns `EVENTS` as JSON.
   *Hint:* look up `flask.jsonify`, or try simply returning the list.
2. **[Dynamic routes](02_DYNAMIC_ROUTES.md).** Add `/event/<int:index>` that shows a single event on its own
   page. What should happen if the index is out of range? *Hint:* `abort(404)`.
3. **[Move the data out of code](03_JSON_DATA.md).** Put the events in `events.json` and load them with
   Python's `json` module when the app starts.
4. **[Query parameters](04_QUERY_PARAMETERS.md).** Support `/?q=roman` to filter events containing a word.
   *Hint:* `from flask import request`, then `request.args.get("q")`.
5. **[A form](05_ADD_EVENT_FORM.md).** Add a page with a form for adding a new event (handle `methods=["POST"]`).
   Notice that new events disappear when the server restarts. That's the point where
   you'd reach for a database, such as SQLite.

---

## Troubleshooting

| Problem | Likely cause |
| --- | --- |
| `flask` is not recognised | The venv isn't activated. Run `.\.venv\Scripts\Activate.ps1`. |
| `TemplateNotFound: index.html` | The folder must be named exactly `templates` and sit next to `app.py`. |
| The page has no styling | The folder must be named exactly `static`. Check the `url_for` call and F12 → Network. |
| Changes don't appear | Check that you ran with `--debug`, then hard-refresh with `Ctrl+F5`. |
| `Address already in use` | Another server is already running. Stop it, or use `flask --app app run --port 5001`. |

---

## A note on hosting (since this repo is "cloudfare_lab")

A static `index.html` can go straight onto **Cloudflare Pages**. A Flask app is
different: it needs a running Python server, and Pages only serves static files. If
you want to deploy it, you have two main options:

- **Host it somewhere that runs Python**, such as Render, Railway, PythonAnywhere, or
  Azure App Service. Look up how to run Flask with a production server like
  `gunicorn` (Linux) or `waitress` (Windows). The `flask run` dev server isn't meant
  for production.
- **Keep using Cloudflare Pages** with **Frozen-Flask**. It renders your Flask routes
  into static HTML files at build time. This works well while your app has no forms
  or per-user data.

## Useful docs

- Flask quickstart: <https://flask.palletsprojects.com/en/stable/quickstart/>
- Flask tutorial (builds a full blog app): <https://flask.palletsprojects.com/en/stable/tutorial/>
- Jinja template designer docs: <https://jinja.palletsprojects.com/en/stable/templates/>
