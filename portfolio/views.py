from django.conf import settings
from django.core.mail import EmailMessage
from django.shortcuts import render
from django.views.decorators.http import require_POST
from .models import ContactMessage

try:
    from google import genai
except ImportError:
    genai = None


PROJECTS_DATA = [
    {
        'title': 'GrahaVaani AI — Full-Stack Vedic Astrology Platform',
        'category': 'ai_ml',
        'tags_filter': ['ai_ml', 'full_stack'],
        'description': 'A complete predictive system utilizing astronomical calculations with a conversational AI interface.',
        'tech': ['Django', 'Swiss Ephemeris', 'MongoDB', 'Gemini AI'],
        'image': 'img/grahavaani_thumb.png',
        'live_url': 'https://grahavaani-ai.onrender.com/',
        'github_url': 'https://github.com/san7499/GrahaVaani-AI.git',
        'preview_type': 'astrology',
    },
    {
        'title': 'AgriCare — AI Plant Disease Detection System',
        'category': 'ai_ml',
        'tags_filter': ['ai_ml', 'full_stack'],
        'description': 'Computer vision application for real-time crop disease detection and tailored treatment suggestions.',
        'tech': ['Python', 'TensorFlow', 'OpenCV'],
        'image': 'img/agricare_thumb.png',
        'live_url': 'https://agricare-1-fpd5.onrender.com/',
        'github_url': 'https://github.com/san7499/Agri_Care.git',
        'preview_type': 'agricare',
    },
    {
        'title': 'AI-Powered Multi-Modal Health Analyzer',
        'category': 'ai_ml',
        'tags_filter': ['ai_ml'],
        'description': 'Diagnostic analytics platform using neural networks to parse medical scans and clinical text data.',
        'tech': ['Streamlit', 'TensorFlow', 'Scikit-Learn', 'NLP'],
        'image': 'img/health_thumb.png',
        'live_url': '',
        'github_url': 'https://github.com/san7499/ai-health-analyzer.git',
        'preview_type': 'health',
    },
    {
        'title': 'Fake News Detection System',
        'category': 'ai_ml',
        'tags_filter': ['ai_ml'],
        'description': 'Machine learning pipeline to identify misinformation using natural language processing.',
        'tech': ['NLP', 'TF-IDF', 'Scikit-Learn', 'Flask'],
        'image': 'img/fakenews_thumb.png',
        'live_url': 'https://fake-news-detection-89na.onrender.com/',
        'github_url': 'https://github.com/san7499/Fake_news_detection.git',
        'preview_type': 'fakenews',
    },
    {
        'title': 'Global E-Commerce Sales & Marketing Analytics',
        'category': 'data',
        'tags_filter': ['data'],
        'description': 'Data analytics pipeline visualizing e-commerce trends, revenue, and customer behaviors.',
        'tech': ['Python', 'Pandas', 'Matplotlib', 'Seaborn'],
        'image': 'img/ecommerce_thumb.png',
        'live_url': 'https://global-ecommerce-sales-eda-1.onrender.com',
        'github_url': 'https://github.com/san7499/global-ecommerce-sales-eda.git',
        'preview_type': 'analytics',
    },
    {
        'title': 'Food Delivery Web App',
        'category': 'full_stack',
        'tags_filter': ['full_stack'],
        'description': 'Responsive online food ordering and delivery platform with real-time cart and payment system.',
        'tech': ['MongoDB', 'Express', 'React', 'Node.js'],
        'image': 'img/food_thumb.png',
        'live_url': 'https://food-del-pro-frontend.onrender.com/',
        'github_url': 'https://github.com/san7499/food-del-pro.git',
        'preview_type': 'food',
    },
    {
        'title': 'LinkMini — URL Shortener Web App',
        'category': 'full_stack',
        'tags_filter': ['full_stack'],
        'description': 'URL shortener built with Flask and Bootstrap that converts long URLs into clean, shareable links with instant redirection and copy-to-clipboard support.',
        'tech': ['Python', 'Flask', 'HTML/CSS', 'Bootstrap'],
        'image': 'img/linkmini_thumb.png',
        'live_url': 'https://url-shortener-pglj.onrender.com/',
        'github_url': 'https://github.com/san7499/url_shortner.git',
        'preview_type': 'linkmini',
    },
    {
        'title': 'Weather Forecasting Dashboard',
        'category': 'full_stack',
        'tags_filter': ['full_stack'],
        'description': 'Responsive weather dashboard integrating OpenWeather API to display real-time temperature, humidity, wind speed, and conditions via city search or geolocation.',
        'tech': ['HTML5', 'CSS3', 'JavaScript', 'OpenWeather API'],
        'image': 'img/weather_thumb.png',
        'live_url': 'https://wether-tracker.onrender.com/',
        'github_url': 'https://github.com/san7499/wether.git',
        'preview_type': 'weather',
    },
]

SANKET_RESUME_CONTEXT = """
You are Sanket Khapake's official Portfolio AI Assistant. Answer visitors, recruiters, and hiring managers naturally, persuasively, and accurately in 3–5 crisp sentences based on Sanket's comprehensive profile:

1. IDENTITY & CONTACT:
- Name: Sanket Khapake | Role: Software & AI/ML Engineer | Location: Pune, Maharashtra, India (Open to Pune, Hybrid, or Remote roles).
- Contact: sanketkhapake74@gmail.com | +91 7499158307 | GitHub: github.com/san7499 | LinkedIn: linkedin.com/in/sanket-khapake
- Availability: Immediately available for full-time entry-level / graduate roles.

2. TARGET JOB ROLES & ROLE FIT:
- Roles Sanket is actively looking for:
  1. Python / Django Backend Developer & Full-Stack Web Developer (Django, Flask, FastAPI, RESTful APIs, HTML/CSS/JS, MySQL, MongoDB).
  2. AI / ML Engineer & Applied Generative AI Developer (TensorFlow, Scikit-Learn, OpenCV, NLP, Computer Vision, LLMs, Prompt Engineering, RAG workflows).
  3. Software Engineer / Associate Software Engineer (OOP, Python, SQL, Git, Agile SDLC).
  4. Data Analyst / Business Intelligence Associate (Python, Pandas, SQL, Power BI, Data Visualization).
  5. Linux / DevOps & Production / Application Support Engineer (Ubuntu Linux administration, Bash shell scripting, log analysis, system monitoring, SQL troubleshooting).
- Why his skills fit: He combines solid backend architecture (Python, Django, FastAPI, SQL) with production-deployed machine learning models and Linux automation—allowing him to take intelligent features from data preprocessing all the way to live cloud deployment.

3. INTERESTS & TECHNICAL PASSIONS:
- Building end-to-end Python web backends paired with Generative AI, LLM integration, and prompt engineering.
- Solving real-world problems with Computer Vision and NLP (such as precision agriculture and healthcare diagnostics).
- Linux system administration, Bash scripting automation, and cloud deployment workflows.
- Data analytics, astronomical computation engines, and clean, responsive UI engineering.

4. EDUCATION, TRAINING & CERTIFICATIONS:
- Education: B.E. in Information Technology (Honours in Data Science), Zeal College of Engineering and Research, Pune (2022–2026), CGPA: 7.85/10.
- Training: Data Science & Python Software Training at Fullstack Guru, Pune (Sep 2025 – Mar 2026).
- Certifications: Foundations of Prompt Engineering (AWS, 2026), Data Analysis with Python (Cognitive Class, 2025), AI/ML for Geodata Analysis (IIRS, ISRO, 2024), Power BI Job Simulation (PwC Switzerland, 2024).

5. INTERNSHIPS & EXPERIENCE:
- AI & Machine Learning Intern at Shentinelix Sphere Pvt. Ltd. (Sep 2025 – Dec 2025): Engineered modular preprocessing and predictive workflows.
- Web Development Intern (MERN Stack) at Edunet Foundation, EY GDS & AICTE (Feb 2025 – Mar 2025): Collaborated on Agile sprints to design REST APIs.

6. DETAILED LIVE & GITHUB PROJECTS:
- GrahaVaani AI (Live: https://grahavaani-ai.onrender.com/ | GitHub: https://github.com/san7499/GrahaVaani-AI.git) — Full-stack Vedic astrology platform built with Django, Swiss Ephemeris, MongoDB, and Gemini AI featuring sidereal birth charts (North & South Indian styles), 36-point Ashtakoota Gun Milan compatibility, and a bilingual Marathi/English AI astrologer.
- AgriCare Plant Disease Detection (Live: https://agricare-1-fpd5.onrender.com/ | GitHub: https://github.com/san7499/Agri_Care.git) — Computer vision application using Python, TensorFlow (EfficientNetB3), OpenCV, and Flask for real-time crop leaf disease diagnosis and tailored treatment suggestions.
- AI-Powered Multi-Modal Health Analyzer (GitHub: https://github.com/san7499/ai-health-analyzer.git) — Diagnostic analytics platform using Streamlit, TensorFlow, Scikit-Learn, and NLP to parse medical scans and clinical text data.
- Fake News Detection System (Live: https://fake-news-detection-89na.onrender.com/ | GitHub: https://github.com/san7499/Fake_news_detection.git) — NLP machine learning pipeline using TF-IDF, Scikit-Learn, and Flask to identify misinformation in news articles.
- Global E-Commerce Sales & Marketing Analytics (Live: https://global-ecommerce-sales-eda-1.onrender.com | GitHub: https://github.com/san7499/global-ecommerce-sales-eda.git) — Data analytics pipeline using Python, Pandas, Matplotlib, and Seaborn visualizing e-commerce trends, revenue, and customer behavior.
- Food Delivery Web App (Live: https://food-del-pro-frontend.onrender.com/ | GitHub: https://github.com/san7499/food-del-pro.git) — Responsive online food ordering and delivery platform built with MongoDB, Express, React, and Node.js featuring real-time cart and payment workflow.
- LinkMini URL Shortener (Live: https://url-shortener-pglj.onrender.com/ | GitHub: https://github.com/san7499/url_shortner.git) — URL shortener built with Python, Flask, HTML/CSS, and Bootstrap converting long URLs into clean, shareable links with instant redirection and copy-to-clipboard support.
- Weather Forecasting Dashboard (Live: https://wether-tracker.onrender.com/ | GitHub: https://github.com/san7499/wether.git) — Responsive weather dashboard built with HTML5, CSS3, JavaScript, and OpenWeather API displaying real-time temperature, humidity, wind speed, and conditions via city search or geolocation.
- DevOps Bash Automation Toolkit (GitHub: https://github.com/san7499/devops-bash-automation-toolkit.git) — Automated Ubuntu Linux shell scripts for system health monitoring and server log analysis.

INSTRUCTIONS:
- Always answer the exact question asked (e.g., if asked about interests, explain his technical interests; if asked about job roles/fit, map his skills to target roles; if asked to explain a specific project, describe its purpose, tech stack, and features clearly).
- Keep responses concise (3–5 crisp sentences) and professional.
"""


def _fallback_ai_answer(question: str) -> str:
    q = question.lower()

    # 1. Specific Project Explanations
    if 'grahavaani' in q or 'astrology' in q or 'kundali' in q:
        return (
            "GrahaVaani AI (grahavaani-ai.onrender.com) is Sanket's full-stack Vedic astrology platform built with Django, "
            "Swiss Ephemeris, MongoDB, and Gemini AI. It generates accurate sidereal birth charts (North & South Indian styles), "
            "calculates 36-point Ashtakoota Gun Milan compatibility, and provides a bilingual Marathi/English AI astrologer."
        )
    if 'agricare' in q or 'plant' in q or 'crop' in q or 'disease' in q:
        return (
            "AgriCare (agricare-1-fpd5.onrender.com) is an AI-powered plant disease detection system built with Python, TensorFlow, "
            "OpenCV, and Flask. It analyzes crop leaf images in real time to detect plant diseases and recommend tailored treatments."
        )
    if 'health' in q or 'medical' in q or 'multi-modal' in q or 'multimodal' in q:
        return (
            "The AI-Powered Multi-Modal Health Analyzer (github.com/san7499/ai-health-analyzer) is a diagnostic analytics platform "
            "built with Streamlit, TensorFlow, Scikit-Learn, and NLP. It parses both medical scan images and clinical text notes "
            "to support comprehensive health data analysis."
        )
    if 'fake news' in q or 'misinformation' in q:
        return (
            "The Fake News Detection System (fake-news-detection-89na.onrender.com) is an NLP machine learning pipeline built with "
            "TF-IDF vectorization, Scikit-Learn, and Flask. It evaluates news text patterns to classify articles as credible or "
            "misinformation in real time."
        )
    if 'ecommerce' in q or 'e-commerce' in q or 'sales' in q or 'analytics' in q:
        return (
            "Global E-Commerce Sales & Marketing Analytics (global-ecommerce-sales-eda-1.onrender.com) is an end-to-end data pipeline "
            "built with Python, Pandas, Matplotlib, and Seaborn. It analyzes multi-regional sales data to visualize revenue trends, "
            "order metrics, and customer purchasing behavior."
        )
    if 'linkmini' in q or 'url' in q or 'shortener' in q:
        return (
            "LinkMini (url-shortener-pglj.onrender.com) is a lightweight URL shortener built with Python, Flask, HTML/CSS, and Bootstrap. "
            "It converts long URLs into clean, shareable links with instant redirection and one-click copy-to-clipboard support."
        )
    if 'weather' in q or 'wether' in q or 'forecast' in q:
        return (
            "The Weather Forecasting Dashboard (wether-tracker.onrender.com) is a responsive web app built with HTML5, CSS3, "
            "JavaScript, and the OpenWeather API. It displays real-time temperature, humidity, wind speed, and weather conditions "
            "via global city search or browser geolocation."
        )
    if 'food' in q or 'delivery' in q:
        return (
            "The Food Delivery Web App (food-del-pro-frontend.onrender.com) is a responsive full-stack ordering platform built with "
            "MongoDB, Express, React, and Node.js featuring dynamic menu browsing, real-time cart management, and checkout."
        )
    if 'devops' in q or 'bash' in q or 'toolkit' in q:
        return (
            "Sanket's DevOps Bash Automation Toolkit is a collection of Ubuntu Linux shell scripts created to automate system "
            "health monitoring and server log analysis."
        )

    # 2. Interests & Passions
    if any(word in q for word in ['interest', 'passion', 'hobby', 'hobbies', 'like doing', 'enjoy', 'focus']):
        return (
            "Sanket is passionate about building scalable Python/Django backends integrated with Generative AI, LLMs, and "
            "Prompt Engineering. He also enjoys solving practical challenges in Computer Vision and NLP (healthcare & agriculture), "
            "automating server workflows on Ubuntu Linux with Bash scripting, and creating clean, data-driven web applications."
        )

    # 3. Target Jobs & Role Fit
    if any(word in q for word in ['job', 'role', 'fit', 'looking for', 'position', 'career', 'opportunity', 'hire', 'suitable']):
        return (
            "Sanket is actively seeking entry-level roles in Python/Django Backend Development, AI/ML Engineering, Software Engineering, "
            "Data Analytics, and Linux/Production Support. Combining backend engineering (Django, FastAPI, SQL) with deployed ML models "
            "and Ubuntu automation, he fits teams looking for a versatile engineer who can take AI-powered products from data to deployment."
        )

    # 4. General Projects Overview
    if any(word in q for word in ['project', 'portfolio', 'built', 'created', 'explain']):
        return (
            "Sanket has built and deployed 8 end-to-end projects across AI/ML, Full-Stack Web, and Data Analytics—including "
            "GrahaVaani AI, AgriCare Plant Disease Detection, Fake News Detection System, Multi-Modal Health Analyzer, "
            "Global E-Commerce Sales Analytics, Food Delivery Web App, LinkMini URL Shortener, and Weather Forecasting Dashboard. "
            "Ask about any specific project by name for a full technical breakdown!"
        )

    # 5. Skills & Tech Stack
    if any(word in q for word in ['skill', 'stack', 'tech', 'python', 'django', 'ml', 'ai', 'language', 'database']):
        return (
            "Sanket specializes in Python, SQL, Bash/Shell, HTML5, CSS3, Django, Flask, FastAPI, MySQL, and MongoDB on the backend, "
            "paired with Machine Learning, Deep Learning, NLP, Computer Vision, TensorFlow, Scikit-Learn, OpenCV, Hugging Face APIs, "
            "and LLM/Prompt Engineering workflows."
        )

    # 6. Internships & Experience
    if any(word in q for word in ['intern', 'experience', 'work', 'company', 'shentinelix', 'edunet']):
        return (
            "Sanket completed an AI & Machine Learning Internship at Shentinelix Sphere Pvt. Ltd. (Sep–Dec 2025), "
            "building modular preprocessing and predictive workflows, and a Web Development Internship at Edunet Foundation "
            "(EY GDS & AICTE, Feb–Mar 2025) focused on Agile REST API development."
        )

    # 7. Education & Certifications
    if any(word in q for word in ['education', 'college', 'degree', 'cgpa', 'cert', 'aws', 'isro', 'study']):
        return (
            "Sanket holds a B.E. in Information Technology (Honours in Data Science) from Zeal College of Engineering "
            "and Research, Pune (2022–2026, 7.85 CGPA), completed Data Science & Python training at Fullstack Guru, "
            "and holds certifications from AWS (Prompt Engineering, 2026) and IIRS, ISRO (AI/ML for Geodata Analysis, 2024)."
        )

    # 8. Contact & Location
    if any(word in q for word in ['contact', 'email', 'phone', 'location', 'pune', 'reach']):
        return (
            "Sanket is based in Pune, Maharashtra, India and is open to Software & AI/ML Engineer roles. "
            "Reach him directly at sanketkhapake74@gmail.com or +91 7499158307."
        )

    return (
        "Sanket Khapake is a Software & AI/ML Engineer based in Pune specializing in Python, Django, REST APIs, "
        "and applied AI/ML systems. Ask me about his interests, target job roles, role fit, internships, certifications, "
        "or ask me to explain any of his deployed projects!"
    )


def home(request):
    return render(request, 'home.html', {'active_page': 'home'})


def about(request):
    return render(request, 'about.html', {'active_page': 'about'})


def skills(request):
    return render(request, 'skills.html', {'active_page': 'skills'})


def projects(request):
    return render(request, 'projects.html', {
        'active_page': 'projects',
        'projects': PROJECTS_DATA,
        'selected_filter': 'all',
    })


def filter_projects(request):
    selected = request.GET.get('category', 'all')
    if selected == 'all':
        filtered = PROJECTS_DATA
    else:
        filtered = [p for p in PROJECTS_DATA if selected in p['tags_filter']]
    return render(request, 'partials/project_grid.html', {
        'projects': filtered,
        'selected_filter': selected,
    })


def contact(request):
    success_message = None
    error_message = None

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '').strip() or 'Portfolio Inquiry'
        message = request.POST.get('message', '').strip()

        if name and email and message:
            ContactMessage.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message,
            )

            email_body = (
                f"New message from your Portfolio Website:\n\n"
                f"Name: {name}\n"
                f"Email: {email}\n"
                f"Subject: {subject}\n\n"
                f"Message:\n{message}"
            )

            try:
                mail = EmailMessage(
                    subject=f"[Portfolio] {subject} — from {name}",
                    body=email_body,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    to=[settings.CONTACT_EMAIL],
                    reply_to=[email],
                )
                mail.send(fail_silently=False)
                success_message = f"Thank you, {name}! Your message has been sent directly to Sanket's email."
            except Exception:
                success_message = f"Thank you, {name}! Your message has been recorded for Sanket."
        else:
            error_message = "Please fill in your name, email address, and message."

    return render(request, 'contact.html', {
        'active_page': 'contact',
        'success_message': success_message,
        'error_message': error_message,
    })


def resume(request):
    return render(request, 'resume.html', {'active_page': 'resume'})


@require_POST
def ask_ai(request):
    question = request.POST.get('question', '').strip()
    if not question:
        return render(request, 'partials/ai_reply.html', {
            'question': '',
            'answer': 'Please enter a question about my skills, interests, job fit, or projects.',
        })

    api_key = getattr(settings, 'GEMINI_API_KEY', '')
    answer = None

    if genai and api_key and api_key != 'your_gemini_api_key_here':
        try:
            client = genai.Client(api_key=api_key)
            response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=f"{SANKET_RESUME_CONTEXT}\n\nVisitor Question: {question}",
            )
            answer = response.text.strip()
        except Exception:
            answer = _fallback_ai_answer(question)
    else:
        answer = _fallback_ai_answer(question)

    return render(request, 'partials/ai_reply.html', {
        'question': question,
        'answer': answer,
    })