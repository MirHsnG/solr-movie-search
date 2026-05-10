from flask import Flask, render_template, request
import requests

app = Flask(__name__)

SOLR_URL = "http://localhost:8983/solr/movies"

@app.route("/", methods=["GET"])
def index():
    query = request.args.get("q", "*:*") or "*:*"
    genre_filter = request.args.get("genre", "")
    sort_by = request.args.get("sort", "")
    page = int(request.args.get("page", 1))
    rows = 5
    start = (page - 1) * rows

    params = {
        "q": query,
        "wt": "json",
        "rows": rows,
        "start": start,
        "hl": "true",
        "hl.fl": "description,title",
        "hl.simple.pre": "<mark>",
        "hl.simple.post": "</mark>",
        "facet": "true",
        "facet.field": "genre",
    }

    if genre_filter:
        params["fq"] = f"genre:{genre_filter}"

    if sort_by == "rating_desc":
        params["sort"] = "rating desc"
    elif sort_by == "rating_asc":
        params["sort"] = "rating asc"
    elif sort_by == "year_desc":
        params["sort"] = "year desc"
    elif sort_by == "year_asc":
        params["sort"] = "year asc"

    results = []
    highlights = {}
    facets = {}
    total = 0
    error = None

    try:
        response = requests.get(f"{SOLR_URL}/select", params=params, timeout=5)
        data = response.json()
        results = data["response"]["docs"]
        total = data["response"]["numFound"]
        highlights = data.get("highlighting", {})
        raw_facets = data.get("facet_counts", {}).get("facet_fields", {}).get("genre", [])
        # Convert flat list to dict
        facets = {raw_facets[i]: raw_facets[i+1] for i in range(0, len(raw_facets), 2) if raw_facets[i+1] > 0}
    except Exception as e:
        error = f"Could not connect to Solr: {e}"

    total_pages = (total + rows - 1) // rows

    return render_template(
        "index.html",
        results=results,
        highlights=highlights,
        facets=facets,
        query=query if query != "*:*" else "",
        genre_filter=genre_filter,
        sort_by=sort_by,
        total=total,
        page=page,
        total_pages=total_pages,
        error=error,
    )

if __name__ == "__main__":
    app.run(debug=True, port=5000)
