import requests

BASE_URL = "https://api.openf1.org/v1"

TEST_SESSION_KEY = 11271
TEST_DATE_START = "2026-05-01T20:38:00"
TEST_DATE_END = "2026-05-01T20:38:10"

TEAM_COLORS = {
    1:  "#3671C6",  # Verstappen - Red Bull
    4:  "#FF8000",  # Norris - McLaren
    16: "#E8002D",  # Leclerc - Ferrari
    44: "#27F4D2",  # Hamilton - Mercedes
    63: "#27F4D2",  # Russell - Mercedes
    55: "#E8002D",  # Sainz - Ferrari
    81: "#FF8000",  # Piastri - McLaren
    14: "#358C75",  # Alonso - Aston Martin
    10: "#64C4FF",  # Gasly - Alpine
    31: "#64C4FF",  # Ocon - Alpine
}

def get_all_drivers_latest(session_key, date_start, date_end):
    url = f"{BASE_URL}/location?session_key={session_key}&date>={date_start}&date<={date_end}"
    print(f"Fetching: {url}\n")
    response = requests.get(url)
    data = response.json()

    if not isinstance(data, list):
        print(f"Unexpected response: {data}")
        return {}

    print(f"Got {len(data)} position records")

    latest = {}
    for entry in data:
        if not isinstance(entry, dict):
            continue
        driver = entry['driver_number']
        latest[driver] = entry

    return latest

if __name__ == "__main__":
    print("Using historical test session (Miami Sprint Qualifying)...\n")

    positions = get_all_drivers_latest(
        TEST_SESSION_KEY,
        TEST_DATE_START,
        TEST_DATE_END
    )

    if not positions:
        print("No positions returned.")
    else:
        print()
        for driver, pos in sorted(positions.items()):
            color = TEAM_COLORS.get(driver, "#FFFFFF")
            print(f"Driver #{driver:2d} | x: {pos['x']:8.1f} | y: {pos['y']:8.1f} | z: {pos['z']:6.1f} | color: {color}")