from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from rest_framework.test import APIClient


class CSVUploadTest(TestCase):

    def setUp(self):
        self.client = APIClient()

    def test_upload_csv(self):
        csv_content = """name,email,age
John Doe,john@example.com,25
Jane Doe,jane@example.com,30
"""

        file = SimpleUploadedFile(
            "test.csv", csv_content.encode("utf-8"), content_type="text/csv"
        )

        response = self.client.post("/api/upload-csv/", {"file": file})

        self.assertEqual(response.status_code, 200)
