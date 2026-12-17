# Project Walkthrough

## What the project demonstrates

This repository demonstrates a small, reproducible data-annotation workflow:

1. Read structured text records from CSV.
2. Suggest one of a fixed set of labels with transparent keyword rules.
3. Validate required information, ID uniqueness, text length and approved labels.
4. Mark suggested records for human review and invalid records for correction.
5. Produce an annotated CSV, JSON metrics and Markdown summary.

## Suggested demonstration for a portfolio

1. Run the sample dataset.
2. Open `data/output/annotated_records.csv` and inspect each suggested label.
3. Open `data/output/summary.md` and explain the status and issue counts.
4. Edit `data/input/clean_sample_records.csv` or make a copy of it with new examples.
5. Add a new label and its keywords to `config/labels.json`.
6. Run the unit tests after making changes.

## Interview explanation

A concise, accurate explanation is:

> I built a Python command-line tool that reads text records from CSV, suggests categories using configurable keyword rules, checks the records against annotation guidelines, and produces review reports. I deliberately separated suggestions from approved manual labels: suggested records are marked for human review, while records with missing fields, duplicate IDs, out-of-range text or unsupported labels are marked invalid. The project includes sample data and automated tests.

Only describe features you have personally run, tested and can explain. The keyword engine is rule-based, not a machine-learning model.
