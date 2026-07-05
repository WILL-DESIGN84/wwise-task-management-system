# Test Plan — Task & Attendance Management System
**Module:** WM-03 — Programming  
**Learner:** [Your Name]

---

## Test Cases

| Test ID | Feature | Steps | Expected Result | Pass/Fail |
|---------|---------|-------|-----------------|-----------|
| T-01 | Register | Go to /register, enter new username & password, submit | Account created, redirected to login | |
| T-02 | Login (valid) | Enter correct username & password | Redirected to dashboard | |
| T-03 | Login (invalid) | Enter wrong password | Error message shown | |
| T-04 | Add Task | Click Add Task, fill form, submit | Task appears in dashboard | |
| T-05 | Complete Task | Click Complete on a task | Task marked as Done (strikethrough) | |
| T-06 | Delete Task | Click Delete, confirm | Task removed from list | |
| T-07 | Mark Attendance | Click Mark Present | Attendance recorded, button disappears | |
| T-08 | Duplicate Attendance | Click Mark Present twice same day | "Already marked" message shown | |
| T-09 | Admin Panel | Login as admin, go to /admin | All users, tasks, and attendance visible | |
| T-10 | Non-admin /admin access | Login as user1, visit /admin | Redirected with error message | |
| T-11 | Logout | Click Logout | Session cleared, redirected to login | |

---

## Bug Fixing Log

| Bug ID | Description | Steps to Reproduce | Fix Applied | Fixed By |
|--------|-------------|-------------------|-------------|----------|
| B-01 | | | | |
| B-02 | | | | |
