# Verification record

Local checks ran with Python 3.12, DuckDB 2.0.1 and Streamlit 1.51.0. The supplied synthetic dataset produced 14 accounts, 5 inbound cases, 6 customers, 3 unique activities, 4 sequences and 11 tasks. All 13 tests passed, including Streamlit AppTest checks across the five views. These checks exercise rendering and data, without a visual browser review.

Run the tests with `python -m unittest discover -s tests -v`. Tests use temporary directories. They cover normalisation, manual approval restrictions, channel fallback, message content, suppression, routing, customer priority, response deduplication, repeated execution, rollback and resumption.

The included GitHub Actions workflow is configured to run tests, build the Docker image, start Compose, check the dashboard health endpoint, compare container and Python output and retain two fictional CSVs for seven days. It runs on push, pull request or manual dispatch. It does not deploy a public service. Docker and hosted GitHub Actions execution were not verified in the packaging environment.
