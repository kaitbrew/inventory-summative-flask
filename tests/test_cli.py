import pytest
import cli


class DummyResp:
    status_code = 200
    ok = True

    def json(self):
        return []


def test_list_items_prints_empty(monkeypatch, capsys):

    monkeypatch.setattr(cli.requests, 'get', lambda *args,
                        **kwargs: DummyResp())

    class Args:
        pass
    args = Args()

    cli.list_items(args)

    captured = capsys.readouterr()
    assert captured.out.strip() == '[]'