# Capstone Final Report
**Module:** WM-04 — Capstone Project  
**System:** Task & Attendance Management System  
**Learner:** [Your Name]  
**Date:** [Date]  
**Provider:** WWise — World Wide Industrial & Systems Engineers

---

## 1. Executive Summary
This report documents the complete development of the Task & Attendance Management System, built as part of the WWise NQF Level 4 workplace modules (WM-01 to WM-04). The system allows employees to manage tasks and mark attendance, and provides administrators with a full oversight dashboard.

---

## 2. Planning (WM-01)
- Attended workplace induction
- Observed company tools: VS Code, GitHub, Python, Flask
- Documented workflows and company processes
- Maintained a daily logbook

---

## 3. Modelling & Design (WM-02)
- Created Use Case Diagram identifying Admin and Employee actors
- Designed ERD with three tables: users, tasks, attendance
- Produced wireframes for Login, Dashboard, and Admin Panel
- Wrote Functional Requirements Document (11 requirements)
- Created User Stories (5 stories)

---

## 4. Development (WM-03)
### Technology Stack
| Layer | Technology |
|-------|-----------|
| Backend | Python / Flask |
| Database | SQLite3 |
| Frontend | HTML, CSS (Jinja2 templates) |
| Version Control | Git / GitHub |

### Features Implemented
- ✅ User Registration & Login (hashed passwords)
- ✅ Add, Complete, Delete Tasks
- ✅ Daily Attendance Marking
- ✅ Admin Dashboard with full oversight
- ✅ Role-based access control (admin vs user)
- ✅ Flash messaging for user feedback

---

## 5. Testing
Testing was conducted using a manual test plan with 11 test cases. All tests passed after bug fixes.

| Category | Tests | Passed |
|----------|-------|--------|
| Authentication | 3 | 3 |
| Task Management | 3 | 3 |
| Attendance | 2 | 2 |
| Admin | 2 | 2 |
| Session/Logout | 1 | 1 |

---

## 6. User Testing Feedback
| Tester | Feedback | Change Made |
|--------|----------|-------------|
| [Name] | | |
| [Name] | | |

---

## 7. Challenges & Solutions
| Challenge | Solution |
|-----------|----------|
| [e.g. Session not persisting] | [Fix applied] |

---

## 8. Maintenance Recommendations
- Upgrade password hashing to `bcrypt` for production
- Add email notifications for due tasks
- Implement password reset functionality
- Add export to CSV for attendance reports
- Deploy to a cloud platform (e.g. Render, PythonAnywhere)

---

## 9. Conclusion
This project successfully demonstrated planning, modelling, coding, testing, and communication skills required at NQF Level 4. The system is functional, well-documented, and version-controlled on GitHub.
