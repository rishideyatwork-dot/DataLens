
import pandas as pd
import pytest

from functions import (
    clean_data,
    convert_column,
    filter_data,
    save_file,
    search_data,
    statistics_data,
)


@pytest.fixture
def sample_data():
    return pd.DataFrame(
        {
            "order_id": ["A-1", "A-2", "A-1"],
            "name": ["  Alice  ", "BOB", "  Alice  "],
            "amount": [10.5, 20.0, 10.5],
            "group": ["x", "y", "x"],
        }
    )


def test_search_data_finds_id(monkeypatch, capsys, sample_data):
    answers = iter(["1", "order_id", "A-2", "3"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    search_data(sample_data)

    output = capsys.readouterr().out
    assert "A-2" in output
    assert "B0B" not in output


def test_search_data_rejects_invalid_range(monkeypatch, capsys, sample_data):
    answers = iter(["2", "not-a-number", "3"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    search_data(sample_data)

    assert "Enter numbers!!!" in capsys.readouterr().out


def test_search_data_matches_numeric_id(monkeypatch, capsys):
    data = pd.DataFrame({"id": [10, 20], "name": ["ten", "twenty"]})
    answers = iter(["1", "id", "20", "3"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    search_data(data)

    output = capsys.readouterr().out
    assert "twenty" in output
    assert "ten" not in output


def test_filter_data_shows_column(monkeypatch, capsys, sample_data):
    answers = iter(["1", "order_id", "4"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    filter_data(sample_data)

    output = capsys.readouterr().out
    assert "A-1" in output
    assert "A-2" in output


def test_filter_data_missing_column(monkeypatch, capsys, sample_data):
    answers = iter(["1", "missing", "4"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    filter_data(sample_data)

    assert "not found!" in capsys.readouterr().out


@pytest.mark.parametrize(
    ("choice", "expected"),
    [
        ("1", int),
        ("2", float),
        ("3", str),
    ],
)
def test_convert_column_supported_types(monkeypatch, choice, expected):
    data = pd.DataFrame({"value": ["10", "20"]})
    answers = iter(["value", choice])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    result = convert_column(data)

    assert result is data
    assert pd.api.types.is_dtype_equal(result["value"].dtype, pd.Series([expected(1)]).dtype)


def test_convert_column_missing_column(monkeypatch, capsys):
    data = pd.DataFrame({"value": [1, 2]})
    monkeypatch.setattr("builtins.input", lambda _: "missing")

    result = convert_column(data)

    assert result is data
    assert "Column not found!" in capsys.readouterr().out


def test_convert_column_datetime(monkeypatch):
    data = pd.DataFrame({"date": ["2024-01-01", "2024-01-02"]})
    answers = iter(["date", "4"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    result = convert_column(data)

    assert pd.api.types.is_datetime64_any_dtype(result["date"])


def test_clean_data_removes_duplicate_rows(monkeypatch, sample_data):
    answers = iter(["3", "10"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    result = clean_data(sample_data)

    assert len(result) == 2
    assert result["order_id"].tolist() == ["A-1", "A-2"]


def test_clean_data_removes_whitespace(monkeypatch, sample_data):
    answers = iter(["6", "name", "10"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    result = clean_data(sample_data)

    assert result["name"].tolist() == ["Alice", "BOB", "Alice"]


def test_clean_data_standardises_lowercase(monkeypatch, sample_data):
    answers = iter(["4", "l", "name", "10"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    result = clean_data(sample_data)

    assert result["name"].tolist() == ["  alice  ", "bob", "  alice  "]


def test_clean_data_resets_index(monkeypatch, sample_data):
    sample_data.index = [4, 5, 6]
    answers = iter(["9", "10"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    result = clean_data(sample_data)

    assert result.index.tolist() == [0, 1, 2]


def test_clean_data_fill_missing_unknown_column(monkeypatch, capsys, sample_data):
    answers = iter(["2", "missing", "10"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    result = clean_data(sample_data)

    assert result.equals(sample_data)
    assert "Coloumn not found!" in capsys.readouterr().out


def test_clean_data_rejects_numeric_standardisation(monkeypatch, capsys, sample_data):
    answers = iter(["4", "u", "amount", "10"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    result = clean_data(sample_data)

    assert result["amount"].tolist() == [10.5, 20.0, 10.5]
    assert "Please select a text coloumn!" in capsys.readouterr().out


def test_save_file_creates_csv_in_original_directory(monkeypatch, tmp_path, sample_data):
    original_path = tmp_path / "source.csv"
    original_path.write_text("order_id,name\n", encoding="utf-8")
    answers = iter(["1", "1", "export"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))
    monkeypatch.setattr("functions.time.sleep", lambda _: None)

    save_file(sample_data, str(original_path))

    assert (tmp_path / "export.csv").exists()


def test_save_file_rejects_invalid_destination(monkeypatch, capsys, sample_data):
    monkeypatch.setattr("builtins.input", lambda _: "9")

    save_file(sample_data, None)

    assert "Invalid choice!" in capsys.readouterr().out


def test_statistics_central_tendency_missing_column(monkeypatch, capsys, sample_data):
    answers = iter(["2", "missing", "6"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    statistics_data(sample_data)

    assert "Not found" in capsys.readouterr().out
