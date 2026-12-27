
import urllib.request
import urllib.error
import time
import csv
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor

WEBSITES = [
    "https://www.google.com",
    "https://www.github.com",
    "https://www.microsoft.com",
    "https://www.wikipedia.org",
    "https://www.python.org"
]


def check_website(url):
    start_time = time.perf_counter()

    try:
        request = urllib.request.Request(
            url,
            headers={"User-Agent": "Python-Uptime-Monitor/1.0"}
        )

        with urllib.request.urlopen(request, timeout=10) as response:
            status = response.status
            result = "UP" if 200 <= status < 400 else "DOWN"

    except urllib.error.HTTPError as error:
        status = error.code
        result = "DOWN"

    except Exception as error:
        status = "N/A"
        result = "DOWN"

    response_time = round(
        (time.perf_counter() - start_time) * 1000, 2
    )

    return [
        url,
        result,
        status,
        response_time,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ]


def save_report(results):
    with open("uptime_report.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Website",
            "Status",
            "HTTP Code",
            "Response Time (ms)",
            "Checked At"
        ])

        writer.writerows(results)


def main():
    print("===== WEBSITE UPTIME MONITOR =====\n")

    with ThreadPoolExecutor(max_workers=5) as executor:
        results = list(executor.map(check_website, WEBSITES))

    for website, status, code, response_time, checked_at in results:
        print(f"Website: {website}")
        print(f"Status: {status}")
        print(f"HTTP Code: {code}")
        print(f"Response Time: {response_time} ms")
        print("-" * 40)

    save_report(results)

    up_count = sum(1 for result in results if result[1] == "UP")
    down_count = len(results) - up_count

    print("\n===== SUMMARY =====")
    print("Total Websites:", len(results))
    print("Online:", up_count)
    print("Offline:", down_count)
    print("\nReport saved: uptime_report.csv")


if __name__ == "__main__":
    main()
