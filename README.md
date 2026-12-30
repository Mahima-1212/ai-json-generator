# AI Structured JSON Generator

## Project description

This beginner-friendly project demonstrates a reliable structured-output
pipeline. It takes a model-like JSON response, parses it, validates it
against a typed Pydantic schema, rejects invalid data, and retries.

**Important:** This version uses predefined mock responses. It does not
connect to a live generative-AI model or claim to generate responses with AI.
It demonstrates the schema, validation, and retry/repair workflow without
requiring an API key.

## Requirements

- Python 3.10 or newer
- pip

## Installation

Open a terminal in this project folder and run:

```bash
python -m pip install -r requirements.txt
```

## Run

```bash
python main.py
```

The first mock response has an invalid `age` type, so validation rejects it.
The second response is valid and is returned as a `Student` object.

## Run tests

```bash
python -m unittest -v
```

The tests check valid data, wrong data types, and unexpected fields.

## Schema

- `name`: string
- `age`: integer
- `department`: string
- `skills`: list of strings
- Extra fields are forbidden.

## Retry decision

The program allows up to three attempts. If JSON parsing or Pydantic
validation fails, it reports the error and tries again. If every attempt
fails, it raises an error instead of returning invalid data.

## Limitation

The mock response list is fixed for demonstration. A real deployment would
replace this source with a generative-AI model call and pass validation
errors back to the model as repair instructions. Even then, the program
returns data only after validation succeeds; it cannot guarantee success
when all attempts fail.
