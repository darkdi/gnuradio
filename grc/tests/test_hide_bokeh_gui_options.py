import builtins

import pytest

from grc.core.utils.hide_bokeh_gui_options_if_not_installed import (
    hide_bokeh_gui_options_if_not_installed,
)


@pytest.mark.parametrize(
    ("options", "labels", "expected_options", "expected_labels"),
    [
        (
            ["qt_gui", "bokeh_gui", "no_gui"],
            ["QT GUI", "Bokeh GUI", "No GUI"],
            ["qt_gui", "no_gui"],
            ["QT GUI", "No GUI"],
        ),
        (
            ["qt_gui", "no_gui"],
            ["QT GUI", "No GUI"],
            ["qt_gui", "no_gui"],
            ["QT GUI", "No GUI"],
        ),
    ],
)
def test_hide_bokeh_gui_options_is_idempotent(
    monkeypatch, options, labels, expected_options, expected_labels
):
    original_import = builtins.__import__

    def import_without_bokeh(name, *args, **kwargs):
        if name == "bokehgui":
            raise ImportError("bokehgui is not installed")
        return original_import(name, *args, **kwargs)

    monkeypatch.setattr(builtins, "__import__", import_without_bokeh)

    class OptionsBlock:
        parameters_data = [
            {
                "id": "generate_options",
                "options": options.copy(),
                "option_labels": labels.copy(),
            }
        ]

    block = OptionsBlock()
    hide_bokeh_gui_options_if_not_installed(block)

    assert block.parameters_data[0]["options"] == expected_options
    assert block.parameters_data[0]["option_labels"] == expected_labels
