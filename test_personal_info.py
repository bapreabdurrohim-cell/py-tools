import unittest

import personal_info


class PersonalInfoTests(unittest.TestCase):
    def test_build_result_includes_os_details_by_default(self):
        personal = {"name": "Rafe", "age": 20, "address": "Dhaka"}
        result = personal_info.build_result(personal)

        self.assertEqual(result["personal"], personal)
        self.assertIn("system", result["os"])
        self.assertIn("python_version", result["os"])

    def test_collect_information_rejects_invalid_age(self):
        with self.assertRaises(ValueError):
            personal_info.collect_information("Rafe", "not-a-number", "Dhaka")

    def test_collect_information_rejects_negative_age(self):
        with self.assertRaises(ValueError):
            personal_info.collect_information("Rafe", -1, "Dhaka")


if __name__ == "__main__":
    unittest.main()
