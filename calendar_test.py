import requests
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

url = "https://in-the-sky.org/newscalyear_ical.php"
years = [2026, 2027]

calendar_data = []

for year in years:
    params = {
        "year": year,
        "maxdiff": 7
    }

    response = requests.get(url, params=params)

    print(f"Year {year}: {response.status_code}")

    calendar_data.append(response.text)

print("Status code:", response.status_code) #checking request
print("Content type:", response.headers.get("Content-Type"))
print("\nCalendar Preview:")
print(response.text[:1000])
print("\nFirst event:")
start = response.text.find("BEGIN:VEVENT")
end = response.text.find("END:VEVENT")

print(response.text[start:end + len("END:VEVENT")])

import re
event_text = response.text[start:end + len("END:VEVENT")]

event_name = re.search(r"SUMMARY:(.*)", event_text)
event_date = re.search(r"DTSTART:(.*)", event_text)

print("\nExtracted data:")
print("\nEvent name:", event_name.group(1))
print("\nEvent date:", event_date.group(1))

events = re.findall(
    r"BEGIN:VEVENT(.*?)END:VEVENT",
    response.text,
    re.DOTALL
)

print("\nTotal events:", len(events))\

event_list = []

for event in events:
    event_name = re.search(r"SUMMARY:(.*)", event)
    event_date = re.search(r"DTSTART:(.*)", event)
    utc_date = datetime.strptime(
        event_date.group(1),
        "%Y%m%dT%H%M%SZ"
    ).replace(tzinfo=ZoneInfo("UTC"))

    wib_date = utc_date.astimezone(ZoneInfo("Asia/Jakarta"))

    event_data = {
        "name": event_name.group(1),
        "utc": utc_date,
        "wib": wib_date
    }

    print(event_data)

    event_list.append(event_data)

    if event_name and event_date:
        print("Event:", event_name.group(1))
        print("Date:", event_date.group(1))
        print("-" * 40) #separator

print("\nStored events:", len(event_list))

#h-1 event
print("\nUpcoming reminder schedule!")

for event in event_list[:5]:
    reminder_time = event["wib"] - timedelta(days=1)

    print("Event:", event["name"])
    print("Time:", event["wib"].strftime("%d %b %Y, %H:%M"))
    print("Reminder:", reminder_time.strftime("%d %b %Y, %H:%M"))
    print("-" * 40)

now = datetime.now(ZoneInfo("Asia/Jakarta"))

#future events
upcoming_events = []

for event in event_list:
    if event["wib"] > now:
        upcoming_events.append(event)

print("\nUpcoming:", len(upcoming_events))

print("\nCurrent - WIB:", now.strftime("%d %b %Y, %H:%M"))

due_reminders = []

for event in upcoming_events:
    reminder_time = event["wib"] - timedelta(days=1)

    if reminder_time <= now:
        due_reminders.append(event)

print("\nDue:", len(due_reminders))