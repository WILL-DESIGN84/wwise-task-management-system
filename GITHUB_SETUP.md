# GitHub Setup Guide
> Step-by-step: upload this project from VS Code to GitHub

---

## Step 1 — Install Git (if not installed)
Download from: https://git-scm.com/download/win  
During install, select **"Use Git from VS Code terminal"**

---

## Step 2 — Create a GitHub Account
Go to https://github.com and sign up (free).

---

## Step 3 — Create a New Repository on GitHub
1. Click the **+** button → **New repository**
2. Name it: `wwise-workplace-modules`
3. Set to **Public**
4. Do **NOT** tick "Add README" (we already have one)
5. Click **Create repository**
6. **Copy the URL** — it looks like:  
   `https://github.com/YOUR-USERNAME/wwise-workplace-modules.git`

---

## Step 4 — Open Project in VS Code
1. Open VS Code
2. Go to **File → Open Folder**
3. Select the `wwise-workplace-modules` folder

---

## Step 5 — Open the VS Code Terminal
Press **Ctrl + `` ` ``** (backtick) to open the terminal

---

## Step 6 — Run These Commands (one at a time)

```bash
# Tell Git who you are (only needed once)
git config --global user.name "Your Name"
git config --global user.email "your@email.com"

# Initialise Git in the project folder
git init

# Stage all files
git add .

# Make your first commit
git commit -m "Initial commit - WWise Workplace Modules WM-01 to WM-04"

# Link to your GitHub repo (paste YOUR URL here)
git remote add origin https://github.com/YOUR-USERNAME/wwise-workplace-modules.git

# Push to GitHub
git branch -M main
git push -u origin main
```

---

## Step 7 — Verify on GitHub
Go to your GitHub repo URL — all your files should now be there! ✅

---

## Future Updates (after making changes)
```bash
git add .
git commit -m "Describe what you changed"
git push
```

---

## Running the App Locally
```bash
cd WM-03-Programming
pip install flask
cd app
python app.py
```
Then open: http://127.0.0.1:5000
