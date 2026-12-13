import tree_sitter_java as tsjava
from tree_sitter import Language, Node, Parser

from app.analysis.ast_parser.base import BaseASTParser
from app.models.responses import ASTFindings

JAVA_LANGUAGE = Language(tsjava.language())

LOOP_NODE_TYPES = {"for_statement", "while_statement", "do_statement", "enhanced_for_statement"}
FUNCTION_NODE_TYPES = {"method_declaration"}
CALL_NODE_TYPE = "method_invocation"


class JavaASTParser(BaseASTParser):
    def __init__(self) -> None:
        self._parser = Parser(JAVA_LANGUAGE)

    def analyze(self, source_code: str) -> ASTFindings:
        tree = self._parser.parse(bytes(source_code, "utf8"))
        root = tree.root_node

        notes: list[str] = []
        loop_nodes = self._find_nodes(root, LOOP_NODE_TYPES)
        function_nodes = self._find_nodes(root, FUNCTION_NODE_TYPES)

        uses_recursion = self._detect_recursion(function_nodes)
        max_nesting = self._max_loop_nesting(root)

        if loop_nodes:
            notes.append(f"found {len(loop_nodes)} loop construct(s)")
        if uses_recursion:
            notes.append("at least one method calls itself")
        if max_nesting >= 2:
            notes.append(f"loops nested {max_nesting} levels deep - watch for quadratic+ complexity")

        return ASTFindings(
            uses_loops=len(loop_nodes) > 0,
            uses_recursion=uses_recursion,
            max_loop_nesting_depth=max_nesting,
            function_count=len(function_nodes),
            notes=self._safe_notes(notes),
        )

    def _find_nodes(self, node: Node, node_types: set[str]) -> list[Node]:
        found: list[Node] = []
        if node.type in node_types:
            found.append(node)
        for child in node.children:
            found.extend(self._find_nodes(child, node_types))
        return found

    def _detect_recursion(self, function_nodes: list[Node]) -> bool:
        for fn in function_nodes:
            name_node = fn.child_by_field_name("name")
            if name_node is None:
                continue
            fn_name = name_node.text.decode("utf8")
            calls = self._find_nodes(fn, {CALL_NODE_TYPE})
            for call in calls:
                name_ref = call.child_by_field_name("name")
                if name_ref is not None and name_ref.text.decode("utf8") == fn_name:
                    return True
        return False

    def _max_loop_nesting(self, node: Node, current_depth: int = 0) -> int:
        depth_here = current_depth + 1 if node.type in LOOP_NODE_TYPES else current_depth
        if not node.children:
            return depth_here
        return max((self._max_loop_nesting(child, depth_here) for child in node.children), default=depth_here)
