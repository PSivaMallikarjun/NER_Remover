import unittest
from app import redact

class RedactionTests(unittest.TestCase):
    def test_email_and_name(self):
        self.assertEqual(redact("Contact Ravi at ravi@example.com", ["Ravi"]), "Contact [NAME] at [EMAIL]")

    def test_phone(self):
        self.assertEqual(redact("Call 9876543210"), "Call [PHONE]")

    def test_url_with_email_is_fully_redacted(self):
        self.assertEqual(redact("Visit https://example.com/?email=a@example.com"), "Visit [URL]")

    def test_empty_names(self):
        self.assertEqual(redact("Hello world", [""]), "Hello world")

    def test_names_are_literal(self):
        self.assertEqual(redact("A.B met AxB", ["A.B"]), "[NAME] met AxB")

if __name__ == "__main__":
    unittest.main()
