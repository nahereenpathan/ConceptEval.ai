from enum import Enum


class Language(str, Enum):
    python = "python"
    cpp = "cpp"
    java = "java"


class ViolationSeverity(str, Enum):
    critical = "critical"  # breaks a functional requirement / wrong output
    major = "major"        # e.g. used recursion when a loop was required
    minor = "minor"        # suboptimal but not explicitly disallowed
