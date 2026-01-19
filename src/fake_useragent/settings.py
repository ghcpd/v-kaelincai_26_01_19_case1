"""Settings for fake_useragent."""

# Browser name replacements
REPLACEMENTS = {
    " ": "",
    "_": "",
}

# Browser shortcuts
SHORTCUTS = {
    "internet explorer": "internetexplorer",
    "ie": "internetexplorer",
    "msie": "internetexplorer",
    "google": "chrome",
    "googlechrome": "chrome",
    "ff": "firefox",
}

# OS replacements - maps high-level OS names to specific versions
OS_REPLACEMENTS = {
    "windows": ["win10", "win7"],
    "macos": ["macos"],
    "linux": ["linux", "ubuntu"],
    "android": ["android"],
    "ios": ["ios"],
}
