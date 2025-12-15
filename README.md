# SpeakFlow Global - English Training Platform

A modern, professional, responsive web application for SpeakFlow Global, an English language training brand focused on empowering learners with confident English communication skills.

## 🎯 Project Overview

SpeakFlow Global is a comprehensive Django-based web application designed for a spoken English training brand. The platform offers:

- **Course Management**: Six structured courses for different levels (Beginner to Advanced, Students, Mothers)
- **Lead Capture**: Free screening session booking system
- **Contact Management**: Contact form with message tracking
- **Admin Panel**: Customized Django admin for managing courses, leads, and messages
- **Responsive Design**: Mobile-first, Bootstrap 5-based UI

## 🚀 Features

### For Students/Learners
- Browse available courses
- View detailed course information
- Book free screening sessions
- Contact the training center
- Learn about the methodology and approach

### For Administrators
- Manage courses (add, edit, toggle availability)
- View and manage screening session leads
- Track contact messages
- Update course content and features
- Monitor lead status and conversions

## 🛠️ Tech Stack

- **Backend**: Django 5.0
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Database**: SQLite (development-ready)
- **Authentication**: Django built-in auth
- **Icons**: Bootstrap Icons
- **Fonts**: Google Fonts (Poppins, Inter)

## 📁 Project Structure

```
speakflow/
├── core/                    # Core app (home, about, contact, methodology)
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
├── courses/                 # Courses app
│   ├── models.py           # Course model
│   ├── views.py            # Course list and detail views
│   ├── urls.py
│   └── admin.py            # Course admin
├── leads/                   # Leads app (screening sessions, contacts)
│   ├── models.py           # ScreeningSessionLead, ContactMessage models
│   ├── views.py            # Screening session form view
│   ├── urls.py
│   └── admin.py            # Leads admin
├── templates/               # Django templates
│   ├── base.html           # Base template
│   ├── includes/           # Navbar, footer
│   ├── core/               # Core app templates
│   ├── courses/            # Course templates
│   └── leads/              # Lead templates
├── static/                  # Static files
│   ├── css/                # Custom CSS
│   ├── js/                 # Custom JavaScript
│   └── images/             # Images
├── speakflow/              # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── manage.py
├── requirements.txt
└── README.md
```

## 📦 Installation & Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone or Download the Project

```bash
cd speakflow
```

### Step 2: Create a Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 5: Create a Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account. You'll use this to log into the Django admin panel.

### Step 6: (Optional) Load Sample Course Data

You can populate the database with initial course data using the seed command:

```bash
python manage.py seed_courses
```

This will create the six standard courses. Alternatively, you can add courses manually through the admin interface.

### Step 7: Run the Development Server

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

- **Homepage**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

## 📚 Available Pages

1. **Home** (`/`) - Landing page with hero, courses preview, methodology, and features
2. **About Us** (`/about/`) - Mission, vision, trainer expertise, philosophy
3. **Courses** (`/courses/`) - List of all available courses
4. **Course Detail** (`/courses/<slug>/`) - Detailed course information
5. **Methodology** (`/methodology/`) - Step-by-step learning process
6. **Free Screening Session** (`/screening/screening-session/`) - Lead capture form
7. **Contact** (`/contact/`) - Contact form and information

## 🎨 Course Structure

The platform includes six courses:

1. **Beginner Spoken English** - For absolute beginners
2. **Basic Spoken English** - Foundation level
3. **Intermediate Spoken English** - Intermediate level
4. **Advanced Spoken English** - Advanced level
5. **Students Online** - Class 1 to Plus Two
6. **Mothers' Magic Program** - Special program for mothers

## 👨‍💼 Admin Panel Usage

### Accessing the Admin Panel

1. Navigate to `http://127.0.0.1:8000/admin/`
2. Login with your superuser credentials

### Managing Courses

- **View all courses**: Click "Courses" in the admin panel
- **Add a new course**: Click "Add Course" and fill in:
  - Course name, slug, level, duration
  - Short and full descriptions
  - Key features (one per line)
  - Target audience (comma-separated)
  - Toggle availability and featured status
  - Set price (optional)
- **Edit a course**: Click on any course name
- **Toggle availability**: Use the list filter or edit individual courses

### Managing Leads

- **View screening session leads**: Click "Screening Session Leads"
- **Update lead status**: Edit a lead and change its status:
  - New
  - Contacted
  - Scheduled
  - Completed
  - Converted
  - Not Interested
- **Add admin notes**: Use the admin notes field to track interactions
- **Bulk actions**: Select multiple leads and use actions to update status

### Managing Contact Messages

- **View contact messages**: Click "Contact Messages"
- **Mark as read**: Use bulk actions or edit individual messages
- **Mark as responded**: Track which messages have been responded to

## 🔧 Configuration

### Database

By default, the project uses SQLite. To switch to PostgreSQL or MySQL:

1. Update `DATABASES` in `speakflow/settings.py`
2. Install the appropriate database adapter (e.g., `psycopg2` for PostgreSQL)
3. Update `requirements.txt`
4. Run migrations again

### Static Files

Static files are served automatically in development. For production:

```bash
python manage.py collectstatic
```

### Media Files

Media files are configured in `settings.py`. Ensure the `media/` directory exists or is created automatically.

## 🎯 Brand Identity

- **Brand Name**: SpeakFlow Global
- **Tagline**: Unlock Your Potential with Confident English Communication
- **Core Belief**: English is not just a language — it is a life skill
- **Tone**: Professional, warm, motivating, global

## 📱 Contact Information

- **Phone/WhatsApp**: 8921329310
- **WhatsApp Link**: https://wa.me/918921329310

## 🔐 Security Notes

For production deployment:

1. Change `SECRET_KEY` in `settings.py`
2. Set `DEBUG = False`
3. Update `ALLOWED_HOSTS`
4. Use a production database (PostgreSQL recommended)
5. Set up proper static/media file serving
6. Use HTTPS
7. Configure proper security headers

## 📝 Development Notes

- The project follows Django best practices
- Code is organized into reusable apps
- Models include proper relationships and validation
- Admin interfaces are customized for usability
- Templates use Django template inheritance
- Static files are properly organized
- Responsive design using Bootstrap 5

## 🤝 Contributing

This is a production-ready application built for SpeakFlow Global. For modifications:

1. Follow Django coding standards
2. Maintain existing code structure
3. Test changes thoroughly
4. Update documentation as needed

## 📄 License

This project is proprietary and intended for SpeakFlow Global use.

## 🆘 Support

For issues or questions, contact the development team or refer to Django documentation:
- Django Docs: https://docs.djangoproject.com/
- Bootstrap 5 Docs: https://getbootstrap.com/docs/5.3/

---

**Built with ❤️ for SpeakFlow Global**

#   s p e a k f l o w  
 