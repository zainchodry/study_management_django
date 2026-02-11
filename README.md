# 📚 Study Management System

A modern, role-based Django web application for managing study assignments, submissions, and student-teacher interactions. Features a beautiful, responsive UI with role-specific dashboards for Admins, Teachers, and Students.

![Django](https://img.shields.io/badge/Django-5.2-green.svg)
![Python](https://img.shields.io/badge/Python-3.10-blue.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ Features

### 🔐 Authentication & Authorization
- User registration with role selection (Admin, Teacher, Student)
- Secure login/logout functionality
- Role-based access control (RBAC)
- User profile management
- Automatic profile creation for new users

### 👨‍💼 Admin Dashboard
- System-wide statistics (users, assignments, submissions)
- User management via Django admin panel
- Comprehensive reports and analytics
- Monitor platform activity

### 👨‍🏫 Teacher Features
- Create and manage assignments
- Review student submissions
- Approve or reject submissions with email notifications
- Track assignment completion rates
- Generate reports on student performance

### 👨‍🎓 Student Features
- View available assignments
- Submit assignments with file uploads
- Track submission status (Pending, Approved, Rejected)
- View personal progress and reports
- Receive notifications on submission feedback

### 🎨 Modern UI/UX
- Beautiful gradient color scheme (purple-blue)
- Glassmorphism effects and smooth animations
- Fully responsive design (mobile, tablet, desktop)
- Interactive components with hover effects
- Card-based layouts
- Empty states with call-to-action buttons

### 📊 Reports & Analytics
- Student submission reports
- Teacher assignment reports
- Admin system-wide reports
- CSV export functionality

### 🔔 Notifications
- Real-time notification system
- Read/unread status tracking
- Email notifications for submission updates

---

## 🛠️ Technology Stack

- **Backend:** Django 5.2
- **Database:** SQLite (development) / PostgreSQL (production ready)
- **Frontend:** HTML5, CSS3, JavaScript (Vanilla)
- **Styling:** Custom CSS with CSS Variables
- **Font:** Inter (Google Fonts)
- **Icons:** Unicode Emoji

---

## 📋 Prerequisites

- Python 3.10 or higher
- pip (Python package manager)
- Git

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone study_management_django.git
cd study_management_django
```

### 2. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

If `requirements.txt` doesn't exist, install core dependencies:

```bash
pip install django pillow
```

### 4. Configure Database

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser (Admin)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account.

### 6. Run Development Server

```bash
python manage.py runserver
```

Visit: `http://127.0.0.1:8000/`

---

## 📁 Project Structure

```
study_management_django/
├── accounts/              # User authentication & profiles
│   ├── models.py         # User, Profile models
│   ├── views.py          # Login, register, profile views
│   ├── signals.py        # Auto-create profiles
│   └── urls.py
├── assignments/          # Assignment management
│   ├── models.py         # Assignment, Submission models
│   ├── views.py          # CRUD operations
│   └── urls.py
├── dashboard/            # Role-based dashboards
│   ├── views.py          # Admin, Teacher, Student dashboards
│   └── urls.py
├── notifications/        # Notification system
│   ├── models.py         # Notification model
│   ├── views.py
│   └── urls.py
├── reports/              # Reports & analytics
│   ├── views.py          # Generate reports
│   └── urls.py
├── static/
│   ├── css/
│   │   └── style.css     # Modern CSS (1000+ lines)
│   └── js/
│       └── main.js       # Interactive features
├── templates/
│   ├── base.html         # Master template
│   ├── admin_dashboard.html
│   ├── teacher_dashboard.html
│   ├── student_dashboard.html
│   ├── login.html
│   ├── register.html
│   ├── profile.html
│   ├── create.html       # Create assignment
│   ├── teacher_list.html # Teacher assignments
│   ├── student_list.html # Student assignments
│   ├── submit.html       # Submit assignment
│   ├── review.html       # Review submissions
│   ├── notifications_list.html
│   └── reports/
│       ├── admin.html
│       ├── teacher.html
│       └── student.html
└── student_management/   # Project settings
    ├── settings.py
    ├── urls.py
    └── wsgi.py
```

---

## 👥 User Roles & Permissions

### 🔴 Admin
- Access to all features
- User management via `/admin/`
- View all assignments and submissions
- System-wide reports
- Dashboard: `/dashboard/admin/`

### 🔵 Teacher
- Create assignments
- View own assignments
- Review student submissions
- Approve/reject submissions
- Teacher-specific reports
- Dashboard: `/dashboard/teacher/`

### 🟢 Student
- View available assignments
- Submit assignments
- Track submission status
- View personal reports
- Dashboard: `/dashboard/student/`

---

## 📖 Usage Guide

### For Teachers

1. **Create an Assignment:**
   - Navigate to "Create Assignment"
   - Fill in title, description, and due date
   - Submit the form

2. **Review Submissions:**
   - Go to "My Assignments"
   - Click "View Submissions" on an assignment
   - Review student work
   - Approve or reject with feedback

### For Students

1. **View Assignments:**
   - Navigate to "Assignments"
   - Browse available assignments

2. **Submit Assignment:**
   - Click "Submit" on an assignment
   - Upload your file
   - Submit the form

3. **Track Progress:**
   - Check dashboard for submission status
   - View "My Reports" for detailed statistics

### For Admins

1. **Manage Users:**
   - Access Django admin at `/admin/`
   - Create, edit, or delete users
   - Assign roles

2. **Monitor System:**
   - View admin dashboard for statistics
   - Generate system-wide reports
   - Export data to CSV

---

## 🎨 Screenshots

### Dashboard Views
- **Admin Dashboard:** System overview with 6 stat cards
- **Teacher Dashboard:** Assignment and submission metrics
- **Student Dashboard:** Personal progress tracking

### Key Pages
- **Login/Register:** Modern gradient background with glassmorphism
- **Assignment List:** Card-based grid layout
- **Submission Form:** Drag-and-drop file upload
- **Reports:** Filterable tables with export functionality

---

## 🔧 Configuration

### Email Settings

Update `student_management/settings.py` for email notifications:

```python
EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
EMAIL_HOST = "smtp.gmail.com"
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = "your-email@gmail.com"
EMAIL_HOST_PASSWORD = "your-app-password"
```

### Static Files

For production, collect static files:

```bash
python manage.py collectstatic
```

### Database

For production, configure PostgreSQL in `settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_db_name',
        'USER': 'your_db_user',
        'PASSWORD': 'your_db_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

---

## 🧪 Testing

Run Django tests:

```bash
python manage.py test
```

Create test users:

```bash
python manage.py shell
```

```python
from accounts.models import User
User.objects.create_user(email='teacher@test.com', password='password', role='TEACHER')
User.objects.create_user(email='student@test.com', password='password', role='STUDENT')
```

---

## 📝 Key Features Explained

### Automatic Profile Creation
When a new user registers, a profile is automatically created using Django signals.

### Role-Based Routing
Login redirects users to their appropriate dashboard based on role:
- Admin → `/dashboard/admin/`
- Teacher → `/dashboard/teacher/`
- Student → `/dashboard/student/`

### Access Control
Each view checks user permissions and returns a 403 error if unauthorized.

### Modern Design System
- CSS custom properties for theming
- Gradient backgrounds and animations
- Responsive breakpoints (480px, 768px, 1024px)
- Utility classes for rapid development

---

## 🚧 Future Enhancements

- [ ] Real-time chat between teachers and students
- [ ] Calendar view for assignment due dates
- [ ] File preview before download
- [ ] Batch operations for assignments
- [ ] Advanced filtering and search
- [ ] Mobile app (React Native)
- [ ] API endpoints (Django REST Framework)
- [ ] WebSocket notifications
- [ ] Grade tracking system
- [ ] Course management

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 👨‍💻 Author

**Your Name**
- GitHub: [@yourusername](https://github.com/yourusername)
- Email: your.email@example.com

---

## 🙏 Acknowledgments

- Django Documentation
- Google Fonts (Inter)
- CSS Tricks for gradient inspiration
- Stack Overflow community

---

## 📞 Support

For support, email your.email@example.com or create an issue in the GitHub repository.

---

## 🔗 Useful Links

- [Django Documentation](https://docs.djangoproject.com/)
- [Python Documentation](https://docs.python.org/)
- [CSS Tricks](https://css-tricks.com/)

---

**Built with ❤️ using Django**
