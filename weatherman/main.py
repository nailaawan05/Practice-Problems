from file_loader import WeatherFileLoader
from report_generator import Generate_Report
import sys
from pathlib import Path

MONTH_DICT = {
    1: "Jan",
    2: "Feb",
    3: "Mar",
    4: "Apr",
    5: "May",
    6: "Jun",
    7: "Jul",
    8: "Aug",
    9: "Sep",
    10: "Oct",
    11: "Nov",
    12: "Dec",
}


def validateInput(user_input, type):
    user_input = user_input.strip()

    if type == "year":
        if user_input.isdigit() and 1996 <= int(user_input) <= 2011:
            return True

    elif type == "month":
        date_info = user_input.split("/")
        if (
            len(date_info) == 2
            and date_info[0].isdigit()
            and date_info[1].isdigit()
            and 1996 <= int(date_info[0]) <= 2011
            and 1 <= int(date_info[1]) <= 12
        ):
            return True

    return False


def convert_to_month(date):
    return MONTH_DICT[int(date.split("/")[1])]

def date_parser(date):
    month = MONTH_DICT[int(date.split("-")[1])]
    day = date.split("-")[2]
    return month, day



# ---------- REPORT FUNCTIONS ----------


def get_yearly_report(year):
    file_loader = WeatherFileLoader()
    report = Generate_Report()

    files = file_loader.getFilesYearly(year)

    if not files:
        print("No data found for that year")
        return

    max_temp = report.get_extreme_value(files, 1)
    month, day = date_parser(max_temp["date"])
    print(f"\nHighest: {max_temp['temp']}C on {month} {day}")

    min_temp = report.get_extreme_value(files, 3, "min")
    month, day = date_parser(min_temp["date"])
    print(f"Lowest: {min_temp['temp']}C on {month} {day}")

    max_humid = report.get_extreme_value(files, 7, "max", "humid")
    month, day = date_parser(max_humid["date"])
    print(f"Highest Humidity: {max_humid['humid']}% on {month} {day}")


def get_monthly_averages(year, month):
    file_loader = WeatherFileLoader()
    report = Generate_Report()

    files = file_loader.getFilesMonthly(year, month)

    if not files:
        print("No data found for that month")
        return

    max_avg = report.get_average_max(files)
    print(f"\nHighest Average: {max_avg}C")

    min_avg = report.get_average_min(files)
    print(f"Lowest Average: {min_avg}C")

    avg_humidity = report.getAverageHumidity(files)
    print(f"Average Humidity: {avg_humidity}%\n")


def get_monthly_chart(year, month):
    file_loader = WeatherFileLoader()
    report = Generate_Report()

    files = file_loader.getFilesMonthly(year, month)

    if not files:
        print("No data found for that month")
        return
    
    print(f"{month} {year}")
    report.get_daily_temperatures_for_month(files)
    


# ---------------- CLI HANDLER ----------------

if len(sys.argv) != 4:
    print("Usage:")
    print("  python main.py -e YYYY <folder>")
    print("  python main.py -a YYYY/MM <folder>")
    print("  python main.py -c YYYY/MM <folder>")
    sys.exit()

mode = sys.argv[1]
date = sys.argv[2]
folder = sys.argv[3]

# make folder usable by file_loader
Path("./lahore_weather").mkdir(exist_ok=True)

# ---------- YEARLY REPORT ----------
if mode == "-e":
    if validateInput(date, "year"):
        get_yearly_report(date)
    else:
        print("Invalid year format")

# ---------- MONTHLY AVERAGE ----------
elif mode == "-a":
    if validateInput(date, "month"):
        month = convert_to_month(date)
        get_monthly_averages(date.split("/")[0], month)
    else:
        print("Invalid date format")

# ---------- CHART ----------
elif mode == "-c":
    if validateInput(date, "month"):
        month = convert_to_month(date)
        get_monthly_chart(date.split("/")[0], month)

    else:
        print("Invalid date format")

else:
    print("Unknown option. Use -e, -a or -c")
