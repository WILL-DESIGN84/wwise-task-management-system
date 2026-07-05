# System Diagrams
**Module:** WM-02 — Modelling Processes

---

## 1. Use Case Diagram (Text Representation)

```
+--------------------------------------------------+
|         Task & Attendance Management System       |
|                                                  |
|  [Employee]                  [Admin]             |
|     |                           |                |
|     |-- Register/Login          |-- Register/Login
|     |-- Add Task                |-- View All Tasks
|     |-- Complete Task           |-- View Attendance
|     |-- Mark Attendance         |-- View Dashboard
|     |-- View Own Tasks          |-- Manage Users  |
|                                                  |
+--------------------------------------------------+
```

---

## 2. Entity Relationship Diagram (ERD)

```
+------------+        +------------+        +--------------+
|   users    |        |   tasks    |        |  attendance  |
+------------+        +------------+        +--------------+
| id (PK)    |1     * | id (PK)    |        | id (PK)      |
| username   |--------| user_id(FK)|        | user_id (FK) |
| password   |        | title      |        | date         |
| role       |        | description|        | checked_in   |
| created_at |        | due_date   |        | timestamp    |
+------------+        | completed  |        +--------------+
                      | created_at |               |
                      +------------+        1      *
                                         users <----+
```

**Relationships:**
- One **User** can have many **Tasks** (1:M)
- One **User** can have many **Attendance** records (1:M)

---

## 3. Process Flowchart — Login Flow

```
START
  |
  v
[User enters username & password]
  |
  v
[System checks if username exists]
  |
  +-- NO --> [Show error: "User not found"]
  |
  YES
  |
  v
[System checks password hash]
  |
  +-- NO --> [Show error: "Incorrect password"]
  |
  YES
  |
  v
[Create session]
  |
  v
[Redirect to Dashboard]
  |
 END
```

---

## 4. Wireframes (Text-Based)

### 4.1 Login Page
```
+----------------------------------+
|         WWise Task Manager       |
|                                  |
|  Username: [________________]    |
|  Password: [________________]    |
|                                  |
|         [  Login  ]              |
|     Don't have an account?       |
|         [ Register ]             |
+----------------------------------+
```

### 4.2 Dashboard (Employee View)
```
+----------------------------------+
| Hello, [Name]        [Logout]    |
+----------------------------------+
| My Tasks (3 pending)             |
| [+ Add Task]                     |
|  - Fix login bug      [Done]     |
|  - Write report       [Done]     |
|  - Test database      [ ]        |
+----------------------------------+
| Attendance                       |
| [Mark Present Today]             |
| Status: ✅ Checked in 08:30      |
+----------------------------------+
```

### 4.3 Admin Dashboard
```
+----------------------------------+
| Admin Panel              [Logout]|
+----------------------------------+
| Total Users: 5                   |
| Tasks Today: 12  Completed: 8    |
| Present Today: 4 / 5             |
+----------------------------------+
| [View All Tasks] [View Attendance]
+----------------------------------+
```
