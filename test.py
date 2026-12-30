import unittest
from pydantic import ValidationError
from main import Student


class TestStudentValidation(unittest.TestCase):
    def test_accepts_valid_data(self):
        data = {
            "name": "Mahi",
            "age": 19,
            "department": "CSE",
            "skills": ["Python", "AI"]
        }
        student = Student.model_validate(data)
        self.assertEqual(student.name, "Mahi")

    def test_rejects_wrong_age_type(self):
        data = {
            "name": "Mahi",
            "age": "nineteen",
            "department": "CSE",
            "skills": ["Python"]
        }
        with self.assertRaises(ValidationError):
            Student.model_validate(data)

    def test_rejects_extra_fields(self):
        data = {
            "name": "Mahi",
            "age": 19,
            "department": "CSE",
            "skills": ["Python"],
            "extra": "not allowed"
        }
        with self.assertRaises(ValidationError):
            Student.model_validate(data)


if __name__ == "__main__":
    unittest.main()
