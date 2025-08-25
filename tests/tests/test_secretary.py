import copy
import sys
from pathlib import Path
import pytest

p = Path(__file__).resolve().parent
root = None
for _ in range(6):
    if (p / "app.py").exists():
        root = p
        break
    p = p.parent
if root and str(root) not in sys.path:
    sys.path.insert(0, str(root))

import app  


@pytest.fixture(autouse=True)
def isolate_state():
    docs_orig = copy.deepcopy(app.documents)
    dirs_orig = copy.deepcopy(app.directories)
    yield
    app.documents[:] = docs_orig
    app.directories.clear()
    app.directories.update(dirs_orig)


def test_check_document_existance_true():
    assert app.check_document_existance("10006") is True


def test_check_document_existance_false():
    assert app.check_document_existance("NOPE") is False


def test_get_doc_owner_name_param():
    assert app.get_doc_owner_name("11-2") == "Геннадий Покемонов"


def test_get_doc_owner_name_input_mock(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda *_: "2207 876234")
    assert app.get_doc_owner_name() == "Василий Гупкин"


def test_get_all_doc_owners_names():
    owners = app.get_all_doc_owners_names()
    assert "Аристарх Павлов" in owners
    assert len(owners) == 3


def test_remove_doc_from_shelf():
    assert "11-2" in app.directories["1"]
    app.remove_doc_from_shelf("11-2")
    assert "11-2" not in app.directories["1"]


def test_add_new_shelf_new():
    shelf, added = app.add_new_shelf("10")
    assert added is True
    assert "10" in app.directories


def test_add_new_shelf_existing():
    shelf, added = app.add_new_shelf("1")
    assert added is False
    assert shelf == "1"


def test_append_doc_to_shelf():
    app.append_doc_to_shelf("XYZ", "9")
    assert "9" in app.directories
    assert "XYZ" in app.directories["9"]


def test_delete_doc_success_param():
    doc_number, ok = app.delete_doc("10006")
    assert ok is True
    assert doc_number == "10006"
    assert app.check_document_existance("10006") is False
    assert "10006" not in app.directories["2"]


def test_delete_doc_fail():
    doc_number, ok = app.delete_doc("NOPE")
    assert ok is False
    assert doc_number == "NOPE"


def test_get_doc_shelf_param():
    assert app.get_doc_shelf("10006") == "2"


def test_get_doc_shelf_none():
    assert app.get_doc_shelf("NOPE") is None


def test_move_doc_to_shelf():
    doc, shelf = app.move_doc_to_shelf("10006", "3")
    assert (doc, shelf) == ("10006", "3")
    assert "10006" not in app.directories["2"]
    assert "10006" in app.directories["3"]


def test_show_document_info():
    doc = {"type": "passport", "number": "X-1", "name": "Тест Тестов"}
    assert app.show_document_info(doc) == 'passport "X-1" "Тест Тестов"'


def test_show_all_docs_info():
    lines = app.show_all_docs_info()
    assert len(lines) == len(app.documents)
    assert any("Василий Гупкин" in l for l in lines)


def test_add_new_doc_params():
    new = app.add_new_doc(
        new_doc_number="A-7",
        new_doc_type="id",
        new_doc_owner_name="Новый Владелец",
        new_doc_shelf_number="5",
    )
    assert any(d["number"] == "A-7" for d in app.documents)
    assert "A-7" in app.directories["5"]
    assert new["name"] == "Новый Владелец"


def test_add_new_doc_with_inputs(monkeypatch):
    it = iter(["B-9", "id", "User X", "7"])
    monkeypatch.setattr("builtins.input", lambda *_: next(it))
    new = app.add_new_doc()
    assert any(d["number"] == "B-9" for d in app.documents)
    assert "B-9" in app.directories["7"]
    assert new["name"] == "User X"