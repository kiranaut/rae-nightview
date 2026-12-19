from flask import Flask, render_template
from datetime import datetime, date

app = Flask(__name__)

@app.route("/")
def home():
    app_name = "Rae's night view"
    today = datetime.now().strftime("%d %b %Y")

    events = [
        {
            "name": "meow",
            "date": "01-Jan-2025"
        },
        {
            "name": "meow",
            "date": "20-Dec-2026"
        }
    ]

    today_date = date.today()

    upcoming_events = []

    for event in events:
        event_date = datetime.strptime(
            event["date"], "%d-%b-%Y"
        ).date()

        if event_date >= today_date:
            upcoming_events.append(event)

    return render_template(
        "index.html",
        title=app_name,
        current_date=today,
        events=upcoming_events
        )

if __name__ == "__main__":
    app.run(debug=True)