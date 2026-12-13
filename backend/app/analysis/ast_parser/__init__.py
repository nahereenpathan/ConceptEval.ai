from app.analysis.ast_parser.base import BaseASTParser
from app.analysis.ast_parser.cpp_parser import CppASTParser
from app.analysis.ast_parser.java_parser import JavaASTParser
from app.analysis.ast_parser.python_parser import PythonASTParser
from app.models.enums import Language

_PARSERS: dict[Language, BaseASTParser] = {
    Language.python: PythonASTParser(),
    Language.cpp: CppASTParser(),
    Language.java: JavaASTParser(),
}


def get_parser(language: Language) -> BaseASTParser:
    return _PARSERS[language]
