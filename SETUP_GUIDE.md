# Hospital Management System - Setup & Run Guide

## Quick Start

The role-based hospital management system has been successfully implemented with complete authentication and role-based dashboards.

### To Run the Server:

**Option 1: Using the startup script**
```bash
bash /home/emobilis/Desktop/hosp/runserver.sh
```

**Option 2: Manual startup (copy-paste into a fresh terminal)**
```bash
cd /home/emobilis/Desktop/hosp/hospital-project/groupproject
/home/emobilis/Desktop/hosp/hospital-project/env/bin/python3.12 manage.py migrate
/home/emobilis/Desktop/hosp/hospital-project/env/bin/python3.12 manage.py runserver
```

### Then Visit:
`http://localhost:8000/`

---

## System Overview

### 6 User Roles Implemented:

1. **Receptionist** (👤 Reception)
   - Manage patients & doctors
   - Book & track appointments
   
2. **Doctor** (👨‍⚕️)
   - View assigned appointments
   - Write prescriptions & diagnoses
   - View lab test results

3. **Lab Technician** (🧪)
   - Manage lab tests
   - Upload test results
   - Track test completion

4. **Pharmacist** (💊)
   - Manage pharmacy inventory
   - Issue medications
   - Track expiring items & low stock

5. **Accountant** (📊)
   - Manage bills & payments
   - Track revenue & pending payments
   - Financial reporting

6. **Admin** (🛡️)
   - Full access to all modules

---

## Key Files Added/Modified

### Models
- `/myapp/models.py` - Added `UserProfile` model with role field

### Forms
- `/myapp/form.py` - Added registration, login & profile forms

### Views
- `/myapp/auth_views.py` - All authentication & dashboard views

### URLs
- `/myapp/urls.py` - Authentication routes

### Templates
- `/templates/auth/` - Login, Register, Profile, Change Password
- `/templates/dashboards/` - Role-specific dashboards

---

## Testing the System

1. Open `http://localhost:8000/`
2. Click **"Register"** → Create test accounts:
   - receptionist@hospital.local
   - doctor@hospital.local
   - admin@hospital.local
   - etc.
3. Each role will see a customized dashboard
4. Use **"Login"** to switch between roles

---

## Features

✅ Multi-role user registration & login
✅ Email-based authentication
✅ Role-based access control
✅ Custom dashboards for each role
✅ Profile management & password change
✅ Responsive Bootstrap UI
✅ Permission-based navigation
✅ Secure session management

---

## Docker Setup (Optional)

If you want to run in Docker:
```bash
docker build -t hospital-mgmt .
docker run -p 8000:8000 hospital-mgmt
```

---

**Created:** March 27, 2026
**Project:** Afya Hospital Management System
