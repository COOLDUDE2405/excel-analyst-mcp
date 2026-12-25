import pytest
import cleaner

def test_inspect_file():
    stats = cleaner.inspect_file("sample_sales.csv")
    assert stats["rows"] == 5
    assert stats["duplicate_rows"] == 1
    assert stats["missing_values"]["amount"] == 1

def test_clean_file(tmp_path):
    out_file = tmp_path / "cleaned.csv"
    result = cleaner.clean_file("sample_sales.csv", output_path=str(out_file), fill_missing="0")
    assert result["rows_before"] == 5
    assert result["rows_after"] == 4
    assert result["duplicates_removed"] == 1
    assert out_file.exists()

def test_summarize_numeric_column():
    summary = cleaner.summarize_column("sample_sales.csv", "amount")
    assert summary["type"] == "numeric"
    assert summary["count"] == 4
    assert summary["sum"] == 7096.0

def test_missing_file_raises_error():
    with pytest.raises(FileNotFoundError):
        cleaner.inspect_file("does_not_exist.csv")
