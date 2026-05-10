# solr-movie-search
# 🎬 CineSearch — Apache Solr Movie Search Engine

A full-stack search application built with **Apache Solr** and **Flask** as part of Lab 13 for CS-347 (Information Retrieval), BSCS-13AB, Faculty of Computing.

---

## 📌 Project Overview

This project demonstrates the core capabilities of Apache Solr including data indexing, full-text search, faceted navigation, filtering, sorting, and term highlighting — integrated with a web frontend built using Flask and HTML/CSS.

---

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Search Engine | Apache Solr 9.10.1 |
| Backend | Python 3.14 + Flask 3.1.3 |
| Frontend | HTML, CSS, Jinja2 |
| Dataset | Custom CSV (8 movies) |
| OS | Windows 10 |

---

## 📁 Project Structure

```
solr-movie-search/
│
├── app.py                  # Flask backend — queries Solr API
├── templates/
│   └── index.html          # Frontend UI (CineSearch)
└── README.md
```

---

## 📊 Dataset

A custom movie dataset (`movies.csv`) with the following fields:

- `id` — Unique identifier
- `title` — Movie title
- `genre` — Genre (Sci-Fi, Action, Drama, etc.)
- `year` — Release year
- `rating` — Rating out of 10
- `director` — Director name
- `description` — Short plot summary

**Movies included:** Inception, Interstellar, Titanic, Avengers Endgame, Joker, The Dark Knight, Parasite, Avatar

---

## ⚙️ Setup & Installation

### Prerequisites
- Apache Solr 9.10.1 installed at `C:\solr-9.10.1\`
- Python 3.x installed
- Dataset file at `C:\solr-data\movies.csv`

### Step 1 — Start Solr
```cmd
cd C:\solr-9.10.1\bin
solr start
```
Solr runs at: `http://localhost:8983/solr`

### Step 2 — Create Collection & Index Data
```cmd
solr create -c movies
solr post -c movies C:\solr-data\movies.csv
```

### Step 3 — Install Flask
```cmd
pip install flask requests
```

### Step 4 — Run the Web App
```cmd
cd C:\solr-data
python app.py
```
App runs at: `http://localhost:5000`

---

## 🔍 Features

- **Full-text search** across title, genre, director, description
- **Genre facets** — clickable sidebar filters by category
- **Sorting** — by rating (high/low) or year (newest/oldest)
- **Term highlighting** — matched keywords highlighted in results
- **Pagination** — 5 results per page
- **Responsive dark UI** — cinema-themed design

---

## 🔎 Solr Queries Demonstrated

| Query Type | Example |
|---|---|
| All documents | `q=*:*` |
| Field search | `q=title:Inception` |
| Boolean | `q=genre:Action AND rating:[8 TO 10]` |
| Filter query | `fq=genre:Sci-Fi` |
| Sort | `sort=rating desc` |
| Faceting | `facet=true&facet.field=genre` |
| Highlighting | `hl=true&hl.fl=description` |

---

## 👨‍💻 Developed By

**[Hasan Anser]**
BSCS-13AB — CS-347 Information Retrieval
Instructor: Dr. Khurram Shahzad
Date: 8th May 2026
