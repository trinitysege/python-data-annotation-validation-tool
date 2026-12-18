# Python Data Annotation and Validation Tool


> **Employer portfolio:** [View the complete 12-project AI & Data Portfolio](https://github.com/trinitysege/python-data-annotation-validation-tool/blob/main/EMPLOYER_PORTFOLIO.md) — a role-based directory linking every live demonstration to its source repository.

A small Python project demonstrating a repeatable text-annotation and data-quality workflow. It reads text records from a CSV file, suggests categories using configurable keyword rules, checks records against annotation guidelines, and generates review reports.

> **Important:** This is a rule-based demonstration, not a trained AI or machine-learning model. Every rule-based suggestion is marked `needs_review` and should be checked by a human before being treated as a correct annotation.

## Features

- Reads UTF-8 CSV files containing `record_id`, `text` and `label` columns.
- Suggests one of five configurable labels: `billing`, `technical_support`, `account_access`, `general_feedback` or `other`.
- Preserves valid manually supplied labels.
- Detects missing IDs, duplicate IDs, blank text, text outside the configured length range and labels not in the approved list.
- Marks rows as `validated_manual`, `needs_review` or `invalid`.
- Produces an annotated CSV, JSON metrics and a Markdown summary.
- Includes sample datasets, annotation guidelines, automated unit tests and a GitHub Actions workflow.
- Uses only the Python standard library; no paid API key or external service is required.

## Project structure

```text
python-data-annotation-validation-tool/
├── .github/
│   └── workflows/
│       └── tests.yml
├── annotation_tool/
│   ├── __init__.py
│   ├── __main__.py
│   ├── annotator.py
│   ├── cli.py
│   ├── config.py
│   ├── io_utils.py
│   ├── pipeline.py
│   ├── report.py
│   └── validators.py
├── config/
│   ├── guidelines.json
│   └── labels.json
├── data/
│   ├── input/
│   │   ├── clean_sample_records.csv
│   │   └── sample_records.csv
│   └── output/
│       └── .gitkeep
├── docs/
│   ├── annotation_guidelines.md
│   └── project_walkthrough.md
├── tests/
│   ├── test_annotator.py
│   ├── test_pipeline.py
│   └── test_validators.py
├── .gitignore
├── LICENSE
├── README.md
├── pyproject.toml
└── requirements.txt
```

## Requirements

- Python 3.10 or later.
- Git (recommended for version control).
- No third-party Python packages are required.

Check your Python version:

```bash
python --version
```

On some Windows installations, use `py --version` and replace `python` with `py` in the commands below if necessary.

## Run the project

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run the sample dataset:

```bash
python -m annotation_tool
```

The default run uses `data/input/sample_records.csv` and writes these files to `data/output/`:

- `annotated_records.csv` — each input record, its manual label, suggested label, final working label, status and validation issues.
- `summary.json` — machine-readable counts by status, label and issue.
- `summary.md` — a human-readable summary report.

For a clean example dataset, run:

```bash
python -m annotation_tool --input data/input/clean_sample_records.csv --output-dir data/output
```

## Use your own CSV file

Create a CSV with these column headings:

```csv
record_id,text,label
A001,"I need a refund for my last payment.",
A002,"The application crashes when I open it.",
A003,"I cannot log in to my account.",account_access
```

Then run:

```bash
python -m annotation_tool --input path/to/your_records.csv --output-dir data/output
```

Use a blank `label` when a human annotator has not assigned one yet. The program will suggest a label and mark the row `needs_review`.

## Configure labels and guidelines

- Edit `config/labels.json` to add labels, descriptions and keywords.
- Edit `config/guidelines.json` to change required columns, minimum/maximum text length or unique-ID requirements.
- Read `docs/annotation_guidelines.md` before changing the category definitions.

When adding a label, give it a unique name. Keep the `default_label` value equal to one of the configured label names.

## Understand the output statuses

| Status | Meaning | Next step |
|---|---|---|
| `validated_manual` | A valid manual label was provided and no validation errors were detected. | Review normally under your team's QA process. |
| `needs_review` | The program supplied a keyword-rule suggestion because no valid manual label was supplied. | A human must verify or change the label. |
| `invalid` | The row has at least one validation error. | Correct the ID, text or label before approval. |

The `final_label` column is a working value. For `needs_review` and `invalid` rows, it is not a quality-approved ground-truth label.

## Run automated tests

From the repository root:

```bash
python -m unittest discover -s tests -v
```

The tests cover keyword suggestions, default-label behaviour, missing text, unsupported labels, duplicate IDs and output-file generation.

## Suggested portfolio demonstration

1. Run the default sample dataset.
2. Open `data/output/annotated_records.csv` and explain how manual labels differ from rule-based suggestions.
3. Open `data/output/summary.md` and explain the record-status and issue counts.
4. Add a new category or keyword to `config/labels.json` and test it with a new CSV row.
5. Run the unit tests and show that they pass.
6. Push your changes to GitHub so reviewers can inspect the code and documentation.

See `docs/project_walkthrough.md` for a short interview explanation.

## Limitations and responsible use

The keyword matcher cannot reliably understand context, sarcasm, negation or ambiguous messages. For example, a sentence may mention a refund while actually asking about account access. It should be treated as a simple baseline to demonstrate workflow design, data validation and human-in-the-loop review—not as a replacement for trained annotators or a production labelling platform. Do not upload private, confidential or personal data into sample repositories.

## License

This project is provided under the MIT License. Replace `Your Name` in `LICENSE` and `pyproject.toml` before publishing if you want your own name shown as the author.

## Interactive browser demo

Run the Streamlit review studio in a browser. It loads sample or uploaded CSV records, shows keyword-rule suggestions, lets a reviewer choose labels, displays validation flags and exports reviewed annotations.

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

Open the local URL shown in the terminal (usually http://localhost:8501). Upload a CSV with `record_id`, `text` and `label` columns or use bundled sample data. A public browser demo is now available below; the local setup instructions remain available for running the application on your own machine.


## Public browser deployment (Streamlit Community Cloud)

[![Deploy to Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io/deploy?repository=trinitysege%2Fpython-data-annotation-validation-tool&branch=main&mainModule=app.py)

**Deployment configuration**

- Repository: `trinitysege/python-data-annotation-validation-tool`
- Branch: `main`
- App entry point: `app.py`
- Dependencies: `requirements.txt`

Select **Deploy** using the button above, sign in to Streamlit Community Cloud, authorize GitHub access if requested, and wait for the app health check to complete. Streamlit will assign the public app URL. Add that verified URL to this README's demo link once deployment succeeds. The button starts deployment; it is not itself a live demo URL.


## Live public demo

**[Open Python Data Annotation and Validation Tool](https://trinitysege-python-data-annotation-validation-tool-app-r89nau.streamlit.app/)**

This interactive application is hosted on Streamlit Community Cloud. The source code, setup instructions, sample data and tests are available in this repository.
