import unittest
from datetime import date

from app import verification_status


class VerificationStatusTests(unittest.TestCase):
    due = date(2026, 12, 12)

    def test_tc06_before_deadline(self):
        self.assertEqual(verification_status(self.due, date(2026, 12, 11)), "Действует")

    def test_tc07_on_deadline(self):
        self.assertEqual(verification_status(self.due, self.due), "Действует")

    def test_tc08_after_deadline(self):
        self.assertEqual(verification_status(self.due, date(2026, 12, 13)), "Просрочено")

    def test_tc09_no_history(self):
        self.assertEqual(verification_status(None, self.due), "Нет данных")
