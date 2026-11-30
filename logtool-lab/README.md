# LogTool — Python Log Analysis CLI

A production-style command-line application for analysing web server access logs using Python. LogTool processes plain-text and gzip-compressed log files, parses records, handles malformed entries, and generates useful statistics through a clean CLI.

Built as a practical Python project covering packaging, object-oriented programming, generators, context managers, decorators, reporting, and command-line application development.

## Project Overview

LogTool reads web server access logs and provides:

- Overall log statistics and error rates
- Top IP addresses, request paths, and HTTP status codes
- HTTP error analysis with configurable status thresholds
- Text and JSON reporting formats
- Multiple input files in a single command
- Gzip-compressed log file support
- Malformed-line detection and tracking
- Configurable logging and error-rate exit codes

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core application |
| argparse | Command-line interface |
| dataclasses | Structured log records |
| Generators | Memory-efficient processing |
| Context managers | Safe file handling |
| Decorators | Timing and deprecation utilities |
| gzip | Compressed log processing |
| JSON | Machine-readable reports |
| pytest | Testing |
| Ruff | Linting |
| Black | Code formatting |
| mypy | Static type checking |
| Git | Version control |

## Project Architecture

```text
logtool-lab/
├── data/
│   ├── access.log
│   └── access.log.1.gz
├── scripts/
│   └── gen_logs.py
├── src/
│   └── logtool/
│       ├── __init__.py
│       ├── __main__.py
│       ├── analyzer.py
│       ├── cli.py
│       ├── models.py
│       ├── reader.py
│       ├── reporters.py
│       ├── timeparse.py
│       └── utils.py
├── tests/
├── .gitignore
├── pyproject.toml
└── README.md
```

## Implemented Features

### Task 1 — Project Scaffold and Packaging

- Created a structured Python package using a `src/` layout.
- Configured project packaging and dependencies in `pyproject.toml`.
- Added a sample log generator.
- Generated deterministic sample access-log data.
- Configured Git ignore rules for generated data and development files.

### Task 2 — Domain Model and Timestamp Parsing

- Implemented an immutable `LogRecord` dataclass.
- Used slots for efficient record storage.
- Added timestamp parsing with timezone awareness.
- Implemented custom `ParseError` handling.
- Handled missing response-size values.

### Task 3 — Context Managers and Decorators

- Implemented `open_log` for plain and gzip file handling.
- Added safe resource management through context managers.
- Created a reusable `Timer` context manager.
- Implemented a `@timed` decorator.
- Added a `@deprecated` decorator with warning support.

### Task 4 — Lazy Generator Pipelines

- Implemented `read_lines()` for sequential file reading.
- Created `parse_records()` to convert log lines into structured records.
- Implemented `filter_records()` for status and path filtering.
- Added `ParseStats` to track processed and malformed lines.
- Used lazy generators to reduce memory consumption.

### Task 5 — Aggregation and Reporting with OOP

- Implemented the `LogAnalyzer` aggregation class.
- Added statistics for records, bytes, IP addresses, paths, and status codes.
- Implemented error-rate and status-class calculations.
- Created an abstract `Reporter` base class.
- Added `TextReporter` and `JsonReporter`.
- Implemented a reporter registry and factory function.

### Task 6 — Production-Grade CLI

- Built the CLI using Python `argparse`.
- Added `summary`, `top`, and `errors` subcommands.
- Supported text and JSON output.
- Added multiple-file input support.
- Implemented verbose and debug logging.
- Added configurable error-rate thresholds.
- Implemented meaningful exit codes for successful execution, input errors, invalid arguments, and threshold failures.

## Installation

Clone the repository:

```bash
git clone https://github.com/abeerashah2009/DCCS-labs.git
cd DCCS-labs/logtool-lab
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the project in editable mode with development dependencies:

```bash
python -m pip install -e ".[dev]"
```

Check the installed command:

```bash
logtool --version
```

## Usage Examples

### 1. Generate a Summary

```bash
logtool summary data/access.log
```

### 2. Generate JSON Output

```bash
logtool summary data/access.log -f json
```

### 3. Analyse Multiple Files

```bash
logtool summary data/access.log data/access.log.1.gz -f json
```

### 4. Find Top IP Addresses

```bash
logtool top data/access.log --by ip -n 4
```

### 5. Find Top Request Paths

```bash
logtool top data/access.log --by path -n 5
```

### 6. Analyse Server Errors

```bash
logtool errors data/access.log --min-status 500 -n 3
```

### 7. Enable Verbose Logging

```bash
logtool -v summary data/access.log
```

For debug-level logging:

```bash
logtool -vv summary data/access.log
```

### 8. Set an Error-Rate Threshold

```bash
logtool summary data/access.log --fail-on-error-rate 0.15
```

The command returns exit code `3` when the calculated error rate exceeds the configured threshold.

## Sample Results

Verified against the generated sample access log:

| Metric | Result |
|---|---:|
| Total valid records | 19,980 |
| Malformed lines | 20 |
| Total response bytes | 17,972,000 |
| Unique IP addresses | 4 |
| HTTP 2xx responses | 14,000 |
| HTTP 3xx responses | 2,000 |
| HTTP 4xx responses | 2,000 |
| HTTP 5xx responses | 1,980 |
| Error rate | 19.92% |

The application also supports combined analysis of plain and gzip-compressed log files.

## Quality Checks

The following development checks were run during implementation:

```bash
ruff check src/logtool
black --check src/logtool
python -m compileall -q src/logtool
mypy --strict src/logtool/cli.py
```

Ruff, Black, and Python compilation checks passed for the implemented CLI.

Static type checking identified a return-type issue in the CLI dispatch function, intentionally retained for the next development task.

## Learning Outcomes

This project demonstrates practical experience with:

- Python package structure and editable installation
- Object-oriented programming and abstraction
- Dataclasses and type annotations
- Iterators, generators, and lazy evaluation
- Context managers and decorators
- File handling and gzip compression
- Logging and exception handling
- CLI design with argparse
- JSON serialization and reporting
- Static analysis and code quality tools
- Git-based project development

## Repository

**GitHub:** [abeerashah2009/DCCS-labs](https://github.com/abeerashah2009/DCCS-labs)

**Project directory:** `logtool-lab`

---

*Developed as a hands-on Python engineering project focused on building a structured, reusable, and memory-efficient command-line application.*
## Task 7 — Automated Testing and Coverage

- Added pytest fixtures and parametrised tests.
- Tested models, parsing, analysis, reporting, utilities, and CLI behaviour.
- Added an 85% minimum coverage requirement.
- Final result: 64 tests passed with 98.95% coverage.

## Task 8 — Code Quality, Profiling, and Optimisation

- Applied Ruff linting and Black formatting.
- Passed strict mypy type checking.
- Profiled the application using cProfile.
- Identified timestamp parsing as a performance bottleneck.
- Implemented a fixed-width parser with cached timezone objects.
- Verified identical results for 19,980 timestamps.
- Improved timestamp parsing from 10.1 µs to 2.39 µs (approximately 4.2x faster).
- Added a full-pipeline benchmark script.
- Measured 106,041 records per second on a 200,000-line log.
- Built and verified the version 0.1.0 wheel package.

## Performance and Benchmarking

Run the benchmark:

```bash
python scripts/bench.py data/big.log
```

Run profiling:

```bash
python -m cProfile -o profile.out -m logtool summary data/big.log
```

## Release Package

Release version: `0.1.0`

Wheel package: `logtool-0.1.0-py3-none-any.whl`

## Final Quality Checks

| Check | Result |
|---|---:|
| Ruff | Passed |
| Black | Passed |
| Mypy | No issues in 9 source files |
| Tests | 64 passed |
| Coverage | 98.95% |
