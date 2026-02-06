# VS Code Setup Guide

## 1. Project Structure

Your folder should look like this:

```
housing-dashboard/
│
├── housing_dashboard.py          # Main dashboard code
├── requirements.txt               # Python dependencies
├── README.md                      # Documentation
├── QUICK_START.md                # Quick start guide
│
├── data/                         # Create this folder
│   └── rogs-2026-partg-section18-housing-data-tables__1_.xlsx
│
└── .venv/                        # Virtual environment (created later)
```

## 2. Step-by-Step Setup

### A. Download the Files

1. **Download from this conversation:**
   - housing_dashboard.py
   - requirements.txt
   - README.md
   - QUICK_START.md

2. **Save them all to your `housing-dashboard` folder**

### B. Create the Data Folder

In VS Code terminal:
```bash
mkdir data
```

Then move your Excel file into the `data/` folder:
- Original location: `/mnt/user-data/uploads/rogs-2026-partg-section18-housing-data-tables__1_.xlsx`
- New location: `./data/rogs-2026-partg-section18-housing-data-tables__1_.xlsx`

### C. Update the File Path

Open `housing_dashboard.py` in VS Code and change line 43:

**OLD:**
```python
FILE_PATH = '/mnt/user-data/uploads/rogs-2026-partg-section18-housing-data-tables__1_.xlsx'
```

**NEW:**
```python
FILE_PATH = './data/rogs-2026-partg-section18-housing-data-tables__1_.xlsx'
```

Or use an absolute path:
```python
import os
FILE_PATH = os.path.join(os.path.dirname(__file__), 'data', 'rogs-2026-partg-section18-housing-data-tables__1_.xlsx')
```

## 3. Set Up Python Virtual Environment

In VS Code terminal:

### Windows:
```bash
# Create virtual environment
python -m venv .venv

# Activate it
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Mac/Linux:
```bash
# Create virtual environment
python3 -m venv .venv

# Activate it
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## 4. VS Code Settings

### A. Select Python Interpreter
1. Press `Ctrl+Shift+P` (or `Cmd+Shift+P` on Mac)
2. Type "Python: Select Interpreter"
3. Choose the one in `.venv` folder

### B. Install Recommended Extensions
- Python (by Microsoft)
- Pylance (by Microsoft)

## 5. Run the Dashboard

In VS Code terminal (with virtual environment activated):
```bash
streamlit run housing_dashboard.py
```

The dashboard will open automatically in your browser at `http://localhost:8501`

## 6. Troubleshooting

### "Module not found" error
Make sure your virtual environment is activated:
- You should see `(.venv)` at the start of your terminal prompt
- If not, activate it again (see Step 3)

### "File not found" error
Check the file path in `housing_dashboard.py`:
```python
# Print the path to debug
import os
print(f"Looking for file at: {FILE_PATH}")
print(f"File exists: {os.path.exists(FILE_PATH)}")
```

### Streamlit won't start
Reinstall:
```bash
pip uninstall streamlit
pip install streamlit
```

## 7. Quick Commands

```bash
# Activate virtual environment (do this every time you open VS Code)
# Windows:
.venv\Scripts\activate
# Mac/Linux:
source .venv/bin/activate

# Run the dashboard
streamlit run housing_dashboard.py

# Stop the dashboard
Ctrl+C (in the terminal)

# Update dependencies
pip install -r requirements.txt --upgrade

# Deactivate virtual environment (when done)
deactivate
```

## 8. Optional: Add to .gitignore

If using Git, create a `.gitignore` file:

```
.venv/
__pycache__/
*.pyc
.streamlit/
data/*.xlsx
.DS_Store
```

This prevents uploading large files and environment-specific files to Git.

## 9. Development Tips

### Live Reload
Streamlit automatically reloads when you save changes to `housing_dashboard.py`

### Debug Mode
Add this at the top of your script:
```python
import streamlit as st
st.set_option('client.showErrorDetails', True)
```

### Cache Clear
If data seems stale, clear Streamlit's cache:
- In the browser: Click menu (☰) → "Clear cache"
- Or restart the server (Ctrl+C, then re-run)

---

You're all set! 🎉
