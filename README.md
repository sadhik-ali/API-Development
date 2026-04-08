# CSV Upload API (Django REST Framework)

## 📌 Overview
This project is a Django REST Framework (DRF) API that allows users to upload a CSV file containing user data. The API validates the data, stores valid records in the database, and returns a summary of the operation.

---

## 🚀 Features

- Upload CSV file via POST API
- Validate user data:
  - Name must be non-empty
  - Email must be valid
  - Age must be between 0 and 120
- Skip duplicate email records
- Return structured JSON response:
  - Success count
  - Error count
  - Duplicate count
  - Detailed validation errors
- Unit testing included
- Clean and formatted code using Black, isort, and Ruff

---

## 🛠️ Tech Stack

- Python
- Django
- Django REST Framework

---

## 📂 API Endpoint

### Upload CSV

**POST** `/api/upload-csv/`

#### Request (form-data)

| Key  | Type | Description |
|------|------|------------|
| file | File | CSV file to upload |

---

## 📄 Sample CSV Input

```csv
name,email,age
JACOB,jacob@gmail.com,25
COBRA,njdd@gmail.com,28
SPIDER,riaaa@gmail.com,12
POLICE,newe@gmail.com,74
CARDS,lasswlan@gmail.com,23
