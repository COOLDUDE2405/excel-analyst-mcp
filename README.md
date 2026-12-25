# Excel & CSV Analyst MCP Server

A local **Model Context Protocol (MCP)** server built with Python, `MCPServer` (MCP SDK v2), `Pandas`, and `OpenPyXL`. It allows AI assistants (such as VS Code Copilot and Claude Desktop) to inspect, clean, and summarize local `.csv` and `.xlsx` spreadsheets without uploading sensitive files to external servers.

## Features & Exposed Tools

1. **`inspect_spreadsheet(file_path)`**  
   Scans a CSV or Excel file and returns row/column counts, column names, per-column missing values, duplicate row counts, and a 5-row preview.
2. **`clean_spreadsheet(file_path, output_path, drop_duplicates, fill_missing, trim_whitespace)`**  
   Trims extra whitespace from text columns, removes duplicate rows, fills missing cells, and exports a clean `.csv` or `.xlsx` file.
3. **`summarize_column(file_path, column)`**  
   Computes `sum`, `mean`, `min`, and `max` for numeric columns, or top value counts for categorical columns.

## Project Structure

```text
excel-analyst-mcp/
├── cleaner.py          # Core Pandas & OpenPyXL data-processing logic
├── server.py           # Thin MCP server wrapper exposing tools via stdio
├── test_cleaner.py     # Pytest unit tests covering cleaning & error handling
├── sample_sales.csv    # Sample dirty dataset for quick testing
└── requirements.txt    # Minimal project dependencies
```

## Quick Setup

```bash
git clone https://github.com
cd excel-analyst-mcp
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Running & Testing

Run automated unit tests:
```bash
pytest -v
```

Test interactively with MCP Inspector:
```bash
npx @modelcontextprotocol/inspector .venv\Scripts\python.exe server.py
```
