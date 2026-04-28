# Smart Expense Tracker (₹)

A comprehensive Django-based expense tracking application with advanced analytics, budget management, and modern UI features. Built for Indian users with rupee (₹) currency support.

## 🚀 Features

### Core Features
- ✅ Add, view, edit, and delete expenses
- ✅ Search expenses by title, description, or tags
- ✅ Filter expenses by category and month
- ✅ CSV export functionality
- ✅ Responsive design for all devices

### Advanced Features
- 📊 **Interactive Dashboard** with real-time statistics
- 💰 **Budget Management** with alerts and tracking
- 📈 **Category-wise Analytics** with pie charts
- 🎯 **Smart Insights** for spending patterns
- 🌙 **Dark/Light Mode** toggle
- 🏷️ **Tag System** for expense categorization
- 📅 **Monthly Summaries** with budget performance
- 🔔 **Budget Alerts** when limits are exceeded

### Analytics & Insights
- Total, monthly, and weekly expense calculations
- Highest spending category identification
- Budget status indicators (good/warning/exceeded)
- Smart spending recommendations
- Monthly trend analysis

## 🛠️ Technology Stack

- **Backend**: Django 4.2.7
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Database**: SQLite
- **Charts**: Chart.js
- **Icons**: Font Awesome

## 📋 Requirements

- Python 3.8+
- Django 4.2.7
- Modern web browser

## 🚀 Quick Start

### 1. Clone/Download the Project
```bash
# If you have the project folder, navigate to it
cd smart_expense_tracker
```

### 2. Install Dependencies
```bash
pip install django
```

### 3. Run Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. (Optional) Add Sample Data
```bash
python setup.py
```
This will create sample expenses and budgets to demonstrate all features.

### 5. Start the Development Server
```bash
python manage.py runserver
```

### 6. Access the Application
Open your browser and navigate to:
```
http://127.0.0.1:8000/
```

## 📁 Project Structure

```
smart_expense_tracker/
├── manage.py                    # Django management script
├── db.sqlite3                   # SQLite database
├── smart_expense_tracker/       # Main project directory
│   ├── settings.py              # Django settings
│   ├── urls.py                  # Main URL configuration
│   └── wsgi.py                  # WSGI configuration
├── tracker/                     # Main app directory
│   ├── models.py                # Database models
│   ├── views.py                 # Application views
│   ├── urls.py                  # App URL configuration
│   ├── forms.py                 # Django forms
│   └── admin.py                 # Admin configuration
├── templates/                   # HTML templates
│   ├── base.html               # Base template
│   ├── dashboard.html          # Dashboard page
│   ├── expense_list.html       # Expense list page
│   ├── add_expense.html        # Add expense page
│   ├── edit_expense.html       # Edit expense page
│   ├── delete_expense.html     # Delete confirmation page
│   ├── budget.html             # Budget setup page
│   └── monthly_summary.html    # Monthly summary page
└── static/                      # Static files
    ├── css/                    # CSS files
    └── js/                     # JavaScript files
```

## 🎯 How to Use

### 1. Dashboard
- View total, monthly, and weekly expenses
- Check budget status and remaining amount
- See category-wise spending breakdown
- Get smart spending insights
- View recent expenses

### 2. Add Expenses
- Click "Add Expense" in navigation
- Fill in title, amount, category, date
- Add optional tags and descriptions
- Save to record the expense

### 3. Manage Expenses
- View all expenses in the expense list
- Search by title, description, or tags
- Filter by category or month
- Edit or delete existing expenses
- Export data to CSV

### 4. Budget Management
- Set monthly budget limits
- Track budget performance
- Receive alerts when approaching limits
- View remaining budget amount

### 5. Analytics
- View monthly summaries
- Analyze spending patterns
- Track budget hit rate
- Export data for further analysis

## 🎨 Features in Detail

### Categories
- Food
- Travel
- Shopping
- Education
- Health
- Bills
- Entertainment
- Others

### Tags
- Use custom tags like #college, #food, #travel
- Filter expenses by tags
- Better expense organization

### Budget Alerts
- **Green**: Within budget (safe spending)
- **Yellow**: Warning zone (80%+ of budget used)
- **Red**: Budget exceeded (overspending alert)

### Smart Insights
- Budget status notifications
- Highest spending category alerts
- Weekly spending warnings
- Personalized recommendations

## 🔧 Admin Access

Access the Django admin panel at:
```
http://127.0.0.1:8000/admin/
```

Create a superuser to access admin features:
```bash
python manage.py createsuperuser
```

## 📱 Responsive Design

The application is fully responsive and works on:
- Desktop computers
- Tablets
- Mobile phones

## 🌓 Dark Mode

Toggle between light and dark themes using the theme switcher in the top-right corner. Your preference is saved locally.

## 📊 Charts and Visualizations

- **Pie Chart**: Category-wise expense distribution
- **Progress Bars**: Budget utilization
- **Statistics Cards**: Key metrics at a glance

## 🔒 Data Privacy

- All data is stored locally in SQLite database
- No external API calls for data storage
- Complete control over your financial data

## 🚀 Deployment

For production deployment:

1. Set `DEBUG = False` in settings.py
2. Configure `ALLOWED_HOSTS`
3. Set up proper database (PostgreSQL recommended)
4. Configure static files serving
5. Set up web server (Nginx + Gunicorn)

## 🤝 Contributing

This project is designed as a learning example for Django development. Feel free to:
- Study the code structure
- Modify features
- Add new functionality
- Improve the UI/UX

## 📚 Learning Objectives

This project demonstrates:
- Django models, views, and templates
- Form handling and validation
- Database relationships and queries
- User authentication basics
- Static file management
- Responsive web design
- JavaScript integration
- Chart.js implementation
- Modern CSS techniques

## 🎓 Perfect For

- College projects and presentations
- Django learning and practice
- Full-stack development examples
- Portfolio projects
- Personal finance management

## 👥 Team Collaboration

This project was built by a team of 4 AI agents:

1. **Agent 1**: Project Planning & System Design
2. **Agent 2**: Django Backend Development
3. **Agent 3**: Frontend Development & UI/UX
4. **Agent 4**: Integration, Testing & Project Organization

## 📞 Support

For issues or questions:
1. Check the Django documentation
2. Review the code comments
3. Test with different data inputs
4. Verify browser compatibility

---

**Happy Expense Tracking! 💰📊**

## 🤝 Contributing

This project is designed as a learning example for Django development. Feel free to:
- Study the code structure
- Modify features
- Add new functionality
- Improve the UI/UX

## 📚 Learning Objectives

This project demonstrates:
- Django models, views, and templates
- Form handling and validation
- Database relationships and queries
- User authentication basics
- Static file management
- Responsive web design
- JavaScript integration
- Chart.js implementation
- Modern CSS techniques

## 🎓 Perfect For

- College projects and presentations
- Django learning and practice
- Full-stack development examples
- Portfolio projects
- Personal finance management

## 👥 Team Collaboration

This project was built by a team of 4 AI agents:

1. **Agent 1**: Project Planning & System Design
2. **Agent 2**: Django Backend Development
3. **Agent 3**: Frontend Development & UI/UX
4. **Agent 4**: Integration, Testing & Project Organization

## 📞 Support

For issues or questions:
1. Check the Django documentation
2. Review the code comments
3. Test with different data inputs
4. Verify browser compatibility

---

**Happy Expense Tracking! 💰📊**
