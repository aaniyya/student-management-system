
# Student Management System

A simple student management application built using Python, Streamlit, and MySQL.

## Features
- Add student records
- View all student records
- Update existing student information
- Delete student records
- Store records persistently in MySQL

## Tech Stack
- Python
- Streamlit
- MySQL
- MySQL Connector
- Pandas

## Project Structure
```text
student-management-system/
├── crud.py
├── db.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup Instructions

1. Clone the repository.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a MySQL database named `student_db`.
4. Create the `students` table:

```sql
CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    age INT NOT NULL,
    email VARCHAR(150) NOT NULL,
    course VARCHAR(100) NOT NULL
);
```

5. Create a `.env` file using `.env.example` as a template.
6. Add your local MySQL credentials to `.env`.
7. Run the application:

```bash
streamlit run crud.py
```

## Future Improvements
- Input validation
- Search and filtering
- Improved error handling
- Better user interface
