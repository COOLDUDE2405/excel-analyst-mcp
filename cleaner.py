from pathlib import Path
import pandas as pd

def load_dataframe(file_path: str) -> pd.DataFrame:
    """Load a CSV or Excel file into a Pandas DataFrame."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    suffix = path.suffix.lower()
    if suffix == ".csv":
        return pd.read_csv(path)
    if suffix in {".xlsx", ".xls"}:
        return pd.read_excel(path)

    raise ValueError(f"Unsupported file format: {suffix}. Use .csv or .xlsx")

def inspect_file(file_path: str) -> dict:
    """Return row/column counts, column names, missing values, and duplicate count."""
    df = load_dataframe(file_path)
    return {
        "file": str(Path(file_path).name),
        "rows": int(len(df)),
        "columns": list(df.columns),
        "missing_values": df.isna().sum().to_dict(),
        "duplicate_rows": int(df.duplicated().sum()),
        "preview": df.head(5).fillna("").to_dict(orient="records"),
    }

def clean_file(
    file_path: str,
    output_path: str | None = None,
    drop_duplicates: bool = True,
    fill_missing: str | None = None,
    trim_whitespace: bool = True,
) -> dict:
    """Clean a CSV/Excel file and save the result to a new file."""
    df = load_dataframe(file_path)
    initial_rows = len(df)

    if trim_whitespace:
        str_cols = df.select_dtypes(include="object").columns
        for col in str_cols:
            df[col] = df[col].apply(lambda x: x.strip() if isinstance(x, str) else x)

    if drop_duplicates:
        df = df.drop_duplicates()

    if fill_missing is not None:
        df = df.fillna(fill_missing)

    source = Path(file_path)
    target = Path(output_path) if output_path else source.with_name(f"{source.stem}_cleaned{source.suffix}")

    if target.suffix.lower() == ".csv":
        df.to_csv(target, index=False)
    elif target.suffix.lower() in {".xlsx", ".xls"}:
        df.to_excel(target, index=False)
    else:
        raise ValueError(f"Unsupported output format: {target.suffix}. Use .csv or .xlsx")

    return {
        "saved_to": str(target),
        "rows_before": int(initial_rows),
        "rows_after": int(len(df)),
        "duplicates_removed": int(initial_rows - len(df)),
    }

def summarize_column(file_path: str, column: str) -> dict:
    """Return numeric statistics or top value counts for a specific column."""
    df = load_dataframe(file_path)
    if column not in df.columns:
        raise ValueError(f"Column '{column}' not found. Available: {list(df.columns)}")

    series = df[column].dropna()
    if pd.api.types.is_numeric_dtype(series):
        return {
            "column": column,
            "type": "numeric",
            "count": int(len(series)),
            "sum": round(float(series.sum()), 2),
            "mean": round(float(series.mean()), 2),
            "min": round(float(series.min()), 2),
            "max": round(float(series.max()), 2),
        }

    return {
        "column": column,
        "type": "categorical",
        "unique_values": int(series.nunique()),
        "top_counts": series.astype(str).value_counts().head(10).to_dict(),
    }
