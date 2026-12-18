
# Flag API Finder

A Python script that automates a time-critical API challenge.

## Requirements

- Python 3.8+
- pip

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd flag-api-finder
```

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate the virtual environment:

Linux / Kali Linux:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Set the API URL if necessary:

```bash
export API_URL="http://localhost:8000"
```

## Usage

Run the script:

```bash
python restapi.py
```

## How it works

The script automatically performs three steps:

1. Requests a new authentication token.
2. Verifies the token and retrieves its unique secret.
3. Exchanges the token and secret for the flag.

All requests are executed sequentially to minimize delays and meet the API deadlines.

## Project Structure

```text
flag-api-finder/
├── restapi.py
├── requirements.txt
└── README.md
```

## Dependencies

The project uses the Python `requests` library.

Install all dependencies with:

```bash
pip install -r requirements.txt
```
