# Study Notes App (Poetry + Streamlit)

A beginner-friendly Python study notes application with three tabs:
- Playwright Basics with Node.js
- Medicare Claims
- Provider Contracts

Each tab shows detailed notes in table format.

## Simple Folder Structure

```text
study-notes-app/
|-- app.py
|-- study_notes_data.py
|-- pyproject.toml
`-- README.md
```

## 1. Install Poetry

Choose one method:

### macOS / Linux

```bash
curl -sSL https://install.python-poetry.org | python3 -
```

### Verify Poetry

```bash
poetry --version
```

## 2. Create the Project

If you are creating this from scratch:

```bash
mkdir study-notes-app
cd study-notes-app
```

Then add the files in this repository:
- app.py
- study_notes_data.py
- pyproject.toml
- README.md

## 3. Install Dependencies

From the project root:

```bash
poetry install
```

## 4. Run the App

```bash
poetry run streamlit run app.py
```

After running, Streamlit prints a local URL (usually http://localhost:8501).
Open it in your browser.

## Sample Data Location

All sample notes are in:
- study_notes_data.py

You can edit that file to add more rows without changing the UI logic in app.py.
