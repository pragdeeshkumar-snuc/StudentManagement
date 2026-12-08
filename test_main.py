import main

def test_add_option(monkeypatch):
    calls = []

    monkeypatch.setattr(main.student, "display_students", lambda: None)
    monkeypatch.setattr(main.student, "add_student",
                        lambda: calls.append("add"))

    inputs = iter(["1", "6"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main.main()

    assert "add" in calls


def test_display_option(monkeypatch):
    calls = []

    monkeypatch.setattr(main.student, "display_students",
                        lambda: calls.append("display"))

    inputs = iter(["2", "6"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main.main()

    assert calls.count("display") == 2


def test_invalid_option(monkeypatch, capsys):
    monkeypatch.setattr(main.student, "display_students", lambda: None)

    inputs = iter(["9", "6"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    main.main()

    output = capsys.readouterr().out

    assert "Invalid choice" in output


def test_exit_option(monkeypatch):
    monkeypatch.setattr(main.student, "display_students", lambda: None)

    monkeypatch.setattr("builtins.input", lambda _: "6")

    main.main()
