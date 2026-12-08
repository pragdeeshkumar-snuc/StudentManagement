import student

def test_add_student(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "102 Bala 20 M")

    student.add_student()

    assert 102 in student.d
    assert student.d[102]["name"] == "Bala"
    assert student.d[102]["age"] == 20


def test_display_students(capsys):
    student.display_students()

    output = capsys.readouterr().out
    assert "Arun" in output


def test_search_student(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "101")

    student.search_student()

    output = capsys.readouterr().out
    assert "Arun" in output


def test_delete_student(monkeypatch):
    student.d[103] = {
        "name": "Ram",
        "age": 19,
        "gender": "M"
    }

    monkeypatch.setattr("builtins.input", lambda _: "103")

    student.delete_student()

    assert 103 not in student.d


def test_update_student(monkeypatch):
    student.d[104] = {
        "name": "Kumar",
        "age": 20,
        "gender": "M"
    }

    inputs = iter(["104", "Ravi 21 M"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    student.update_student()

    assert student.d[104]["name"] == "Ravi"
    assert student.d[104]["age"] == 21


def test_validate_student():
    assert student.validate_student("Arun", 20, "M") == True


def test_invalid_age():
    assert student.validate_student("Arun", 35, "M") == False
