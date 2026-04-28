# VS Code Setup for Smart Expense Tracker

## 🚀 Quick Setup in VS Code

### 1. Open Project in VS Code
- Open VS Code
- File → Open Folder
- Select `smart_expense_tracker` folder

### 2. Install Required Extensions
Install these VS Code extensions:
- **Python** (by Microsoft)
- **Django** (Baptima)
- **Pylance** (Microsoft)
- **Python Docstring Generator** (Nils De Moor)

### 3. Configure Python Interpreter
1. Press `Ctrl+Shift+P` (or `Cmd+Shift+P` on Mac)
2. Type "Python: Select Interpreter"
3. Choose the Python interpreter you want to use
4. Recommended: Python 3.8+ with Django installed

### 4. Install Django (if not installed)
Open terminal in VS Code (`Ctrl+``) or `Ctrl+Shift+``) and run:
```bash
pip install django
```

### 5. Run the Application

#### Method 1: Using Run Button (F5)
1. Go to Run and Debug panel (Ctrl+Shift+D)
2. Select "Django" configuration
3. Click the green Run button (F5)

#### Method 2: Using Tasks
1. Press `Ctrl+Shift+P`
2. Type "Tasks: Run Task"
3. Choose "Run Django Server"

#### Method 3: Using Terminal
1. Open terminal in VS Code (`Ctrl+``)
2. Run:
```bash
python manage.py runserver
```

### 6. Access the Application
Open your browser and navigate to:
```
http://127.0.0.1:8000/
```

## 🛠️ Available VS Code Tasks

Right-click in VS Code and select "Run Task" to see these options:

- **Run Django Server** - Starts the development server
- **Run Migrations** - Applies database migrations
- **Create Superuser** - Creates admin user
- **Add Sample Data** - Populates with sample expenses

## 🎯 Debugging in VS Code

### Using the Debugger
1. Set breakpoints in your code (click on line numbers)
2. Press F5 to start debugging
3. Use the Debug Console to inspect variables

### Common Debugging Scenarios
- **Template Errors**: Check templates folder
- **Database Issues**: Check models.py and migrations
- **URL Problems**: Check urls.py files
- **Form Issues**: Check forms.py file

## 📁 Project Structure in VS Code Explorer

```
smart_expense_tracker/
├── .vscode/                    # VS Code configuration
│   ├── launch.json              # Debug configurations
│   └── tasks.json               # Task configurations
├── manage.py                   # Django management script
├── smart_expense_tracker/       # Project settings
├── tracker/                     # Main app
│   ├── models.py               # Database models
│   ├── views.py                # Application logic
│   ├── urls.py                 # URL routing
│   ├── forms.py                 # Django forms
│   └── admin.py                # Admin interface
├── templates/                  # HTML templates
├── static/                     # CSS and JS files
└── db.sqlite3                  # SQLite database
```

## 🔧 Customizing VS Code

### Recommended Settings
Create `.vscode/settings.json` for workspace settings:
```json
{
    "python.defaultInterpreterPath": "python3",
    "python.linting.enabled": true,
    "python.linting.pylintEnabled": true,
    "python.formatting.provider": "black"
}
```

### Recommended Extensions
```json
{
    "recommendations": [
        "ms-python.python",
        "batisteo.vscord",
        "ms-python.django-template",
        "kevinrose.cake-intellisense",
        "ms-vscode.vscode-typescript-next"
    ]
}
```

## 🐛 Troubleshooting in VS Code

### Common Issues
1. **Python Interpreter Not Found**: Select correct interpreter in VS Code
2. **Django Not Installed**: Run `pip install django` in terminal
3. **Port Already in Use**: Stop any other server using port 8000
4. **Template Errors**: Check for syntax errors in HTML templates
5. **Migration Errors**: Run `python manage.py makemigrations` first

### Debug Console
- View output from Django server
- See error messages and stack traces
- Monitor database queries

## 🎨 Tips for VS Code Development

1. **Use Auto-completion**: VS Code provides Django template and Python auto-completion
2. **Code Navigation**: Use `Ctrl+Click` to jump to definitions
3. **Git Integration**: Built-in Git support for version control
4. **Live Server**: Automatic browser refresh on file changes
5. **Integrated Terminal**: Run commands without leaving VS Code

## 🚀 Ready to Code!

Your Smart Expense Tracker is now fully configured for VS Code development. Happy coding! 🎉
