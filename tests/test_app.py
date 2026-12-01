import io
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from app import create_app


class CodingTutorTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.app = create_app({
            "TESTING": True,
            "SECRET_KEY": "test-secret",
            "DATABASE_PATH": str(Path(self.temp_dir.name) / "test.sqlite"),
        })
        self.client = self.app.test_client()
        response = self.client.get("/api/me")
        self.csrf = response.json["csrf_token"]

    def tearDown(self):
        self.temp_dir.cleanup()

    def post_json(self, path, payload, csrf=None):
        return self.client.post(
            path,
            json=payload,
            headers={"X-CSRF-Token": csrf or self.csrf},
        )

    def register(self):
        response = self.post_json("/api/register", {
            "name": "Alex Learner",
            "email": "alex@example.com",
            "password": "learning123",
        })
        self.assertEqual(response.status_code, 201)
        self.csrf = response.json["csrf_token"]
        return response.json["user"]

    def test_registration_login_and_password_not_stored_as_plaintext(self):
        user = self.register()
        self.assertEqual(user["name"], "Alex Learner")
        with self.app.app_context():
            from app import get_db
            row = get_db().execute(
                "SELECT password_hash FROM users WHERE id = ?", (user["id"],)
            ).fetchone()
            self.assertNotEqual(row["password_hash"], "learning123")

        self.post_json("/api/logout", {})
        self.csrf = self.client.get("/api/me").json["csrf_token"]
        response = self.post_json("/api/login", {
            "email": "alex@example.com",
            "password": "learning123",
        })
        self.assertEqual(response.status_code, 200)

    def test_chat_is_saved_and_lesson_progress_is_persisted(self):
        self.register()
        lesson = self.client.get("/api/courses/python/lessons/loops")
        self.assertEqual(lesson.status_code, 200)
        self.assertIn("for loop", lesson.json["explanation"])
        self.assertFalse(lesson.json["completed"])

        conversation = self.post_json("/api/conversations", {}).json
        response = self.post_json("/api/chat", {
            "conversation_id": conversation["id"],
            "message": "Can you explain a for loop?",
        })
        self.assertEqual(response.status_code, 200)
        self.assertIn("loop repeats", response.json["reply"])

        transcript = self.client.get(
            f"/api/conversations/{conversation['id']}"
        ).json["messages"]
        self.assertEqual([message["role"] for message in transcript], ["user", "assistant"])

        progress = self.post_json("/api/progress", {
            "course_slug": "python",
            "lesson_slug": "loops",
        })
        self.assertEqual(progress.status_code, 200)
        dashboard = self.client.get("/api/dashboard").json
        self.assertEqual(dashboard["completed_count"], 1)
        self.assertTrue(
            self.client.get("/api/courses/python/lessons/loops").json["completed"]
        )
        self.assertEqual(
            self.client.get("/api/courses/python/lessons/unknown/unknown").status_code,
            404,
        )

    def test_csrf_and_conversation_ownership_are_enforced(self):
        self.register()
        missing_csrf = self.client.post("/api/conversations", json={})
        self.assertEqual(missing_csrf.status_code, 403)
        conversation = self.post_json("/api/conversations", {}).json

        self.post_json("/api/logout", {})
        self.csrf = self.client.get("/api/me").json["csrf_token"]
        self.post_json("/api/register", {
            "name": "Different Learner",
            "email": "different@example.com",
            "password": "learning456",
        })
        response = self.client.get(f"/api/conversations/{conversation['id']}")
        self.assertEqual(response.status_code, 404)

    def test_invalid_progress_is_rejected(self):
        self.register()
        response = self.post_json("/api/progress", {
            "course_slug": "not-a-course",
            "lesson_slug": "not-a-lesson",
        })
        self.assertEqual(response.status_code, 400)

    def test_additional_language_courses_are_available(self):
        self.register()
        dashboard = self.client.get("/api/dashboard").json
        course_slugs = {course["slug"] for course in dashboard["courses"]}
        self.assertTrue({"java", "cpp", "sql"}.issubset(course_slugs))

        java_lesson = self.client.get("/api/courses/java/lessons/syntax")
        cpp_lesson = self.client.get("/api/courses/cpp/lessons/types")
        sql_lesson = self.client.get("/api/courses/sql/lessons/select")
        self.assertEqual(java_lesson.status_code, 200)
        self.assertEqual(cpp_lesson.status_code, 200)
        self.assertEqual(sql_lesson.status_code, 200)

    def test_more_programming_courses_are_available(self):
        self.register()
        dashboard = self.client.get("/api/dashboard").json
        course_slugs = {course["slug"] for course in dashboard["courses"]}
        self.assertTrue({"go", "rust", "ruby"}.issubset(course_slugs))

        for course_slug, lesson_slug in (
            ("go", "variables"),
            ("rust", "variables"),
            ("ruby", "values"),
        ):
            response = self.client.get(
                f"/api/courses/{course_slug}/lessons/{lesson_slug}"
            )
            self.assertEqual(response.status_code, 200)

    def test_live_ai_provider_returns_model_response(self):
        self.register()
        conversation = self.post_json("/api/conversations", {}).json
        response_body = {
            "candidates": [{
                "content": {"parts": [{"text": "Let's solve it one step at a time."}]}
            }]
        }
        with patch.dict(os.environ, {"GEMINI_API_KEY": "test-key"}):
            self.assertTrue(self.client.get("/api/me").json["ai_enabled"])
            with patch(
                "app.urllib.request.urlopen",
                return_value=io.BytesIO(json.dumps(response_body).encode("utf-8")),
            ) as urlopen:
                response = self.post_json("/api/chat", {
                    "conversation_id": conversation["id"],
                    "message": "How do functions work?",
                })
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["reply"], "Let's solve it one step at a time.")
        self.assertIn("test-key", urlopen.call_args.args[0].full_url)


if __name__ == "__main__":
    unittest.main()
