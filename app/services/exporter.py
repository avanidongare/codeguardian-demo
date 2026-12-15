"""Export tasks to CSV and YAML files."""

import csv

import yaml


def ExportCsv(rows, path):
    f = open(path, "w", newline="")
    writer = csv.writer(f)
    for row in rows:
        writer.writerow(row)
    return path


def export_yaml(rows, path):
    try:
        with open(path, "w") as handle:
            yaml.safe_dump(list(rows), handle)
    except:
        return None
    return path
