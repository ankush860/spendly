



# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**Spendly** is a web-based expense tracker built with Flask that helps users track their finances. It's structured as a step-by-step learning project where students implement features incrementally.

## Architecture

### Backend (app.py)
- Flask application running on port 5001 with debug mode enabled
- Routes organized with placeholder routes for unimplemented features
- Templates rendered via `render_template()`

### Database (database/db.py)
- SQLite database (expense_tracker.db - gitignored)
- Requires implementation of:
  - `get_db()` - returns SQLite connection with row_factory and foreign_keys enabled
  - `init_db()` - creates tables
  - `seed_db()` - inserts sample data

### Frontend Structure
- **Templates** (`templates/`): HTML templates extending `base.html`
  - `landing.html` - Marketing landing page with demo video modal
  - `register.html` - User registration form
  - `login.html` - User authentication form
  - `terms.html`, `privacy.html` - Legal pages
- **Static CSS** (`static/css/style.css`) - All styling
- **Static JS** (`static/js/main.js`) - Interactive features (video modal)

## Development Commands

```bash
# Activate virtual environment
.\venv\Scripts\activate  # PowerShell
# or
.\venv\Scripts\activate.bat  # Command Prompt

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py

# Open in browser
http://localhost:5001

# Run tests
pytest

# Run specific test file
pytest tests/test_file.py
```

## Route Status

| Route | Status | Template |
|-------|--------|----------|
| `/` | ✅ Implemented | landing.html |
| `/register` | ✅ Implemented | register.html |
| `/login` | ✅ Implemented | login.html |
| `/terms` | ✅ Implemented | terms.html |
| `/privacy` | ✅ Implemented | privacy.html |
| `/logout` | 🚧 Placeholder | - |
| `/profile` | 🚧 Placeholder | - |
| `/expenses/add` | 🚧 Placeholder | - |
| `/expenses/<id>/edit` | 🚧 Placeholder | - |
| `/expenses/<id>/delete` | 🚧 Placeholder | - |

## Implementation Steps

1. **Database Setup** - Implement `get_db()`, `init_db()`, `seed_db()` in `database/db.py`
2. **Database initialization** - Run `python -c "from database.db import init_db, seed_db; init_db(); seed_db()"`
3. **User Registration** - Add POST handler for `/register`
4. **User Authentication** - Add POST handler for `/login`
5. **Logout** - Implement `/logout` route
6. **Profile** - Implement `/profile` route with authentication
7. **Add Expense** - Implement expense creation
8. **Edit Expense** - Implement expense editing
9. **Delete Expense** - Implement expense deletion