import pytest
import json
from project import all_input, get_checklist, delete_checklist, add_items, delete_items, replace_item, print_specific_destination, print_checklist


@pytest.fixture(autouse=True)
def no_repeat(monkeypatch):
    monkeypatch.setattr("project.repeat", lambda *args, **kwargs: None)

def test_all_input(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "   liBraRY  ")
    assert all_input("Input: ") == "Library"

def test_get_checklist(tmp_path, monkeypatch):
    inputs = iter(["LIBRARY", "bOOk", "  laptop", "pouch  ", "sToP", "Z"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))


    file_name = tmp_path / "users_list.json"

    monkeypatch.setattr("project.repeat", lambda func, file_name=None: (_ for _ in ()).throw(SystemExit))
    with pytest.raises(SystemExit):
        get_checklist(str(file_name))

    data = json.loads(file_name.read_text())
    assert "Library" in data
    assert data["Library"] == ["Book", "Laptop", "Pouch"]


def test_delete_checklist(tmp_path, monkeypatch):
    file_name = tmp_path / "users_list.json"

    file_name.write_text(json.dumps({"Library" : ["Book", "Laptop"]}))
    monkeypatch.setattr("builtins.input", lambda _: "    lIBrARY    ")

    delete_checklist(str(file_name))
    data = json.loads(file_name.read_text())
    assert "Library" not in data

def test_add_items(tmp_path, monkeypatch):
    file_name = tmp_path / "users_list.json"
    file_name.write_text(json.dumps({"Library" : ["Book"]}))

    inputs = iter(["liBrary", "laPToP", "  pouch", " STOP  "])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    add_items(str(file_name))

    data = json.loads(file_name.read_text())
    assert data["Library"] == ["Book", "Laptop", "Pouch"]

def test_delete_items(tmp_path, monkeypatch):
    file_name = tmp_path / "users_list.json"
    file_name.write_text(json.dumps({"Library" : ["Book" , "Laptop", "Pouch"]}))

    inputs = iter(["librarY", "1", " sToP   "])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    delete_items(str(file_name))

    data = json.loads(file_name.read_text())
    assert data["Library"] == ["Laptop", "Pouch"]

def test_replace_item(tmp_path, monkeypatch):
    file_name = tmp_path / "users_list.json"
    file_name.write_text(json.dumps({"Library" : ["Book", "Laptooop", "Pouch"]}))

    inputs = iter(["LiBrArY", "laptOoop", "laptop"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    replace_item(str(file_name))

    data = json.loads(file_name.read_text())
    assert data["Library"] == ["Book", "Laptop", "Pouch"]


def test_print_specific_destination(tmp_path, monkeypatch, capsys):
    file_name = tmp_path / "users_list.json"
    file_name.write_text(json.dumps({"Library" : ["Book", "Laptop", "Pouch"]}))
    monkeypatch.setattr("builtins.input", lambda _: "   lIbRaRY  ")
    print_specific_destination(str(file_name))

    output = capsys.readouterr().out
    assert "Library" in output
    assert "Book" in output
    assert "Laptop" in output
    assert "Pouch" in output

def test_print_checklist(tmp_path, capsys):
    file_name = tmp_path / "users_list.json"
    checklist = {
        "Library" : ["Book", "Laptop", "Pouch"],
        "Beach" : ["Towel", "Sunscreen"],
        "Mall" : ["Shopping bag"]
    }
    file_name.write_text(json.dumps(checklist, indent = 2))
    print_checklist(str(file_name))

    output = capsys.readouterr().out
    assert "Library" in output
    assert "Book" in output
    assert "Laptop" in output
    assert "Pouch" in output

    assert "Beach" in output
    assert "Towel" in output
    assert "Sunscreen" in output

    assert "Mall" in output
    assert "Shopping bag" in output

