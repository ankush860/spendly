---
# Spec: Login and Logout

## Overview
Implement user authentication (login) and session management (logout) so users can securely access their expense tracking features. This step completes the authentication flow that was partially implemented during registration, enabling authenticated users to track their expenses in their profile dashboard.

## Depends on
- Step 01 — Database setup (`users` table, `get_db()`)
- Step 02 — Registration (users can already create accounts)

## Routes
- `GET /login` — render login form — public
- `POST /login` — process login, establish session — public
- `GET /logout` — clear session, redirect to landing — public
- `GET /profile` — render user's expenses dashboard — logged-in (already implemented)

## Database changes
No database changes required. The `users` table already exists with proper schema. Session management uses Flask's built-in session.

## Templates
- **Create:** None
- **Modify:** `templates/login.html`
  - Change form `action` to `url_for('login')` with `method="post"`
  - Already has error display block (`{% if error %}`)
  - Already has input `name` attributes

## Files to change
- `app.py` — the `/login` route already handles POST but needs verification; `/logout` is already implemented
- `templates/login.html` — update form action from hardcoded path to `url_for()`

## Files to create
None.

## New dependencies
No new dependencies. Uses existing:
- `werkzeug.security.check_password_hash` (already installed)
- Flask's built-in `session`, `flash`, `redirect`, `url_for`

## Rules for implementation
- No SQLAlchemy or ORMs
- Parameterised queries only — never use f-strings in SQL
- Verify password with `werkzeug.security.check_password_hash` — never compare plaintext
- Password verification: `check_password_hash(user['password'], password)`
- On successful login, set session:
  - `session['user_id'] = user['id']`
  - `session['name'] = user['name']`
- On failure, re-render form with error — do not redirect
- Use `abort(405)` if an unsupported HTTP method reaches `/login`
- All templates extend `base.html`
- Use `url_for()` for every internal link — never hardcode URLs
- Use CSS variables — never hardcode hex values

## Definition of done
- [ ] GET `/login` renders the login form without errors
- [ ] Submitting valid credentials establishes session and redirects to `/profile`
- [ ] Submitting invalid credentials re-renders form with "Invalid email or password" error
- [ ] Submitting empty email shows "Email and password are required" error
- [ ] Submitting empty password shows "Email and password are required" error
- [ ] User's name appears in the navigation bar after successful login
- [ ] GET `/logout` clears session and redirects to `/` (landing page)
- [ ] After logout, accessing `/profile` redirects to `/login`
- [ ] Passwords are never stored in session (only user ID and name)

---

## Current State Analysis

### Already Implemented
Looking at `app.py`, the login and logout routes are **already implemented**:

**Login route (lines 57-83):**
- Handles both GET and POST
- Validates empty fields
- Verifies password with `check_password_hash`
- Sets session on success: `user_id` and `name`
- Shows "Invalid email or password" on failure

**Logout route (lines 100-103):**
- Clears session
- Redirects to landing page

### Only Change Needed
The `login.html` template has a hardcoded form action:
```html
<form method="POST" action="/login">
```

Should be changed to:
```html
<form method="POST" action="{{ url_for('login') }}">
```

**Note:** The `/profile` route (lines 106-120) is also already implemented - it checks session and displays user's expenses. This is not a placeholder.

---
---