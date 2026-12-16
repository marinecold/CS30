from thonny import get_workbench

def load_plugin():
    get_workbench().add_syntax_theme(
        "GitHub Dark",
        "Default Dark",
        {
            "TEXT": {"foreground": "#C9D1D9", "background": "#0D1117"},
            "keyword": {"foreground": "#FF7B72", "font": "BoldEditorFont"},
            "builtin": {"foreground": "#79C0FF"},
            "definition": {"foreground": "#D2A8FF"},
            "string": {"foreground": "#A5D6FF"},
            "string3": {"foreground": "#A5D6FF"},
            "comment": {"foreground": "#8B949E", "font": "ItalicEditorFont"},
            "number": {"foreground": "#79C0FF"},
            "current_line": {"background": "#161B22"},
            "sel": {"background": "#1F3A5F"},
        }
    )
