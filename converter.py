import csv
import json


class DataConverter:
    @staticmethod
    def csv_to_json(csv_file, json_file):
        data = []
        with open(csv_file, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                data.append(row)
        with open(json_file, "w") as f:
            json.dump(data, f, indent=2)
        return data

    @staticmethod
    def json_to_csv(json_file, csv_file):
        with open(json_file, "r") as f:
            data = json.load(f)
        if not data:
            return
        keys = data[0].keys()
        with open(csv_file, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(data)
