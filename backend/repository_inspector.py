
import os
import ast
from pathlib import Path


class RepositoryInspector:

    SUPPORTED_EXTENSIONS = {
        ".py", ".js", ".jsx", ".ts", ".tsx",
        ".java", ".cpp", ".c", ".h", ".hpp",
        ".cs", ".go", ".rs", ".php"
    }

    EXCLUDED_DIRECTORIES = {
        "venv", ".venv", "node_modules",
        "__pycache__", ".git", ".idea",
        ".vscode", "dist", "build", "coverage"
    }

    EXCLUDED_FILE_NAMES = {
        ".env", ".env.local", ".env.production",
        "id_rsa", "id_ed25519"
    }

    MAX_FILE_SIZE = 1_000_000
    MAX_FUNCTIONS = 40
    MAX_CLASSES = 30
    MAX_IMPORTS = 30
    MAX_FINDINGS = 30
    MAX_SOURCE_PREVIEW = 1500

    def inspect_repository(self, repository_path):

        root = Path(repository_path).expanduser().resolve()

        if not root.exists():
            raise ValueError("Repository path does not exist.")

        if not root.is_dir():
            raise ValueError("Provided path is not a directory.")

        result = {
            "repository": root.name,
            "repository_path": str(root),
            "total_files": 0,
            "total_lines": 0,
            "languages": {},
            "files": [],
            "python_details": []
        }

        for current_root, directories, filenames in os.walk(
            root,
            followlinks=False
        ):

            current_path = Path(current_root)

            directories[:] = [
                directory
                for directory in directories
                if directory not in self.EXCLUDED_DIRECTORIES
                and not directory.startswith(".")
                and not (current_path / directory).is_symlink()
            ]

            for filename in filenames:

                file_path = current_path / filename

                if file_path.is_symlink():
                    continue

                if filename.lower() in self.EXCLUDED_FILE_NAMES:
                    continue

                if file_path.suffix.lower() not in self.SUPPORTED_EXTENSIONS:
                    continue

                try:
                    if file_path.stat().st_size > self.MAX_FILE_SIZE:
                        continue

                    relative_path = file_path.relative_to(root)

                    content = file_path.read_text(
                        encoding="utf-8",
                        errors="replace"
                    )

                    lines = len(content.splitlines())
                    extension = file_path.suffix.lower()

                    result["total_files"] += 1
                    result["total_lines"] += lines

                    result["languages"][extension] = (
                        result["languages"].get(extension, 0) + 1
                    )

                    result["files"].append({
                        "file": str(relative_path),
                        "extension": extension,
                        "lines": lines
                    })

                    if extension == ".py":

                        python_information = self.inspect_python_file(
                            content,
                            str(relative_path)
                        )

                        result["python_details"].append(
                            python_information
                        )

                except (OSError, ValueError):
                    continue

        return result

    def inspect_python_file(self, content, file_name):

        information = {
            "file": file_name,
            "classes": [],
            "functions": [],
            "imports": [],
            "syntax_valid": True,
            "syntax_error": None,
            "code_findings": []
        }

        try:
            tree = ast.parse(content, filename=file_name)

        except SyntaxError as error:

            information["syntax_valid"] = False
            information["syntax_error"] = {
                "message": error.msg,
                "line": error.lineno
            }

            return information

        # Extract class names and their methods.
        for node in ast.walk(tree):

            if isinstance(node, ast.ClassDef):

                methods = [
                    child.name
                    for child in node.body
                    if isinstance(
                        child,
                        (ast.FunctionDef, ast.AsyncFunctionDef)
                    )
                ]

                information["classes"].append({
                    "name": node.name,
                    "line": node.lineno,
                    "methods": methods
                })

        information["classes"] = information["classes"][
            :self.MAX_CLASSES
        ]

        # Extract functions and their actual source code.
        function_nodes = [
            node for node in ast.walk(tree)
            if isinstance(
                node,
                (ast.FunctionDef, ast.AsyncFunctionDef)
            )
        ]

        function_nodes.sort(key=lambda node: node.lineno)

        for node in function_nodes[:self.MAX_FUNCTIONS]:

            source = ast.get_source_segment(content, node) or ""

            if len(source) > self.MAX_SOURCE_PREVIEW:
                source = source[:self.MAX_SOURCE_PREVIEW]
                source += "\n... source preview truncated ..."

            arguments = [
                argument.arg
                for argument in node.args.args
            ]

            information["functions"].append({
                "name": node.name,
                "line": node.lineno,
                "end_line": node.end_lineno,
                "arguments": arguments,
                "async": isinstance(node, ast.AsyncFunctionDef),
                "source_preview": source
            })

        # Extract imported modules.
        for node in ast.walk(tree):

            if isinstance(node, ast.Import):

                for alias in node.names:
                    information["imports"].append(alias.name)

            elif isinstance(node, ast.ImportFrom):

                module = node.module or ""

                information["imports"].append(module)

        information["imports"] = sorted(
            set(information["imports"])
        )[:self.MAX_IMPORTS]

        # Identify basic code-quality indicators.
        findings = []

        for node in ast.walk(tree):

            if isinstance(node, ast.ExceptHandler) and node.type is None:
                findings.append({
                    "type": "bare_except",
                    "line": node.lineno,
                    "message": "Bare except clause found."
                })

            if isinstance(node, ast.Call):

                if isinstance(node.func, ast.Name):

                    if node.func.id in {"eval", "exec"}:
                        findings.append({
                            "type": "dynamic_execution",
                            "line": node.lineno,
                            "message": (
                                f"{node.func.id}() call found. "
                                "Review its usage."
                            )
                        })

        for line_number, line in enumerate(
            content.splitlines(),
            start=1
        ):

            if "TODO" in line:
                findings.append({
                    "type": "todo",
                    "line": line_number,
                    "message": "TODO comment found."
                })

            if "FIXME" in line:
                findings.append({
                    "type": "fixme",
                    "line": line_number,
                    "message": "FIXME comment found."
                })

        information["code_findings"] = findings[
            :self.MAX_FINDINGS
        ]

        return information


if __name__ == "__main__":

    inspector = RepositoryInspector()

    repository = inspector.inspect_repository(".")

    print("\n===== SYNAPSE AI REPOSITORY INSPECTION =====")

    print("Repository:", repository["repository"])
    print("Total source files:", repository["total_files"])
    print("Total lines:", repository["total_lines"])

    print("\n===== LANGUAGES =====")

    for extension, count in repository["languages"].items():
        print(extension, ":", count)

    print("\n===== PYTHON SOURCE ANALYSIS =====")

    for file_info in repository["python_details"]:

        print("\nFile:", file_info["file"])
        print("Syntax valid:", file_info["syntax_valid"])
        print("Classes:", file_info["classes"])
        print("Imports:", file_info["imports"])

        print("\nFunctions:")

        for function in file_info["functions"]:
            print(
                function["name"],
                "| Line:",
                function["line"],
                "| Arguments:",
                function["arguments"]
            )

        print("\nCode findings:", file_info["code_findings"])
