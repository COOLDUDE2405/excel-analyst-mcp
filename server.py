from mcp.server.mcpserver import MCPServer
import cleaner

mcp = MCPServer("Excel & CSV Analyst")

@mcp.tool()
def inspect_spreadsheet(file_path: str) -> dict:
    """Inspect a CSV or Excel file for row counts, column names, missing values, and duplicates."""
    return cleaner.inspect_file(file_path)

@mcp.tool()
def clean_spreadsheet(
    file_path: str,
    output_path: str | None = None,
    drop_duplicates: bool = True,
    fill_missing: str | None = None,
    trim_whitespace: bool = True,
) -> dict:
    """Clean a CSV or Excel file by trimming whitespace, removing duplicates, and filling missing cells."""
    return cleaner.clean_file(
        file_path=file_path,
        output_path=output_path,
        drop_duplicates=drop_duplicates,
        fill_missing=fill_missing,
        trim_whitespace=trim_whitespace,
    )

@mcp.tool()
def summarize_column(file_path: str, column: str) -> dict:
    """Summarize a specific column with numeric stats (sum, mean, min, max) or top category counts."""
    return cleaner.summarize_column(file_path=file_path, column=column)

if __name__ == "__main__":
    mcp.run()
