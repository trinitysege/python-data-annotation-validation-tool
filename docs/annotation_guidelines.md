# Annotation Guidelines

## Purpose

Use these guidelines to label short customer-support messages consistently. The project is a small demonstration of an annotation and quality-checking workflow.

## Approved labels

| Label | Use when the message is mainly about | Examples of clues |
|---|---|---|
| `billing` | Payments, charges, invoices, subscriptions, receipts, refunds or prices | payment, charged, invoice, refund |
| `technical_support` | Errors, crashes, broken features, installation or performance faults | error, crash, not working, freezes |
| `account_access` | Login, sign-in, password, account lock or verification | log in, password, verification code |
| `general_feedback` | Opinions, compliments, suggestions or feature requests | excellent, feedback, please add, improve |
| `other` | A message that does not clearly fit another category | Use only when no stronger category applies |

## Annotation rules

1. Read the complete message before choosing a label.
2. Choose the label that best represents the message's main intent.
3. Do not assign a label based on one word if the full context points to a different intent.
4. Use only the approved labels listed above.
5. Leave the `label` cell blank when a human annotator has not yet decided. The tool will provide a rule-based suggestion for review.
6. Do not treat a rule-based suggestion as a confirmed answer. A person must review it against the full message and these guidelines.
7. Each `record_id` must be present and unique.
8. Each record must contain text between 5 and 2,000 characters after leading and trailing whitespace is removed.
9. Correct invalid labels, missing information and duplicate IDs before marking a record as complete.
10. When a message reasonably fits more than one category, use its primary purpose and document uncertainty for a reviewer.

## Input CSV format

The input file must contain these exact column names:

- `record_id`: a unique identifier for the message.
- `text`: the message to classify.
- `label`: a manually assigned approved label, or blank if it still needs annotation.

## Output status meanings

- `validated_manual`: a valid approved label was already supplied and no validation errors were detected.
- `needs_review`: the label was suggested by keyword rules and needs a human decision.
- `invalid`: one or more validation errors were found. Correct the record before approval.

## Scope and limitations

The suggestion engine uses simple keyword rules. It does not understand context, sarcasm, negation or every possible spelling variation. It is not a trained machine-learning model and does not replace human annotation or quality assurance.
