# -*- coding: utf-8 -*-
"""Generator strony sterowany treścią. Netlify uruchamia go po każdej zmianie w panelu."""
import os, re, yaml, json, shutil
from bs4 import BeautifulSoup
try:
    from PIL import Image
except Exception:
    Image=None

_DIMS_CACHE={}
def img_dims(relpath):
    """Zwraca (width,height) prawdziwego pliku w images/, albo None jeśli nieznane."""
    if Image is None: return None
    if relpath in _DIMS_CACHE: return _DIMS_CACHE[relpath]
    p=os.path.join(HERE, relpath.lstrip('/'))
    try:
        with Image.open(p) as im:
            dims=im.size
    except Exception:
        dims=None
    _DIMS_CACHE[relpath]=dims
    return dims

HERE=os.path.dirname(os.path.abspath(__file__))
THUMB_WIDTHS=(480,900)
def make_thumb(rel,w):
    """Lekka wersja zdjecia (webp) do hero i kafelkow. Zwraca (sciezka wzgledna, szer, wys) albo None."""
    if Image is None: return None
    src=os.path.join(HERE,rel)
    try:
        with Image.open(src) as im:
            if im.width<=w: w=im.width
            h=round(im.height*w/im.width)
            name=rel.replace("images/","",1).rsplit(".",1)[0].replace("/","-")+f"-{w}.webp"
            outdir=os.path.join(HERE,"public","images","t"); os.makedirs(outdir,exist_ok=True)
            outp=os.path.join(outdir,name)
            if not os.path.isfile(outp) or os.path.getmtime(outp)<os.path.getmtime(src):
                im.convert("RGB").resize((w,h),Image.LANCZOS).save(outp,"WEBP",quality=62,method=6)
            return "images/t/"+name,w,h
    except Exception:
        return None

def optimize_imgs(html,lang):
    """Dodaje width/height (brak skoku ukladu), lazy-load kafelkow i srcset dla hero/kafelkow."""
    pref="../" if lang=="en" else ""
    first_eager=[True]
    def fix(m):
        tag=m.group(0)
        sm=re.search(r'\ssrc="([^"]+)"',tag)
        if not sm: return tag
        src=sm.group(1)
        rel=src[3:] if src.startswith("../") else src
        if not rel.startswith("images/"): return tag
        is_card='class="cat-bg"' in tag
        is_hero='loading="eager"' in tag
        if (is_card or is_hero) and "srcset=" not in tag:
            ths=[make_thumb(rel,w) for w in THUMB_WIDTHS]
            ths=[t for t in ths if t]
            if ths:
                big=ths[-1]
                srcset=", ".join(f"{pref}{t[0]} {t[1]}w" for t in ths)
                sizes="(max-width:760px) 100vw, 45vw" if is_hero else "(max-width:760px) 100vw, 33vw"
                tag=tag.replace(f'src="{src}"',f'src="{pref}{big[0]}" srcset="{srcset}" sizes="{sizes}" width="{big[1]}" height="{big[2]}"',1)
        elif "width=" not in tag:
            d=img_dims(rel)
            if d: tag=tag.replace(f'src="{src}"',f'src="{src}" width="{d[0]}" height="{d[1]}"',1)
        if is_card and "loading=" not in tag:
            tag=tag.replace("<img ",'<img loading="lazy" decoding="async" ',1)
        if is_hero and first_eager[0]:
            first_eager[0]=False
            tag=tag.replace("<img ",'<img fetchpriority="high" ',1)
        return tag
    return re.sub(r'<img\b[^>]*>',fix,html)

def clean_links(html,lang):
    """Linki wewnetrzne bez .html (zgodnie z canonical; unika dodatkowego przekierowania 301)."""
    home="/en/" if lang=="en" else "/"
    html=html.replace('href="en/index.html"','href="/en/"')
    def _idx(m):
        up=m.group(0).startswith('href="../')
        return 'href="'+("/" if up else home)+(m.group(1) or "")+'"'
    def _pg(m):
        return 'href="'+m.group(1)+(m.group(2) or "")+'"'
    html=re.sub(r'href="(?:\.\./)?index\.html(#[^"]*)?"',_idx,html)
    html=re.sub(r'href="((?:\.\./)?(?:en/)?[a-z0-9-]+)\.html(#[^"]*)?"',_pg,html)
    return html

DOMAIN="https://fotokaz.pl"
# Link plakietki Production Paradise — profil Marcina.
PP_LISTING_URL="https://www.productionparadise.com/member/warsaw/marcin-kazmieruk"
SRC=os.path.join(HERE,"source.html")
OUT=os.path.join(HERE,"public")
site=yaml.safe_load(open(os.path.join(HERE,"content","site.yml"),encoding="utf-8"))
pages_cfg=yaml.safe_load(open(os.path.join(HERE,"content","pages.yml"),encoding="utf-8"))
galleries=yaml.safe_load(open(os.path.join(HERE,"content","galleries.yml"),encoding="utf-8")) or {}

# ---------- Wygląd strony (globalne ustawienia z panelu) ----------
FONTS={
 "fraunces_outfit":{"head":"'Fraunces',serif","body":"'Outfit',sans-serif",
   "url":"https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300..900;1,9..144,300..700&family=Outfit:wght@300;400;500;600&display=swap"},
 "playfair_inter":{"head":"'Playfair Display',serif","body":"'Inter',sans-serif",
   "url":"https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,600;0,700;0,800;1,400;1,500;1,600&family=Inter:wght@300;400;500;600&display=swap"},
 "cormorant_jost":{"head":"'Cormorant Garamond',serif","body":"'Jost',sans-serif",
   "url":"https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500&family=Jost:wght@300;400;500;600&display=swap"},
 "space_inter":{"head":"'Space Grotesk',sans-serif","body":"'Inter',sans-serif",
   "url":"https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@300;400;500;600&display=swap"},
 "libre_source":{"head":"'Libre Baskerville',serif","body":"'Source Sans 3',sans-serif",
   "url":"https://fonts.googleapis.com/css2?family=Libre+Baskerville:ital,wght@0,400;0,700;1,400&family=Source+Sans+3:wght@300;400;500;600&display=swap"},
}
ACCENTS={
 "blekit":("#7da2d9","#a9c5ee"),
 "zloto":("#c9a86a","#e2c78f"),
 "terakota":("#cc7a5c","#e3a184"),
 "szalwia":("#8fae8b","#b4ccb0"),
 "grafit":("#9aa7bd","#c3cddd"),
}
SIZES={  # (fs_base, fs_copy)
 "mniejszy":("15px","16px"),
 "standard":("16px","17px"),
 "wiekszy":("17px","18px"),
}
_font=FONTS.get(str(site.get("theme_font","fraunces_outfit")),FONTS["fraunces_outfit"])
_acc=ACCENTS.get(str(site.get("theme_accent","blekit")),ACCENTS["blekit"])
_sz=SIZES.get(str(site.get("theme_text_size","standard")),SIZES["standard"])
_hw=str(site.get("theme_heading_weight","400") or "400")
FONTS_LINK=('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
 '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
 f'<link rel="preload" as="style" href="{_font["url"]}" onload="this.onload=null;this.rel=\'stylesheet\'">\n'
 f'<noscript><link rel="stylesheet" href="{_font["url"]}"></noscript>')
THEME_STYLE=('<style>:root{'
 f'--font-head:{_font["head"]};--font-body:{_font["body"]};'
 f'--accent:{_acc[0]};--accent-soft:{_acc[1]};'
 f'--hw-head:{_hw};--fs-base:{_sz[0]};--fs-copy:{_sz[1]}'
 '}</style>')

soup=BeautifulSoup(open(SRC,encoding="utf-8").read(),"html.parser")
css=soup.find("style").text+"\n.ppage{display:block}\n"
import hashlib
CSS_VER=hashlib.md5(css.encode("utf-8")).hexdigest()[:8]

NAV=[("kulinarna.html","Kulinarna","Food"),("biznes.html","Biznes","Business"),
     ("hotele.html","Hotele","Hotels"),
     ("wydarzenia.html","Wydarzenia","Events"),("teatr.html","Teatr","Theatre"),
     ("sluby.html","Śluby","Weddings"),("wyroznienia.html","Wyróżnienia","Awards"),
     ("o-mnie.html","O mnie","About"),("kontakt.html","Kontakt","Contact")]
SPEC_FILES={"kulinarna.html","biznes.html","hotele.html","wydarzenia.html","teatr.html","sluby.html"}
IMG_SLOTS={
 "HERO_IMG_KULINARNA":("hero_img_kulinarna","images/food/51.webp"),
 "HERO_IMG_BIZNES":("hero_img_biznes","images/biznes/11.webp"),
 "HERO_IMG_WYDARZENIA":("hero_img_wydarzenia","images/wydarzenia/30.webp"),
 "HERO_IMG_TEATR":("hero_img_teatr","images/teatr/06.webp"),
 "HERO_IMG_SLUBY":("hero_img_sluby","images/sluby/12.webp"),
 "CAT_IMG_KULINARNA":("cat_img_kulinarna","images/food/07.webp"),
 "CAT_IMG_BIZNES":("cat_img_biznes","images/biznes/05.webp"),
 "CAT_IMG_HOTELE":("cat_img_hotele","images/hotele/05.webp"),
 "CAT_IMG_WYDARZENIA":("cat_img_wydarzenia","images/wydarzenia/12.webp"),
 "CAT_IMG_TEATR":("cat_img_teatr","images/teatr/03.webp"),
 "CAT_IMG_SLUBY":("cat_img_sluby","images/sluby/05.webp"),
}

GAL_ALT={'kulinarna':'Fotografia kulinarna','biznes':'Fotografia biznesowa i portret',
         'hotele':'Fotografia wnętrz hotelowych','wydarzenia':'Fotografia eventowa',
         'teatr':'Fotografia teatralna','sluby':'Fotografia ślubna',
         'wyroznienia':'Nagroda i wyróżnienie — Marcin Kaźmieruk'}

def esc(s): return s.replace("&","&amp;").replace('"',"&quot;")

# edytowalne teksty: id -> {pl_anchor,en_anchor} wczytane z _anchors.json + stałe
ANCHORS=json.load(open(os.path.join(HERE,"_anchors.json"),encoding="utf-8"))
# uzupełnij o pola opinii/plakietki/opisów (te same anchory co wartości domyślne w site.yml)
for k in ["reviews_badge","review1_quote","review2_quote","review3_quote",
          "cap_kulinarna","cap_biznes","cap_wydarzenia","cap_teatr","cap_sluby","cap_hotele","award_intro","award_foodelia","award_ipa","award_flashmasters","award_spotlight"]:
    ANCHORS[k]={"pl":site[k]["pl"],"en":site[k]["en"]}

def transform(inner_html, lang):
    frag=BeautifulSoup(inner_html,"html.parser")
    for node in frag.find_all(attrs={"data-en":True}):
        en=node.get("data-en")
        if lang=="en":
            node.clear()
            for c in list(BeautifulSoup(en,"html.parser").contents): node.append(c)
        del node["data-en"]
        if node.has_attr("data-pl"): del node["data-pl"]
    for node in frag.find_all(attrs={"data-en-placeholder":True}):
        en=node.get("data-en-placeholder")
        if lang=="en":
            node["placeholder"]=en
        del node["data-en-placeholder"]
    return frag.decode_contents()

def apply_content(html, lang):
    for fid,pair in ANCHORS.items():
        anchor=pair[lang]; val=site.get(fid,{}).get(lang)
        if val is None: continue
        if anchor and anchor in html:
            html=html.replace(anchor, val)
    return html

GALLERY_LIMIT=24
def _gal_item(base,i,src,lang,eager_src=True):
    dims=img_dims(src)
    dim_attr=f' width="{dims[0]}" height="{dims[1]}"' if dims else ''
    alt=f'{esc(base)} {i} — Marcin Kaźmieruk'
    if eager_src:
        return f'\n      <a class="item"><img src="{src}" alt="{alt}" loading="lazy"{dim_attr}></a>'
    return f'\n      <a class="item"><img data-src="{src}" alt="{alt}"{dim_attr}></a>'

def render_gallery(cat):
    base=GAL_ALT.get(cat,cat); items=""
    all_src=[s.lstrip('/') for s in (galleries.get(cat,[]) or [])]
    head=all_src[:GALLERY_LIMIT]; rest=all_src[GALLERY_LIMIT:]
    for i,src in enumerate(head,1):
        items+=_gal_item(base,i,src,"pl")
    if rest:
        more_items="".join(_gal_item(base,i,src,"pl",eager_src=False) for i,src in enumerate(rest,len(head)+1))
        items+=f'\n      <div class="masonry-more" hidden>{more_items}\n      </div>'
    return items

def render_gallery_more_btn(cat):
    all_src=galleries.get(cat,[]) or []
    if len(all_src)<=GALLERY_LIMIT: return ""
    n=len(all_src)-GALLERY_LIMIT
    return (f'\n<button type="button" class="btn show-more-btn" data-en="Show {n} more photos">'
            f'Zobacz jeszcze {n} zdjęć</button>')

def nav_html(cur,lang):
    lbl="fotokaz, home page" if lang=="en" else "fotokaz, strona główna"
    logo=f'<a href="index.html" class="logo" aria-label="{lbl}">foto<span>kaz</span></a>'
    spec_items=""
    for f,pl,en in NAV:
        if f not in SPEC_FILES: continue
        act=' class="active"' if f==cur else ''
        spec_items+=f'<a href="{f}"{act}>{en if lang=="en" else pl}</a>'
    drop_active=' active' if cur in SPEC_FILES else ''
    portfolio=f'<div class="nav-drop"><button type="button" class="{drop_active.strip()}" aria-expanded="false" aria-haspopup="true">Portfolio <span class="car" aria-hidden="true">&#9662;</span></button><div class="nav-drop-menu">{spec_items}</div></div>'
    rest_items=""
    for f,pl,en in NAV:
        if f in SPEC_FILES: continue
        act=' class="active"' if f==cur else ''
        rest_items+=f'<a href="{f}"{act}>{en if lang=="en" else pl}</a>'
    lang_link=(f'<a href="../{cur}" class="lang" hreflang="pl">PL</a>' if lang=="en"
               else f'<a href="en/{cur}" class="lang" hreflang="en">EN</a>')
    return f'<nav>\n  {logo}\n  <div class="links">{portfolio}{rest_items}{lang_link}</div>\n  <button class="menu-btn" aria-label="Menu">&#9776;</button>\n</nav>'

def footer_html(lang):
    if lang=="en":
        tag="Marcin Kaźmieruk · Food, business, event, theatre and wedding photography"; priv="Privacy policy"
        copy="ELT-Centre Marcin Kaźmieruk · NIP 6112505234 · © 2026. All rights reserved."; lab={f:en for f,pl,en in NAV}
    else:
        tag="Marcin Kaźmieruk · Fotografia kulinarna · biznesowa · eventowa · teatralna · ślubna"; priv="Polityka prywatności"
        copy="ELT-Centre Marcin Kaźmieruk · NIP 6112505234 · © 2026. Wszystkie prawa zastrzeżone."; lab={f:pl for f,pl,en in NAV}
    fn="".join(f'<a href="{f}">{lab[f]}</a>' for f,_,_ in NAV)
    imgpref="../" if lang=="en" else ""
    badge_alt=("Trusted member of Production Paradise" if lang=="en" else "Zaufany członek Production Paradise")
    badge=(f'\n  <div class="pp-badge"><a href="{PP_LISTING_URL}" target="_blank" rel="noopener">'
           f'<img src="{imgpref}images/pp-trusted-member.png" alt="{badge_alt}" loading="lazy" width="180" height="45"></a></div>')
    return f'<footer><div class="wrap">\n  <div class="logo">foto<span>kaz</span></div>\n  <div class="tag">{tag}</div>\n  <div class="fnav">{fn}</div>\n  <div class="fnav" style="margin-top:4px"><a href="prywatnosc.html">{priv}</a></div>{badge}\n  <div class="copy">{copy}</div>\n</div></footer>'

SCRIPT=open(os.path.join(HERE,"_script.html"),encoding="utf-8").read()

def curl(pref,page):
    """Kanoniczny adres bez .html (Cloudflare Pages przekierowuje /x.html na /x)."""
    if page=="index.html": return f"{DOMAIN}/{pref}"
    return f"{DOMAIN}/{pref}{page[:-5] if page.endswith('.html') else page}"
CF_BEACON='<!-- Cloudflare Web Analytics --><script type=\'module\' src=\'https://static.cloudflareinsights.com/beacon.min.js\' data-cf-beacon=\'{"token": "b5c6156c6e534dadba41b69f80ecd1e0"}\'></script><!-- End Cloudflare Web Analytics -->'

def jsonld(page,lang,inner_html=""):
    b=DOMAIN
    biz='{"@context":"https://schema.org","@type":"LocalBusiness","name":"Marcin Kaźmieruk Fotografia","image":"%s/images/sluby/12.webp","@id":"%s/#business","url":"%s/","telephone":"+48505183969","email":"info@fotokaz.pl","address":{"@type":"PostalAddress","streetAddress":"ul. Podgórze 1A/1","addressLocality":"Jelenia Góra","postalCode":"58-500","addressRegion":"Dolny Śląsk","addressCountry":"PL"},"areaServed":["PL","Europe"],"priceRange":"$$$","sameAs":["https://www.facebook.com/marcin4funphotos","https://www.instagram.com/marcin4funphotos","https://www.instagram.com/fotofoodie"],"aggregateRating":{"@type":"AggregateRating","ratingValue":"5.0","reviewCount":"133","bestRating":"5"},"founder":{"@type":"Person","name":"Marcin Kaźmieruk","jobTitle":"Fotograf","award":["#1 Foodelia 2025","#1 Foodelia 2026","Foodelia Jury Member","IPA 2026","Flash Masters Top 10","Flash Masters Wedding Photography 2026 Top 15","Two Mann Studios Scholarship","Osobowość Roku 2025 Jelenia Góra"]},"knowsAbout":["fotografia kulinarna","fotografia komercyjna","fotografia eventowa","fotografia ślubna","fotografia teatralna"]}'%(b,b,b)
    out=[biz]
    if page=="o-mnie.html":
        out.append('{"@context":"https://schema.org","@type":"Person","name":"Marcin Kaźmieruk","jobTitle":"Fotograf","url":"%s/o-mnie","knowsLanguage":["pl","en"]}'%b)
    if inner_html and "faq" in inner_html:
        fsoup=BeautifulSoup(inner_html,"html.parser")
        qas=[]
        for det in fsoup.select(".faq details"):
            summ=det.find("summary"); p=det.find("p")
            if summ and p:
                q=summ.get_text(strip=True); a=p.get_text(strip=True)
                qas.append('{"@type":"Question","name":%s,"acceptedAnswer":{"@type":"Answer","text":%s}}'%(json.dumps(q,ensure_ascii=False),json.dumps(a,ensure_ascii=False)))
        if qas:
            out.append('{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[%s]}'%",".join(qas))
    return "\n".join('<script type="application/ld+json">%s</script>'%o for o in out)

def build(page,lang):
    cfg=pages_cfg[page]
    title=cfg["title_"+lang]; desc=cfg["desc_"+lang]
    ppage=soup.find("div",attrs={"data-page":page})
    inner=transform(ppage.decode_contents(),lang)
    inner=apply_content(inner,lang)
    inner=inner.replace('WEB3KEY_PLACEHOLDER', str(site.get('web3_key','')))
    for tok,(key,default) in IMG_SLOTS.items():
        val=(site.get(key) or default).lstrip('/')
        inner=inner.replace(tok, val)
    for cat in GAL_ALT:                          # wstaw galerie z galleries.yml
        inner=inner.replace(f'<!--GALLERY:{cat}-->', render_gallery(cat))
        inner=inner.replace(f'<!--GALLERY_MORE:{cat}-->', render_gallery_more_btn(cat))
    if lang=="en":
        inner=re.sub(r'(src|href)="images/', r'\1="../images/', inner)
        cssref=f"../style.css?v={CSS_VER}"; canon=curl("en/",page); loc="en_GB"; hl="en"
        alt_pl=curl("",page); alt_en=canon
    else:
        cssref=f"style.css?v={CSS_VER}"; canon=curl("",page); loc="pl_PL"; hl="pl"
        alt_pl=canon; alt_en=curl("en/",page)
    inner=optimize_imgs(inner,lang)
    ogimg=f"{DOMAIN}/images/food/51.webp"
    robots='<meta name="robots" content="noindex,follow">' if cfg.get("noindex") else '<meta name="robots" content="index,follow,max-image-preview:large">'
    doc=f'''<!DOCTYPE html>
<html lang="{hl}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{robots}
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="pl" href="{alt_pl}">
<link rel="alternate" hreflang="en" href="{alt_en}">
<link rel="alternate" hreflang="x-default" href="{alt_pl}">
<meta name="author" content="Marcin Kaźmieruk">
<meta name="theme-color" content="#0a0e1a">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Marcin Kaźmieruk Fotografia">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{ogimg}">
<meta property="og:locale" content="{loc}">
<meta name="twitter:card" content="summary_large_image">
{FONTS_LINK}
<link rel="stylesheet" href="{cssref}">
{THEME_STYLE}
{jsonld(page,lang,inner)}
</head>
<body>
<a href="#main" class="skip-link">{'Skip to content' if lang=='en' else 'Przejdź do treści'}</a>
{nav_html(page,lang)}
<main id="main"><div class="ppage show">
{inner}
</div></main>
{footer_html(lang)}
{SCRIPT}
{CF_BEACON}
</body>
</html>'''
    return clean_links(doc,lang)

os.makedirs(os.path.join(OUT,"en"),exist_ok=True)
open(os.path.join(OUT,"style.css"),"w",encoding="utf-8").write(css)
for page in pages_cfg:
    open(os.path.join(OUT,page),"w",encoding="utf-8").write(build(page,"pl"))
    open(os.path.join(OUT,"en",page),"w",encoding="utf-8").write(build(page,"en"))
urls=[]
for page in pages_cfg:
    if pages_cfg[page].get("noindex"): continue   # np. prywatnosc.html, zablokowana w robots.txt
    for pref in ("","en/"):
        loc=curl(pref,page)
        pr="1.0" if page=="index.html" else "0.8"
        urls.append(f"  <url><loc>{loc}</loc><changefreq>monthly</changefreq><priority>{pr}</priority></url>")
open(os.path.join(OUT,"sitemap.xml"),"w",encoding="utf-8").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"\n".join(urls)+"\n</urlset>\n")
open(os.path.join(OUT,"robots.txt"),"w",encoding="utf-8").write(f"User-agent: *\nAllow: /\nDisallow: /prywatnosc.html\nDisallow: /prywatnosc\nDisallow: /en/prywatnosc.html\nDisallow: /en/prywatnosc\nDisallow: /admin/\n\nSitemap: {DOMAIN}/sitemap.xml\n")

# ---- strona 404 ----
def page_404(lang):
    if lang=="en":
        title="Page not found | Marcin Kaźmieruk Photography"
        h1="Page not found"; p="This page doesn't exist or has moved. Head back to the homepage."
        btn="Back to homepage"; cssref=f"../style.css?v={CSS_VER}"; home="../index.html"
    else:
        title="Nie znaleziono strony | Marcin Kaźmieruk Fotografia"
        h1="404 — nie znaleziono strony"; p="Ta strona nie istnieje albo została przeniesiona. Wróć na stronę główną."
        btn="Wróć na stronę główną"; cssref=f"style.css?v={CSS_VER}"; home="index.html"
    body=f'''<section class="page-hero"><div class="wrap" style="text-align:center">
<h1>{h1}</h1>
<p style="margin:20px auto 34px;max-width:520px">{p}</p>
<a href="{home}" style="display:inline-flex;padding:15px 30px;border:1px solid var(--accent);color:var(--ink);text-decoration:none;text-transform:uppercase;letter-spacing:.1em;font-size:13px;border-radius:2px">{btn}</a>
</div></section>'''
    return clean_links(f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="robots" content="noindex,follow">
<meta name="theme-color" content="#0a0e1a">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300..900;1,9..144,300..700&family=Outfit:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{cssref}">
</head>
<body>
{nav_html("404.html",lang)}
<main id="main">{body}</main>
{footer_html(lang)}
{SCRIPT}
{CF_BEACON}
</body>
</html>''',lang)

open(os.path.join(OUT,"404.html"),"w",encoding="utf-8").write(page_404("pl"))
open(os.path.join(OUT,"en","404.html"),"w",encoding="utf-8").write(page_404("en"))

for d in ("images","admin"):
    sp=os.path.join(HERE,d)
    if os.path.isdir(sp): shutil.copytree(sp, os.path.join(OUT,d), dirs_exist_ok=True)
hp=os.path.join(HERE,"_headers")
if os.path.isfile(hp): shutil.copy(hp, os.path.join(OUT,"_headers"))
rp=os.path.join(HERE,"_redirects")
if os.path.isfile(rp): shutil.copy(rp, os.path.join(OUT,"_redirects"))
print("OK build ->", OUT)
