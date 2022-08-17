from patternbox.cli import build_parser


def test_parser_has_expected_commands() -> None:
    parser = build_parser()
    subparsers_action = next(
        a for a in parser._actions if getattr(a, "dest", "") == "command"
    )
    choices = sorted(subparsers_action.choices.keys())
    assert choices == ["add", "list", "search"]

