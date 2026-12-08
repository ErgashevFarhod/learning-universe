import json
from io import StringIO

from django.contrib.auth.models import Permission, User
from django.core.management import call_command
from django.test import TestCase

from .content.bulma_course import LESSONS, REFERENCE, TASKS
from .models import AccessRequest, Content, TeacherTaskSolution


class BulmaCourseTests(TestCase):
    def test_course_is_bilingual_linked_and_solutions_are_separate(self):
        call_command("seed_bulma", publish=True, stdout=StringIO())
        self.assertEqual(Content.objects.filter(subject__slug="bulma", kind="lesson").count(), 2)
        self.assertEqual(TeacherTaskSolution.objects.filter(content__subject__slug="bulma").count(), 6)
        path = f"/api/content/{TASKS[2]['slug']}/"
        solution = path + "teacher-solution/task-01/"
        self.assertEqual(self.client.get(path).status_code, 403)
        self.assertEqual(self.client.get(solution).status_code, 403)

        teacher = User.objects.create_user("bulma-teacher", is_staff=True)
        access = AccessRequest.objects.create(user=teacher, status="approved")
        self.client.force_login(teacher)
        for lesson in LESSONS:
            for language in ("ru", "uz"):
                payload = self.client.get(f"/api/content/{lesson['slug']}/?lang={language}").json()
                self.assertEqual(len(payload["blocks"]), len(lesson["blocks"]))
                self.assertTrue(all("correct_answer" not in block for block in payload["blocks"]))
            question = next(block for block in lesson["blocks"] if block["kind"] == "practice")
            result = self.client.post(f"/api/content/{lesson['slug']}/answer/{question['key']}/",
                json.dumps({"answer": question["correct_answer"], "language": "ru"}), content_type="application/json")
            self.assertTrue(result.json()["correct"])

        reference = self.client.get("/api/content/bulma-reference/?lang=uz").json()
        self.assertEqual(len(reference["blocks"]), len(REFERENCE))
        topics = {topic for linked in reference["related"] for topic in linked["topics"]}
        self.assertTrue(all(block["key"] in topics for block in reference["blocks"]))
        for task in TASKS:
            payload = self.client.get(f"/api/content/{task['slug']}/?lang=uz").json()
            self.assertEqual(payload["related"][0]["slug"], task["lesson"])
            self.assertFalse(payload["can_view_teacher_answers"])
            self.assertFalse(any(block["key"] == "target" for block in payload["blocks"]))
            self.assertEqual([block["code"] for block in payload["blocks"]], [task["starter"], "", ""])
        self.assertEqual(self.client.get(solution).status_code, 403)

        permission = Permission.objects.get(codename="view_teachertasksolution", content_type__app_label="learning")
        teacher.user_permissions.add(permission)
        self.assertTrue(self.client.get(path).json()["can_view_teacher_answers"])
        response = self.client.get(solution)
        self.assertContains(response, "schedule-note")
        self.assertEqual(response.json()["files"][0]["name"], "styles.css")
        self.assertIn("no-store", response["Cache-Control"])

        access.status = "revoked"
        access.save(update_fields=["status"])
        self.assertEqual(self.client.get(solution).status_code, 403)

        task = Content.objects.get(slug=TASKS[2]["slug"])
        task.translations.filter(language="ru").update(title="Teacher edit")
        call_command("seed_bulma", publish=True, stdout=StringIO())
        self.assertEqual(task.translations.get(language="ru").title, "Teacher edit")
        self.assertEqual(TeacherTaskSolution.objects.filter(content__subject__slug="bulma").count(), 6)
