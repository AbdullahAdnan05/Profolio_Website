# Personal Portfolio & Learning Platform

A personal portfolio and technical knowledge-sharing website built with **Django**: projects, research work, and a "Learning Stuff" section of articles organised by subject and chapter.

It has **no database**. Every piece of content is a JSON or Markdown file in `content/`, so adding a project, paper or article means editing a file. You never touch Python code or run migrations.

## Features

- **Five sections:** Home, About, Projects, Research Work, Learning Stuff
- **Detail pages** for every project, research item, subject and article
- **Markdown articles** with headings, tables, images, code blocks with syntax highlighting, math (KaTeX), an "On this page" contents list, previous/next links and related articles
- **Light and dark theme** that remembers the visitor's choice
- **Works on phones, tablets and desktops**, with a menu button on small screens
- **Readable URLs**, e.g. `/learning/machine-learning/linear-regression/`
- **Accessibility:** skip link, keyboard focus styles, ARIA labels

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3.10+, Django 5+ |
| Templates | Django template language |
| Styling | Hand-written CSS, no build step |
| Scripts | Vanilla JavaScript |
| Content | JSON + Markdown (`python-markdown`) |
| Code highlighting / math | highlight.js, KaTeX (CDN) |
| Database | None |

## Getting Started

```bash
# 1. Create and activate a virtual environment
python -m venv .venv
.venv\Scripts\activate            # Windows
# source .venv/bin/activate       # macOS / Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the development server
python manage.py runserver
```

Open <http://127.0.0.1:8000/>. You don't need to run `migrate`.

---

## Quick Guide: How to Change Stuff

> **Rule of thumb:** you only ever edit files inside `content/` (text) and `static/images/` (pictures).
> Save the file, refresh the browser, done. No restart and no Python needed.

### ✍️ Add a new article (Markdown → web page)

Articles live in **`content/learning_stuff/<subject_folder>/`**. Every `.md` file you drop in becomes a page.

**Step 1.** Choose the subject folder, for example:

```
content/learning_stuff/machine_learning/
```

**Step 2.** Create a new file in it. The file name becomes the URL, so use lowercase words joined by `_`:

```
content/learning_stuff/machine_learning/decision_trees.md
```

**Step 3.** Paste this at the top of the file and edit the values:

```markdown
---
title: Decision Trees
description: How decision trees split data, explained simply.
date: 2026-11-05
order: 4
tags: [supervised, classification]
---
```

| Field | What it does |
|---|---|
| `title` | Big heading on the page and on the card |
| `description` | Short summary under the title and on the card |
| `date` | Shown on the article; the newest articles appear on the Home page |
| `order` | Chapter number. 1 comes first, then 2, and so on. It also sets the Previous/Next order |
| `tags` | Small labels. Articles that share a tag show up under "Related articles" |

**Step 4.** Write the article below the `---` using normal Markdown:

````markdown
## Introduction

Some text with **bold**, *italic* and a [link](https://example.com).

![Diagram](/static/images/articles/tree.png)

| Column A | Column B |
|---|---|
| 1 | 2 |

Inline math $x^2$ and a block equation:

$$
H(S) = -\sum p_i \log_2 p_i
$$

```python
from sklearn.tree import DecisionTreeClassifier
```
````

**Step 5.** Save and open the article:

```
http://127.0.0.1:8000/learning/machine-learning/decision-trees/
```

(The underscores in folder and file names become hyphens in the URL.)

**Adding images to an article:** put the picture in `static/images/articles/`, then write
`![Alt text](/static/images/articles/your-image.png)` in the Markdown.

**Already have a `.md` file?** Copy it into the subject folder and add the `---` header from step 3 at the very top. That's it.

### 📚 Add a new subject

1. Create a folder: `content/learning_stuff/data_science/`
2. Inside it, create `subject.json`:
   ```json
   { "title": "Data Science", "order": 4, "description": "Working with real-world data." }
   ```
3. Add `.md` articles to the folder as shown above.
4. It appears automatically on `/learning/` at `/learning/data-science/`.

### 🛠️ Add a project

1. (Optional) Put screenshots in `static/images/projects/`.
2. Open `content/projects.json` and copy an existing `{ ... }` block. Paste it after a comma and edit it. See [Add a project](#add-a-project) for every field.
3. Give it a unique `"slug"`, e.g. `"face-mask-detector"`. It becomes `/projects/face-mask-detector/`.

### 🔬 Add research

Open `content/research.json`, add an object inside the `[ ]` brackets, and give it a unique `"slug"`. See [Add research](#add-research) for the fields.

### 👤 Change your personal info

| I want to change… | Edit this file | Field |
|---|---|---|
| Name / title / tagline | `content/profile.json` | `name`, `title`, `tagline` |
| Profile photo | put photo in `static/images/`, then `content/profile.json` | `photo` → `"images/me.jpg"` |
| Email & social links | `content/profile.json` | `email`, `socials[].url` |
| Home page intro text | `content/home.json` | `intro` |
| "Current work & updates" boxes | `content/home.json` | `updates` |
| Biography ("About the Author") | `content/about.json` | `bio` (one string per paragraph) |
| Formal Education | `content/about.json` | `education` |
| Work Experience | `content/about.json` | `experience` |
| Skills | `content/about.json` | `skills` |
| Colours / fonts / rounded corners | `static/css/style.css` | variables at the top (`--accent`, `--radius`, …) |

### ⚠️ Common mistakes

- **JSON errors:** every item except the last needs a comma after it, and all text goes in `"double quotes"`. If a page breaks after editing JSON, paste the file into <https://jsonlint.com> to find the problem.
- **Article not showing:** check the file ends in `.md`, sits inside a subject folder, and that folder contains `subject.json`.
- **Header not working:** the `---` lines must be the very first line of the file, with nothing above them.
- **Image not loading:** the path must start with `/static/images/...` in Markdown, or `images/...` in JSON.

## Project Structure

Each page is its own Django app, with its own `urls.py`, `views.py` and templates. Shared logic lives in `core`.

```
.
├── manage.py
├── requirements.txt
├── config/                    # Project settings & root URLconf
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── core/                      # Shared app (no pages of its own)
│   ├── content.py             #   loads JSON / Markdown from content/
│   ├── context_processors.py  #   profile + nav available in every template
│   └── utils.py               #   get_or_404 helper
│
├── home/                      # /            Home page
├── about/                     # /about/      About page
├── projects/                  # /projects/   Project list + detail
├── research/                  # /research/   Research list + detail
├── learning/                  # /learning/   Subjects, chapters, articles
│   ├── urls.py
│   ├── views.py
│   └── templates/learning/
│       ├── subject_list.html
│       ├── subject_detail.html
│       └── article_detail.html
│
├── templates/                 # Shared templates
│   ├── base.html
│   └── components/            #   navbar, footer, cards, icons, …
│
├── static/
│   ├── css/style.css
│   ├── js/main.js
│   └── images/
│
└── content/                   # ← all website content lives here
    ├── profile.json
    ├── home.json
    ├── about.json
    ├── projects.json
    ├── research.json
    └── learning_stuff/
        ├── machine_learning/
        │   ├── subject.json
        │   ├── introduction.md
        │   └── linear_regression.md
        ├── computer_vision/
        └── deep_learning/
```

## URLs

| URL | Page |
|---|---|
| `/` | Home |
| `/about/` | About |
| `/projects/` | All projects |
| `/projects/<slug>/` | Project detail |
| `/research/` | All research |
| `/research/<slug>/` | Research detail |
| `/learning/` | All subjects |
| `/learning/<subject>/` | Chapters in a subject |
| `/learning/<subject>/<article>/` | Article |

## Managing Content

| What | Where |
|---|---|
| Name, title, photo, email, social links | `content/profile.json` |
| Home intro and "Current work & updates" | `content/home.json` |
| Bio, education, experience, skills, workspace | `content/about.json` |
| Projects | `content/projects.json` |
| Research | `content/research.json` |
| Subjects and articles | `content/learning_stuff/` |

Put images in `static/images/` and refer to them as `images/<file>`. An empty link (`""`) hides its button or icon.

### Add a project

Add an object to `content/projects.json`. The `slug` must be unique; it becomes the URL.

```json
{
  "slug": "face-mask-detector",
  "title": "Face Mask Detector",
  "featured": true,
  "summary": "One-line summary shown on the card.",
  "thumbnail": "images/projects/mask-thumb.png",
  "image": "images/projects/mask-cover.png",
  "technologies": ["Python", "OpenCV", "PyTorch"],
  "github": "https://github.com/you/repo",
  "demo": "",
  "description": ["Paragraph one.", "Paragraph two."],
  "problem": "What problem it solves.",
  "features": ["Feature one", "Feature two"],
  "screenshots": ["images/projects/mask-1.png"]
}
```

`"featured": true` also shows the project on the home page. If `demo` is empty, the Live Demo button is hidden.

### Add research

Add an object to `content/research.json`:

```json
{
  "slug": "my-paper",
  "title": "Paper title",
  "category": "Computer Vision",
  "year": "2026",
  "publication": "Conference / Journal name",
  "authors": ["Author One", "Author Two"],
  "abstract": "Abstract text…",
  "thumbnail": "images/research/my-paper.png",
  "links": [
    {"label": "PDF", "url": "https://…"},
    {"label": "Code", "url": "https://…"}
  ],
  "sections": [{"heading": "Method", "paragraphs": ["…"]}],
  "citation": "@article{…}"
}
```

### Add a subject

Create a folder in `content/learning_stuff/` with a `subject.json` inside:

```json
{ "title": "Data Science", "order": 4, "description": "Short description for the card." }
```

The folder name becomes the URL, with underscores replaced by hyphens (`data_science` → `/learning/data-science/`).

### Add an article

Put a `.md` file in the subject's folder, starting with a short header:

```markdown
---
title: Feature Engineering
description: One-line summary shown on cards and under the title.
date: 2026-11-05
order: 4
tags: [supervised, features]
---

## A heading

Normal Markdown: **bold**, lists, tables, images, links.

Inline math $E = mc^2$ and display math:

$$
J(\mathbf{w}) = \frac{1}{m}\sum_{i=1}^{m}(\hat{y}_i - y_i)^2
$$

```python
print("code blocks are highlighted")
```
```

- `order` sets the chapter number and the previous/next order.
- `tags` decide which articles appear under "Related articles".
- The file name becomes the URL (`feature_engineering.md` → `.../feature-engineering/`).

## Customising the Look

All styling is in `static/css/style.css`. Colours and fonts are CSS variables at the top of the file:

```css
:root {
  --accent: #2ba283;   /* main green */
  --bg: #ffffff;
  --heading: #111111;
}
[data-theme="dark"] { /* dark-theme overrides */ }
```

## Deployment Notes

Before going live, set these environment variables:

```bash
DJANGO_DEBUG=0
DJANGO_SECRET_KEY=<a long random string>
DJANGO_ALLOWED_HOSTS=yourdomain.com
```

Then collect the static files with `python manage.py collectstatic`. Serve the `staticfiles/` folder with your web server or a package such as WhiteNoise. Because there is no database, any host that can run a WSGI app will do.

## Credits

The visual design takes inspiration from the [Geeky](https://themewagon.com/themes/geeky-nextjs/) blog template. The app-per-section layout is modelled on [mohsinwarind/portfolio-vercel](https://github.com/mohsinwarind/portfolio-vercel).
