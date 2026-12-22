# Portfolio Website

A personal portfolio site for **Danish Siddiqui** — built to showcase data science and Gen AI work in a way that feels fun and approachable rather than generic. The site highlights experience, skills, and projects with a focus on data analytics, machine learning, and Large Language Models.

Live design goals: dark frosted-glass UI, a deep purple → orange gradient palette with lime accents, animated hero text, and a featured "Gen AI & LLMs" card as the visual centerpiece.

---

## Tech Stack

- **Backend:** [Flask](https://flask.palletsprojects.com/) (Python) with Jinja2 templating
- **Styling:** [Tailwind CSS v3](https://tailwindcss.com/) (JIT) + custom CSS in `templates/base.html`
- **Fonts:** Space Grotesk (headings) + Inter (body) via Google Fonts
- **Server (prod):** Gunicorn

---

## Project Structure

```
portfolio-website/
├── app.py                          # Flask routes + hardcoded project data
├── build_static.py                 # Renders every route to static HTML in dist/
├── requirements.txt                # Python dependencies
├── package.json                    # Tailwind dev dependency + build script
├── tailwind.config.js              # Tailwind configuration
├── postcss.config.js
├── templates/
│   ├── base.html                   # Shared layout, nav, footer, custom CSS
│   ├── index.html                  # Home / hero page
│   ├── experience.html             # Work history
│   ├── projects.html               # Project listing
│   ├── webdev.html                 # Web dev projects page
│   ├── celestial_body.html         # Detail page for the Random Forest project
│   └── components/
│       ├── card.html
│       ├── projects_card.html
│       └── tag.html
└── static/
    ├── src/input.css               # Tailwind source
    ├── css/main.css                # Compiled Tailwind output
    └── scripts/
        ├── aspiringAnimation.js    # Rotating hero text
        └── headerHover.js
```

---

## Routes

| Route             | Template               | Description                          |
| ----------------- | ---------------------- | ------------------------------------ |
| `/`               | `index.html`           | Home page with hero + skills         |
| `/experience`    | `experience.html`      | Work history                         |
| `/projects/data` | `projects.html`        | Data science project listing         |
| `/projects/webdev` | `webdev.html`        | Web development projects             |
| `/celestial`      | `celestial_body.html`  | Detailed write-up for a Random Forest project |

---

## Getting Started

### 1. Clone and enter the project
```bash
git clone <repo-url>
cd portfolio-website
```

### 2. Set up the Python environment
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Install Node dependencies (for Tailwind)
```bash
npm install
```

### 4. Build the CSS
One-off build:
```bash
npx tailwindcss -i ./static/src/input.css -o ./static/css/main.css
```

Watch mode (rebuilds on template changes):
```bash
npm run tailwind
```

> **Note:** Tailwind's JIT compiler only includes utility classes it finds in your templates. After adding new Tailwind classes to any `.html` file, you must rebuild for them to take effect.

### 5. Run the Flask app
```bash
python app.py
```

The site will be available at [http://localhost:5000](http://localhost:5000).

### 6. Build and preview the static site
```bash
python build_static.py
python -m http.server 8000 --directory dist
```

The static version will be available at [http://localhost:8000](http://localhost:8000).

The build finds the pages from the routes in `app.py`, so a new route is picked up automatically. It stops with an error if a route takes URL parameters, doesn't accept GET, or doesn't return a 200. `dist/` is deleted and recreated on every build, so don't edit files in it.

---

## Design System

Custom CSS classes are defined in [`templates/base.html`](templates/base.html) inside a `<style>` block:

**Cards**
- `.glass-card` — default frosted glass card (skills, projects)
- `.glass-card-ai` — highlighted lime/yellow variant for the Gen AI feature card
- `.glass-card-exp` — experience card with an orange left border

**Tags**
- `.tag` — green tech tags
- `.tag-ai` — lime tags for Gen AI skills
- `.tag-date` — orange date tags

**Buttons**
- `.btn-primary` — solid white fill
- `.btn-outline` — lime outline

**Other**
- `.section-eyebrow` — uppercase lime section label with line accent
- `.hero-dots` — dot-grid texture (applied via `::before`, so the base class stays free for gradients)
- `#aspiring_text::after` — animated blinking cursor for the rotating hero text

**Color palette**
- Deep purple `#5f0f40` → Orange `#fb8b24` gradient
- Lime `#DAFF7D` accent

---

## Adding or Editing Content

- **Projects:** edit the hardcoded `projects` list in [`app.py`](app.py) inside the `datascience()` route. Each project is a dict with `topic`, `title`, `subtitle` (HTML allowed), and `link`.
- **Experience:** edit [`templates/experience.html`](templates/experience.html) directly.
- **Hero rotating text:** edit the phrases in [`static/scripts/aspiringAnimation.js`](static/scripts/aspiringAnimation.js).
- **Nav / footer:** edit [`templates/base.html`](templates/base.html).

Remember to rebuild Tailwind after template edits if you add new utility classes.

---

## Deployment

Make sure `static/css/main.css` is built before deploying. Neither option below rebuilds it.

### Render web service (current deployment)

The app is production-ready with Gunicorn:
```bash
gunicorn app:app
```

### Render Static Site

| Setting           | Value                                                          |
| ----------------- | -------------------------------------------------------------- |
| Build command     | `pip install -r requirements.txt && python build_static.py`    |
| Publish directory | `dist`                                                         |
