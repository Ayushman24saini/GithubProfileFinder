# 🔍 GitHub Profile Finder

A Django web application that lets you search any GitHub username and view their profile, repositories, stats and account details — all fetched live from the GitHub API.

---

## 📸 Preview

```
Homepage → Search any username → Result page with full profile card
```

---

## ✨ Features

- 🔎 Search any GitHub username
- 👤 Profile card with avatar, name, bio, location, company, website, twitter
- 📦 Top 6 repositories sorted by stars
- 📊 Stats — repos, followers, following, gists
- 🌐 Direct link to GitHub profile
- ⚡ Server-side rendering with Django + Jinja2
- 🎨 Modern dark UI with animated background

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Django 6.x |
| Templating | Django Templates (Jinja2) |
| API | GitHub REST API v3 |
| HTTP Client | Python `requests` |
| Frontend | HTML, CSS |
| Environment | python-dotenv |

---

## 📁 Project Structure

```
GitProfileFinder/
├── homepage/
│   ├── views.py           # homeView, resultView, handler
│   ├── urls.py            # URL routing
│   └── templates/
│       ├── homepage.html  # Search page
│       └── result.html    # Profile result page
├── GitProfileFinder/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── .env                   # Environment variables (not committed)
├── .gitignore
├── manage.py
└── requirements.txt
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/GitProfileFinder.git
cd GitProfileFinder
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create a `.env` file

```bash
touch .env
```

Add your GitHub token:

```
TOKEN=ghp_yourtokenhere
```

> **How to get a GitHub token:**
> 1. Go to [github.com/settings/tokens](https://github.com/settings/tokens)
> 2. Click **Generate new token (classic)**
> 3. No scopes needed for public data
> 4. Copy and paste the token into `.env`

### 5. Run migrations

```bash
python manage.py migrate
```

### 6. Start the server

```bash
python manage.py runserver
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.

---

## ⚙️ Environment Variables

| Variable | Description | Required |
|---|---|---|
| `TOKEN` | GitHub Personal Access Token | ✅ Yes |

---

## 🔌 API Endpoints Used

| Endpoint | Description |
|---|---|
| `GET /users/{username}` | Fetch user profile data |
| `GET /users/{username}/repos` | Fetch user repositories |
| `GET /rate_limit` | Check API rate limit status |

> Without a token: **60 requests/hour**
> With a token: **5000 requests/hour**

---

## 📄 URL Routes

| URL | View | Description |
|---|---|---|
| `/` | `homeView` | Search page |
| `/result/?user=username` | `resultView` | Profile result page |

---

## 🧠 How It Works

```
User submits form on homepage (POST /)
        ↓
homeView redirects to /result/?user=username
        ↓
resultView reads ?user from GET params
        ↓
handler() fetches GitHub API with token
        ↓
Returns github_user dict + repos list
        ↓
result.html renders everything with Django templates
```

---

## 🐛 Common Issues

### SSL Certificate Error
```
SSLCertVerificationError: certificate verify failed
```
**Fix:** Add `verify=False` to requests calls or install certifi:
```bash
pip install certifi
```

### GitHub API Rate Limit
```
GitHub API rate limit exceeded
```
**Fix:** Add a valid `TOKEN` to your `.env` file.

### User Not Found
```
User not found.
```
**Fix:** Check the username spelling and try again.

### Token Not Loading
```
Invalid GitHub token.
```
**Fix:** Make sure `.env` is in the root of the project and the server was restarted after adding the token.

---

## 📦 Requirements

```
Django>=6.0
requests
python-dotenv
certifi
urllib3
```

Generate `requirements.txt`:
```bash
pip freeze > requirements.txt
```

---

## 🔒 .gitignore

Make sure these are in your `.gitignore`:

```
.env
__pycache__/
*.pyc
venv/
db.sqlite3
```

---

## 📝 License

MIT License — feel free to use and modify.

---

## 🙌 Acknowledgements

- [GitHub REST API](https://docs.github.com/en/rest)
- [Django](https://www.djangoproject.com/)
- [Python Requests](https://requests.readthedocs.io/)