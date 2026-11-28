"""Render the focused Grace Curtis Semrush evidence from the workbook transcription."""
from collections import Counter
from html import escape
import json
from statistics import mean


TITLE_DESTINATIONS = {
    "Frontier": "frontier",
    "Floating Hotel": "floating-hotel",
    "Idolfire": "idolfire",
    "Heaven's Graveyard": "heavens-graveyard",
}

CHART_ORDER = (
    "Author discovery", "Sapphic fantasy", "Frontier", "Idolfire", "Fantasy mystery",
    "Floating Hotel", "Heaven's Graveyard", "Cosy sci-fi", "Queer science fiction",
)

PRIORITIES = (
    "grace curtis", "grace curtis books", "grace curtis author", "grace curtis frontier",
    "floating hotel by grace curtis", "sapphic fantasy books", "cosy sci fi books",
    "fantasy mystery books",
)


def render_search_discovery(root, live_profile):
    dataset = json.loads((root / "_data/grace-curtis-keywords.json").read_text(encoding="utf-8"))
    rows = dataset["keywords"]
    by_keyword = {row["Keyword"]: row for row in rows}
    market = escape(dataset["market"])
    volume_by_category = Counter()
    for row in rows:
        volume_by_category[row["Cluster"]] += row["Monthly volume"]
    overall_volume = sum(volume_by_category.values())
    average_difficulty = mean(row["KD %"] for row in rows)
    specific_categories = {"Author discovery", *TITLE_DESTINATIONS}
    specific_volume = sum(volume_by_category[category] for category in specific_categories)
    specific_share = specific_volume / overall_volume
    chart_maximum = max(volume_by_category.values())
    sapphic = by_keyword["sapphic fantasy books"]

    def chart_row(category):
        volume = volume_by_category[category]
        category_type = "search-specific" if category in specific_categories else "search-genre"
        return (f'<li class="{category_type}"><span>{escape(category)}</span>'
                f'<span class="search-bar" aria-hidden="true"><span style="--search-width:{volume/chart_maximum:.4%}"></span></span>'
                f'<strong>{volume:,}</strong></li>')

    def priority_row(keyword):
        row = by_keyword[keyword]
        text = escape(row["Proposed destination"])
        cluster = row["Cluster"]
        anchor = TITLE_DESTINATIONS.get(cluster)
        if cluster == "Author discovery":
            anchor = "about"
        if cluster in {"Sapphic fantasy", "Cosy sci-fi", "Fantasy mystery"}:
            anchor = "mood-selector"
        return (f'<tr><th scope="row">{escape(keyword)}</th><td>{row["Monthly volume"]:,}</td>'
                f'<td>{row["KD %"]:.0%}</td><td>{escape(row["Intent"])}</td>'
                f'<td><a href="{live_profile}#{anchor}">{text}</a></td></tr>')

    metrics = (
        (len(rows), "Selected keywords"),
        (f"{overall_volume:,}", f"Combined estimated monthly {market} searches"),
        (f"{average_difficulty:.1%}", "Mean keyword difficulty"),
        (market, "Research market"),
    )
    metric_html = "".join(f'<div><dt>{label}</dt><dd>{value}</dd></div>' for value, label in metrics)
    bars = "\n".join(chart_row(category) for category in CHART_ORDER)
    priority = "\n".join(priority_row(keyword) for keyword in PRIORITIES)
    return f"""
<section class="search-discovery" aria-labelledby="search-intent">
  <h3 id="search-intent">The paths readers take.</h3>
  <p>Understanding how readers search for authors, books and imagined worlds helped me identify opportunities to connect existing search interest with a more personalised discovery experience.</p>
  <p class="meta">Semrush estimates · UK · 28 November 2026</p>
  <dl class="search-metrics">{metric_html}</dl>
  <figure class="search-chart" aria-labelledby="search-chart-title">
    <figcaption id="search-chart-title">Estimated monthly UK searches by category</figcaption>
    <p class="search-legend"><span class="search-specific">Author and book terms</span><span class="search-genre">Genre terms</span></p>
    <ul role="list">{bars}</ul>
  </figure>
  <h4>Three routes to discovery</h4>
  <div class="strategy-definitions">
    <div><h5>Readers who know the author</h5><p>“Grace Curtis”, “Grace Curtis author” and “Grace Curtis books” lead to the <a href="{live_profile}">introduction</a>, <a href="{live_profile}#about">biography</a> and <a href="{live_profile}#books">complete bibliography</a>.</p></div>
    <div><h5>Readers who know the book</h5><p>“Grace Curtis Frontier”, “Floating Hotel by Grace Curtis”, “Idolfire Grace Curtis” and “Heaven’s Graveyard Grace Curtis” map to <a href="{live_profile}#books">book features and publisher links</a>.</p></div>
    <div><h5>Readers looking for their next read</h5><p>“Sapphic fantasy books”, “cosy sci-fi books” and “fantasy mystery books” map to the <a href="{live_profile}#mood-selector">mood guide</a> and genre-specific hooks, with future editorial content as an option.</p></div>
  </div>
  <p>The research helps clarify which parts of the existing experience to make easy to find. Descriptive headings and specific hooks can answer these searches in natural language.</p>
  <h4 id="priority-keywords">Priority keyword opportunities</h4>
  <p>Priorities reflect relevance, intent and estimated difficulty alongside volume.</p>
  <div class="search-table-scroll" role="region" aria-labelledby="priority-keywords" tabindex="0">
    <table class="search-table">
      <thead><tr><th scope="col">Keyword</th><th scope="col">UK searches/month</th><th scope="col">KD</th><th scope="col">Intent</th><th scope="col">Proposed destination</th></tr></thead>
      <tbody>{priority}</tbody>
    </table>
  </div>
  <p class="search-key">Semrush intent codes · I informational, T transactional, C commercial, N navigational. KD means estimated keyword difficulty.</p>
  <h4>What the research suggests</h4>
  <dl class="strategy-definitions">
    <div><dt>Existing author interest</dt><dd>About {specific_share:.0%} of the combined volume ({specific_volume:,} of {overall_volume:,}) relates to Grace’s name or a book title. That supports prioritising the intro, bibliography and individual titles. The unqualified name can include searches for other people.</dd></div>
    <div><dt>Sapphic fantasy discovery</dt><dd>“Sapphic fantasy books” is the strongest selected non-branded term at {sapphic["Monthly volume"]} estimated searches per month and {sapphic["KD %"]:.0%} KD. It supports <cite>Idolfire</cite>’s genre positioning.</dd></div>
    <div><dt>Niche reading experiences</dt><dd>Cosy sci-fi ({volume_by_category["Cosy sci-fi"]}) and fantasy mystery ({volume_by_category["Fantasy mystery"]}) show modest estimated demand within this selection. The mood guide gives those experiences distinct entry points.</dd></div>
    <div><dt>Alternative discovery channels</dt><dd>The selected queer science fiction terms have zero estimated volume. Semrush returned no results for “fantasy books for gamers”, so it has no assigned metrics and is excluded from the chart. Social, community and editorial routes could still be explored for both groups.</dd></div>
  </dl>
  <p><a href="../../assets/downloads/Grace_Curtis_Keyword_Research.xlsx" download>Download the keyword research</a><br>{len(rows)} selected keywords, search intent, keyword difficulty and content mapping.</p>
  <details id="search-methodology"><summary>Research methodology and limitations</summary>
    <p>Semrush Keyword Magic Tool · United Kingdom database · 28 November 2026 · Broad match. The workbook reconstructs a focused selection from recorded Semrush results across author, book and genre searches. Filters varied between some searches.</p>
    <p>The analysis retains relevant zero estimates and excludes misleading terms such as “cosy fantasy” and “fantasy murder mystery” where they misdescribe the novels.</p>
    <ul><li>Combined volume sums estimates across selected queries. It does not count unique readers or predict traffic.</li>
    <li>Keyword difficulty is a third-party estimate.</li>
    <li>These estimates alone cannot validate the reader personas.</li>
    <li>Ranking and traffic improvements have yet to be demonstrated.</li></ul>
  </details>
</section>
"""
