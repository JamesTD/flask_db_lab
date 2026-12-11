from flask import Flask, abort, render_template, jsonify, request, redirect, url_for
import json
from pathlib import Path

app = Flask(__name__)

with app.open_resource("events.json") as events_file:
    EVENTS = json.load(events_file)

@app.route('/')
def home():
    query = request.args.get("q", "").strip()
    filtered_events = [
        event for event in EVENTS
        if query.casefold() in event["when"].casefold()
        or query.casefold() in event["what"].casefold()
    ]
    return render_template("index.html", events=filtered_events, query=query)

@app.route("/api/events")
def api_events():
    return jsonify(EVENTS)

@app.route("/event/<int:index>")
def event_detail(index):
    if index >= len(EVENTS):
        abort(404)
    return render_template("event.html", event=EVENTS[index])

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