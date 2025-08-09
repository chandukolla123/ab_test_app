# A/B Testing Flask Web App

## Project Overview

This project is a simple Flask web application demonstrating a basic A/B testing framework for a startup experimenting with user interface designs to enhance user engagement.

Users are randomly assigned to one of two versions (A or B) of a logged-in home page. Session management ensures users consistently see the same version during their session. Button clicks on each version are tracked, recording the user, assigned version, IP address, and timestamp.

---

## Features

- **Static Intro Page:** A welcome page linking to the home page.
- **A/B Home Pages:** Two versions of the home page (A and B) with distinct content and interactive buttons.
- **A/B Testing Logic:** Users are randomly distributed to version A or B with session stickiness.
- **Interaction Tracking:** Button clicks send data (username, version, IP, timestamp) to the server and log it to `click_log.csv`.
- **Session Management:** Flask sessions maintain version assignment across visits.
  
---

## Setup Instructions

### Prerequisites

- Python 3.x
- pip (Python package installer)

### Installation

1. Clone or download this repository.

2. Navigate to the project folder:

   ```bash
   cd ab_test_app

3. Create and activate a virtual environment:

python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
4. Install dependencies:

pip install -r requirements.txt

Running the App
1.Run the Flask application:

python app.py
2.Open a web browser and visithttp://localhost:5000

Navigate through the intro page to the home page. You will be randomly assigned to version A or B, and button clicks will be tracked.

Usage Notes
The app uses a hardcoded username demo_user for interaction tracking; you can integrate real user authentication if needed.

Click data is stored in click_log.csv in CSV format.

The IP logged will be 127.0.0.1 if running locally.

File Structure

ab_test_app/
├── app.py                  # Main Flask app
├── click_log.csv           # Click tracking logs (created at runtime)
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
├── .gitignore              # Files/folders excluded from git
├── static/
│   └── style.css           # CSS styling
└── templates/
    ├── intro.html          # Intro page HTML template
    ├── home_a.html         # Version A home page template
    └── home_b.html         # Version B home page template
