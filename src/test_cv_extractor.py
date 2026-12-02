import unittest

from cv_extractor import current_cv, extract_cv

OTHER_CV = """wiki Depta
wdepta@gmail.com| +353 87 123 4567

Skills
Python, SQL, Teamwork

Education
BSc Computing, Munster Technological University, 2027

Work Experience
Junior Developer, TechCorp, 2024-2025
Software Intern, DataWorks, 2023

Projects
Budget Tracker - Web app for tracking monthly spending
"""


class TestCV(unittest.TestCase):
    def setUp(self):
        self.result = extract_cv(current_cv)

    def test_five_table_2_sections(self):
        self.assertEqual(list(self.result.keys()),
                         ["personal_info", "skills", "education", "work_experience", "projects"])

    def test_personal_info(self):
        self.assertEqual(self.result["personal_info"]["name"], "Karen Amumpaire")
        self.assertEqual(self.result["personal_info"]["email"], "karen.amumpaire@mymtu.ie")

    def test_education(self):
        education = self.result["education"]
        self.assertEqual(len(education), 2)
        self.assertEqual(education[1]["graduation_year"], "2022")

    def test_work_experience(self):
        jobs = self.result["work_experience"]
        self.assertEqual(len(jobs), 4)
        self.assertEqual(jobs[3]["job_title"], "Peer Mentor")
        self.assertEqual(jobs[3]["company"], "Foroige")
        self.assertEqual(jobs[0]["company"], "Munster Technological University (MTU) Kerry")


class TestOtherCV(unittest.TestCase):
    def setUp(self):
        self.result = extract_cv(OTHER_CV)

    def test_skills(self):
        self.assertEqual(self.result["skills"]["core_skills"], ["Python", "SQL"])
        self.assertEqual(self.result["skills"]["soft_skills"], ["Teamwork"])

    def test_education_on_one_line(self):
        self.assertEqual(self.result["education"][0]["institution"], "Munster Technological University")

    def test_jobs_on_one_line(self):
        self.assertEqual(self.result["work_experience"][1]["company"], "DataWorks")

    def test_projects(self):
        self.assertEqual(self.result["projects"][0]["project_name"], "Budget Tracker")


class TestEmpty(unittest.TestCase):
    def test_empty_cv(self):
        result = extract_cv("")
        self.assertEqual(result["education"], [])
        self.assertEqual(result["work_experience"], [])


if __name__ == "__main__":
    unittest.main()
