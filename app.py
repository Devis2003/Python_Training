# This script reads a CSV file, filters out rows where the age is less than 18, and writes the filtered data to a JSON file.
# build part of day 1

import csv
import json


def read_csv(file_path):
    with open(file_path, "r") as file:
        reader = csv.DictReader(file)
        return list(reader)


def filter_adults(rows):
    filtered = []

    for row in rows:
        if int(row["age"]) >= 18:
            filtered.append(row)

    return filtered


def write_json(data, output_file):
    with open(output_file, "w") as file:
        json.dump(data, file, indent=4)


def main():
    rows = read_csv("data.csv")

    filtered_rows = filter_adults(rows)

    write_json(filtered_rows, "output.json")
    


main()