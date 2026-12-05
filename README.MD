# 🚀 Learning Management System (LMS)

**Learning Management System** is a backend application developed using Python, Django REST Framework, and MySQL. It provides a platform to manage courses, modules, lessons, students, and trainers through RESTful APIs.

## 🎯 Project Overview

The system is designed to manage learning activities through different modules:

- **Accounts** – Handles user registration, authentication, and profile management.
- **Course Management** – Manages courses and their details.
- **Module Management** – Organizes course content into modules.
- **Lesson Management** – Manages lessons and learning materials.

## 👥 User Roles & Features

### 👨‍🏫 Trainer

- Trainer registration and authentication.
- Manage trainer profiles.
- Create and manage courses.
- Add modules to courses.
- Create and manage lessons.
- Add lesson descriptions and video URLs.

### 🎓 Student

- Student registration and authentication.
- Manage student profiles.
- View available courses.
- Enroll in courses.
- Access course modules and lessons.
- View learning materials.

## 📚 Course Management

- Create, update, and manage courses.
- Add course name and description.
- Manage course duration and fees.
- Assign trainers to courses.
- Organize courses into modules.

## 📖 Module Management

- Create and manage modules.
- Associate modules with courses.
- Add module descriptions and topics.
- Assign trainers to modules.

## 🎬 Lesson Management

- Create and manage lessons.
- Associate lessons with modules.
- Add lesson titles and descriptions.
- Include video URLs.
- Manage lesson duration.

## ⚙️ Core Features

- User Authentication
- Student & Trainer Profile Management
- Course CRUD Operations
- Module CRUD Operations
- Lesson CRUD Operations
- Course Enrollment
- REST API Development
- Database Integration

## 🛠️ Technology Stack

- **Programming Language:** Python
- **Backend Framework:** Django
- **API Framework:** Django REST Framework
- **Database:** MySQL
- **API Testing:** Postman / HTTP Client
- **Version Control:** Git & GitHub
- **IDE:** Visual Studio Code

## 📂 Project Structure

```text
Learning_management/
│
├── Learning_Management_system/
│
├── accounts/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── course_manage/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── module_manage/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── lesson_manage/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
│
├── APIDOC.HTTP
├── manage.py
└── requirements.txt
```

## 💻 Installation & Setup

**1. Clone the repository**

```bash
git clone https://github.com/ayushnandakumar04-cpu/Learning_management.git
```

**2. Navigate to the project directory**

```bash
cd Learning_management
```

**3. Create a virtual environment**

```bash
python -m venv env
```

**4. Activate the virtual environment**

```bash
env\Scripts\activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Apply migrations**

```bash
python manage.py makemigrations
python manage.py migrate
```

**7. Run the development server**

```bash
python manage.py runserver
```

## 🔗 GitHub Repository

[Learning Management System – GitHub](https://github.com/ayushnandakumar04-cpu/Learning_management)

## 👨‍💻 Developer

**Ayush Nandakumar**

Python | Django | Django REST Framework | MySQL

[GitHub Profile](https://github.com/ayushnandakumar04-cpu)-[https://github.com/ayushnandakumar04-cpu/Learning_management.git]
