"""Generate the Grace Curtis case study and archived portfolio prototype."""
import json
from html import escape

from grace_curtis_search import render_search_discovery

author = "https://www.hachette.co.uk/contributor/grace-curtis/"
interview = "https://hodderscape.co.uk/blogs/exclusive-author-content/grace-curtis-on-writing-characters-and-creating-different-worlds"
journalism = "https://www.eurogamer.net/someone-should-make-a-game-about-blackwater-dam"
imprint = "https://hodderscape.co.uk/collections/author-grace-curtis"

live_profile = "https://mosambrook-ai.github.io/Grace-Curtis-Author-Profile/"

portrait_credit = "© Nicky Ebbage 2022"


def page(title, desc, prefix, nav, content, script, metadata):
    return f"""<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
{metadata}<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<meta property="og:type" content="website"><meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}"><meta name="twitter:card" content="summary">
<link rel="stylesheet" href="{prefix}project.css">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;600;700&amp;family=Fraunces:ital,wght@0,500;1,500&amp;display=swap">
<script defer src="{prefix}{script}"></script></head>
<body><a class="skip" href="#main">Skip to content</a><div class="shell">
<nav aria-label="Main">{nav}</nav><main id="main" tabindex="-1">{content}</main>
<footer class="site-footer"><span class="meta">Independent portfolio concept by Mollie Sambrook</span><a href="#main">Back to top ↑</a></footer>
</div></body></html>
"""


def book_article(book, prefix):
    title = escape(book["title"])
    cover = book["cover"]
    return (f'<article class="book" id="{book["id"]}" data-reason="{escape(book["reason"])}">'
            f'<img class="book-cover" src="{prefix}covers/{book["id"]}.webp" width="{cover["width"]}" height="{cover["height"]}" loading="lazy" decoding="async" alt="UK hardback cover of {title} by Grace Curtis">'
            f'<div><p class="kicker">{escape(book["genre"])}</p><h3 tabindex="-1">{title}</h3>'
            f'<p class="meta">UK hardback · Published {book["date"]}</p>'
            f'<p><strong>{escape(book["hook"])}</strong></p><p>{escape(book["copy"])}</p>'
            f'<p class="meta">{escape(book["themes"])}</p>'
            f'<a href="{book["url"]}">Explore {title} at Hachette UK</a></div></article>')


def chapter(number, slug, title, content):
    return (f'<details class="chapter" id="{slug}" name="project-chapters">'
            f'<summary><span class="chapter-number">{number:02d}</span><span class="chapter-title">{title}</span></summary>'
            f'<div class="chapter-panel">{content}</div></details>')


def source(title, url, claims):
    return f'<li><a href="{url}">{title}</a> · 26 November 2026 · {claims}</li>'


def research_asset(prefix, filename, description, width, height):
    path = prefix + "research/" + filename
    return (f'<figure class="research-asset"><a href="{path}">'
            f'<img src="{path}" width="{width}" height="{height}" loading="lazy" decoding="async" alt="{escape(description)}"></a>'
            f'<figcaption>{escape(description)} · <a href="{path}">View full size</a></figcaption></figure>')



def render_grace_curtis(root, route, site):
    books = json.loads((root / "_data/grace-curtis-books.json").read_text(encoding="utf-8"))
    case_assets = "../../assets/grace-curtis/"
    profile_assets = "../" + case_assets
    mood_order = (2, 1, 0, 3)
    choices = "".join(
        f'<button type="button" data-book="{book["id"]}" aria-pressed="false">'
        f'<img src="{profile_assets}illustrations/{book["illustration"]}.webp" width="480" height="480" alt="">'
        f'{escape(book["mood"])}</button>'
        for book in (books[index] for index in mood_order)
    )
    profile = f"""
    <div class="archive-notice"><p><strong>Archived portfolio prototype.</strong> This earlier version documents the reading-guide design.</p>
    <a href="{live_profile}">Open the current author site</a></div>
    <header class="masthead profile-hero">
      <div><p class="kicker">Independent author discovery concept</p><h1>Grace Curtis</h1>
      <p class="lead">Worlds worth getting lost in.</p>
      <p>Grace Curtis is a science fiction and fantasy writer from Newcastle upon Tyne. Her novels take readers from a climate-ravaged Earth to a hotel travelling between worlds and into landscapes marked by ruined civilisations.</p>
      <a class="action" href="#reading-guide">Find your first Grace Curtis book</a></div>
      <figure class="author-portrait"><img src="{profile_assets}grace-curtis-portrait.webp" width="600" height="600" fetchpriority="high" alt="Grace Curtis seated with her chin resting on her hand">
      <figcaption>{portrait_credit}</figcaption></figure>
    </header>
    <section class="editorial" id="reading-guide"><h2>Where should I start?</h2>
    <div class="mood-guide" hidden>
      <div class="mood-panel">
        <h3>What are you in the mood for?</h3>
        <div class="moods" role="group" aria-label="Choose a reading mood">{choices}</div>
        <a href="#books">Browse all four books</a>
      </div>
      <div class="mood-panel recommendation">
        <p class="kicker">Your next read</p>
        <p class="mood-prompt">Choose a mood to find your first Grace Curtis book.</p>
        <img class="recommendation-art" src="{profile_assets}illustrations/compass.webp" width="480" height="480" alt="">
        <div class="mood-result" hidden>
          <h3 class="recommendation-title" tabindex="-1"></h3>
          <p class="recommendation-copy"></p>
          <a class="action recommendation-link" href="#books"></a>
          <button class="mood-reset" type="button">Pick another mood</button>
        </div>
      </div>
    </div>
    <div class="book-gallery" id="books"><h2 tabindex="-1">All four books</h2>
    <div class="books">{''.join(book_article(book, profile_assets) for book in books)}</div></div></section>
    <section class="editorial" id="beyond"><img class="about-illustration" src="{profile_assets}illustrations/compass-heather.webp" width="320" height="320" alt="" loading="lazy"><h2>The worlds beyond the page.</h2>
    <p>In a Hodderscape Q&amp;A, Curtis describes how imagining people encountering the remains of Roman Britain helped shape <cite>Idolfire</cite>. She also recalls pitching its journey as a shift from the exploratory feel of <cite>Breath of the Wild</cite> towards the atmosphere of <cite>Dark Souls</cite>. That account offers a way into her approach to invented places.</p>
    <p>Her games writing offers another point of entry. A Eurogamer piece about Blackwater Dam considers a real landscape as the setting for a game.</p>
    <ul><li><a href="{interview}">Read the Hodderscape Q&amp;A</a></li>
    <li><a href="{journalism}">Read the Blackwater Dam piece at Eurogamer</a></li>
    <li><a href="{author}">Grace Curtis at Hachette UK</a></li><li><a href="{imprint}">Browse her books at Hodderscape</a></li></ul>
    </section>"""
    profile_html = page(
        "Grace Curtis | Archived Portfolio Prototype",
        "An archived version of Mollie Sambrook’s Grace Curtis reading-guide prototype.",
        profile_assets, f'<a href="../">Project case study</a><a href="{live_profile}">Live author site</a>', profile, "reading.js",
        '<meta name="robots" content="noindex,follow">')

    sources = [
        source("Grace Curtis · Hachette UK contributor profile", author, "Newcastle upon Tyne and four-novel bibliography."),
        source("Hodderscape · Grace Curtis Q&A", interview, "Hiking and climbing, gaming journalism bio, and Curtis’s account of post-Roman Britain, Breath of the Wild and Dark Souls as Idolfire influences."),
        source("Hodderscape · Grace Curtis", imprint, "UK imprint’s author collection."),
        *(source(f'{b["title"]} · Hachette UK', b["url"], f'UK hardback on-sale date ({b["date"]}), genre and synopsis.') for b in books),
        source("Eurogamer · Someone should make a game about: Blackwater Dam", journalism, "Original games feature and Grace Curtis byline."),
    ]


    def strategy_feature(name):
        fragment = root / "_content/cases/grace-curtis" / f"{name}.html"
        return (fragment.read_text(encoding="utf-8")
                .replace("{{CASE_ASSETS}}", case_assets)
                .replace("{{LIVE_PROFILE}}", live_profile))

    mind_map = strategy_feature("mind-map")
    journey = strategy_feature("reader-journey")
    editorial_approach = strategy_feature("editorial-approach")
    measurement = strategy_feature("measurement")
    search_discovery = render_search_discovery(root, live_profile)
    search_audit = strategy_feature("search-audit")
    readers = strategy_feature("personas")
    comparable_sites = strategy_feature("comparable-author-sites")
    direction = strategy_feature("design")
    evidence = strategy_feature("evidence")


    design_archive = f"""
    <details id="creative-mockups"><summary>Creative direction mockups</summary>
    {research_asset(case_assets, "hero-mockup.webp", f"Golden-hour hero mockup · Portrait {portrait_credit}", 1400, 788)}
    {research_asset(case_assets, "selector-mockup.webp", "Mood selector mockup showing the choices and an Idolfire recommendation", 1400, 717)}
    </details>"""

    def screenshot(name, caption, width, height):
        image = f"{case_assets}{name}.jpg"
        return (f'<figure id="{name}"><a href="{image}">'
                f'<img src="{image}" width="{width}" height="{height}" loading="lazy" alt="{escape(caption)}"></a>'
                f'<figcaption>{escape(caption)}</figcaption></figure>')

    hero_views = (
        screenshot("profile-desktop", f"Live author hero on desktop · Portrait {portrait_credit}", 1440, 655)
        + screenshot("profile-mobile", f"Live author hero on a 390 px phone · Portrait {portrait_credit}", 390, 844)
    )
    guide_views = (
        screenshot("selector-start", "Live illustrated reading guide with four mood choices and a direct catalogue link", 800, 636)
        + screenshot("selector-idolfire", "Live Idolfire recommendation after choosing a slow-burn sapphic romance", 800, 467)
    )
    earlier_guide = screenshot("selector-before", "Text-only mood buttons in the original portfolio prototype, rendered from revision 21ea9da", 1440, 330)
    mobile_result = screenshot("selector-mobile", "Live mobile recommendation after taking the optional second-question route", 350, 519)
    author_detail = screenshot("profile-about", "Live About Grace section with the standalone painted heather sprig", 1440, 663)
    campaign = strategy_feature("campaign")
    interview_campaign = strategy_feature("interview-campaign")
    metadata = (f'<link rel="canonical" href="{site}{route}">'
                f'<meta property="og:url" content="{site}{route}">'
                f'<meta property="og:image" content="{live_profile}images/grace-curtis-share.jpg">')
    worlds = (
        ("frontier", "Frontier", "A lone traveller above copper plains at sunset"),
        ("floating-hotel", "Floating Hotel", "A warmly lit hotel drifting among stars"),
        ("idolfire", "Idolfire", "Two travellers approaching moonlit ruins"),
        ("heavens-graveyard", "Heaven’s Graveyard", "A lantern lighting an arch into a buried city"),
    )
    plates = "".join(
        f'<figure class="atlas-plate atlas-plate--{slug}"><img src="{case_assets}atlas/{slug}.webp" '
        f'width="360" height="450" decoding="async" alt="{description}">'
        f'<figcaption>{title}</figcaption></figure>'
        for slug, title, description in worlds
    )
    case = f"""
    <header class="atlas-hero">
      <div class="atlas-intro">
        <div class="atlas-copy">
          <p class="kicker">Project 02 / Author marketing</p>
          <p class="atlas-author">Grace Curtis</p>
          <h1><span>Worlds worth</span> <span>getting lost in.</span></h1>
          <p class="lead">An author discovery experience bringing together literary storytelling, audience research and creative strategy.</p>
          <p class="atlas-description">From an original author interview to an interactive reading guide and an illustrated promotional campaign, this project explores how readers discover the person behind the books and the worlds within them.</p>
          <div class="atlas-actions">
            <a class="action" href="{live_profile}">Visit the live author site</a>
            <a href="#chapters">Explore the case study</a>
          </div>
        </div>
        <div class="atlas-plates">{plates}</div>
      </div>
      <ul class="atlas-deliverables" aria-label="Project deliverables" role="list">
        <li><span>04</span> Illustrated book worlds</li>
        <li><span>01</span> Original author interview</li>
        <li><span>01</span> Interactive reading guide</li>
        <li><span>02</span> Proposed campaign series</li>
      </ul>
    </header>"""
    case += '<section class="editorial" id="chapters"><h2>Case study</h2>'
    case += '<ul class="case-jump-links"><li><a href="#creating-the-experience">Live experience and development</a></li><li><a href="#in-conversation-with-grace-curtis">Original interview</a></li><li><a href="#find-your-next-world">Campaign proposal</a></li><li><a href="#project-status">Project status</a></li></ul>'
    case += chapter(1, "finding-the-story", "Finding the story", f"""
    <p>I developed an author profile for Grace Curtis that helps new readers choose where to start with her four novels. I used public reader discussions and publisher material to write distinct hooks for each book, then turned those hooks into an illustrated mood selector.</p>
    <p><strong>Audience</strong> · New and genre-adjacent readers encountering Curtis through bookselling, editorial or social discovery.</p>
    <p><strong>Role and scope</strong> · Independent research, positioning, copy, creative direction and site implementation. The <a href="#creating-the-experience">live experience</a> includes the reading guide and my original interview with Grace. See <a href="#project-status">project status</a> for research and promotion still to do.</p>
    {journey}
    <details><summary>Original strategy mind map</summary>{mind_map}</details>""")
    case += chapter(2, "understanding-the-author", "Understanding the author", f"""
    {editorial_approach}
    <details id="research-sources"><summary>Research source register</summary><ul class="sources">{''.join(sources)}</ul></details>""")
    case += chapter(3, "finding-the-readers", "Finding the readers", f"""
    {readers}
    {comparable_sites}
    {search_discovery}
    <p><a href="#seo-plan">Technical SEO audit and indexing checks</a></p>""")
    case += chapter(4, "creating-the-experience", "Creating the experience", f"""
    <h3 id="live-author-experience">The live author experience</h3>
    <p>I gave readers two clear routes into Grace’s catalogue, an illustrated recommendation and a direct path to all four novels.</p>
    <ul class="case-jump-links">
    <li><a class="action" href="{live_profile}">Visit the live author site</a></li>
    <li><a href="{live_profile}#mood-selector">Try the illustrated guide</a></li>
    <li><a href="{live_profile}#books">Browse all four novels</a></li></ul>
    <div class="live-hero-screenshots">{hero_views}</div>
    <h3 id="reading-guide-development">From text choices to illustrated recommendations</h3>
    <ol class="development-steps">
    <li><strong>Text-only guide.</strong> The first prototype tested a short route from a reading mood to a title. The buttons made the interaction concrete before I invested in a visual system.</li>
    <li><strong>Illustrated choices.</strong> I paired a campfire, coupe glass, trail marker and stone arch with specific hooks to help readers distinguish the four moods at a glance.</li>
    <li><strong>Recommendation and next step.</strong> Each choice returns a reason to start with one book and a link to its gallery card. The optional second question gives undecided readers another way in. The gallery keeps book comparison and publisher links available independently.</li>
    <li><strong>Phone layout.</strong> I stacked the hero and selector content, kept the portrait credit visible, and gave long answers room to wrap. The layout keeps the choice and next action readable on a narrow screen.</li>
    </ol>
    <div class="guide-screenshots">{guide_views}</div>
    <details id="development-screenshots"><summary>Earlier guide and mobile recommendation</summary>
    <div class="live-hero-screenshots">{earlier_guide}{mobile_result}</div>
    <p><a href="profile/">Open the archived portfolio prototype</a></p></details>
    {direction}
    <p>I used a golden-hour moorland backdrop, the credited author portrait and AI-assisted gouache accents to give the profile personality at its first point of contact.</p>
    {design_archive}
    <section aria-labelledby="in-conversation-with-grace-curtis">
    <h3 id="in-conversation-with-grace-curtis">The original interview</h3>
    <p>I prepared the Q&amp;A under the working title <cite>A World Worth Walking Through</cite>. It appears on the live author site as <a href="{live_profile}#conversation">In conversation with Grace</a>, with my byline and Grace’s three answers. The Hodderscape Q&amp;A in the <a href="#research-sources">source register</a> is separate background research.</p>
    <ul>
    <li><strong>Countryside walks.</strong> I opened with Grace’s favourite-walk answer. Her account of a hill walk and a possible waterfall gives the moorland a personal connection. I used painted heather to carry the landscape into the bio.</li>
    <li><strong>A moment beyond the blurb.</strong> Grace chose a scene about shelling peas in <cite>Heaven’s Graveyard</cite>. I selected her broad bean line as the pull quote and paired it with a painted pod to give the humour room on the page.</li>
    <li><strong>A research rabbit hole.</strong> I kept her answer about the Spartans last. It closes the conversation on her curiosity and point of view.</li>
    </ul>
    <p>I lightly copy-edited for typos and punctuation while retaining Grace’s phrasing, humour and qualifications. The historical details remain in her attributed answers.</p>
    <details id="original-interview-excerpts"><summary>Original questions and selected answers</summary>
    <p>Questions by Mollie Sambrook. Excerpts from Grace Curtis’s answers, reproduced with permission.</p>
    <h4>If you took me on a favourite walk, where would you make me stop, and what would you point out?</h4>
    <blockquote><p>I’d take you up the side of a hill (sorry) […]</p></blockquote>
    <h4>Is there a tiny queer moment in one of your books that you’re especially fond of, the sort of thing that would never make it into the blurb?</h4>
    <blockquote><p>Without giving too much away, there’s a moment in <cite>Heaven’s Graveyard</cite> where someone describes another character shelling peas in the most down-bad way possible. I remain very happy with it (and think about it every time I’m shelling peas). Let us meditate together on the inherent lesbianism of the broad bean.</p></blockquote>
    <h4>What’s the most niche thing you’ve learned for a book that you’re still waiting for someone to ask you about?</h4>
    <blockquote><p>I’m obsessed with the fact that the Spartan military had, as far as we can tell, a slightly below-average record of wins and losses in ancient Greek battles (even if you control for naval battles, which they were famously bad at).</p></blockquote>
    <p><a href="{live_profile}#conversation">Read the full original interview</a></p>
    </details>
    <details><summary>Botanical detail on the live site</summary>{author_detail}</details>
    </section>""")
    case += chapter(5, "beyond-the-profile", "Beyond the profile", f"""
    {strategy_feature("campaign-film")}
    {campaign}
    {strategy_feature("campaign-rollout")}
    {interview_campaign}
    <section aria-labelledby="project-status">
    <h3 id="project-status">Project status</h3>
    <dl class="project-status">
    <dt>Implemented and live</dt><dd>Author hero, illustrated selector, optional second question, four-book gallery, bio and original interview.</dd>
    <dt>Interview material</dt><dd>Grace’s replies were received, edited and published on the author site. The full Q&amp;A is on the author site. Selected answers are reproduced here with permission.</dd>
    <dt>Author review and permissions</dt><dd>A selected games-writing link on the standalone profile awaits Grace’s selection or approval. Grace has approved use of the creative materials on her author profile. Wider promotional use still needs approval. This is an independent portfolio project.</dd>
    <dt>Proposed promotion</dt><dd>Find Your Next World includes the completed V3 film, four concept illustrations, a six-slide carousel and proposed captions. A World Worth Walking Through adds three illustrated interview cards for portfolio review. The campaign has yet to launch or be measured.</dd>
    <dt>Planned validation</dt><dd>Mobile usability, referral performance and search visibility are still to be measured.</dd></dl>
    </section>
    <div class="features">{search_audit}

    {measurement}</div>""")
    case += '</section>' + evidence
    case_html = page(
        "Worlds worth getting lost in. | Grace Curtis · The Art of Being Noticed",
        "An independent author-marketing case study covering editorial research, an original interview and a live illustrated reading guide.", case_assets,
        f'<a href="../../#work">Back to portfolio work</a><a href="#chapters">Case study chapters</a><a href="{live_profile}">Live author site</a>', case, "chapters.js", metadata)
    return {name: "\n".join(line.rstrip() for line in html.split("\n"))
            for name, html in (("index.html", case_html), ("profile/index.html", profile_html))}
