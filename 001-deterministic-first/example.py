"""Illustrative diagnostic rule, not a production incident."""
import unittest


def diagnose(error_code: str) -> str:
    if error_code == "TOKEN_EXPIRED":
        return "CHECK_CREDENTIAL_EXPIRY"
    return "ESCALATE_FOR_INVESTIGATION"


class DiagnosticTests(unittest.TestCase):
    def test_known_failure(self):
        self.assertEqual(diagnose("TOKEN_EXPIRED"), "CHECK_CREDENTIAL_EXPIRY")

    def test_unknown_failure(self):
        self.assertEqual(diagnose("UNKNOWN"), "ESCALATE_FOR_INVESTIGATION")


if __name__ == "__main__":
    unittest.main()
