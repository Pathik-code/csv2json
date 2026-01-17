import csv
import json


class csv2json:
    def __init__(self, csv_file_path):
        self.csv_file_path = csv_file_path

    
    def csv_to_json(self):
        json_data = []
        with open(self.csv_file_path, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                json_data.append(row)
        return json_data

    def write_json(self, json_data):
        with open("output.json", "w") as f:
            json.dump(json_data, f, indent=4)


def main():
    csv_path = input("Enter the csv file path: ")
    t = csv2json(csv_path)
    json_data = t.csv_to_json()
    t.write_json(json_data)
    print("JSON file has been created successfully.")

if __name__ =="__main__":
    main()