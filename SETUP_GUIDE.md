# 🚀 Quick Setup for VS Code Users

## What You'll Do (5 minutes)

1. ✅ Create a project folder
2. ✅ Download 4 files from this chat
3. ✅ Copy your Excel file
4. ✅ Install Python packages
5. ✅ Run the dashboard

---

## Step-by-Step

### 1️⃣ Create Your Project Folder

Open VS Code, then open a terminal (`Terminal → New Terminal`) and run:

```bash
# Navigate to where you want your project (e.g., Documents)
cd Documents

# Create project folder
mkdir housing-dashboard
cd housing-dashboard

# Create data subfolder
mkdir data
```

Your folder structure will be:
```
Documents/
  housing-dashboard/        ← Your project folder
    data/                   ← Put Excel file here
```

---

### 2️⃣ Download These Files

From this conversation, download and save to `housing-dashboard/`:

1. **housing_dashboard.py** - The main app
2. **requirements.txt** - Python packages needed
3. **README.md** - Full documentation
4. **QUICK_START.md** - How to use the dashboard

---

### 3️⃣ Copy Your Excel File

Move or copy:
```
rogs-2026-partg-section18-housing-data-tables__1_.xlsx
```

**To:**
```
housing-dashboard/data/rogs-2026-partg-section18-housing-data-tables__1_.xlsx
```

**Tip:** You can drag and drop the file into the `data` folder in VS Code's Explorer panel.

---

### 4️⃣ Install Python Packages

In VS Code terminal:

**Windows:**
```bash
# Create virtual environment
python -m venv .venv

# Activate it (you'll see (.venv) appear in your prompt)
.venv\Scripts\activate

# Install packages
pip install -r requirements.txt
```

**Mac/Linux:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate it
source .venv/bin/activate

# Install packages
pip install -r requirements.txt
```

This will take 1-2 minutes to install all dependencies.

---

### 5️⃣ Run the Dashboard

In the same terminal (with `.venv` activated):

```bash
streamlit run housing_dashboard.py
```

Your browser will automatically open to `http://localhost:8501` 🎉

---

## Your Final Folder Structure

```
housing-dashboard/
│
├── housing_dashboard.py          ← Main app code
├── requirements.txt               ← Package list
├── README.md                      ← Documentation
├── QUICK_START.md                ← Usage guide
│
├── data/                         
│   └── rogs-2026-partg-section18-housing-data-tables__1_.xlsx  ← Excel file
│
└── .venv/                        ← Python packages (auto-created)
    ├── Scripts/                  ← (Windows)
    ├── bin/                      ← (Mac/Linux)
    └── ...
```

---

## ⚠️ Common Issues

### "No module named 'streamlit'"
**Solution:** Activate your virtual environment first
```bash
# Windows
.venv\Scripts\activate

# Mac/Linux
source .venv/bin/activate
```

### "File not found" error
**Solution:** Check that your Excel file is in the `data/` folder
```bash
# In VS Code terminal, check if file exists:
ls data/
# You should see: rogs-2026-partg-section18-housing-data-tables__1_.xlsx
```

### Can't see virtual environment in VS Code
**Solution:** Select the Python interpreter
1. Press `Ctrl+Shift+P` (or `Cmd+Shift+P` on Mac)
2. Type "Python: Select Interpreter"
3. Choose the one with `.venv`

---

## Next Steps

Once running:

1. **Explore the tabs** - Start with "📊 Overview"
2. **Read QUICK_START.md** - Learn what each tab does
3. **Try Custom Analysis** - Create your own charts

To stop the dashboard: Press `Ctrl+C` in the terminal

To run again: 
```bash
# Activate environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Mac/Linux

# Run
streamlit run housing_dashboard.py
```

---

## Optional: VS Code Extensions

Install these for better Python development:
- **Python** (by Microsoft) - Core Python support
- **Pylance** (by Microsoft) - Better code completion

Search in VS Code: `View → Extensions` → Search for extension name

---

**That's it!** You're ready to explore Australian housing data 🏘️

Need help? Check:
- README.md - Full documentation
- QUICK_START.md - Detailed usage guide
- VS_CODE_SETUP.md - Extended troubleshooting
