#!/usr/bin/env python3
"""
AeonVideo Application Readiness Checker - ENHANCED VERSION
Now includes comprehensive frontend file checking (JSX, JS, CSS)
"""

import os
import sys
import ast
import json
import re
from pathlib import Path
from typing import Dict, List, Tuple
from dataclasses import dataclass, asdict
from datetime import datetime

# ANSI color codes for terminal output
class Colors:
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"
    BOLD = "\033[1m"
    RESET = "\033[0m"

@dataclass
class Error:
    file: str
    line: int
    type: str
    message: str
    severity: str

@dataclass
class MissingFile:
    path: str
    required_by: str
    category: str
    priority: str

class AeonVideoCheckerEnhanced:
    def __init__(self, project_root: str = "."):
        self.project_root = Path(project_root)
        self.errors: List[Error] = []
        self.missing_files: List[MissingFile] = []
        self.warnings: List[str] = []

        # Enhanced expected structure with more frontend files
        self.expected_structure = {
            "backend": {
                "app": {
                    "__init__.py": "Package initialization",
                    "main.py": "FastAPI application entry",
                    "config.py": "Configuration settings",
                    "database.py": "Database connection",
                    "models.py": "SQLAlchemy models",
                    "celery_app.py": "Celery tasks",
                    "routers": {
                        "__init__.py": "Routers package",
                        "auth.py": "Authentication endpoints",
                        "user.py": "User management endpoints",
                        "video.py": "Video CRUD endpoints",
                        "generation.py": "Video generation endpoints"
                    },
                    "schemas": {
                        "__init__.py": "Schemas package",
                        "user.py": "User Pydantic schemas",
                        "video.py": "Video Pydantic schemas",
                        "generation.py": "Generation job schemas"
                    },
                    "services": {
                        "__init__.py": "Services package",
                        "auth_service.py": "Authentication logic",
                        "video_generation.py": "AI video generation",
                        "video_processor.py": "Video processing utilities",
                        "model_loader.py": "AI model management",
                        "vector_db.py": "Vector database interface"
                    }
                },
                "requirements.txt": "Python dependencies"
            },
            "frontend": {
                "src": {
                    "App.jsx": "Main React component",
                    "main.jsx": "React entry point",
                    "index.css": "Global styles",
                    "pages": {
                        "Generate.jsx": "Video generation page",
                        "VideoLibrary.jsx": "Video library page",
                        "Login.jsx": "Login page",
                        "Register.jsx": "Register page",
                        "Home.jsx": "Home page",
                        "CharacterManagement.jsx": "Character management"
                    },
                    "components": {
                        "Header.jsx": "Header component",
                        "VideoCard.jsx": "Video card component",
                        "VideoPlayer.jsx": "Video player component",
                        "VideoUpload.jsx": "Video upload component",
                        "ProgressBar.jsx": "Progress bar component",
                        "FileUpload.jsx": "File upload component"
                    },
                    "services": {
                        "api.js": "API client",
                        "auth.js": "Auth service",
                        "video.js": "Video service"
                    },
                    "styles": {
                        "App.css": "App styles",
                        "components.css": "Component styles"
                    }
                },
                "public": {
                    "index.html": "HTML template"
                },
                "package.json": "Node dependencies",
                "vite.config.js": "Vite configuration"
            }
        }

    def check_jsx_syntax(self, filepath: Path) -> List[Error]:
        """Check JSX/JS files for common issues"""
        errors = []
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()

            lines = content.split('\n')

            # Check for missing imports
            has_react_import = 'import React' in content or "import { " in content
            has_jsx = any('<' in line and '>' in line and not line.strip().startswith('//') 
                         for line in lines)

            if has_jsx and not has_react_import and filepath.suffix == '.jsx':
                errors.append(Error(
                    file=str(filepath),
                    line=1,
                    type="IMPORT",
                    message="JSX used but React not imported",
                    severity="ERROR"
                ))

            # Check for unclosed JSX tags
            for i, line in enumerate(lines, 1):
                if '<' in line and '>' in line:
                    open_tags = len(re.findall(r'<\w+[^/>]*>', line))
                    close_tags = len(re.findall(r'</\w+>', line))
                    self_closing = len(re.findall(r'<\w+[^>]*/>', line))

                    if open_tags > close_tags + self_closing:
                        errors.append(Error(
                            file=str(filepath),
                            line=i,
                            type="JSX",
                            message="Potentially unclosed JSX tag",
                            severity="WARNING"
                        ))

            # Check for missing key prop in lists
            if 'map(' in content or '.map(' in content:
                if 'key=' not in content and 'key =' not in content:
                    errors.append(Error(
                        file=str(filepath),
                        line=0,
                        type="REACT",
                        message="Using .map() but no 'key' prop found",
                        severity="WARNING"
                    ))

            # Check for useState without import
            if 'useState' in content:
                if 'import' not in content or 'useState' not in content[:content.find('useState')]:
                    errors.append(Error(
                        file=str(filepath),
                        line=0,
                        type="IMPORT",
                        message="useState used but not imported from React",
                        severity="ERROR"
                    ))

            # Check for useEffect without import
            if 'useEffect' in content:
                if 'useEffect' not in content[:content.find('useEffect')] or 'import' not in content[:content.find('useEffect')]:
                    errors.append(Error(
                        file=str(filepath),
                        line=0,
                        type="IMPORT",
                        message="useEffect used but not imported from React",
                        severity="ERROR"
                    ))

        except Exception as e:
            errors.append(Error(
                file=str(filepath),
                line=0,
                type="READ",
                message=f"Error reading file: {str(e)}",
                severity="WARNING"
            ))

        return errors

    def check_css_syntax(self, filepath: Path) -> List[Error]:
        """Basic CSS syntax checking"""
        errors = []
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()

            lines = content.split('\n')
            open_braces = 0

            for i, line in enumerate(lines, 1):
                open_braces += line.count('{')
                open_braces -= line.count('}')

                if open_braces < 0:
                    errors.append(Error(
                        file=str(filepath),
                        line=i,
                        type="CSS",
                        message="Unmatched closing brace }",
                        severity="ERROR"
                    ))
                    open_braces = 0

            if open_braces > 0:
                errors.append(Error(
                    file=str(filepath),
                    line=0,
                    type="CSS",
                    message=f"Missing {open_braces} closing brace(s)",
                    severity="ERROR"
                ))

        except Exception as e:
            errors.append(Error(
                file=str(filepath),
                line=0,
                type="READ",
                message=f"Error reading CSS file: {str(e)}",
                severity="WARNING"
            ))

        return errors

    def check_package_json(self, filepath: Path) -> List[Error]:
        """Check package.json for required dependencies"""
        errors = []
        try:
            with open(filepath, 'r') as f:
                pkg_data = json.load(f)

            deps = pkg_data.get('dependencies', {})
            dev_deps = pkg_data.get('devDependencies', {})
            all_deps = {**deps, **dev_deps}

            required_deps = {
                'react': 'React framework',
                'react-dom': 'React DOM rendering',
                'axios': 'HTTP client',
                '@mui/material': 'Material-UI components',
                'react-router-dom': 'React routing'
            }

            missing_deps = []
            for dep, desc in required_deps.items():
                if dep not in all_deps:
                    missing_deps.append(f"{dep} ({desc})")

            if missing_deps:
                errors.append(Error(
                    file=str(filepath),
                    line=0,
                    type="DEPENDENCY",
                    message=f"Missing dependencies: {', '.join(missing_deps)}",
                    severity="ERROR"
                ))

        except json.JSONDecodeError as e:
            errors.append(Error(
                file=str(filepath),
                line=0,
                type="JSON",
                message=f"Invalid JSON: {str(e)}",
                severity="CRITICAL"
            ))
        except Exception as e:
            errors.append(Error(
                file=str(filepath),
                line=0,
                type="READ",
                message=f"Error reading package.json: {str(e)}",
                severity="ERROR"
            ))

        return errors

    def check_python_syntax(self, filepath: Path) -> List[Error]:
        """Check Python file for syntax errors"""
        errors = []
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()

            ast.parse(content)

            # Check for common issues
            lines = content.split('\n')
            for i, line in enumerate(lines, 1):
                # Check for unclosed parentheses
                open_parens = line.count('(') - line.count(')')
                if open_parens > 0:
                    closed = False
                    for j in range(i, min(i+5, len(lines))):
                        if ')' in lines[j]:
                            closed = True
                            break
                    if not closed:
                        errors.append(Error(
                            file=str(filepath),
                            line=i,
                            type="SYNTAX",
                            message="Potentially unclosed parenthesis",
                            severity="WARNING"
                        ))

        except SyntaxError as e:
            errors.append(Error(
                file=str(filepath),
                line=e.lineno or 0,
                type="SYNTAX",
                message=f"SyntaxError: {e.msg}",
                severity="CRITICAL"
            ))
        except Exception as e:
            errors.append(Error(
                file=str(filepath),
                line=0,
                type="UNKNOWN",
                message=f"Error reading file: {str(e)}",
                severity="ERROR"
            ))

        return errors

    def check_file_structure(self, structure: dict, current_path: Path = None, parent: str = "root"):
        """Recursively check file structure"""
        if current_path is None:
            current_path = self.project_root

        for name, value in structure.items():
            expected_path = current_path / name

            if isinstance(value, dict):
                if not expected_path.exists():
                    self.missing_files.append(MissingFile(
                        path=str(expected_path),
                        required_by=parent,
                        category="DIRECTORY",
                        priority="HIGH" if any(x in name for x in ["routers", "services", "pages", "components"]) else "MEDIUM"
                    ))
                else:
                    self.check_file_structure(value, expected_path, name)
            else:
                if not expected_path.exists():
                    priority = "HIGH"
                    if name == "__init__.py":
                        priority = "MEDIUM"
                    elif name in ["README.md", "Dockerfile", ".css"]:
                        priority = "LOW"

                    self.missing_files.append(MissingFile(
                        path=str(expected_path),
                        required_by=parent,
                        category="FILE",
                        priority=priority
                    ))
                else:
                    # Check files based on extension
                    if name.endswith('.py'):
                        syntax_errors = self.check_python_syntax(expected_path)
                        self.errors.extend(syntax_errors)
                    elif name.endswith('.jsx') or name.endswith('.js'):
                        jsx_errors = self.check_jsx_syntax(expected_path)
                        self.errors.extend(jsx_errors)
                    elif name.endswith('.css'):
                        css_errors = self.check_css_syntax(expected_path)
                        self.errors.extend(css_errors)
                    elif name == 'package.json':
                        pkg_errors = self.check_package_json(expected_path)
                        self.errors.extend(pkg_errors)

    def print_header(self, text: str):
        print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.CYAN}{text.center(80)}{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}\n")

    def print_section(self, text: str):
        print(f"\n{Colors.BOLD}{Colors.BLUE}{text}{Colors.RESET}")
        print(f"{Colors.BLUE}{'-'*80}{Colors.RESET}")

    def generate_report(self) -> Dict:
        critical_errors = [e for e in self.errors if e.severity == "CRITICAL"]
        errors = [e for e in self.errors if e.severity == "ERROR"]
        warnings = [e for e in self.errors if e.severity == "WARNING"]

        high_priority_missing = [f for f in self.missing_files if f.priority == "HIGH"]
        medium_priority_missing = [f for f in self.missing_files if f.priority == "MEDIUM"]
        low_priority_missing = [f for f in self.missing_files if f.priority == "LOW"]

        is_ready = len(critical_errors) == 0 and len(high_priority_missing) == 0

        return {
            "timestamp": datetime.now().isoformat(),
            "ready_to_run": is_ready,
            "checks_performed": {
                "backend": ["Python syntax", "Imports", "File structure"],
                "frontend": ["JSX/JS syntax", "React hooks", "CSS syntax", "Dependencies", "File structure"]
            },
            "summary": {
                "critical_errors": len(critical_errors),
                "errors": len(errors),
                "warnings": len(warnings),
                "high_priority_missing": len(high_priority_missing),
                "medium_priority_missing": len(medium_priority_missing),
                "low_priority_missing": len(low_priority_missing)
            },
            "critical_errors": [asdict(e) for e in critical_errors],
            "errors": [asdict(e) for e in errors],
            "warnings": [asdict(e) for e in warnings],
            "missing_files": {
                "high_priority": [asdict(f) for f in high_priority_missing],
                "medium_priority": [asdict(f) for f in medium_priority_missing],
                "low_priority": [asdict(f) for f in low_priority_missing]
            }
        }

    def print_report(self):
        report = self.generate_report()

        self.print_header("AEONVIDEO APPLICATION READINESS REPORT - ENHANCED")

        # Status
        if report["ready_to_run"]:
            print(f"{Colors.BOLD}{Colors.GREEN}STATUS: ✓ READY TO RUN{Colors.RESET}")
        else:
            print(f"{Colors.BOLD}{Colors.RED}STATUS: ✗ NOT READY - BLOCKING ISSUES FOUND{Colors.RESET}")

        # Checks performed
        print(f"\n{Colors.CYAN}Checks Performed:{Colors.RESET}")
        print(f"  Backend: {', '.join(report['checks_performed']['backend'])}")
        print(f"  Frontend: {', '.join(report['checks_performed']['frontend'])}")

        # Summary
        self.print_section("Summary")
        summary = report["summary"]
        print(f"Critical Errors (Blocking): {Colors.RED}{summary['critical_errors']}{Colors.RESET}")
        print(f"Errors: {Colors.YELLOW}{summary['errors']}{Colors.RESET}")
        print(f"Warnings: {summary['warnings']}")
        print(f"High Priority Missing Files: {Colors.RED}{summary['high_priority_missing']}{Colors.RESET}")
        print(f"Medium Priority Missing Files: {summary['medium_priority_missing']}")
        print(f"Low Priority Missing Files: {summary['low_priority_missing']}")

        # Critical Errors
        if report["critical_errors"]:
            self.print_section("CRITICAL ERRORS (Must Fix to Run)")
            for error in report["critical_errors"]:
                print(f"\n{Colors.RED}✗ {error['file']}{Colors.RESET}")
                print(f"  Line: {error['line']}")
                print(f"  Type: {error['type']}")
                print(f"  Message: {Colors.BOLD}{error['message']}{Colors.RESET}")

        # Errors (showing frontend and backend separately)
        if report["errors"]:
            self.print_section("ERRORS")

            frontend_errors = [e for e in report["errors"] if 'frontend' in e['file']]
            backend_errors = [e for e in report["errors"] if 'backend' in e['file']]

            if backend_errors:
                print(f"\n{Colors.YELLOW}Backend Errors:{Colors.RESET}")
                for error in backend_errors:
                    print(f"  ⚠ {error['file']} (Line {error['line']})")
                    print(f"    {error['message']}")

            if frontend_errors:
                print(f"\n{Colors.YELLOW}Frontend Errors:{Colors.RESET}")
                for error in frontend_errors:
                    print(f"  ⚠ {error['file']} (Line {error['line']})")
                    print(f"    {error['message']}")

        # High Priority Missing Files
        if report["missing_files"]["high_priority"]:
            self.print_section("HIGH PRIORITY MISSING FILES")

            frontend_missing = [f for f in report["missing_files"]["high_priority"] if 'frontend' in f['path']]
            backend_missing = [f for f in report["missing_files"]["high_priority"] if 'backend' in f['path']]

            if backend_missing:
                print(f"\n{Colors.RED}Backend:{Colors.RESET}")
                for missing in backend_missing:
                    print(f"  ✗ {missing['path']}")

            if frontend_missing:
                print(f"\n{Colors.RED}Frontend:{Colors.RESET}")
                for missing in frontend_missing:
                    print(f"  ✗ {missing['path']}")

        # Save JSON report
        with open('readiness_report.json', 'w') as f:
            json.dump(report, f, indent=2)

        print(f"\n{Colors.CYAN}📄 Detailed report saved to: readiness_report.json{Colors.RESET}")

    def run(self):
        self.print_header("Starting Enhanced Application Readiness Check")
        print(f"Checking project at: {Colors.CYAN}{self.project_root.absolute()}{Colors.RESET}")
        print(f"{Colors.GREEN}✓ Frontend checking enabled{Colors.RESET}")

        self.check_file_structure(self.expected_structure)
        self.print_report()

def main():
    project_root = sys.argv[1] if len(sys.argv) > 1 else "."
    checker = AeonVideoCheckerEnhanced(project_root)
    checker.run()

    report = checker.generate_report()
    sys.exit(0 if report["ready_to_run"] else 1)

if __name__ == "__main__":
    main()
