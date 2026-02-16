from colorama import init, Fore, Style

init(autoreset=True)

class Generate_Report:
    # get min, max values
    def get_extreme_value(self, files, column_index, mode="max", field_name="temp"):
        result = {field_name: None, "date": ""}

        for f in files:
            with open(str(f), "r") as file:
                lines = file.readlines()

                for line in lines[2:]:
                    dayInfo = line.strip().split(",")

                    if len(dayInfo) > column_index and dayInfo[column_index]:
                        value = int(dayInfo[column_index])

                        if result[field_name] is None:
                            result[field_name] = value
                            result["date"] = dayInfo[0]

                        elif mode == "max" and value > result[field_name]:
                            result[field_name] = value
                            result["date"] = dayInfo[0]

                        elif mode == "min" and value < result[field_name]:
                            result[field_name] = value
                            result["date"] = dayInfo[0]

        return result
    
    # get average max 
    def get_average_max(self, files):
        max_temps = []

        for f in files:
            with open(f, "r") as file:
                for line in list(file)[2:]:
                    parts = line.strip().split(",")
                    if len(parts) > 1 and parts[1]:
                        max_temps.append(int(parts[1]))

        return sum(max_temps) // len(max_temps) if max_temps else 0
    
    # get average min 
    def get_average_min(self, files):
        max_temps = []

        for f in files:
            with open(f, "r") as file:
                for line in list(file)[2:]:
                    parts = line.strip().split(",")
                    if len(parts) > 3 and parts[3]:
                        max_temps.append(int(parts[3]))

        return sum(max_temps) // len(max_temps) if max_temps else 0

    # get average humidity 
    def getAverageHumidity(self, files):
        humidities = []

        for f in files:
            with open(f, "r") as file:
                for line in list(file)[2:]:
                    parts = line.strip().split(",")
                    if len(parts) > 8 and parts[8]:
                        humidities.append(int(parts[8]))

        return sum(humidities) // len(humidities) if humidities else 0

    #get daily temperatures
    def get_daily_temperatures_for_month(self, files):
        for f in files:
            with open(str(f), "r") as file:
                lines = file.readlines()

                for line in lines[2:-1]:
                    dayInfo = line.strip().split(",")
                    if len(dayInfo) > 4 and dayInfo[1] and dayInfo[3]:
                        date = dayInfo[0].split("-")[2]
                        print(
                            date
                            + " "
                            + Fore.BLUE
                            + "+" * int(dayInfo[3])
                            + Fore.RED
                            + "+" * int(dayInfo[1])
                            + Style.RESET_ALL
                            + " "
                            + dayInfo[3]
                            + "C - "
                            + dayInfo[1]
                            + "C"
                        )

