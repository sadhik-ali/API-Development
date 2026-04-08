import csv
import io

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import User
from .serializers import UserSerializer


class CSVUploadView(APIView):
    """
    API to upload CSV and process user data
    """

    def post(self, request):
        file = request.FILES.get("file")

        # 🔹 Check file exists
        if not file:
            return Response(
                {"error": "No file uploaded"}, status=status.HTTP_400_BAD_REQUEST
            )

        # 🔹 Check file type
        if not file.name.endswith(".csv"):
            return Response(
                {"error": "Only CSV files are allowed"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            # 🔹 Read CSV file
            data = file.read().decode("utf-8")
            csv_file = io.StringIO(data)
            reader = csv.DictReader(csv_file)
        except Exception:
            return Response(
                {"error": "Invalid CSV file"}, status=status.HTTP_400_BAD_REQUEST
            )

        success_count = 0
        error_count = 0
        duplicate_count = 0
        errors = []

        for index, row in enumerate(reader, start=1):

            # 🔹 Skip empty rows
            if not any(row.values()):
                continue

            serializer = UserSerializer(data=row)

            if serializer.is_valid():
                email = serializer.validated_data.get("email")

                # 🔹 Handle duplicate emails
                if User.objects.filter(email=email).exists():
                    duplicate_count += 1
                    continue

                serializer.save()
                success_count += 1

            else:
                error_count += 1
                errors.append({"row": index, "errors": serializer.errors})

        return Response(
            {
                "success_count": success_count,
                "error_count": error_count,
                "duplicate_count": duplicate_count,
                "errors": errors,
            },
            status=status.HTTP_200_OK,
        )
