# Functional Requirements Document
**Module:** WM-02 — Modelling Processes  
**System:** Task & Attendance Management System  
**Learner:** [Your Name]  
**Date:** [Date]

---

## 1. System Overview
A web-based system to manage employee tasks and track attendance. Designed for small teams.

---

## 2. Users / Actors
| Actor | Description |
|-------|-------------|
| Admin | Manages users, views all data, generates reports |
| Employee | Logs attendance, manages own tasks |

---

## 3. Functional Requirements

### 3.1 Authentication
- FR-01: Users shall be able to register with username and password
- FR-02: Users shall be able to log in and log out securely
- FR-03: Admin users shall have elevated privileges

### 3.2 Task Management
- FR-04: Users shall be able to create a new task with title, description, and due date
- FR-05: Users shall be able to mark tasks as complete
- FR-06: Admin shall be able to view all tasks for all users
- FR-07: Users shall be able to edit and delete their own tasks

### 3.3 Attendance
- FR-08: Users shall be able to mark themselves as present for a given date
- FR-09: The system shall record the timestamp of check-in
- FR-10: Admin shall be able to view attendance records for all users

### 3.4 Reports / Dashboard
- FR-11: Admin shall see a dashboard with total tasks, completed tasks, and attendance summary
- FR-12: Users shall see their own task completion rate

---

## 4. Non-Functional Requirements
- NFR-01: The system shall respond to requests within 2 seconds
- NFR-02: Passwords shall be stored as hashed values (not plain text)
- NFR-03: The system shall work on Chrome, Firefox, and Edge

---

## 5. User Stories

| ID | As a... | I want to... | So that... |
|----|---------|--------------|------------|
| US-01 | Employee | log in securely | my data is protected |
| US-02 | Employee | add a task | I can track my work |
| US-03 | Employee | mark attendance | my presence is recorded |
| US-04 | Admin | view all tasks | I can monitor team progress |
| US-05 | Admin | view attendance | I can track who was present |
