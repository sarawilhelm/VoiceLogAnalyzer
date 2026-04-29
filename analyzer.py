import pandas as pd


class CallAnalyzer:
    def __init__(self, file_name):
        self.data = pd.read_csv(file_name)

    def total_calls(self):
        return len(self.data)

    def success_calls(self):
        return len(self.data[self.data["status"] == "success"])

    def failed_calls(self):
        return len(self.data[self.data["status"] == "failed"])

    def average_duration(self):
        return self.data["duration"].mean()

    def average_quality(self):
        return self.data["quality"].mean()

    def worst_server(self):
        failed = self.data[self.data["status"] == "failed"]
        result = failed["server"].value_counts()
        return result.idxmax()

    def worst_country(self):
        result = self.data.groupby("country")["quality"].mean()
        return result.idxmin()