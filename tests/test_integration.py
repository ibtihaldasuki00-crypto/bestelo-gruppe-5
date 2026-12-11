from bestelo.__main__ import main

def test_demo_runs(capsys):
    main()
    out=capsys.readouterr().out
    assert "Kreditkarte **** 4242: 104.36 € belastet" in out
    assert "3 Kunden gespeichert und wieder geladen" in out
