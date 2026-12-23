"""
Lightweight REST & Static Web Server for Claude Certified Architect Learning App.
Zero-dependency implementation using Python's built-in http.server.
"""

import os
import sys
import json
import random
import datetime
import urllib.parse
from http.server import HTTPServer, SimpleHTTPRequestHandler
import analyzer

APP_DIR = os.path.dirname(os.path.abspath(__file__))
PORT = 8000


class LearningAppHTTPHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=APP_DIR, **kwargs)

    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        query = urllib.parse.parse_qs(parsed.query)

        if path == "/api/modules":
            self.handle_get_modules()
        elif path == "/api/questions":
            self.handle_get_questions(query)
        elif path == "/api/health":
            self.send_json({"status": "ok", "version": "2.0.0"})
        else:
            super().do_GET()

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        content_length = int(self.headers.get("Content-Length", 0))
        body_bytes = self.rfile.read(content_length) if content_length > 0 else b"{}"
        try:
            body = json.loads(body_bytes.decode("utf-8")) if body_bytes else {}
        except Exception:
            body = {}

        if path == "/api/rescan":
            self.handle_rescan()
        elif path == "/api/submit_test":
            self.handle_submit_test(body)
        else:
            self.send_error(404, "Endpoint not found")

    def send_json(self, data: dict, status_code: int = 200):
        body = json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def handle_get_modules(self):
        try:
            if not os.path.exists(analyzer.MODULES_METADATA_FILE):
                analyzer.scan_all_modules()
            if not os.path.exists(analyzer.DATA_FILE):
                analyzer.generate_questions_for_all_modules()

            with open(analyzer.MODULES_METADATA_FILE, "r", encoding="utf-8") as f:
                scanned_modules = json.load(f)

            with open(analyzer.DATA_FILE, "r", encoding="utf-8") as f:
                q_data = json.load(f)

            questions = q_data.get("questions", [])
            topics = sorted(list(set(q.get("topic", "") for q in questions if q.get("topic"))))

            self.send_json({
                "success": True,
                "modules": scanned_modules,
                "question_modules": q_data.get("modules", []),
                "total_questions": len(questions),
                "exam_questions_count": q_data.get("exam_questions_count", 0),
                "topics": topics,
                "exam_blueprint": q_data.get("exam_blueprint", analyzer.EXAM_BLUEPRINT),
            })
        except Exception as e:
            self.send_json({"success": False, "error": str(e)}, 500)

    def handle_get_questions(self, query: dict):
        try:
            if not os.path.exists(analyzer.DATA_FILE):
                analyzer.generate_questions_for_all_modules()

            with open(analyzer.DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)

            questions = data.get("questions", [])

            module_filter = query.get("module", [None])[0]
            if module_filter and module_filter != "all":
                questions = [q for q in questions if q.get("module") == module_filter]

            topic = query.get("topic", [None])[0]
            if topic and topic != "all":
                questions = [q for q in questions if q.get("topic") == topic]

            difficulty = query.get("difficulty", [None])[0]
            if difficulty and difficulty != "all":
                questions = [q for q in questions if q.get("difficulty") == difficulty]

            exam_only = query.get("exam_only", ["false"])[0].lower() == "true"
            if exam_only:
                questions = [q for q in questions if q.get("is_exam_question")]

            shuffle = query.get("shuffle", ["false"])[0].lower() == "true"
            if shuffle:
                questions = list(questions)
                random.shuffle(questions)

            count_str = query.get("count", ["all"])[0]
            if count_str and count_str != "all":
                try:
                    count = int(count_str)
                    questions = questions[:count]
                except ValueError:
                    pass

            self.send_json({
                "success": True,
                "count": len(questions),
                "questions": questions,
            })
        except Exception as e:
            self.send_json({"success": False, "error": str(e)}, 500)

    def handle_rescan(self):
        try:
            data = analyzer.generate_questions_for_all_modules()
            self.send_json({
                "success": True,
                "message": "Rescanned and validated all course modules successfully",
                "total_questions": len(data.get("questions", [])),
                "modules": data.get("modules", []),
                "scanned_folders": data.get("scanned_folders", []),
            })
        except Exception as e:
            self.send_json({"success": False, "error": str(e)}, 500)

    def handle_submit_test(self, submission: dict):
        try:
            answers = submission.get("answers", {})  # { q_id: selected_index }
            question_ids = submission.get("question_ids") or list(answers.keys())
            user_name = submission.get("user_name", "Claude Architect Candidate")
            time_spent = submission.get("time_spent_seconds", 0)
            session_type = submission.get("session_type", "standard")
            module_label = submission.get("module_label", "Claude Certified Architect Foundations")

            with open(analyzer.DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)

            q_map = {q["id"]: q for q in data.get("questions", [])}

            total = 0
            correct_count = 0
            topic_stats = {}
            detailed_results = []

            for q_id in question_ids:
                q = q_map.get(q_id)
                if not q:
                    continue
                total += 1
                user_idx = answers.get(q_id)
                is_correct = (user_idx is not None and user_idx == q["correct_index"])
                if is_correct:
                    correct_count += 1

                topic = q.get("topic", "General")
                if topic not in topic_stats:
                    topic_stats[topic] = {"correct": 0, "total": 0}
                topic_stats[topic]["total"] += 1
                if is_correct:
                    topic_stats[topic]["correct"] += 1

                detailed_results.append({
                    "id": q_id,
                    "module": q.get("module", ""),
                    "scenario": q.get("scenario", ""),
                    "question": q["question"],
                    "options": q["options"],
                    "selected_index": user_idx,
                    "correct_index": q["correct_index"],
                    "is_correct": is_correct,
                    "topic": topic,
                    "domain_weight": q.get("domain_weight", ""),
                    "explanation": q.get("explanation", ""),
                    "citation": q.get("citation", ""),
                    "lesson_ref": q.get("lesson_ref", ""),
                    "source_file": q.get("source_file", ""),
                })

            percentage = round((correct_count / total * 100), 1) if total > 0 else 0.0
            scaled_score = int(round(percentage * 10))
            pass_threshold = 72.0 if session_type == "ccar_mock" else 80.0
            passed = percentage >= pass_threshold

            if percentage >= 90:
                rank_title = "Claude Master Architect"
                rank_tier = "Master (Tier 1)"
                rank_badge = "🏆"
                rank_color = "#f59e0b"
            elif percentage >= 80:
                rank_title = "Senior AI Specialist"
                rank_tier = "Advanced (Tier 2)"
                rank_badge = "🥇"
                rank_color = "#10b981"
            elif percentage >= 72:
                rank_title = "Certified Architect Associate"
                rank_tier = "Exam Pass (Tier 3)"
                rank_badge = "🥈"
                rank_color = "#3b82f6"
            else:
                rank_title = "Foundational Learner"
                rank_tier = "Developing (Tier 4)"
                rank_badge = "🥉"
                rank_color = "#8b5cf6"

            topic_breakdown = {}
            for t, stats in topic_stats.items():
                pct = round((stats["correct"] / stats["total"] * 100), 1) if stats["total"] > 0 else 0.0
                topic_breakdown[t] = {
                    "correct": stats["correct"],
                    "total": stats["total"],
                    "percentage": pct,
                }

            completion_date = datetime.datetime.now().strftime("%B %d, %Y")

            self.send_json({
                "success": True,
                "summary": {
                    "user_name": user_name,
                    "module_label": module_label,
                    "session_type": session_type,
                    "total_questions": total,
                    "correct_count": correct_count,
                    "incorrect_count": total - correct_count,
                    "percentage": percentage,
                    "scaled_score": scaled_score,
                    "pass_threshold": pass_threshold,
                    "passed": passed,
                    "time_spent_seconds": time_spent,
                    "rank_title": rank_title,
                    "rank_tier": rank_tier,
                    "rank_badge": rank_badge,
                    "rank_color": rank_color,
                    "completion_date": completion_date,
                    "topic_breakdown": topic_breakdown,
                },
                "details": detailed_results,
            })
        except Exception as e:
            self.send_json({"success": False, "error": str(e)}, 500)


def run(port=PORT):
    server_address = ("", port)
    httpd = HTTPServer(server_address, LearningAppHTTPHandler)
    print(f"🚀 Claude Certified Architect Learning Server running at http://localhost:{port}")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server...")
        httpd.server_close()


if __name__ == "__main__":
    port = PORT
    if len(sys.argv) > 1:
        port = int(sys.argv[1])
    run(port)
