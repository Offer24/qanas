#!/usr/bin/env python3
# قناص الجديد — static site builder. Reads data/items.json, emits the site.
import json, datetime, html, os

BASE = "https://offer24.github.io/qanas"
SITE = "قناص الجديد"
DESC = "كل جديد ومميز يوميا في كل مجال: أدوات ذكاء اصطناعي، برامج، ألعاب، أغاني، كتب، طب، سيارات، عروض، افتتاحات، تريندات وأسعار، بتواريخها ومصادرها وروابطها المباشرة."

FIELDS = {
 "ai-tools":"أدوات الذكاء الاصطناعي","pc-software":"برامج الكمبيوتر","mobile":"برامج الموبايل",
 "games":"الألعاب","ar-music":"الأغاني العربية","en-music":"الأغاني الأجنبية","books":"الكتب",
 "medicine":"الطب والاكتشافات","cars":"السيارات والمركبات","deals":"الكوبونات والعروض",
 "malls":"محلات ومولات جديدة","places":"أماكن مفتتحة جديدة","reels":"تريندات الريلز",
 "faceless":"ريلز بدون وجه (AI)","products":"منتجات مبتكرة","news":"تريندات الأخبار",
 "prices-gold":"أسعار الذهب والعملات","prices-goods":"أسعار السلع","prices-raw":"أسعار المواد الخام",
}

MONTHS = ["يناير","فبراير","مارس","أبريل","مايو","يونيو","يوليو","أغسطس","سبتمبر","أكتوبر","نوفمبر","ديسمبر"]
def ardate(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} {MONTHS[d.month-1]} {d.year}"

def esc(s): return html.escape(s, quote=True)

def head(title, desc, url, img=None, extra=""):
    img = img or "assets/img/cover.jpg"
    imgabs = img if img.startswith("http") else f"{BASE}/{img}"
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{imgabs}">
<meta property="og:locale" content="ar_AR">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{imgabs}">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='0.9em' font-size='90'>🎯</text></svg>">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
<link rel="alternate" type="application/rss+xml" title="{SITE}" href="{BASE}/feed.xml">
{extra}
</head>
<body>
<header class="site-header">
  <a class="logo" href="{BASE}/">◆ {SITE}</a>
  <p class="tagline">الجديد والمميز كل يوم، في كل مجال</p>
</header>
"""

FOOT = f"""
<footer class="site-footer">
  <p>{SITE} — رصد يومي للجديد والمميز، بالتواريخ والمصادر. كل الأسعار والمواعيد منقولة عن مصادرها وتتغير دون إشعار.</p>
  <p>الصور على هذا الموقع توضيحية مولدة بالذكاء الاصطناعي، وليست لقطات أو صورا حقيقية للمنتجات أو الأحداث.</p>
  <p><a href="{BASE}/feed.xml">RSS</a> · <a href="{BASE}/sitemap.xml">خريطة الموقع</a></p>
</footer>
</body>
</html>
"""

def card(it):
    return f"""
<article class="card" data-field="{it['field']}" data-sub="{esc(it['sub'])}" data-date="{it['date']}" data-title="{esc(it['title'])}" data-tags="{esc(' '.join(it['tags']))}">
  <a href="articles/{it['slug']}.html" class="card-img"><img src="{it['img']}" alt="{esc(it['title'])}" loading="lazy"></a>
  <div class="card-body">
    <div class="card-meta"><span class="badge">{FIELDS[it['field']]}</span><span class="sub">{esc(it['sub'])}</span><time datetime="{it['date']}">{ardate(it['date'])}</time></div>
    <h2><a href="articles/{it['slug']}.html">{esc(it['title'])}</a></h2>
    <p class="blurb">{esc(it['blurb'])}</p>
    <div class="card-actions">
      <a class="btn btn-detail" href="articles/{it['slug']}.html">التفاصيل الكاملة</a>
      <a class="btn btn-src" href="{it['link']}" target="_blank" rel="noopener">الرابط المباشر ↗</a>
    </div>
  </div>
</article>"""

def build_index(items):
    today = max(i["date"] for i in items)
    chips = "".join(f'<button class="chip" data-field="{k}">{v}</button>' for k, v in FIELDS.items())
    ld = {"@context":"https://schema.org","@type":"CollectionPage","name":SITE,"description":DESC,"url":BASE+"/",
          "mainEntity":{"@type":"ItemList","numberOfItems":len(items),
            "itemListElement":[{"@type":"ListItem","position":n+1,"url":f"{BASE}/articles/{i['slug']}.html","name":i["title"]} for n,i in enumerate(items)]}}
    extra = f'<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>'
    cards = "".join(card(i) for i in items)
    return head(SITE+" | كل جديد ومميز يوميا", DESC, BASE+"/", "assets/img/cover.jpg", extra) + f"""
<main>
<section class="controls">
  <input id="q" type="search" placeholder="ابحث في كل الجديد..." aria-label="بحث">
  <div class="chips" id="fieldChips"><button class="chip active" data-field="all">الكل</button>{chips}</div>
  <div class="chips subs" id="subChips"></div>
  <div class="chips" id="dateChips"><button class="chip active" data-days="0">كل التواريخ</button><button class="chip" data-days="1">اليوم</button><button class="chip" data-days="7">آخر 7 أيام</button><button class="chip" data-days="30">آخر 30 يوم</button></div>
</section>
<p class="count" id="count"></p>
<section class="grid" id="grid">{cards}
</section>
<p class="empty" id="empty" hidden>لا نتائج مطابقة. جرّب بحثا آخر.</p>
</main>
<script src="assets/js/app.js"></script>
""" + FOOT

def build_article(it, related):
    url = f"{BASE}/articles/{it['slug']}.html"
    imgabs = f"{BASE}/{it['img']}"
    paras = "".join(f"<p>{esc(p)}</p>" for p in it["paras"])
    facts = "".join(f"<li>{esc(f)}</li>" for f in it.get("facts", []))
    facts_html = f'<aside class="facts"><h3>أهم النقاط</h3><ul>{facts}</ul></aside>' if facts else ""
    ld = {"@context":"https://schema.org","@type":"Article","headline":it["title"],"description":it["blurb"],
          "image":imgabs,"datePublished":it["date"],"dateModified":it["date"],"inLanguage":"ar",
          "author":{"@type":"Organization","name":SITE,"url":BASE+"/"},
          "publisher":{"@type":"Organization","name":SITE,"url":BASE+"/"},
          "mainEntityOfPage":url}
    extra = f'<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>'
    rel = "".join(f'<a class="rel" href="{r["slug"]}.html">{esc(r["title"])}</a>' for r in related)
    return head(it["title"]+" | "+SITE, it["blurb"], url, it["img"], extra).replace('href="assets/css', 'href="../assets/css').replace('src="assets/js','src="../assets/js') + f"""
<main class="article">
<nav class="crumbs"><a href="../index.html">الرئيسية</a> ‹ <a href="../index.html#{it['field']}">{FIELDS[it['field']]}</a> ‹ {esc(it['sub'])}</nav>
<h1>{esc(it['title'])}</h1>
<div class="article-meta"><span class="badge">{FIELDS[it['field']]}</span><span class="sub">{esc(it['sub'])}</span><span>{esc(it['kind'])}: <time datetime="{it['date']}">{ardate(it['date'])}</time></span></div>
<img class="hero" src="../{it['img']}" alt="{esc(it['title'])}">
<p class="imgnote">صورة توضيحية مولدة بالذكاء الاصطناعي وليست لقطة حقيقية</p>
<div class="content">
{paras}
</div>
{facts_html}
<div class="srcbox">
  <a class="btn btn-detail" href="{it['link']}" target="_blank" rel="noopener">الوصول المباشر ↗</a>
  <p>المصدر: <a href="{it['source_url']}" target="_blank" rel="noopener">{esc(it['source_name'])}</a> · تاريخ الرصد: {ardate(it['date'])}</p>
</div>
<h3 class="rel-h">من نفس المجال</h3>
<div class="rel-list">{rel}</div>
</main>
""" + FOOT

def main():
    items = json.load(open("data/items.json"))
    items.sort(key=lambda i: i["date"], reverse=True)
    os.makedirs("articles", exist_ok=True)
    open("index.html","w").write(build_index(items))
    for it in items:
        rel = [r for r in items if r["field"]==it["field"] and r["slug"]!=it["slug"]][:4] or [r for r in items if r["slug"]!=it["slug"]][:4]
        open(f"articles/{it['slug']}.html","w").write(build_article(it, rel))
    today = datetime.date.today().isoformat()
    urls = [f"<url><loc>{BASE}/</loc><lastmod>{today}</lastmod><changefreq>daily</changefreq><priority>1.0</priority></url>"]
    urls += [f"<url><loc>{BASE}/articles/{i['slug']}.html</loc><lastmod>{i['date']}</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>" for i in items]
    open("sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"\n".join(urls)+"\n</urlset>")
    open("robots.txt","w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    entries = "".join(f"""<item><title>{esc(i['title'])}</title><link>{BASE}/articles/{i['slug']}.html</link><guid>{BASE}/articles/{i['slug']}.html</guid><pubDate>{i['date']}T09:00:00+02:00</pubDate><description>{esc(i['blurb'])}</description></item>""" for i in items[:30])
    open("feed.xml","w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>{SITE}</title><link>{BASE}/</link><description>{DESC}</description><language>ar</language>{entries}</channel></rss>')
    print("built", len(items), "items")

if __name__ == "__main__":
    main()
