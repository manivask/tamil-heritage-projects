"""
Analyzer & Knowledge Extraction Engine for Claude Certified Architect Learning App.
Parses .txt and .docx files in Claude_learning subfolders, validates citations and
question integrity, and builds the complete multi-module question bank.
"""

import os
import re
import json
import zipfile
import xml.etree.ElementTree as ET
from typing import List, Dict, Any

from bank_ai_fluency import get_ai_fluency_questions
from bank_claude_api import get_claude_api_questions
from bank_ccar_exam import get_ccar_exam_questions

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(APP_DIR, "questions_data.json")
MODULES_METADATA_FILE = os.path.join(APP_DIR, "modules_metadata.json")

EXAM_BLUEPRINT = {
    "exam_name": "Claude Certified Architect - Foundations (CCAR-F)",
    "total_questions": 60,
    "time_limit_minutes": 120,
    "passing_scaled_score": 720,
    "max_scaled_score": 1000,
    "domains": [
        {"name": "Agentic Architecture & Orchestration", "weight": 27, "target_questions": 16},
        {"name": "Claude Code Configuration & Workflows", "weight": 20, "target_questions": 12},
        {"name": "Prompt Engineering & Structured Output", "weight": 20, "target_questions": 12},
        {"name": "Tool Design & MCP Integration", "weight": 18, "target_questions": 11},
        {"name": "Context Management & Reliability", "weight": 15, "target_questions": 9},
    ],
}


def extract_text_from_docx(file_path: str) -> str:
    """Extract clean text from a .docx file without external dependencies."""
    try:
        with zipfile.ZipFile(file_path) as z:
            xml_content = z.read("word/document.xml")
            tree = ET.fromstring(xml_content)
            paragraphs = []
            for p in tree.iter("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}p"):
                texts = [
                    node.text
                    for node in p.iter("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t")
                    if node.text
                ]
                if texts:
                    paragraphs.append("".join(texts).strip())
            return "\n".join(p for p in paragraphs if p)
    except Exception as e:
        print(f"Error reading docx {file_path}: {e}")
        return ""


def extract_text_from_file(file_path: str) -> str:
    """Extract text from .txt or .docx."""
    if file_path.endswith(".docx"):
        return extract_text_from_docx(file_path)
    if file_path.endswith(".txt"):
        try:
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                return f.read()
        except Exception as e:
            print(f"Error reading txt {file_path}: {e}")
            return ""
    return ""


def scan_all_modules() -> Dict[str, Any]:
    """Scan all module folders in Claude_learning and collect metadata and word counts."""
    modules = {}

    for item in sorted(os.listdir(BASE_DIR)):
        item_path = os.path.join(BASE_DIR, item)
        if os.path.isdir(item_path) and item != "learning_app" and not item.startswith("."):
            files_info = []
            total_words = 0
            for root, _, files in os.walk(item_path):
                for f in sorted(files):
                    if f.endswith((".txt", ".docx")) and not f.startswith("~$"):
                        f_path = os.path.join(root, f)
                        rel_path = os.path.relpath(f_path, BASE_DIR)
                        content = extract_text_from_file(f_path)
                        word_count = len(content.split())
                        total_words += word_count
                        files_info.append({
                            "name": f,
                            "path": rel_path,
                            "type": "docx" if f.endswith(".docx") else "txt",
                            "size_bytes": os.path.getsize(f_path),
                            "word_count": word_count,
                            "snippet": content[:300] if content else "",
                        })
            modules[item] = {
                "name": item,
                "folder_path": os.path.relpath(item_path, BASE_DIR),
                "files_count": len(files_info),
                "total_words": total_words,
                "files": files_info,
            }

    with open(MODULES_METADATA_FILE, "w", encoding="utf-8") as f:
        json.dump(modules, f, indent=2)

    return modules


def validate_question_bank(questions: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Validate structural integrity and verbatim course citations across all questions."""
    seen_ids = set()
    issues = []

    # Load raw texts for source-backed modules
    raw_texts: Dict[str, str] = {}
    for folder in ["AI Fluency Framework & Foundations", "Building with the Claude API"]:
        folder_path = os.path.join(BASE_DIR, folder)
        if os.path.isdir(folder_path):
            for fname in os.listdir(folder_path):
                if fname.endswith((".txt", ".docx")) and not fname.startswith("~$"):
                    raw_texts[fname] = re.sub(r"\s+", " ", extract_text_from_file(os.path.join(folder_path, fname))).strip()

    for q in questions:
        qid = q.get("id", "<missing>")
        if qid in seen_ids:
            issues.append(f"Duplicate id: {qid}")
        seen_ids.add(qid)

        opts = q.get("options", [])
        if len(opts) != 4 or len(set(opts)) != 4:
            issues.append(f"Invalid options in {qid}")

        cidx = q.get("correct_index")
        if not isinstance(cidx, int) or cidx < 0 or cidx >= len(opts):
            issues.append(f"Invalid correct_index in {qid}")

        if not q.get("explanation") or not q.get("citation"):
            issues.append(f"Missing explanation/citation in {qid}")

        # Verify verbatim quotes for course-file-backed modules
        if q.get("module") in ("AI Fluency Framework & Foundations", "Building with the Claude API"):
            target_file = q.get("citation_file") or q.get("source_file")
            text = raw_texts.get(target_file, "")
            if not text:
                issues.append(f"Missing source file '{target_file}' for {qid}")
            else:
                parts = [p.strip() for p in q["citation"].split("...") if p.strip()]
                for part in parts:
                    if re.sub(r"\s+", " ", part).strip() not in text:
                        issues.append(f"Non-verbatim citation in {qid}: {part[:60]}")

    return {
        "valid": len(issues) == 0,
        "total_checked": len(questions),
        "issues": issues,
    }


def generate_questions_for_all_modules() -> Dict[str, Any]:
    """Scan course directories, assemble all 3 modules, validate, and write questions_data.json."""
    scanned_folders = scan_all_modules()

    m1 = get_ai_fluency_questions()
    m2 = get_claude_api_questions()
    m3 = get_ccar_exam_questions()
    questions = m1 + m2 + m3

    validation = validate_question_bank(questions)
    if not validation["valid"]:
        raise ValueError(f"Question bank validation failed: {validation['issues']}")

    module_definitions = [
        {
            "id": "ai-fluency",
            "name": "AI Fluency Framework & Foundations",
            "badge": "Module 1 · Course Foundations",
            "description": "Revalidated 4D Framework, GenAI mechanics, prompting, discernment, and diligence grounded verbatim in all 15 course files.",
            "question_count": len(m1),
            "topics": sorted(list(set(q["topic"] for q in m1))),
        },
        {
            "id": "claude-api",
            "name": "Building with the Claude API",
            "badge": "Module 2 · API Engineering",
            "description": "Request lifecycle, API key security, Messages API parameters, stop reasons, and stateless multi-turn state management.",
            "question_count": len(m2),
            "topics": sorted(list(set(q["topic"] for q in m2))),
        },
        {
            "id": "ccar-f-exam",
            "name": "CCAR-F Exam Scenarios",
            "badge": "Module 3 · Certification Exam",
            "description": "60 production scenario questions across the 5 official CCAR-F domains (Agent SDK, Claude Code, Prompting, MCP, Context & Reliability).",
            "question_count": len(m3),
            "topics": [d["name"] for d in EXAM_BLUEPRINT["domains"]],
        },
    ]

    data = {
        "course_title": "Claude Certified Architect Foundations",
        "total_questions": len(questions),
        "exam_questions_count": sum(1 for q in questions if q.get("is_exam_question")),
        "exam_blueprint": EXAM_BLUEPRINT,
        "modules": module_definitions,
        "scanned_folders": list(scanned_folders.keys()),
        "validation": validation,
        "questions": questions,
    }

    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"Generated verified question bank: {len(questions)} questions across {len(module_definitions)} modules at {DATA_FILE}")
    return data


if __name__ == "__main__":
    generate_questions_for_all_modules()
