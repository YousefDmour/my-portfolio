# Yousef AL-Dmour | Portfolio

A responsive personal portfolio built with Flask. It introduces Yousef's work in data science and AI and features selected computer vision projects.

## Features

- Responsive portfolio page with project and contact sections
- Project details and links to their GitHub repositories
- Flask-rendered HTML with custom CSS
- Render deployment configuration included

## Tech stack

- Python
- Flask
- HTML and CSS
- Gunicorn for production serving

## Run locally

Python 3 and `pip` are required.

1. Clone the repository and open its directory:

   ```powershell
   git clone https://github.com/YousefDmour/my-portfolio.git
   cd my-portfolio
   ```

2. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Install dependencies and start the Flask app:

   ```powershell
   pip install -r requirements.txt
   python app.py
   ```

4. Open [http://127.0.0.1:5000](http://127.0.0.1:5000).

## Deployment

The included `render.yaml` configures a Render web service. Connect this repository to Render and deploy the `main` branch; Render installs dependencies from `requirements.txt` and serves the app with Gunicorn.

## Project structure

```text
app.py              Flask application and project content
requirements.txt    Python dependencies
render.yaml         Render web service configuration
templates/
  index.html         Portfolio page template
static/
  style.css          Responsive page styles
```

## Featured projects

- [Football Ball Detection and Tracking Using Deep Learning](https://github.com/YousefDmour/Football-Ball-Detection-and-Tracking-Using-Deep-Learning)
- [ExamWatch - AI Exam Monitoring System](https://github.com/YousefDmour/ai-exam-monitoring-system)
