# Générateur du site statique laurentterry.com
import html, json, os, sys

OUT = sys.argv[1]
SITE = "https://laurentterry.com"
E = html.escape

def az(asin): return f"https://www.amazon.fr/dp/{asin}"
def azs(q): return "https://www.amazon.fr/s?k=" + q.replace(" ", "+")

def jpg_size(f):
    """Largeur et hauteur réelles d'une image JPEG (pour ne pas rogner les couvertures)."""
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "images", f), "rb") as fh:
            d = fh.read()
        i = 2
        while i < len(d):
            if d[i] != 0xFF: i += 1; continue
            m = d[i + 1]
            if m in (0xC0, 0xC1, 0xC2):
                return int.from_bytes(d[i + 7:i + 9], "big"), int.from_bytes(d[i + 5:i + 7], "big")
            i += 2 + int.from_bytes(d[i + 2:i + 4], "big")
    except OSError:
        pass
    return 640, 960

BOOKS = [
  dict(slug="lorsque-le-palmier-pleure", title="Lorsque le palmier pleure", serie=1, year="2022",
       cover="lorsque-le-palmier-pleure.jpg", paper="lorsque-le-palmier-pleure-papier.jpg", tone="#c2410c",
       tag="Un thriller noir entre Miami et Cuba",
       award="Lauréat du Prix des Étoiles 2023, catégorie Noir & Suspense",
       accroche="Lui seul veut découvrir la vérité.",
       resume=["West Emerton, chroniqueur faits divers pour un tabloïd de seconde zone, tente tant bien que mal de surmonter la mort tragique de son fils lorsqu’un écho du passé vient réduire en miettes ce fragile équilibre.",
               "Son grand amour, disparu il y a vingt ans, lui laisse un message énigmatique avant d’être découvert assassiné, le corps rivé au tronc d’un palmier de Miami Beach.",
               "Ébranlé, le journaliste se lance à la poursuite du tueur, mais va vite comprendre que des forces puissantes se dressent entre lui et la vérité.",
               "En pleine campagne pour l’élection du maire de Miami, son enquête le mènera de La Nouvelle-Orléans aux rues malfamées de La Havane sur les traces d’un tueur qu’il est le seul à vouloir arrêter."],
       buy=[("Ebook Kindle", az("B0B5M5PT5N")), ("Broché", az("B0B5L8VYLW"))],
       avis=[("Pour les amateurs de polar, à lire de toute urgence !", "Patrick, lecteur Amazon"),
             ("Lieutenant douteux, gang de Cubains dangereux, tout est en place pour des heures de lecture passionnante. (…) Je vous encourage à suivre cette histoire qui n’aura qu’un but, c’est de vous étonner jusqu’à la fin.", "Carole, Les Mille et une pages"),
             ("J’ai réellement passé un très bon moment de lecture. Je conseille ce roman à tous les amateurs de thrillers ou de policiers bien construits.", "Shanaclaes, lectrice Babelio")]),
  dict(slug="et-le-soleil-se-meurt", title="Et le soleil se meurt", serie=2, year="2024",
       cover="et-le-soleil-se-meurt.jpg", paper="et-le-soleil-se-meurt-papier.jpg", tone="#4d7c0f",
       tag="Un thriller noir entre Miami et Haïti",
       accroche="Hanté par ses échecs, confronté à un meurtre rituel vaudou, le détective West Emerton n’a d’autre choix que de plonger dans la violence, quitte à réveiller les monstres du passé.",
       resume=["Lorsqu’il se voit confier une nouvelle affaire, West Emerton est au bord de la rupture. Empêtré dans les terribles conséquences de sa dernière enquête, dépassé par la crise existentielle de sa fille, il ne s’attend pas à faire face au meurtre le plus horrible de sa carrière.",
               "Un dealer de Little Haïti est retrouvé assassiné, une plume de corbeau dans la bouche, dans une scène tout droit tirée d’une cérémonie vaudou.",
               "Ignorée par les forces de l’ordre, la sœur de la victime se tourne alors vers West comme ultime recours face à la barbarie.",
               "Enquêtant sur la violence qui marque au fer rouge la communauté haïtienne, le détective va devoir tout risquer pour exhumer la vérité, quitte à remuer un passé que personne, de Miami à Port-au-Prince, ne souhaite voir ressurgir."],
       buy=[("Ebook Kindle", az("B0D1ZM9361")), ("Broché", az("B0D1TVQ7RZ"))],
       avis=[("Accrochez-vous, sensations garanties.", "Darki19, lecteur Amazon"),
             ("C’est à la fois plaisant et inquiétant… en clair, le polar idéal « toutes saisons », que ce soit le soir au coin du feu ou bien l’été pour bouquiner à la plage ! Je recommande !", "Ludovic, lecteur Amazon")]),
  dict(slug="au-crepuscule-des-ames", title="Au crépuscule des âmes", serie=3, year="2026",
       cover="au-crepuscule-des-ames.jpg", paper="au-crepuscule-des-ames-papier.jpg", tone="#0369a1",
       tag="Un thriller noir de Miami à la frontière mexicaine",
       accroche="Il pensait enquêter sur un massacre. Il se retrouve au milieu d’une guerre.",
       resume=["Une fusillade éclate dans un centre commercial de Miami. En quelques minutes, des dizaines de vies basculent. Son ex-femme est tuée. Sa fille lutte entre la vie et la mort.",
               "Pour le privé West Emerton, l’enquête devient une affaire personnelle. Mais très vite, une évidence s’impose : ce massacre n’était qu’un commencement. Quelqu’un tire les ficelles. Quelqu’un qui ne reculera devant rien.",
               "De Miami à la frontière mexicaine, Emerton s’engage dans une affaire qui le dépasse. Car cette fois, il ne traque plus seulement un homme. Il affronte un système tout entier."],
       buy=[("Ebook Kindle", az("B0H7JLLHFN")), ("Broché", az("B0HBWXDNVC"))],
       avis=[]),
  dict(slug="a-l-ombre-du-mais", title="À l’ombre du maïs", serie=4, year=None, preorder=True,
       cover="a-l-ombre-du-mais.jpg", paper=None, tone="#a16207",
       tag="Un thriller noir de Miami au Kansas",
       accroche="Une jeune femme est retrouvée morte au milieu d’un champ de maïs du Kansas. Quelques jours plus tôt, elle avait appelé West Emerton à l’aide.",
       resume=["Grace Holloway avait quitté Red Creek pour étudier le droit à Miami. Lorsqu’elle contacte West Emerton, elle lui demande de l’aider à comprendre ce qui s’est passé dans sa ville natale. West ne donne pas suite.",
               "Quelques jours plus tard, la jeune femme est retrouvée morte, vêtue d’une robe immaculée, au milieu d’un champ de maïs.",
               "Chargée de l’enquête, Sarah Caldwell connaît Red Creek et ses habitants depuis toujours. Mais les premières investigations révèlent que Grace avait commencé à poser des questions sur le passé de la ville. Que cherchait-elle exactement ? Et pourquoi personne ne semble disposé à en parler ?",
               "Cette fois, West répond à l’appel.",
               "De Miami aux immensités agricoles du Kansas, son enquête le conduit au cœur d’une communauté où les loyautés se transmettent de génération en génération, où l’entre-soi est la règle.",
               "Sarah connaît ces règles. West, lui, n’a aucune intention de les respecter.",
               "Car Grace avait compris quelque chose.",
               "Et à Red Creek, les champs conservent leurs secrets longtemps après la moisson.",
               "Le quatrième volet des enquêtes de West Emerton, par Laurent Terry, auteur de Manipulé et Usurpé (éditions Plon)."],
       buy=[("Précommander l’ebook sur Amazon", az("B0HR42YNL4"))], avis=[]),
  dict(slug="normalite", title="Normalité", year="2020", cover="normalite.jpg", tone="#334155",
       tag="Roman d’anticipation",
       accroche="Et si les émotions disparaissaient ?",
       resume=["Reclus sous un dôme de métal gigantesque, les survivants d’une épidémie mondiale sont contraints de prendre chaque jour NORMALITÉ, un antidote qui les protège du virus, mais inhibe les émotions humaines les plus élémentaires (amour, haine, colère).",
               "Dans ce monde aseptisé, Adam subit plus que les autres les effets de NORMALITÉ : depuis sa naissance, il n’a jamais éprouvé la moindre émotion. À présent adulte, et en apparence intégré, un événement inattendu va, le jour de ses vingt-cinq ans, écarter le voile de mensonge qui nimbe ce monde clos, et lui permettre de ressentir enfin le bruissement de la vie."],
       buy=[("Voir sur Amazon", az("B086FXR3H1"))],
       avis=[("Voilà une très bonne surprise dans le monde des récits de dystopie !", "Inès, lectrice Amazon"),
             ("J’aime beaucoup cette façon de présenter un récit pertinent afin de nous faire réfléchir sur nous-mêmes, la société et ses débordements et notre avenir proche. Je vous le conseille donc sans hésiter (…)", "Kazcook, lectrice Babelio")]),
  dict(slug="usurpe", title="Usurpé", year="2011", editor="Plon", cover="usurpe.jpg", tone="#7f1d1d",
       tag="Thriller, collection Nuit blanche",
       accroche="La réussite a un prix.",
       resume=["Brillant homme d’affaires de San Francisco, Thomas Eckelton ouvre les yeux ce matin-là sur un véritable cauchemar : il est au cœur d’El Paraíso, le tentaculaire bidonville de Bogotá, une des villes les plus dangereuses au monde.",
               "Il n’a ni papiers d’identité ni argent. Il est seul, dans un univers ultra violent. Comble de l’horreur, il découvre qu’il a changé de visage !",
               "Pourquoi l’a-t-on abandonné dans la métropole de tous les dangers ? Comment revenir dans la société lorsqu’on a perdu son identité ? Comment lutter contre ceux qui, dans l’ombre, ont tout fait pour vous détruire ?"],
       buy=[("Broché", az("2259210309")),
            ("Kobo", "https://www.kobo.com/fr/fr/ebook/usurpe"), ("Fnac", "https://www.fnac.com/a2649011/Collectif-Usurpe")],
       avis=[("Un des romans qui démontrent que les Français savent faire des thrillers « à l’américaine ». Passionnant du début à la fin.", "Pif2501, Polars Pourpres"),
             ("Tout s’enchaîne, pas de temps mort, on fonce, on VEUT savoir qui est derrière tout ça (…)", "Micelnat, lecteur Babelio")]),
  dict(slug="manipule", title="Manipulé", year="2009", editor="Plon", cover="manipule.jpg", tone="#1e293b",
       tag="Thriller, premier roman",
       accroche="Et si votre univers n’était qu’illusion ?",
       resume=["Imaginez un homme qui découvre par hasard qu’il a une intelligence hors norme. Que ses souvenirs sont peuplés de choses qu’il ne comprend pas. Incohérentes. Étranges. Monstrueuses.",
               "Qu’on a lancé des tueurs à ses trousses pour le maintenir dans l’ignorance de ce qu’il est vraiment. Que sa vie n’est peut-être qu’une gigantesque manipulation. Une manipulation qui remet en cause jusqu’à sa propre identité…"],
       buy=[("Ebook Kindle", az("B006GD3VJM")), ("Broché", az("2259208096")),
            ("Kobo", "https://www.kobo.com/fr/fr/ebook/manipule"), ("Fnac", "https://www.fnac.com/a3722099/Laurent-Terry-Manipule")],
       avis=[("Un thriller haletant.", "Simon Marty, Marianne"),
             ("Ce bouquin m’a tenu en haleine du début à la fin. L’auteur a une écriture agréable, qui donne envie de tourner les pages de plus en plus vite.", "Délivrium, lecteur Babelio")]),
]
SERIE = [b for b in BOOKS if b.get("serie")]
AUTRES = [b for b in BOOKS if not b.get("serie")]

CERCLE = "newsletter.html#inscription"
KIT_FORM = "960867503b"  # formulaire Kit « Le Cercle (site) »
SOCIAL = [("Instagram", "https://www.instagram.com/laurent.terry/"),
          ("TikTok", "https://www.tiktok.com/@laurent.terry"),
          ("Facebook", "https://www.facebook.com/laurentterry.officiel")]


def mail():
    e = "contact@laurentterry.com"
    enc = "".join(f"&#{ord(c)};" for c in e)
    return f'<a href="&#109;&#97;&#105;&#108;&#116;&#111;&#58;{enc}">{enc}</a>'

def todo(t): return f'<span class="todo">À compléter : {E(t)}</span>'

def cover(b, cls="cv", paper=False):
    f = b.get("paper") if paper else b.get("cover")
    if f:
        w, h = jpg_size(f)
        return f'<img class="{cls}" src="images/{f}" alt="Couverture de {E(b["title"])}" width="{w}" height="{h}" loading="lazy">'
    lab = "Les enquêtes de West Emerton" if b.get("serie") else (b.get("editor") or "Roman")
    return (f'<div class="{cls} tcv" style="--t:{b["tone"]}" role="img" aria-label="Couverture de {E(b["title"])}">'
            f'<span class="tn">Laurent <b>TERRY</b></span><span class="tt">{E(b["title"])}</span><span class="tl">{E(lab)}</span></div>')

CF_TOKEN = ""  # jeton Cloudflare Web Analytics

import hashlib
CSS_V = hashlib.md5(open(os.path.join(OUT, "css", "site.css"), "rb").read()).hexdigest()[:8]
SIG = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "signature.svg"), encoding="utf-8").read().replace(' role="img" aria-label="Laurent Terry"', ' aria-hidden="true" focusable="false"').replace("<title>Laurent Terry</title>", "")

UMAMI_ID = "837202e0-f1ec-4602-8c82-d60b5249d740"  # Umami Cloud

def beacon():
    out = f'<script defer src="https://cloud.umami.is/script.js" data-website-id="{UMAMI_ID}"></script>\n' if UMAMI_ID else ""
    if not CF_TOKEN: return out
    return out + "<script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{\"token\": \"" + CF_TOKEN + "\"}'></script>\n"

PROMO = f'<p class="promo"><a href="{CERCLE}">Une nouvelle offerte : rejoignez le Cercle, ma&nbsp;newsletter&nbsp;→</a></p>\n'

def head(title, desc, path, extra="", promo=True):
    url = SITE + "/" + path
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark">
<title>{E(title)}</title>
<meta name="claude:search" content="Site d’auteur du romancier Laurent Terry, auteur de thrillers dont la série West Emerton. On y découvre ses romans, leurs résumés et liens d’achat, sa biographie et l’inscription à sa newsletter. Style éditorial minimaliste en noir et blanc avec un filet rouge.">
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/images/lorsque-le-palmier-pleure.jpg">
<meta property="og:locale" content="fr_FR">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..100,300..800&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;1,6..72,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css?v={CSS_V}">
{beacon()}{extra}</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
{PROMO if promo else ""}<header class="top">
  <a class="sig" href="index.html" aria-label="Laurent Terry, romancier, accueil"><span class="sn">{SIG}</span></a>
  <nav class="nav" aria-label="Navigation principale">
    <a href="lorsque-le-palmier-pleure.html">West Emerton</a><a href="romans.html">Romans</a><a href="bio.html">Biographie</a><a href="newsletter.html">Newsletter</a><a href="contact.html">Contact</a>
  </nav>
</header>
<main id="contenu">
'''

def foot():
    soc = "".join(f'<a href="{u}" rel="me">{n}</a>' for n, u in SOCIAL)
    return f'''</main>
<footer class="foot band">
  <div class="fgrid">
    <div><a class="sig" href="index.html" aria-label="Laurent Terry, accueil"><span class="sn">{SIG}</span></a>
    <p class="muted">J’écris des thrillers. Le premier tome de la série West Emerton, <a href="lorsque-le-palmier-pleure.html">Lorsque le palmier pleure</a>, est le meilleur point d’entrée.</p></div>
    <div><h2 class="fh">Me suivre</h2><p class="links">{soc}</p></div>
    <div><h2 class="fh">Écrire</h2><p>{mail()}</p><p><a href="mentions-legales.html">Mentions légales</a></p></div>
  </div>
  <p class="muted small">© Laurent Terry. Tous droits réservés.</p>
</footer>
</body>
</html>
'''

def buybtns(b, big=False):
    out = []
    for i, (lab, u) in enumerate(b["buy"]):
        cls = "btn" + (" pri" if i == 0 else "")
        if u: out.append(f'<a class="{cls}" href="{u}" rel="noopener">{E(lab)} sur Amazon</a>' if "amazon" in u and "Amazon" not in lab else f'<a class="{cls}" href="{u}" rel="noopener">{E(lab)}</a>')
        else: out.append(f'<span class="btn off">{E(lab)}</span>{todo("lien Amazon")}')
    return '<div class="buy">' + "".join(out) + "</div>"

def card(b):
    sub = f'Tome {b["serie"]}' if b.get("serie") else (b.get("year") or "")
    if b.get("preorder"): sub += " · en précommande"
    return (f'<a class="card" href="{b["slug"]}.html">{cover(b)}'
            f'<span class="ct">{E(b["title"])}</span><span class="cs">{E(sub)}</span></a>')

def book_page(b):
    meta = []
    if b.get("serie"): meta.append(f'Les enquêtes de West Emerton, tome {b["serie"]}')
    if b.get("year"): meta.append(b["year"])
    if b.get("editor"): meta.append(b["editor"])
    desc = (b["accroche"] or b["tag"]) + " Un roman de Laurent Terry."
    resume = "".join(f"<p>{E(p)}</p>" for p in b["resume"]) if b.get("resume") else f'<p>{todo("résumé officiel du tome 4 et date de parution")}</p>'
    avis = ""
    if b["avis"]:
        avis = '<section class="band avis"><h2 class="h2">Ce qu’en disent les lecteurs</h2><div class="qs">' + "".join(
            f'<figure class="q"><blockquote>« {E(t)} »</blockquote><figcaption>{E(a)}</figcaption></figure>' for t, a in b["avis"]) + "</div></section>"
    nav = ""
    if b.get("serie"):
        i = b["serie"]
        prev = next((x for x in SERIE if x["serie"] == i - 1), None)
        nxt = next((x for x in SERIE if x["serie"] == i + 1), None)
        nav = '<nav class="band snav" aria-label="Autres tomes">' + (f'<a href="{prev["slug"]}.html">← Tome {i-1} · {E(prev["title"])}</a>' if prev else "<span></span>") + (f'<a href="{nxt["slug"]}.html">Tome {i+1} · {E(nxt["title"])} →</a>' if nxt else "") + "</nav>"
    ld = {"@context": "https://schema.org", "@type": "Book", "name": b["title"].replace("’", "'"), "author": {"@type": "Person", "name": "Laurent Terry"}, "inLanguage": "fr"}
    if b.get("serie"): ld["isPartOf"] = {"@type": "BookSeries", "name": "Les enquêtes de West Emerton"}
    if b.get("cover"): ld["image"] = f'{SITE}/images/{b["cover"]}'
    extra = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
    signed = ""
    award = f'<p class="award">{E(b["award"])}</p>' if b.get("award") else ""
    acc = f'<p class="acc">{E(b["accroche"])}</p>' if b.get("accroche") else ""
    return head(f'{b["title"]} · Laurent Terry', desc, b["slug"], extra) + f'''
<section class="band bhero" style="--t:{b["tone"]}">
  <div class="bgrid">
    <div class="bcv">{cover(b, "cv big")}</div>
    <div class="btx">
      <p class="eyebrow">{E(" · ".join(meta)) or E(b["tag"])}</p>
      <h1 class="h1">{E(b["title"])}</h1>
      <p class="tag">{E(b["tag"])}</p>
      {award}{acc}
      <div class="resume">{resume}</div>
      {buybtns(b)}
      {signed}
    </div>
  </div>
</section>
{avis}
{nav}
''' + foot()

def index():
    lpp = SERIE[0]
    fan = "".join(f'<img src="images/{b["cover"]}" alt="Couverture de {E(b["title"])}" width="640" height="960">' for b in SERIE if b.get("cover") and b["serie"] <= 3)
    serie = "".join(card(b) for b in SERIE)
    autres = "".join(card(b) for b in AUTRES)
    ld = {"@context": "https://schema.org", "@type": "Person", "name": "Laurent Terry", "jobTitle": "Romancier", "url": SITE, "sameAs": [u for _, u in SOCIAL]}
    return head("Laurent Terry · Romancier, auteur de thrillers", "Site officiel de Laurent Terry, romancier français. Thrillers noirs, dont la série West Emerton : Lorsque le palmier pleure, Prix des Étoiles 2023 Noir & Suspense.", "", f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n') + f'''
<section class="hero">
  <div class="hgrid">
    <div class="htx">
      <p class="eyebrow">Romancier</p>
      <h1 class="hname">Laurent <b>TERRY</b></h1>
      <p class="lead">J’écris des thrillers. Des romans noirs où le quotidien est bousculé par l’extraordinaire, de Miami à La Havane, de Port-au-Prince à la frontière mexicaine.</p>
      <div class="buy"><a class="btn pri" href="{lpp['slug']}.html">Commencer par le tome 1</a><a class="btn ghost" href="romans.html">Tous les romans</a></div>
      <p class="award light">Lorsque le palmier pleure, lauréat du Prix des Étoiles 2023, catégorie Noir & Suspense</p>
    </div>
    <div class="fan" aria-hidden="false">{fan}</div>
  </div>
</section>

{cercle_block()}

<section class="band" id="west-emerton">
  <div class="shead"><h2 class="h2">Les enquêtes de West Emerton</h2>
  <p class="muted">Un enquêteur cabossé, Miami pour port d’attache, et des affaires qui le mènent toujours plus loin que prévu. Chaque tome se lit indépendamment, mais l’histoire de West se construit de l’un à l’autre.</p></div>
  <div class="cards">{serie}</div>
</section>

<section class="band alt">
  <div class="shead"><h2 class="h2">Mes autres romans</h2>
  <p class="muted">Mon premier roman, Manipulé, est paru chez Plon en 2009. Suivront Usurpé, puis Normalité, ma première incursion dans l’anticipation.</p></div>
  <div class="cards">{autres}</div>
</section>



<section class="band about">
  <img class="portrait" src="images/portrait.jpg" alt="Portrait de Laurent Terry" width="900" height="1119" loading="lazy">
  <div class="shead"><h2 class="h2">Qui suis-je ?</h2>
  <p>Je suis romancier. J’ai publié mon premier roman en 2009 aux éditions Plon, avant de poursuivre en indépendant. Mes lectures m’ont formé : Michael Connelly, Don Winslow, James Lee Burke, Stephen King, Pierre Lemaitre, Ernest Hemingway, Albert Camus…</p>
  <p><a href="bio.html">Lire ma biographie →</a></p></div>
</section>
''' + foot()

def romans():
    return head("Romans · Laurent Terry", "Tous les romans de Laurent Terry : la série West Emerton, Manipulé, Usurpé, Normalité.", "romans") + f'''
<section class="band"><h1 class="h1">Romans</h1>
<h2 class="h2 sp">Les enquêtes de West Emerton</h2><div class="cards">{"".join(card(b) for b in SERIE)}</div>
<h2 class="h2 sp">Romans indépendants</h2><div class="cards">{"".join(card(b) for b in AUTRES)}</div>
</section>
''' + foot()

def bio():
    return head("Biographie · Laurent Terry", "Laurent Terry, romancier français, auteur de thrillers et de la série West Emerton.", "bio") + f'''
<section class="band"><div class="prose">
<h1 class="h1">Biographie</h1>
<img class="portrait" src="images/portrait.jpg" alt="Portrait de Laurent Terry" width="900" height="1119">
<p>Je suis Laurent Terry, romancier français. J’écris des thrillers, nourris par les maîtres du genre, de l’intemporel Arthur Conan Doyle à Michael Connelly, en passant par Stephen King.</p>
<p><a href="manipule.html">Manipulé</a>, mon premier roman, paru chez Plon en 2009, a marqué le début de mon aventure dans le monde des lettres. Salué par le Prix des Blogauteurs, il a été traduit en Corée et réédité chez Pocket. Il a été suivi d’<a href="usurpe.html">Usurpé</a> (Plon, 2011), puis de <a href="normalite.html">Normalité</a> (2020), ma première incursion dans le roman d’anticipation.</p>
<p>Avec <a href="lorsque-le-palmier-pleure.html">Lorsque le palmier pleure</a> (2022), lauréat du Prix des Étoiles 2023 dans la catégorie Noir & Suspense, j’ai ouvert la série des enquêtes de West Emerton, poursuivie avec <a href="et-le-soleil-se-meurt.html">Et le soleil se meurt</a> (2024) et <a href="au-crepuscule-des-ames.html">Au crépuscule des âmes</a> (2026). Le quatrième tome, <a href="a-l-ombre-du-mais.html">À l’ombre du maïs</a>, est en précommande.</p>
<p>Je travaille également sur une nouvelle série policière et sur d’autres projets de romans.</p>
<p>Mes influences : Michael Connelly, Don Winslow, James Lee Burke, George Pelecanos, Stephen King, Pierre Lemaitre, Jean-Christophe Grangé, Ernest Hemingway et Albert Camus.</p>
</div></section>
''' + foot()

def contact():
    soc = "".join(f'<li><a href="{u}" rel="me">{n}</a></li>' for n, u in SOCIAL)
    return head("Contact · Laurent Terry", "Contacter Laurent Terry, romancier.", "contact") + f'''
<section class="band"><div class="prose">
<h1 class="h1">Contact</h1>
<p>Pour une question, une rencontre, un salon ou une demande presse, écrivez-moi :</p>
<p class="big">{mail()}</p>
<h2 class="h2 sp">Sur les réseaux</h2><ul class="plain">{soc}</ul>
</div></section>
''' + foot()

def legal():
    return head("Mentions légales · Laurent Terry", "Mentions légales du site laurentterry.com.", "mentions-legales") + f'''
<section class="band"><div class="prose">
<h1 class="h1">Mentions légales</h1>
<p><b>Éditeur du site :</b> Laurent Terry (nom de plume). Contact : {mail()}</p>
<p><b>Hébergement :</b> GitHub, Inc. (GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis, github.com</p>
<p><b>Propriété intellectuelle :</b> les textes, couvertures et photographies de ce site sont la propriété de leur auteur. Toute reproduction sans autorisation est interdite.</p>
<p id="donnees"><b>Données personnelles :</b> ce site ne dépose aucun cookie. La fréquentation est mesurée de façon anonyme et agrégée avec Umami (Umami Software, Inc.), sans cookie ni identification des visiteurs. L’inscription à la newsletter est gérée par Kit (ConvertKit LLC), selon sa propre politique de confidentialité : votre adresse e-mail n’y sert qu’à vous envoyer la newsletter, et vous pouvez vous désinscrire en un clic depuis chaque e-mail.</p>
</div></section>
''' + foot()

def cercle_block(h1=False):
    b = f'''<section class="band cercle" id="cercle">
  <div class="cgrid">
    <a class="ccover" href="{CERCLE}" tabindex="-1" aria-hidden="true"><img src="images/pour-l-eternite.jpg" width="600" height="900" alt="" loading="lazy"></a>
    <div><h2 class="h2">Entrez dans le Cercle</h2>
    <p class="tease">Los Angeles. Deux flics de la Criminelle sonnent à la porte d’une riche résidente. Les hommes qu’elle a aimés ont une fâcheuse tendance à s’évaporer…</p>
    <p>Le Cercle, c’est ma newsletter. Inscrivez-vous et recevez en cadeau ma nouvelle <em>Pour l’éternité</em>. Vous suivrez aussi l’écriture des prochains romans, les sorties et les coulisses.</p>
    <p><a class="btn pri" href="{CERCLE}">Recevoir ma nouvelle offerte</a></p><p class="small muted">Inscription gratuite, désinscription en un clic.</p></div>
  </div>
</section>'''
    if not h1:
        return b
    form = (f'<div class="kitform" id="inscription"><script async data-uid="{KIT_FORM}" src="https://laurent-terry.kit.com/{KIT_FORM}/index.js"></script>'
            f'<noscript><p><a class="btn pri" href="https://laurent-terry.kit.com/{KIT_FORM}">Recevoir ma nouvelle offerte</a></p></noscript></div>')
    b = b.replace(f'<p><a class="btn pri" href="{CERCLE}">Recevoir ma nouvelle offerte</a></p>', form)
    b = b.replace(f'<a class="ccover" href="{CERCLE}"', '<a class="ccover" href="#inscription"')
    return b.replace('<h2 class="h2">Entrez dans le Cercle</h2>', '<h1 class="h1">Entrez dans le Cercle</h1>')

def newsletter():
    return head("Newsletter · Laurent Terry", "Inscrivez-vous à la lettre d’information de Laurent Terry et recevez en cadeau sa nouvelle Pour l’éternité.", "newsletter", promo=False) + cercle_block(True) + foot()

AMAZON_AUTEUR = "https://www.amazon.fr/stores/Laurent-Terry/author/B004MQ8LMM"

def pasmoi():
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark">
<title>Statistiques · Laurent Terry</title>
<meta name="robots" content="noindex, nofollow">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..100,300..800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css?v={CSS_V}">
</head>
<body class="liens">
<main>
<span class="sn lsig">{SIG}</span>
<p class="lsub" id="etat">…</p>
<p><button class="btn pri" id="bt" type="button"></button></p>
<p class="small muted">À ouvrir une fois sur chaque appareil et chaque navigateur. Si tu vides les données du navigateur, il faudra repasser ici.</p>
<p><a href="index.html">Retour au site</a></p>
</main>
<script>
(function(){{
  var k='umami.disabled', e=document.getElementById('etat'), b=document.getElementById('bt');
  function off(){{ try{{return localStorage.getItem(k)==='1';}}catch(x){{return false;}} }}
  function maj(){{
    if(off()){{ e.textContent='C’est fait : tes visites sur cet appareil ne sont plus comptées dans Umami.'; b.textContent='Recompter mes visites'; }}
    else {{ e.textContent='Tes visites sur cet appareil sont comptées dans Umami.'; b.textContent='Ne plus compter mes visites'; }}
  }}
  b.onclick=function(){{ try{{ if(off()) localStorage.removeItem(k); else localStorage.setItem(k,'1'); }}catch(x){{}} maj(); }};
  if(!off() && location.hash!=='#garder'){{ try{{localStorage.setItem(k,'1');}}catch(x){{}} }}
  maj();
}})();
</script>
</body>
</html>
"""

def liens():
    items = [
        (CERCLE, "images/pour-l-eternite.jpg", "Recevoir ma nouvelle offerte", "« Pour l’éternité », en cadeau quand vous rejoignez le Cercle, ma newsletter", True),
        ("lorsque-le-palmier-pleure.html", "images/lorsque-le-palmier-pleure.jpg", "Commencer la série West Emerton", "Tome 1 : Lorsque le palmier pleure", False),
        (AMAZON_AUTEUR, "images/au-crepuscule-des-ames.jpg", "Tous mes livres sur Amazon", "Kindle et brochés", False),
        ("index.html", None, "Mon site", "laurentterry.com", False),
    ]
    btns = "".join(
        f'<a class="lk{" pri" if pri else ""}" href="{u}">' + (f'<img src="{img}" alt="" width="44" height="66">' if img else '<span class="lkx" aria-hidden="true">→</span>') + f'<span><b>{E(t)}</b><small>{E(sub)}</small></span></a>'
        for u, img, t, sub, pri in items)
    soc = "".join(f'<a href="{u}">{n}</a>' for n, u in SOCIAL)
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark">
<title>Laurent Terry · Liens</title>
<meta name="description" content="Les liens de Laurent Terry, romancier : nouvelle offerte, romans, site.">
<meta name="robots" content="noindex">
<meta property="og:title" content="Laurent Terry · Liens">
<meta property="og:image" content="{SITE}/images/pour-l-eternite.jpg">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..100,300..800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css?v={CSS_V}">
{beacon()}</head>
<body class="liens">
<main>
<img class="lav" src="images/portrait.jpg" alt="Portrait de Laurent Terry" width="96" height="96">
<span class="sn lsig">{SIG}</span>
<p class="lsub">Romancier. J’écris des thrillers.</p>
<nav class="lks" aria-label="Liens">{btns}</nav>
<p class="lsoc">{soc}</p>
</main>
</body>
</html>
'''

def telechargements():
    return head("Votre nouvelle offerte · Laurent Terry", "Téléchargement réservé aux membres du Cercle des lecteurs.", "telechargements", '<meta name="robots" content="noindex, nofollow">\n') + f'''
<section class="band"><div class="dl">
<img class="cover" src="images/pour-l-eternite.jpg" width="600" height="900" alt="Couverture de la nouvelle Pour l’éternité, de Laurent Terry">
<div class="prose">
<h1 class="h1">Merci, et bienvenue dans le Cercle</h1>
<p>Voici la nouvelle que je vous ai promise. Elle se lit d’une traite, idéalement un soir où rien ne presse.</p>
<h2>Pour l’éternité</h2>
<div class="buy"><a class="btn pri" href="files/pour-l-eternite.epub" download data-umami-event="telechargement-epub">Télécharger en EPUB (liseuse)</a><a class="btn line" href="files/pour-l-eternite.pdf" download data-umami-event="telechargement-pdf">Télécharger en PDF</a></div>
<p class="small muted">EPUB : pour les liseuses (Kobo, Kindle via « Send to Kindle », Apple Livres…) et les applications de lecture. PDF : pour lire sur ordinateur, tablette ou téléphone, ou pour imprimer.</p>
<p>Si elle vous a plu, la série des enquêtes de West Emerton commence avec <a href="lorsque-le-palmier-pleure.html">Lorsque le palmier pleure</a>.</p>
<p>Bonne lecture,<br>Laurent</p>
</div></div></section>
''' + foot()

def notfound():
    # <base href="/"> : la page 404 peut être servie sous un sous-dossier (ex. /newsletter/x), les liens relatifs doivent partir de la racine
    return head("Page introuvable · Laurent Terry", "Page introuvable.", "404").replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<base href="/">', 1).replace(
        f'data-website-id="{UMAMI_ID}">',
        # pas de visite comptée : seulement un événement avec l'adresse demandée (repérer les liens cassés)
        f'data-website-id="{UMAMI_ID}" data-auto-track="false" onload="umami.track(\'page-introuvable\', {{chemin: location.pathname + location.search}})">', 1) + '''
<section class="band"><div class="prose"><h1 class="h1">Page introuvable</h1>
<p>Cette page n’existe pas ou plus. Revenez à <a href="index.html">l’accueil</a> ou découvrez <a href="romans.html">mes romans</a>.</p></div></section>
''' + foot()

# Page d'atterrissage pour la publicité (Facebook) : hors menu, hors sitemap, noindex
KIT_FORM_PUB = "b4ae27a7d8"  # formulaire Kit « Le Cercle (Facebook) », id 10304323
EXTRAIT = [
 "Sur le seuil, Mina Wanders les toisait.",
 "Elle portait un maillot de bain doré, largement échancré, comme si recevoir la police au sortir de la piscine allait de soi. Juchée sur ses escarpins, elle les dominait d’une bonne tête.",
 "Tom en resta muet.",
 "Elle leur tendit une main fine, à la peau opaline. Trois de ses doigts portaient des bagues presque identiques, ornées de gros diamants d’un bleu sombre, assez inhabituel.",
 "— Mina Wanders, annonça-t-elle comme une évidence. Que puis-je pour vous, messieurs ?",
 "Tom serra la main tendue, mais ce fut Harvey qui répondit.",
 "— Nous travaillons pour la police de L.A., madame, vous nous avez téléphoné.",
 "— Ah, bien sûr, je vous en prie, entrez.",
 "Elle fit volte-face, et les précéda dans un dédale de couloirs jusqu’à atteindre une porte vitrée qui donnait sur le jardin et sa piscine. L’eau avait le même éclat que les cailloux qui décoraient la main de la propriétaire.",
 "— Je vous en prie, installez-vous, je suis à vous dans un instant.",
 "Elle disparut. Quelques secondes plus tard, un type arriva avec un plateau. Une carrure de bodybuilder, un sourire d’escort boy, et une large cicatrice en plein milieu du visage.",
 "Il déposa le thé et les gâteaux secs, dévisagea les deux flics d’un air soupçonneux, puis déguerpit sans un mot.",
 "Le monde à l’envers.",
 "[…]",
 "Mina Wanders fit enfin son apparition. Elle avait revêtu un peignoir de soie blanche et s’assit face à eux.",
 "— Robert vous a proposé quelque chose ?",
 "— Inutile, nous sommes en service, madame, fit Tom pour reprendre la main. C’est bien vous qui avez appelé, n’est-ce pas ?",
 "— Oui. Je crois bien que mon mari a disparu.",
 "Tom n’aurait pu en témoigner devant une cour de justice, mais il aurait juré qu’en prononçant ces mots, elle souriait. Un sourire carnassier.",
]

def offerte():
    import re
    form = (f'<div class="kitform" id="inscription"><script async data-uid="{KIT_FORM_PUB}" src="https://laurent-terry.kit.com/{KIT_FORM_PUB}/index.js"></script>'
            f'<noscript><p><a class="btn pri" href="https://laurent-terry.kit.com/{KIT_FORM_PUB}">Recevoir ma nouvelle offerte</a></p></noscript></div>')
    h = head("Pour l’éternité, une nouvelle offerte · Laurent Terry",
             "Recevez gratuitement Pour l’éternité, une nouvelle noire de Laurent Terry, en rejoignant le Cercle, sa newsletter.",
             "offerte", '<meta name="robots" content="noindex, nofollow">\n', promo=False)
    h = re.sub(r'\s*<nav class="nav".*?</nav>', '', h, flags=re.S)
    ext = "".join(f'<p class="sep">{E(t)}</p>' if t == "[…]" else f"<p>{E(t)}</p>" for t in EXTRAIT)
    avis = [("Pour les amateurs de polar, à lire de toute urgence !", "Patrick, lecteur Amazon, à propos de Lorsque le palmier pleure"),
            ("Accrochez-vous, sensations garanties.", "Darki19, lecteur Amazon, à propos de Et le soleil se meurt"),
            ("Un des romans qui démontrent que les Français savent faire des thrillers « à l’américaine ». Passionnant du début à la fin.", "Pif2501, Polars Pourpres")]
    qs = "".join(f'<figure class="q"><blockquote>« {E(t)} »</blockquote><figcaption>{E(a)}</figcaption></figure>' for t, a in avis)
    return h + f'''
<section class="band cercle offre">
  <div class="cgrid">
    <div class="ccover"><img src="images/pour-l-eternite.jpg" width="600" height="900" alt="Couverture de la nouvelle Pour l’éternité"></div>
    <div>
    <p class="eyebrow">Nouvelle inédite · offerte</p>
    <h1 class="h1">Pour l’éternité</h1>
    <p class="tease">Los Angeles. Deux flics de la Criminelle sonnent chez une riche résidente d’un quartier huppé. Son mari a disparu. Elle n’a pas l’air si triste. Et les hommes qu’elle a aimés ont une fâcheuse tendance à s’évaporer…</p>
    <p>Laissez-moi votre adresse e-mail et je vous envoie la nouvelle, en EPUB et en PDF, dès que vous aurez confirmé votre inscription.</p>
    {form}
    <p class="small muted">Gratuit. Vous rejoignez le Cercle, ma newsletter. Désinscription en un clic, à tout moment.</p>
    </div>
  </div>
</section>
<section class="band"><div class="prose">
<h2 class="h2">Ce que vous recevez</h2>
<ul class="offre-liste">
<li><strong><em>Pour l’éternité</em></strong>, une nouvelle noire d’une vingtaine de minutes de lecture, à dévorer d’une traite.</li>
<li><strong>En bonus</strong>, les premiers chapitres de <em>Lorsque le palmier pleure</em>, le premier tome des enquêtes de West Emerton.</li>
<li><strong>Le Cercle</strong> : je vous écris quand j’ai quelque chose à raconter. Un nouveau roman, les coulisses de l’écriture, mes lectures du moment. Pas de publicité, et votre adresse n’est jamais partagée.</li>
</ul>
<p class="suite"><a class="btn pri" href="#inscription">Je veux la nouvelle</a></p>
</div></section>
<section class="band extrait"><div class="prose">
<h2 class="h2">Les premières pages</h2>
<p class="small muted">Lieutenants Tom Spiegel et Gaylord Harvey, LAPD, section criminelle. Une résidence privée, maison numéro 36.</p>
{ext}
<p class="suite"><a class="btn pri" href="#inscription">Lire la suite, c’est gratuit</a></p>
</div></section>
<section class="band"><div class="prose">
<h2 class="h2">Qui suis-je ?</h2>
<img class="portrait" src="images/portrait.jpg" alt="Portrait de Laurent Terry" width="900" height="1119" loading="lazy">
<p>Je m’appelle Laurent Terry et j’écris des thrillers. Mon premier roman, <em>Manipulé</em>, est paru chez Plon en 2009, puis chez Pocket. Depuis, j’ai notamment lancé la série des enquêtes de West Emerton, un journaliste de Miami qui perçoit le monde un peu trop fort. Le premier tome, <em>Lorsque le palmier pleure</em>, a reçu le Prix des Étoiles 2023 dans la catégorie Noir &amp; Suspense.</p>
<p>Mes maîtres s’appellent Michael Connelly, Don Winslow et Stephen King. Si vous les aimez aussi, vous êtes au bon endroit.</p>
<p class="suite"><a class="btn pri" href="#inscription">Rejoindre le Cercle</a></p>
</div></section>
<section class="band avis"><h2 class="h2">Ce qu’en disent les lecteurs</h2><div class="qs">{qs}</div>
<p class="suite"><a class="btn pri" href="#inscription">Recevoir ma nouvelle offerte</a></p></section>
<section class="band"><div class="prose faq">
<h2 class="h2">Questions fréquentes</h2>
<h3 class="h3">Pourquoi un e-mail de confirmation ?</h3>
<p>Pour être sûr que l’adresse est bien la vôtre. Cliquez sur le lien qu’il contient : la nouvelle arrive juste après. Rien reçu au bout de quelques minutes ? Regardez dans les courriers indésirables ou l’onglet Promotions.</p>
<h3 class="h3">Sur quoi la lire ?</h3>
<p>Liseuse (Kobo, Kindle), téléphone, tablette ou ordinateur : l’EPUB et le PDF sont fournis.</p>
<h3 class="h3">Et si je ne veux plus recevoir vos lettres ?</h3>
<p>Un lien de désinscription figure en bas de chaque e-mail. Un clic, et c’est fini. Vous gardez la nouvelle.</p>
<p class="suite"><a class="btn pri" href="#inscription">Recevoir <em>Pour l’éternité</em> gratuitement</a></p>
</div></section>
</main>
<footer class="foot band"><p class="muted small">© Laurent Terry · <a href="mentions-legales.html">Mentions légales</a> · <a href="index.html">Le site</a></p></footer>
<a class="btn pri stick" id="stick" href="#inscription">Recevoir ma nouvelle offerte</a>
<script>(function(){{var f=document.getElementById('inscription'),b=document.getElementById('stick');if(!('IntersectionObserver' in window))return;new IntersectionObserver(function(e){{b.classList.toggle('on',!e[0].isIntersecting&&e[0].boundingClientRect.top<0);}}).observe(f);}})();</script>
<script>document.addEventListener('submit',function(e){{if(e.target.closest&&e.target.closest('.formkit-form')&&window.umami)umami.track('inscription-offerte');}},true);</script>
</body>
</html>
'''

files = {"index.html": index(), "romans.html": romans(), "bio.html": bio(),
         "contact.html": contact(), "mentions-legales.html": legal(), "404.html": notfound(), "telechargements.html": telechargements(), "newsletter.html": newsletter(), "liens.html": liens(), "pas-moi.html": pasmoi(), "offerte.html": offerte()}
for b in BOOKS: files[b["slug"] + ".html"] = book_page(b)
for n, c in files.items():
    open(os.path.join(OUT, n), "w", encoding="utf-8").write(c)

pages = [""] + [n[:-5] for n in files if n not in ("index.html", "404.html", "telechargements.html", "liens.html", "pas-moi.html", "offerte.html")]
open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE}/{p}</loc></url>\n" for p in pages) + "</urlset>\n")
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
open(os.path.join(OUT, "_redirects"), "w").write("/elementor-494  /normalite  301\n/elementor-494/  /normalite  301\n/?page_id=322  /bio  301\n")
open(os.path.join(OUT, "CNAME"), "w").write("laurentterry.com\n")
open(os.path.join(OUT, ".nojekyll"), "w").write("")
# Ancienne page d'inscription Mailchimp (lp.laurentterry.com/cercle, redirigé par Ionos vers www.laurentterry.com/cercle)
os.makedirs(os.path.join(OUT, "cercle"), exist_ok=True)
open(os.path.join(OUT, "cercle", "index.html"), "w", encoding="utf-8").write('<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Le Cercle · Laurent Terry</title><link rel="canonical" href="' + SITE + '/newsletter"><meta http-equiv="refresh" content="0; url=/newsletter#inscription"><meta name="robots" content="noindex"></head><body><p><a href="/newsletter#inscription">Rejoindre le Cercle, ma newsletter</a></p></body></html>')
os.makedirs(os.path.join(OUT, "elementor-494"), exist_ok=True)
open(os.path.join(OUT, "elementor-494", "index.html"), "w", encoding="utf-8").write('<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Normalité · Laurent Terry</title><link rel="canonical" href="' + SITE + '/normalite"><meta http-equiv="refresh" content="0; url=/normalite"><meta name="robots" content="noindex"></head><body><p><a href="/normalite">Normalité</a></p></body></html>')
open(os.path.join(OUT, "favicon.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" fill="#fff"/><rect x="5" y="5" width="3" height="22" fill="#b3131b"/><text x="11" y="24" font-family="Arial,Helvetica,sans-serif" font-weight="800" font-size="20" fill="#111">T</text></svg>')
print("ok", len(files))
