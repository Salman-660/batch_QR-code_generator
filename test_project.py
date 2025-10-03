import pytest
from project import csv_input, single_input, qr_generator

def test_csv_input(tmp_path):
    file = tmp_path / "test.csv"
    file.write_text("id,name\n1,Salman\n")
    assert csv_input(file, 1) == ["name", "Salman"]

def test_csv_input_2(tmp_path):
    file = tmp_path / "test.csv"
    file.write_text("id\n1\n")
    with pytest.raises(IndexError):
        csv_input(file, 5)

def test_single_input(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "Hi")
    assert single_input() == "Hi"

def test_qr_generator(tmp_path):
    file = tmp_path / "qr.png"
    qr_generator("Hello", "black", "white", str(file))
    assert file.exists()
