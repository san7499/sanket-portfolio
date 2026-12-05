# 🚀 Sanket Khapake — AI-Powered Developer Portfolio

A full-stack, glassmorphic personal portfolio built with **Django**, **Tailwind CSS**, **HTMX**, **Alpine.js**, and **Google Gemini AI**. Designed with an Obsidian-Slate architectural aesthetic, it showcases live deployed AI/ML and web systems, interactive project filtering, an embedded fullscreen resume viewer, Gmail-integrated contact messaging, and a conversational AI Assistant trained on Sanket's engineering profile.

💻 **Repository:** [https://github.com/san7499/sanket-portfolio](https://github.com/san7499/sanket-portfolio)  
👤 **Portfolio Owner:** [Sanket Khapake](https://www.linkedin.com/in/sanket-khapake/)

---

## ✨ Key Features

- **Conversational Portfolio AI Assistant (`Ask Sanket's AI`):**
  - Powered by **Google Gemini (`gemini-2.5-flash`)** via the `google-genai` SDK, paired with an intelligent local fallback engine.
  - Available both as an inline command bar on the Home page and a global slide-over drawer across all routes.
  - Answers recruiter and visitor queries on target roles, skill-to-role fit, technical interests, internships, certifications, and project architectures.
- **Interactive Project Showcase & Live HTMX Filtering:**
  - Filter projects dynamically across **All**, **AI / ML**, **Full-Stack**, and **Data Analytics** categories with zero full-page reloads.
  - Features custom UI preview cards, tech stack badges, live Render deployments, and GitHub repository links.
- **Database + Gmail SMTP Contact Pipeline:**
  - Persists every contact form submission inside Django's `ContactMessage` model (manageable via Django Admin) while simultaneously sending formatted email notifications via Gmail SMTP with visitor `reply_to` support.
- **Interactive Resume & Credentials Viewer:**
  - Embedded live PDF preview with a fullscreen Alpine.js lightbox inspection modal and one-click PDF download.
- **Obsidian-Slate Glassmorphic UI:**
  - Responsive bento layouts, Devicon skill matrices, subtle ambient gradients, and architectural dot-grid framing.

---

## 🛠️ Tech Stack

- **Backend:** Python 3, Django, Gunicorn, WhiteNoise
- **Frontend & Interactivity:** HTML5, CSS3, Tailwind CSS, HTMX, Alpine.js, Devicon
- **AI Integration:** Google Gemini API (`google-genai`)
- **Database:** SQLite3 (Development) / PostgreSQL-ready
- **Email & Deployment:** Gmail SMTP (`EmailMessage`), Render

---

## 📂 Featured Projects Included

| Project | Stack | Live Demo | Source Code |
| :--- | :--- | :--- | :--- |
| **GrahaVaani AI** (Vedic Astrology Platform) | Django, Swiss Ephemeris, MongoDB, Gemini AI | [Live Demo](https://grahavaani-ai.onrender.com/) | [GitHub](https://github.com/san7499/GrahaVaani-AI) |
| **AgriCare** (Plant Disease Detection) | Python, TensorFlow, OpenCV, Flask | [Live Demo](https://agricare-1-fpd5.onrender.com/) | [GitHub](https://github.com/san7499/Agri_Care) |
| **AI-Powered Multi-Modal Health Analyzer** | Streamlit, TensorFlow, Scikit-Learn, NLP | — | [GitHub](https://github.com/san7499/ai-health-analyzer) |
| **Fake News Detection System** | NLP, TF-IDF, Scikit-Learn, Flask | [Live Demo](https://fake-news-detection-89na.onrender.com/) | [GitHub](https://github.com/san7499/Fake_news_detection) |
| **Global E-Commerce Sales & Marketing Analytics** | Python, Pandas, Matplotlib, Seaborn | [Live Demo](https://global-ecommerce-sales-eda-1.onrender.com) | [GitHub](https://github.com/san7499/global-ecommerce-sales-eda) |
| **Food Delivery Web App** | MongoDB, Express, React, Node.js | [Live Demo](https://food-del-pro-frontend.onrender.com/) | [GitHub](https://github.com/san7499/food-del-pro) |
| **LinkMini** (URL Shortener Web App) | Python, Flask, HTML5, CSS3, Bootstrap | [Live Demo](https://url-shortener-pglj.onrender.com/) | [GitHub](https://github.com/san7499/url_shortner) |
| **Weather Forecasting Dashboard** | HTML5, CSS3, JavaScript, OpenWeather API | [Live Demo](https://wether-tracker.onrender.com/) | [GitHub](https://github.com/san7499/wether) |

---

## 🗂️ Project Structure

```text
Sanket-portfolio/
├── manage.py
├── requirements.txt
├── .gitignore
├── smart_portfolio/
│   ├── settings.py              # Django, WhiteNoise, Gemini & Gmail SMTP config
│   ├── urls.py                  # Root URL routing
│   └── wsgi.py
├── portfolio/
│   ├── admin.py                 # ContactMessage admin registration
│   ├── context_processors.py    # Global profile & social links injector
│   ├── models.py                # ContactMessage database model
│   ├── urls.py                  # Page, HTMX filter & AI endpoint routes
│   └── views.py                 # Views, project data, Gemini AI & email logic
├── static/
│   ├── css/theme.css            # Obsidian-Slate & glassmorphism styles
│   ├── docs/                    # Sanket_Khapake_Resume.pdf
│   └── img/                     # Sanket.jpg & project assets
└── templates/
    ├── base.html                # Master layout, navbar & global AI drawer
    ├── home.html                # Hero section & inline Ask Sanket's AI bar
    ├── about.html               # Engineering philosophy, internships & education
    ├── skills.html              # Categorized tech stack & verified certifications
    ├── projects.html            # Filterable project showcase
    ├── contact.html             # Direct message form & contact details
    ├── resume.html              # Live PDF preview & fullscreen modal
    └── partials/
        ├── ai_reply.html        # HTMX chat bubble partial
        └── project_grid.html    # HTMX project cards grid partial