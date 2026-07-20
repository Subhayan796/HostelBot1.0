# 📖 HostelBot Development Notes

## Lesson 1 - Setting up Flask + Gemini API

### 1. Create a virtual environment

```bash
python -m venv venv
```

**Purpose**

Creates an isolated Python environment for this project.
This keeps project packages separate from other Python projects.

---

### 2. Activate the virtual environment

Windows PowerShell

```bash
.\venv\Scripts\Activate
```

If successful, the terminal changes to

```text
(venv) PS C:\...
```

**Meaning**

Python will now use packages installed inside this project only.

---

### 3. Install Flask

```bash
pip install flask
```

**Purpose**

Flask is the backend web framework.

It allows Python to create a web server and send webpages to the browser.

---

### 4. Install Google's Gemini SDK

```bash
pip install google-genai
```

**Purpose**

Allows Python to communicate with Google's Gemini API.

---

### 5. Install python-dotenv

```bash
pip install python-dotenv
```

**Purpose**

Reads variables from the `.env` file.

---

### 6. Create a `.env` file

Contents

```text
GEMINI_API_KEY=YOUR_API_KEY
```

**Purpose**

Stores the API key securely.

Never hardcode API keys inside Python files.

---

### 7. Run the Flask application

```bash
python app.py
```

**Purpose**

Starts the Flask web server.

If successful, the terminal shows

```text
Running on http://127.0.0.1:5000
```

Open that address in Chrome.

---

### 8. Stop the Flask server

Press

```text
Ctrl + C
```

---

### 9. If Python shell accidentally opens

You'll see

```text
>>>
```

Exit using

```python
exit()
```

or

```python
quit()
```

---

## Problem I encountered

Model

```text
gemini-2.5-flash
```

gave

```text
404 NOT_FOUND
```

because it is no longer available to new users.

Changing it to

```text
gemini-3.5-flash
```

fixed the issue.

---

## Things I learned

- What Flask is.
- What a virtual environment is.
- Why we use `.env` files.
- Why API keys should never be hardcoded.
- How to connect Flask with Gemini.
- How to run a Flask server.
- How to stop a Flask server.
- How to troubleshoot a model error.