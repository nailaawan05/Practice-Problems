from pathlib import Path

class WeatherFileLoader:
    def getFilesYearly(self, year):
        file_names = self.loadFiles()
        file_by_year = []

        for f in file_names:
            if year in f.name:
                file_by_year.append(f)

        return file_by_year

    def getFilesMonthly(self, year, month):
        file_names = self.loadFiles()
        file_by_month = []

        for f in file_names:
            if year in f.name and month in f.name:
                file_by_month.append(f)

        return file_by_month

    def loadFiles(self):
        dir_path = Path("./lahore_weather")
        file_names = [fn for fn in dir_path.iterdir() if fn.is_file()]
        return file_names

