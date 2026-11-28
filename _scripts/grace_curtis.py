"""Generate the Grace Curtis case study and archived portfolio prototype."""
import json
from html import escape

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


def hero(label, title, content, prefix):
    return f"""<header class="masthead"><div><p class="kicker">{label}</p>
<h1>{title}</h1>{content}</div><img class="masthead-image" src="{prefix}moorland.webp" width="1536" height="1024" fetchpriority="high" decoding="async" alt="A stone wall crossing moorland at dusk beneath a blue and amber sky"></header>"""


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
        return fragment.read_text(encoding="utf-8").replace("{{CASE_ASSETS}}", case_assets)

    mind_map = strategy_feature("mind-map")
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
    slides = [
        ("Which Grace Curtis book should you read first?", "Choose by the kind of world you want to spend time in.", ""),
        *((b["title"], b["hook"],
           f'<img src="{case_assets}covers/{b["id"]}.webp" width="{b["cover"]["width"]}" height="{b["cover"]["height"]}" loading="lazy" alt="UK hardback cover of {escape(b["title"])}">')
          for b in books),
        ("Find your first book.", "Explore all four reading routes in the author profile.", ""),
    ]
    storyboard = "".join(
        f'<article class="slide"><p class="kicker">Slide {i:02d} / 06</p><h3>{escape(title)}</h3><p>{escape(copy)}</p>{art}</article>'
        for i, (title, copy, art) in enumerate(slides, 1)
    )
    metadata = (f'<link rel="canonical" href="{site}{route}">'
                f'<meta property="og:url" content="{site}{route}">'
                f'<meta property="og:image" content="{live_profile}images/grace-curtis-share.jpg">')
    case = hero("Project 02 / Author marketing / Independent concept", "Worlds worth getting lost in.",
                '<p class="lead">An author discovery experience for Grace Curtis.</p>'
                '<p>An independent concept by Mollie Sambrook covering audience research, editorial copywriting, visual identity and interactive book discovery.</p>'
                f'<a class="action" href="{live_profile}">Visit the live author site</a>', case_assets)
    case += '<section class="editorial" id="chapters"><h2>Case study</h2>'
    case += '<ul class="case-jump-links"><li><a href="#creating-the-experience">Live experience and development</a></li><li><a href="#in-conversation-with-grace-curtis">Original interview</a></li><li><a href="#project-status">Project status</a></li></ul>'
    case += chapter(1, "finding-the-story", "Finding the story", f"""
    <p>I developed an author profile for Grace Curtis that helps new readers choose where to start with her four novels. I used public reader discussions and publisher material to write distinct hooks for each book, then turned those hooks into an illustrated mood selector.</p>
    <p><strong>Objective</strong> · Help new readers choose a first book and reach its UK publisher page with confidence.</p>
    <p><strong>Audience</strong> · New and genre-adjacent readers encountering Curtis through bookselling, editorial or social discovery.</p>
    <p><strong>Role and scope</strong> · Independent research, positioning, copy, creative direction and site implementation. The <a href="#creating-the-experience">live experience</a> includes the reading guide and my original interview with Grace. See <a href="#project-status">project status</a> for research and promotion still to do.</p>{mind_map}""")
    case += chapter(2, "understanding-the-author", "Understanding the author", f"""
    <h3>Intimate stories in expansive worlds.</h3>
    <p>My proposed positioning connects speculative places with human relationships. The books offer different kinds of travel and discovery, with romance, found family or memory giving readers a reason to care about where the journey leads.</p>
    <ul><li><strong>Literary identity and genre</strong> · The publisher describes Curtis as a writer from Newcastle upon Tyne. Her work spans queer science fiction and sapphic fantasy.</li>
    <li><strong>Influences</strong> · Curtis connects <cite>Idolfire</cite> with post-Roman Britain and open-world games in her <a href="{interview}">Hodderscape Q&amp;A</a>. My <a href="#in-conversation-with-grace-curtis">original interview</a> is a separate source.</li>
    <li><strong>Recurring themes</strong> · A preliminary editorial reading identifies exploration, relationships and the histories places carry.</li>
    <li><strong>Journalism and interests</strong> · Games writing, hiking and climbing provide subjects for further editorial exploration.</li>
    <li><strong>Tone</strong> · The proposed editorial voice is observant, warm and specific, with room for mystery.</li></ul>
    <details id="research-sources"><summary>Research source register</summary><ul class="sources">{''.join(sources)}</ul></details>""")
    case += chapter(3, "finding-the-readers", "Finding the readers", f"""
    {readers}
    <p>For the proposed search queries and how I would evaluate them, see <a href="#search-intent">Search intent and indexing</a>.</p>
    {comparable_sites}""")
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
    <li><strong>The Cheviots.</strong> I opened with Grace’s favourite-walk answer. Her account of Murder Cleugh and a possible waterfall gives the moorland a personal connection. I used painted heather to carry the landscape into the bio.</li>
    <li><strong>A moment beyond the blurb.</strong> Grace chose a scene about shelling peas in <cite>Heaven’s Graveyard</cite>. I selected her broad bean line as the pull quote and paired it with a painted pod to give the humour room on the page.</li>
    <li><strong>A research rabbit hole.</strong> I kept her answer about the Spartans last. It closes the conversation on her curiosity and point of view.</li>
    </ul>
    <p>I lightly copy-edited for typos and punctuation while retaining Grace’s phrasing, humour and qualifications. The historical details remain in her attributed answers.</p>
    <details id="original-interview-excerpts"><summary>Original questions and selected answers</summary>
    <p>Questions by Mollie Sambrook. Excerpts from Grace Curtis’s answers, reproduced with permission.</p>
    <h4>If you took me on a favourite walk, where would you make me stop, and what would you point out?</h4>
    <blockquote><p>I’d take you up the side of a hill (sorry) in the Cheviots and show you Murder Cleugh, named for an ’orrid murder that occurred there some 400 years ago.</p></blockquote>
    <h4>Is there a tiny queer moment in one of your books that you’re especially fond of, the sort of thing that would never make it into the blurb?</h4>
    <blockquote><p>Without giving too much away, there’s a moment in <cite>Heaven’s Graveyard</cite> where someone describes another character shelling peas in the most down-bad way possible. I remain very happy with it (and think about it every time I’m shelling peas). Let us meditate together on the inherent lesbianism of the broad bean.</p></blockquote>
    <h4>What’s the most niche thing you’ve learned for a book that you’re still waiting for someone to ask you about?</h4>
    <blockquote><p>I’m obsessed with the fact that the Spartan military had, as far as we can tell, a slightly below-average record of wins and losses in ancient Greek battles (even if you control for naval battles, which they were famously bad at).</p></blockquote>
    <p><a href="{live_profile}#conversation">Read the full original interview</a></p>
    </details>
    <details><summary>Botanical detail on the live site</summary>{author_detail}</details>
    </section>""")
    case += chapter(5, "beyond-the-profile", "Beyond the profile", f"""
    <section aria-labelledby="project-status">
    <h3 id="project-status">Project status</h3>
    <dl class="project-status">
    <dt>Implemented and live</dt><dd>Author hero, illustrated selector, optional second question, four-book gallery, bio and original interview.</dd>
    <dt>Interview material</dt><dd>Grace’s replies were received, edited and published on the author site. The full Q&amp;A is on the author site. Selected answers are reproduced here with permission.</dd>
    <dt>Author review and permissions</dt><dd>A selected games-writing link on the standalone profile awaits Grace’s selection or approval. Reuse of interview excerpts in promotion also needs approval. This is an independent portfolio project.</dd>
    <dt>Proposed promotion</dt><dd>The existing social carousel remains a concept. Distribution and campaign results are unverified.</dd>
    <dt>Planned validation</dt><dd>Mobile usability, referral performance and search visibility are still to be measured.</dd></dl>
    </section>
    <div class="features"><details id="search-intent"><summary>Search intent and indexing</summary>
    <p id="seo-plan">The live author site has a descriptive title, meta description and social share image. It has no robots noindex directive and no canonical tag. The portfolio case study has a self-referencing canonical and no noindex directive. The archived portfolio profile declares <code>noindex,follow</code>. These are metadata observations. Indexing and search performance have yet to be verified.</p>
    <ul><li><strong>Author discovery</strong> · “Grace Curtis” and “Grace Curtis books” map to the introduction and catalogue.</li>
    <li><strong>Title-led</strong> · Individual book titles, qualified with the author’s name where useful, map to the book cards and publisher links.</li>
    <li><strong>Choice-led</strong> · “Which Grace Curtis book to read first” maps to the mood selector.</li>
    <li><strong>Genre-led</strong> · Queer science fiction, sapphic fantasy and cosy science fiction remain hypotheses to validate before developing discovery content.</li></ul></details>
    <details id="carousel"><summary>Social carousel storyboard</summary><p>Six designed concept slides for a potential author-discovery campaign.</p><div class="slides">{storyboard}</div></details>
    <details id="measurement"><summary>Measurement and usability plan</summary>
    <ul><li><strong>Profile visits and referrals</strong> · Compare entrances and tagged referrals by source.</li><li><strong>Guide interaction</strong> · Record mood selections, individual book selections and outbound publisher link clicks. Treat those clicks as intent signals.</li><li><strong>Mobile usability</strong> · Ask readers to pick a book, explain how two options differ and find publisher information using the guide. Record completion, first click, hesitation and qualitative notes.</li><li><strong>Carousel engagement</strong> · Compare saves, shares and profile referrals if the campaign is published.</li><li><strong>Organic visibility</strong> · Track impressions and relevant queries only if indexing is approved.</li></ul>
    <p>Record version, date, source, device, task or event, denominator and result for future findings. Use observation first, then test copy or ordering changes.</p></details></div>""")
    case += '</section>' + evidence
    case_html = page(
        "Worlds worth getting lost in. | Grace Curtis · The Art of Being Noticed",
        "An independent author-marketing case study covering editorial research, an original interview and a live illustrated reading guide.", case_assets,
        f'<a href="../../#work">Back to portfolio work</a><a href="#chapters">Case study chapters</a><a href="{live_profile}">Live author site</a>', case, "chapters.js", metadata)
    return {name: "\n".join(line.rstrip() for line in html.split("\n"))
            for name, html in (("index.html", case_html), ("profile/index.html", profile_html))}
