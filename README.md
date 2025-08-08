##  TaskMaster - Personal Task Manager (Django) Assessment 

###  Features

- **User Authentication**
  - User Registration
  - Login / Logout (Secure POST method logout)
- **Task Management**
  - Create, View, Update, Delete Tasks
  - Each task linked to the logged-in user
  - Fields: Title, Description, Due Date, Priority, Completion Status
- **Filtering**
  - Filter tasks by **Status** (Pending/Completed)
  - Filter tasks by **Priority** (Low/Medium/High)
- **UI Features**
  - Responsive Bootstrap-based design
  - Navbar with dynamic links
  - Task table view
  - Highlight overdue tasks in red
  - Django Messages Framework for success/error feedback
- **Admin Panel**
  - Manage tasks directly from Django Admin
  - Search, filter, and sort tasks

---

###  Technologies Used

- **Backend:** Django 5.x (Python 3.10+)
- **Database:** SQLite (default, can be changed to PostgreSQL/MySQL)
- **Frontend:** HTML, CSS, Bootstrap 5
- **Others:** Django Messages Framework, Django Authentication

### Installation & Setup

1. Clone the repository

```
https://github.com/tushar-3549/TaskMaster-Assignment
cd TaskMaster-Assignment
```

2. Create & activate a virtual environment
```
python3 -m venv venv
source venv/bin/activate     # Linux/Mac
```
3. Install dependencies: `requirements.txt`
4. Run migrations
```
python manage.py makemigrations
python manage.py migrate
```
5. Create a superuser: `python manage.py createsuperuser`
6. Run the development server: `python manage.py runserver`

### URLs & Usage

| URL                 | Description           |
| ------------------- | --------------------- |
| `/register/`        | New user registration |
| `/accounts/login/`  | Login page            |
| `/accounts/logout/` | Logout (POST only)    |
| `/`                 | Task list (home page) |
| `/create/`          | Create new task       |
| `/update/<id>/`     | Update task           |
| `/delete/<id>/`     | Delete task           |
| `/admin/`           | Django admin panel    |

### Screenshots:

<img width="1809" height="718" alt="image" src="https://github.com/user-attachments/assets/46dd6a9f-771c-4990-9920-01cb4b9a5736" />

<img width="1792" height="589" alt="image" src="https://github.com/user-attachments/assets/6d49cab1-e3f5-4b88-a85d-e2a227f0ba21" />

<img width="1794" height="681" alt="image" src="https://github.com/user-attachments/assets/e060246a-4d00-47dc-8d0e-0f5ed63d1df6" />

<img width="1764" height="803" alt="image" src="https://github.com/user-attachments/assets/cc72d64d-b56c-4bea-9a84-2a8780cdf587" />

<img width="1783" height="721" alt="image" src="https://github.com/user-attachments/assets/aecd6296-8209-4bb0-ab1f-6f8e6e3311dd" />

<img width="1802" height="786" alt="image" src="https://github.com/user-attachments/assets/554a2fbc-4475-4f96-806b-7895cd81583a" />

<img width="1725" height="343" alt="image" src="https://github.com/user-attachments/assets/11173416-b501-44a5-b1c5-c2086586517a" />

<img width="1742" height="414" alt="image" src="https://github.com/user-attachments/assets/8f56bf33-4cc8-44b8-84b1-c6cc1162de87" />


