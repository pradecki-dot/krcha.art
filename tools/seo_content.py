# -*- coding: utf-8 -*-
"""SEO content for krcha.art: terms, home head texts, sub-page texts (5 languages).

Used by tools/build_lang.py. Nothing here is executed on its own.
Rules: the surname Krcha is never declined; only facts already on the page
(plus the technique list confirmed by the owner) are used.
"""
from __future__ import annotations

LANGS = ["pl", "en", "de", "fr", "zh"]

# Page ids -> slug per language (path without leading/trailing slash).
PAGE_IDS = ["olej", "akwarela", "monotypia", "techniki", "bio", "emil"]
PAGE_SLUG = {
    "olej": {"pl": "obrazy-olejne", "en": "oil-paintings", "de": "oelgemaelde", "fr": "peintures-a-l-huile", "zh": "youhua"},
    "akwarela": {"pl": "akwarela", "en": "watercolours", "de": "aquarelle", "fr": "aquarelles", "zh": "shuicai"},
    "monotypia": {"pl": "monotypia", "en": "monotype", "de": "monotypie", "fr": "monotype", "zh": "danbanhua"},
    "techniki": {"pl": "techniki", "en": "techniques", "de": "techniken", "fr": "techniques", "zh": "jifa"},
    "bio": {"pl": "o-artystce", "en": "about-the-artist", "de": "ueber-die-kuenstlerin", "fr": "a-propos-de-l-artiste", "zh": "guanyu-yishujia"},
    "emil": {"pl": "emil-krcha", "en": "emil-krcha", "de": "emil-krcha", "fr": "emil-krcha", "zh": "emil-krcha"},
}
LANG_PREFIX = {"pl": "", "en": "/en", "de": "/de", "fr": "/fr", "zh": "/zh"}


def page_path(page: str, lang: str) -> str:
    return f"{LANG_PREFIX[lang]}/{PAGE_SLUG[page][lang]}/"


# Sitemap lastmod (bump when content changes).
LASTMOD = "2026-12-20"

# Link/label texts for the footer, section links and sub-page menus.
PAGE_LABEL = {
    "olej": {
        "pl": "Obrazy olejne Marii Krcha",
        "en": "Oil paintings by Maria Krcha",
        "de": "Ölgemälde von Maria Krcha",
        "fr": "Peintures à l’huile de Maria Krcha",
        "zh": "Maria Krcha 的油画",
    },
    "akwarela": {
        "pl": "Akwarele Marii Krcha",
        "en": "Watercolours by Maria Krcha",
        "de": "Aquarelle von Maria Krcha",
        "fr": "Aquarelles de Maria Krcha",
        "zh": "Maria Krcha 的水彩",
    },
    "monotypia": {
        "pl": "Monotypie Marii Krcha",
        "en": "Monotypes by Maria Krcha",
        "de": "Monotypien von Maria Krcha",
        "fr": "Monotypes de Maria Krcha",
        "zh": "Maria Krcha 的单版画",
    },
    "techniki": {
        "pl": "Techniki Marii Krcha",
        "en": "Techniques of Maria Krcha",
        "de": "Techniken von Maria Krcha",
        "fr": "Techniques de Maria Krcha",
        "zh": "Maria Krcha 的技法",
    },
    "bio": {
        "pl": "O artystce: Maria Krcha-Radecka",
        "en": "About the artist: Maria Krcha-Radecka",
        "de": "Über die Künstlerin: Maria Krcha-Radecka",
        "fr": "À propos de l’artiste : Maria Krcha-Radecka",
        "zh": "关于艺术家：Maria Krcha-Radecka",
    },
    "emil": {
        "pl": "Emil Krcha",
        "en": "Emil Krcha",
        "de": "Emil Krcha",
        "fr": "Emil Krcha",
        "zh": "Emil Krcha",
    },
}
HOME_LABEL = {
    "pl": "Strona główna",
    "en": "Home",
    "de": "Startseite",
    "fr": "Accueil",
    "zh": "首页",
}
PAGES_NAV_ARIA = {
    "pl": "Strony Marii Krcha",
    "en": "Pages by Maria Krcha",
    "de": "Seiten von Maria Krcha",
    "fr": "Pages de Maria Krcha",
    "zh": "Maria Krcha 的页面",
}
RELATED_H2 = {
    "pl": "Zobacz też",
    "en": "See also",
    "de": "Siehe auch",
    "fr": "Voir aussi",
    "zh": "另请参阅",
}
INQUIRE_LINK = {
    "pl": "Zapytaj o cenę",
    "en": "Ask about the price",
    "de": "Preis anfragen",
    "fr": "Demander le prix",
    "zh": "询价",
}
ORDER_ANCHOR = "#zamowienie"

# Terms used by the verification script (phrase -> language -> accepted forms).
TERMS = {
    "Maria Krcha": {l: ["Maria Krcha"] for l in LANGS},
    "Emil Krcha": {**{l: ["Emil Krcha"] for l in LANGS}, "pl": ["Emil Krcha", "Emila Krcha", "Emilowi Krcha", "Emilem Krcha"]},
    "Krcha-Radecka": {l: ["Krcha-Radecka"] for l in LANGS},
    "Kraków": {"pl": ["Kraków", "Krakow"], "en": ["Kraków"], "de": ["Krakau"], "fr": ["Cracovie"], "zh": ["克拉科夫"]},
    "galeria obrazów": {"pl": ["galeria obrazów", "Galeria obrazów"], "en": ["painting gallery", "Painting gallery"], "de": ["Gemäldegalerie"], "fr": ["galerie de peintures", "Galerie de peintures"], "zh": ["绘画画廊"]},
    "malarstwo": {"pl": ["malarstwo", "Malarstwo"], "en": ["painting", "Painting"], "de": ["Malerei", "malerei"], "fr": ["peinture", "Peinture"], "zh": ["绘画"]},
    "malarstwo olejne": {"pl": ["malarstwo olejne", "Malarstwo olejne"], "en": ["oil painting", "Oil painting"], "de": ["Ölmalerei"], "fr": ["peinture à l’huile", "Peinture à l’huile"], "zh": ["油画"]},
    "malarstwo akrylowe": {"pl": ["malarstwo akrylowe", "akrylowe", "Malarstwo akrylowe"], "en": ["acrylic painting", "Acrylic painting", "acrylic"], "de": ["Acrylmalerei", "Acryl"], "fr": ["peinture acrylique", "acrylique"], "zh": ["丙烯画", "丙烯"]},
    "pastel olejny": {"pl": ["pastel olejny", "Pastel olejny"], "en": ["oil pastel", "Oil pastel"], "de": ["Ölpastell"], "fr": ["pastel gras", "Pastel gras"], "zh": ["油画棒"]},
    "pastel suchy": {"pl": ["pastel suchy", "Pastel suchy"], "en": ["soft pastel", "Soft pastel"], "de": ["Trockenpastell"], "fr": ["pastel sec", "Pastel sec"], "zh": ["软粉彩"]},
    "akwarela": {"pl": ["akwarela", "Akwarela", "Akwarele", "akwarele"], "en": ["watercolour", "Watercolour", "Watercolours"], "de": ["Aquarell"], "fr": ["aquarelle", "Aquarelle"], "zh": ["水彩"]},
    "monotypia": {"pl": ["monotypia", "Monotypia", "Monotypie", "monotypie"], "en": ["monotype", "Monotype", "Monotypes"], "de": ["Monotypie"], "fr": ["monotype", "Monotype"], "zh": ["单版画"]},
    "tusz": {"pl": ["tusz", "Tusz", "tuszem"], "en": ["ink", "Ink"], "de": ["Tusche"], "fr": ["encre", "Encre"], "zh": ["水墨"]},
    "olej": {"pl": ["olej", "Olej", "oleje", "olejne", "Oleje"], "en": ["oil", "Oil"], "de": ["Öl"], "fr": ["huile", "Huile"], "zh": ["油画", "油彩"]},
    "grafika": {"pl": ["grafika", "Grafika", "graficzna"], "en": ["graphic art", "Graphic art"], "de": ["Grafik"], "fr": ["arts graphiques", "Arts graphiques"], "zh": ["版画"]},
}

# ---------------------------------------------------------------- home head
TITLES = {
    "pl": "Maria Krcha — galeria obrazów, malarstwo olejne i akrylowe",
    "en": "Maria Krcha – painting gallery, oil and acrylic painting",
    "de": "Maria Krcha – Gemäldegalerie, Öl- und Acrylmalerei",
    "fr": "Maria Krcha – galerie de peintures, huile et acrylique",
    "zh": "Maria Krcha — 绘画画廊：油画与丙烯画",
}
DESCRIPTIONS = {
    "pl": "Maria Krcha-Radecka, Kraków, wnuczka stryjeczna Emila Krcha: galeria obrazów, malarstwo olejne i akrylowe, pastel olejny, pastel suchy, akwarela, monotypia.",
    "en": "Maria Krcha-Radecka, Kraków, great-niece of Emil Krcha: painting gallery, oil and acrylic painting, oil pastel, soft pastel, watercolour, monotype, ink.",
    "de": "Maria Krcha-Radecka, Krakau, Großnichte von Emil Krcha: Gemäldegalerie, Öl- und Acrylmalerei, Ölpastell, Trockenpastell, Aquarell, Monotypie, Tusche.",
    "fr": "Maria Krcha-Radecka, Cracovie, petite-nièce d’Emil Krcha : galerie de peintures, huile, acrylique, pastel gras, pastel sec, aquarelle, monotype, encre.",
    "zh": "Maria Krcha-Radecka，克拉科夫，Emil Krcha 的侄孙女：绘画画廊，油画、丙烯画、油画棒、软粉彩、水彩、单版画与水墨。",
}
HERO_TITLE = {
    "pl": "Maria Krcha, obrazy olejne",
    "en": "Maria Krcha, oil paintings",
    "de": "Maria Krcha, Ölgemälde",
    "fr": "Maria Krcha, peintures à l’huile",
    "zh": "Maria Krcha，油画",
}
HERO_SUB = {  # the former H1
    "pl": "Galeria w półmroku",
    "en": "Gallery in half-light",
    "de": "Galerie im Halbdunkel",
    "fr": "Galerie dans la pénombre",
    "zh": "半明半暗的画廊",
}
HERO_INTRO = {
    "pl": "Maria Krcha-Radecka, malarka z Krakowa. Galeria obrazów: malarstwo olejne i akrylowe, pastel olejny, pastel suchy, akwarela, monotypia, tusz oraz grafika.",
    "en": "Maria Krcha-Radecka, a painter from Kraków. A painting gallery of oil and acrylic painting, oil pastel and soft pastel, watercolour, monotype, ink and graphic art.",
    "de": "Maria Krcha-Radecka, Malerin aus Krakau. Gemäldegalerie mit Ölmalerei und Acrylmalerei, Ölpastell und Trockenpastell, Aquarell, Monotypie, Tusche und Grafik.",
    "fr": "Maria Krcha-Radecka, peintre de Cracovie. Galerie de peintures : peinture à l’huile et peinture acrylique, pastel gras et pastel sec, aquarelle, monotype, encre et arts graphiques.",
    "zh": "Maria Krcha-Radecka，来自克拉科夫的画家。绘画画廊：油画与丙烯画、油画棒与软粉彩、水彩、单版画、水墨与版画。",
}
OG_IMAGE_ALT = {
    "pl": "Spirala — obraz Marii Krcha",
    "en": "Spirala — a painting by Maria Krcha",
    "de": "Spirala — ein Gemälde von Maria Krcha",
    "fr": "Spirala — une peinture de Maria Krcha",
    "zh": "Spirala——Maria Krcha 的画作",
}

# Person.knowsAbout (no investment wording).
KNOWS_ABOUT = {
    "pl": [
        "galeria obrazów", "malarstwo", "malarstwo olejne", "obrazy olejne", "olej", "obrazy na płótnie",
        "stara technika laserunkowa", "laserunek", "malarstwo akrylowe", "pastel olejny", "pastel suchy",
        "akwarela", "monotypia", "tusz", "grafika", "rysunek", "ceramika", "scenografia",
        "sztuka polska", "obrazy dla dzieci", "wystrój pokoju dziecięcego", "Kraków",
    ],
    "en": [
        "painting gallery", "painting", "oil painting", "oil paintings", "oil", "oil on canvas",
        "old-master glazing", "glazing technique", "acrylic painting", "oil pastel", "soft pastel",
        "watercolour", "monotype", "ink", "graphic art", "drawing", "ceramics", "stage design",
        "Polish art", "paintings for children", "children's room decor", "Kraków",
    ],
    "de": [
        "Gemäldegalerie", "Malerei", "Ölmalerei", "Ölgemälde", "Öl", "Ölgemälde auf Leinwand",
        "Lasurtechnik", "Lasurmalerei", "Acrylmalerei", "Ölpastell", "Trockenpastell",
        "Aquarell", "Monotypie", "Tusche", "Grafik", "Zeichnung", "Keramik", "Bühnenbild",
        "polnische Kunst", "Bilder für Kinder", "Kinderzimmer-Deko", "Krakau",
    ],
    "fr": [
        "galerie de peintures", "peinture", "peinture à l’huile", "peintures à l’huile", "huile", "peinture sur toile",
        "technique du glacis", "peinture acrylique", "pastel gras", "pastel sec",
        "aquarelle", "monotype", "encre", "arts graphiques", "dessin", "céramique", "scénographie",
        "art polonais", "tableaux pour enfants", "décoration de chambre d’enfant", "Cracovie",
    ],
    "zh": [
        "绘画画廊", "绘画", "油画", "油彩", "布面油画", "罩染", "透明薄涂法", "丙烯画", "油画棒", "软粉彩",
        "水彩", "单版画", "水墨", "版画", "素描", "陶瓷", "舞台美术",
        "波兰艺术", "适合儿童的画", "儿童房装饰", "克拉科夫",
    ],
}
PERSON_JOB = {
    "pl": "Malarka i scenografka",
    "en": "Painter and stage designer",
    "de": "Malerin und Bühnenbildnerin",
    "fr": "Peintre et scénographe",
    "zh": "画家与舞台美术家",
}
PLACE_NAME = {"pl": "Kraków", "en": "Kraków", "de": "Krakau", "fr": "Cracovie", "zh": "克拉科夫"}

# ---------------------------------------------------------------- footer / links
PAGES_FOOTER_LABEL = PAGES_NAV_ARIA

# ---------------------------------------------------------------- sub-pages
# Each page: title, description, kicker, h1, lead (list of paragraphs).
PAGES = {
    "olej": {
        "title": {
            "pl": "Obrazy olejne Marii Krcha — malarstwo olejne, Kraków",
            "en": "Maria Krcha oil paintings — oil painting, Kraków",
            "de": "Ölgemälde von Maria Krcha — Ölmalerei, Krakau",
            "fr": "Peintures à l’huile de Maria Krcha — Cracovie",
            "zh": "Maria Krcha 的油画 — 油画与绘画画廊，克拉科夫",
        },
        "desc": {
            "pl": "Galeria obrazów: malarstwo olejne Maria Krcha-Radecka z Krakowa. Obrazy olejne na płótnie i desce w ciemnych ramach, technika laserunku. Ceny na zapytanie.",
            "en": "Painting gallery: oil painting by Maria Krcha-Radecka from Kraków. Oil on canvas and panel in dark frames, glazing technique. Prices on request.",
            "de": "Gemäldegalerie: Ölmalerei von Maria Krcha-Radecka aus Krakau. Öl auf Leinwand und Holz in dunklen Rahmen, Lasurtechnik. Preise auf Anfrage.",
            "fr": "Galerie de peintures : peinture à l’huile de Maria Krcha-Radecka, Cracovie. Huile sur toile et sur panneau, cadres sombres, glacis. Prix sur demande.",
            "zh": "绘画画廊：来自克拉科夫的 Maria Krcha-Radecka 的油画。布面与木板油画，深色画框，罩染技法。价格面议。",
        },
        "kicker": {
            "pl": "Malarstwo olejne · Kraków",
            "en": "Oil painting · Kraków",
            "de": "Ölmalerei · Krakau",
            "fr": "Peinture à l’huile · Cracovie",
            "zh": "油画 · 克拉科夫",
        },
        "h1": {
            "pl": "Obrazy olejne Marii Krcha",
            "en": "Oil paintings by Maria Krcha",
            "de": "Ölgemälde von Maria Krcha",
            "fr": "Peintures à l’huile de Maria Krcha",
            "zh": "Maria Krcha 的油画",
        },
        "lead": {
            "pl": ["Malarstwo olejne: Maria Krcha-Radecka, malarka z Krakowa. Galeria obrazów — oleje na płótnie i na desce, pokazane w oryginalnych ciemnych ramach."],
            "en": ["Oil painting by Maria Krcha-Radecka, a painter from Kraków. A painting gallery of oils on canvas and on panel, shown in their original dark frames."],
            "de": ["Ölmalerei von Maria Krcha-Radecka, Malerin aus Krakau. Gemäldegalerie mit Ölbildern auf Leinwand und auf Holz in ihren originalen dunklen Rahmen."],
            "fr": ["Peinture à l’huile de Maria Krcha-Radecka, peintre de Cracovie. Galerie de peintures : huiles sur toile et sur panneau, dans leurs cadres sombres d’origine."],
            "zh": ["Maria Krcha-Radecka 是克拉科夫的画家，从事油画创作。绘画画廊展出布面与木板油画，均配原装深色画框。"],
        },
        "h2_craft": {
            "pl": "Malarstwo olejne i laserunek",
            "en": "Oil painting and glazing",
            "de": "Ölmalerei und Lasurtechnik",
            "fr": "Peinture à l’huile et glacis",
            "zh": "油画与罩染技法",
        },
    },
    "akwarela": {
        "title": {
            "pl": "Akwarele Marii Krcha — akwarela, tusz i kredka, Kraków",
            "en": "Maria Krcha watercolours — watercolour and ink, Kraków",
            "de": "Aquarelle von Maria Krcha — Aquarell und Tusche, Krakau",
            "fr": "Aquarelles de Maria Krcha — aquarelle et encre, Cracovie",
            "zh": "Maria Krcha 的水彩 — 水彩与水墨，克拉科夫",
        },
        "desc": {
            "pl": "Akwarela Maria Krcha-Radecka, Kraków: pejzaże i miasta, akwarela z kredką, projekty kostiumów, ilustracje (akwarela i tusz). Galeria obrazów.",
            "en": "Watercolour by Maria Krcha-Radecka, Kraków: landscapes and cities, watercolour with crayon, costume designs, illustrations in watercolour and ink.",
            "de": "Aquarell von Maria Krcha-Radecka, Krakau: Landschaften und Städte, Aquarell mit Farbstift, Kostümentwürfe, Illustrationen in Aquarell und Tusche.",
            "fr": "Aquarelle de Maria Krcha-Radecka, Cracovie : paysages et villes, aquarelle et crayon, projets de costumes, illustrations à l’aquarelle et à l’encre.",
            "zh": "克拉科夫 Maria Krcha-Radecka 的水彩：风景与城市、水彩加彩铅、服装设计、插图（水彩与水墨）。绘画画廊，价格面议。",
        },
        "kicker": {
            "pl": "Akwarela · Kraków",
            "en": "Watercolour · Kraków",
            "de": "Aquarell · Krakau",
            "fr": "Aquarelle · Cracovie",
            "zh": "水彩 · 克拉科夫",
        },
        "h1": {
            "pl": "Akwarele Marii Krcha",
            "en": "Watercolours by Maria Krcha",
            "de": "Aquarelle von Maria Krcha",
            "fr": "Aquarelles de Maria Krcha",
            "zh": "Maria Krcha 的水彩",
        },
        "lead": {
            "pl": ["Akwarela: Maria Krcha-Radecka, malarka z Krakowa. W galerii obrazów — pejzaże i miasta, akwarela z kredką, projekty kostiumów oraz ilustracje dla dzieci (akwarela i tusz)."],
            "en": ["Watercolour by Maria Krcha-Radecka, a painter from Kraków. The painting gallery shows landscapes and cities, watercolour with crayon, costume designs and illustrations for children (watercolour and ink)."],
            "de": ["Aquarell von Maria Krcha-Radecka, Malerin aus Krakau. Die Gemäldegalerie zeigt Landschaften und Städte, Aquarell mit Farbstift, Kostümentwürfe und Illustrationen für Kinder (Aquarell und Tusche)."],
            "fr": ["Aquarelle de Maria Krcha-Radecka, peintre de Cracovie. La galerie de peintures présente paysages et villes, aquarelle et crayon, projets de costumes et illustrations pour enfants (aquarelle et encre)."],
            "zh": ["Maria Krcha-Radecka 是克拉科夫的画家，创作水彩。绘画画廊展出风景与城市、水彩加彩铅、服装设计，以及儿童插图（水彩与水墨）。"],
        },
    },
    "monotypia": {
        "title": {
            "pl": "Monotypie Marii Krcha — monotypia i grafika, Kraków",
            "en": "Maria Krcha monotypes — monotype and graphic art, Kraków",
            "de": "Monotypien von Maria Krcha — Monotypie und Grafik, Krakau",
            "fr": "Monotypes de Maria Krcha — monotype et arts graphiques",
            "zh": "Maria Krcha 的单版画 — 单版画与版画，克拉科夫",
        },
        "desc": {
            "pl": "Monotypia Maria Krcha-Radecka, Kraków: odbitki liści z akwarelą, monotypie i grafika. Galeria obrazów. Ceny na zapytanie.",
            "en": "Monotype by Maria Krcha-Radecka, Kraków: leaf prints with watercolour, monotypes and graphic art. Painting gallery. Prices on request.",
            "de": "Monotypie von Maria Krcha-Radecka, Krakau: Blattdrucke mit Aquarell, Monotypien und Grafik. Gemäldegalerie. Preise auf Anfrage.",
            "fr": "Monotype de Maria Krcha-Radecka, Cracovie : empreintes de feuilles et aquarelle, monotypes et arts graphiques. Galerie de peintures.",
            "zh": "克拉科夫 Maria Krcha-Radecka 的单版画：叶印与水彩、单版画与版画。绘画画廊，价格面议。",
        },
        "kicker": {
            "pl": "Monotypia · grafika",
            "en": "Monotype · graphic art",
            "de": "Monotypie · Grafik",
            "fr": "Monotype · arts graphiques",
            "zh": "单版画 · 版画",
        },
        "h1": {
            "pl": "Monotypie Marii Krcha",
            "en": "Monotypes by Maria Krcha",
            "de": "Monotypien von Maria Krcha",
            "fr": "Monotypes de Maria Krcha",
            "zh": "Maria Krcha 的单版画",
        },
        "lead": {
            "pl": ["Monotypia to technika graficzna, w której powstaje jeden, niepowtarzalny odbitek. Maria Krcha-Radecka z Krakowa łączy ją z akwarelą — odbitki liści i monotypie z tytułami takimi jak «Ślimaki w mieście» czy «Zegar i pszczoła»."],
            "en": ["Monotype is a graphic art technique that produces a single, unique print. Maria Krcha-Radecka from Kraków combines it with watercolour: leaf prints and monotypes with titles such as “Snails in the City” and “Clock and Bee”."],
            "de": ["Die Monotypie ist eine grafische Technik, die einen einzigen, unwiederholbaren Abdruck ergibt. Maria Krcha-Radecka aus Krakau verbindet sie mit Aquarell: Blattdrucke und Monotypien wie «Schnecken in der Stadt» und «Uhr und Biene»."],
            "fr": ["Le monotype est une technique des arts graphiques qui donne une seule épreuve unique. Maria Krcha-Radecka, de Cracovie, l’associe à l’aquarelle : empreintes de feuilles et monotypes comme «Escargots en ville» et «Horloge et abeille»."],
            "zh": ["单版画是一种版画技法，每次只得到一幅独一无二的印迹。克拉科夫的 Maria Krcha-Radecka 将它与水彩结合：叶印，以及《城中的蜗牛》《钟与蜜蜂》等单版画。"],
        },
    },
    "techniki": {
        "title": {
            "pl": "Techniki Marii Krcha: olej, akryl, pastel, akwarela, tusz",
            "en": "Techniques of Maria Krcha: oil, acrylic, pastel, ink",
            "de": "Techniken von Maria Krcha: Öl, Acryl, Pastell, Tusche",
            "fr": "Techniques de Maria Krcha : huile, acrylique, pastel, encre",
            "zh": "Maria Krcha 的技法：油画、丙烯、粉彩、水彩、水墨",
        },
        "desc": {
            "pl": "Techniki Maria Krcha-Radecka, Kraków: malarstwo olejne i akrylowe, pastel olejny, pastel suchy, akwarela, monotypia, tusz i grafika. Galeria obrazów.",
            "en": "Techniques of Maria Krcha-Radecka, Kraków: oil and acrylic painting, oil pastel, soft pastel, watercolour, monotype, ink and graphic art. Painting gallery.",
            "de": "Techniken von Maria Krcha-Radecka, Krakau: Öl- und Acrylmalerei, Ölpastell, Trockenpastell, Aquarell, Monotypie, Tusche und Grafik. Gemäldegalerie.",
            "fr": "Techniques de Maria Krcha-Radecka, Cracovie : peinture à l’huile et acrylique, pastel gras, pastel sec, aquarelle, monotype, encre. Galerie de peintures.",
            "zh": "克拉科夫 Maria Krcha-Radecka 的技法：油画、丙烯画、油画棒、软粉彩、水彩、单版画、水墨与版画。绘画画廊。",
        },
        "kicker": {
            "pl": "Techniki · malarstwo i grafika",
            "en": "Techniques · painting and graphic art",
            "de": "Techniken · Malerei und Grafik",
            "fr": "Techniques · peinture et arts graphiques",
            "zh": "技法 · 绘画与版画",
        },
        "h1": {
            "pl": "Techniki Marii Krcha",
            "en": "Techniques of Maria Krcha",
            "de": "Techniken von Maria Krcha",
            "fr": "Techniques de Maria Krcha",
            "zh": "Maria Krcha 的技法",
        },
        "lead": {
            "pl": ["Maria Krcha-Radecka, malarka z Krakowa, pracuje w technikach: malarstwo olejne, malarstwo akrylowe, pastel olejny, pastel suchy, akwarela, monotypia (grafika) i tusz. Poniżej każda technika z odnośnikiem do prac na stronie — tam, gdzie już je pokazujemy."],
            "en": ["Maria Krcha-Radecka, a painter from Kraków, works in oil painting, acrylic painting, oil pastel, soft pastel, watercolour, monotype (graphic art) and ink. Below, each technique links to the works on this site wherever they are already shown."],
            "de": ["Maria Krcha-Radecka, Malerin aus Krakau, arbeitet mit Ölmalerei, Acrylmalerei, Ölpastell, Trockenpastell, Aquarell, Monotypie (Grafik) und Tusche. Unten verweist jede Technik auf die Arbeiten auf dieser Seite, soweit sie bereits gezeigt werden."],
            "fr": ["Maria Krcha-Radecka, peintre de Cracovie, travaille la peinture à l’huile, la peinture acrylique, le pastel gras, le pastel sec, l’aquarelle, le monotype (arts graphiques) et l’encre. Ci-dessous, chaque technique renvoie aux œuvres du site lorsqu’elles y sont déjà présentées."],
            "zh": ["Maria Krcha-Radecka 是克拉科夫的画家，创作涉及油画、丙烯画、油画棒、软粉彩、水彩、单版画（版画）与水墨。下面每种技法都链接到本站已展示的作品。"],
        },
    },
    "bio": {
        "title": {
            "pl": "Maria Krcha-Radecka, Kraków — wnuczka stryjeczna Emila Krcha",
            "en": "Maria Krcha-Radecka, Kraków — great-niece of Emil Krcha",
            "de": "Maria Krcha-Radecka, Krakau — Großnichte von Emil Krcha",
            "fr": "Maria Krcha-Radecka, Cracovie — petite-nièce d’Emil Krcha",
            "zh": "Maria Krcha-Radecka，克拉科夫 — Emil Krcha 的侄孙女",
        },
        "desc": {
            "pl": "Maria Krcha-Radecka, malarka z Krakowa, wnuczka stryjeczna Emila Krcha: malarstwo olejne i akrylowe, pastel olejny, pastel suchy, akwarela, monotypia.",
            "en": "Maria Krcha-Radecka, painter from Kraków, great-niece of Emil Krcha: oil and acrylic painting, oil pastel, soft pastel, watercolour, monotype, ink.",
            "de": "Maria Krcha-Radecka, Malerin aus Krakau, Großnichte von Emil Krcha: Öl- und Acrylmalerei, Ölpastell, Trockenpastell, Aquarell, Monotypie, Tusche.",
            "fr": "Maria Krcha-Radecka, peintre de Cracovie, petite-nièce d’Emil Krcha : huile, acrylique, pastel gras, pastel sec, aquarelle, monotype, encre.",
            "zh": "克拉科夫画家 Maria Krcha-Radecka，Emil Krcha 的侄孙女：油画、丙烯画、油画棒、软粉彩、水彩、单版画、水墨。",
        },
        "kicker": {
            "pl": "O artystce · Kraków",
            "en": "About the artist · Kraków",
            "de": "Über die Künstlerin · Krakau",
            "fr": "À propos de l’artiste · Cracovie",
            "zh": "关于艺术家 · 克拉科夫",
        },
        "h1": {
            "pl": "O artystce: Maria Krcha-Radecka",
            "en": "About the artist: Maria Krcha-Radecka",
            "de": "Über die Künstlerin: Maria Krcha-Radecka",
            "fr": "À propos de l’artiste : Maria Krcha-Radecka",
            "zh": "关于艺术家：Maria Krcha-Radecka",
        },
        "lead": {
            "pl": ["Maria Krcha-Radecka — malarka i scenografka z Krakowa. Malarstwo olejne i akrylowe, pastel olejny, pastel suchy, akwarela, monotypia, tusz oraz grafika."],
            "en": ["Maria Krcha-Radecka — painter and stage designer from Kraków. Oil and acrylic painting, oil pastel, soft pastel, watercolour, monotype, ink and graphic art."],
            "de": ["Maria Krcha-Radecka — Malerin und Bühnenbildnerin aus Krakau. Öl- und Acrylmalerei, Ölpastell, Trockenpastell, Aquarell, Monotypie, Tusche und Grafik."],
            "fr": ["Maria Krcha-Radecka — peintre et scénographe de Cracovie. Peinture à l’huile et acrylique, pastel gras, pastel sec, aquarelle, monotype, encre et arts graphiques."],
            "zh": ["Maria Krcha-Radecka——克拉科夫的画家与舞台美术家。油画与丙烯画、油画棒、软粉彩、水彩、单版画、水墨与版画。"],
        },
        "h2_life": {
            "pl": "Życiorys i scenografia",
            "en": "Biography and stage design",
            "de": "Lebenslauf und Bühnenbild",
            "fr": "Parcours et scénographie",
            "zh": "生平与舞台美术",
        },
        "h2_oil": {
            "pl": "Malarstwo olejne",
            "en": "Oil painting",
            "de": "Ölmalerei",
            "fr": "Peinture à l’huile",
            "zh": "油画",
        },
        "h2_emil": {
            "pl": "Emil Krcha",
            "en": "Emil Krcha",
            "de": "Emil Krcha",
            "fr": "Emil Krcha",
            "zh": "Emil Krcha",
        },
    },
    "emil": {
        "title": {
            "pl": "Emil Krcha (1894–1972) — malarz | krcha.art",
            "en": "Emil Krcha (1894–1972) – Polish painter | krcha.art",
            "de": "Emil Krcha (1894–1972) – polnischer Maler | krcha.art",
            "fr": "Emil Krcha (1894–1972) – peintre polonais | krcha.art",
            "zh": "Emil Krcha (1894–1972) — 波兰画家 | krcha.art",
        },
        "desc": {
            "pl": "Emil Krcha (1894–1972) — polski malarz postimpresjonista, profesor ASP w Krakowie i PWSSP we Wrocławiu, dziadek stryjeczny Marii Krcha. Biogram i kontekst rodzinny.",
            "en": "Emil Krcha (1894–1972) – Polish post-impressionist painter, professor at the Academy of Fine Arts in Kraków and Wrocław, great-uncle of Maria Krcha. Biography and family context.",
            "de": "Emil Krcha (1894–1972) – polnischer postimpressionistischer Maler, Professor an den Kunstakademien in Krakau und Breslau, Großonkel von Maria Krcha. Biografie.",
            "fr": "Emil Krcha (1894–1972) – peintre post-impressionniste polonais, professeur aux Beaux-Arts de Cracovie et Wrocław, grand-oncle de Maria Krcha. Biographie.",
            "zh": "Emil Krcha（1894–1972）——波兰后印象派画家，克拉科夫与弗罗茨瓦夫美术学院教授，Maria Krcha 的叔祖父。生平简介与家族背景。",
        },
        "kicker": {
            "pl": "Historia rodziny artystów · 1894–1972",
            "en": "Family of artists · 1894–1972",
            "de": "Künstlerfamilie · 1894–1972",
            "fr": "Famille d’artistes · 1894–1972",
            "zh": "艺术世家 · 1894–1972",
        },
        "h1": {
            "pl": "Emil Krcha (1894–1972) — malarz",
            "en": "Emil Krcha (1894–1972) – painter",
            "de": "Emil Krcha (1894–1972) – Maler",
            "fr": "Emil Krcha (1894–1972) – peintre",
            "zh": "Emil Krcha (1894–1972) — 画家",
        },
        "lead": {
            "pl": [
                "Emil Krcha (ur. 1894 w Kałuszu, zm. 1972 w Krakowie) — polski malarz postimpresjonista, pedagog, współzałożyciel Zrzeszenia Artystów Plastyków «Zwornik», profesor PWSSP we Wrocławiu i ASP w Krakowie.",
                "Brat dziadka Marii Krcha-Radeckiej, czyli jej dziadek stryjeczny. Ta strona ma charakter wyłącznie informacyjny — obrazy Emila Krcha nie są przedmiotem sprzedaży w galerii krcha.art.",
            ],
            "en": [
                "Emil Krcha (b. 1894 in Kałusz, d. 1972 in Kraków) – Polish post-impressionist painter, educator, co-founder of the «Zwornik» artists’ group, professor in Wrocław and at the Academy of Fine Arts in Kraków.",
                "Brother of Maria Krcha-Radecka’s grandfather (her great-uncle). This page is purely informational — paintings by Emil Krcha are not for sale at krcha.art.",
            ],
            "de": [
                "Emil Krcha (geb. 1894 in Kałusz, gest. 1972 in Krakau) – polnischer postimpressionistischer Maler, Pädagoge, Mitbegründer der Künstlergruppe «Zwornik», Professor in Breslau und an der Kunstakademie in Krakau.",
                "Bruder des Großvaters von Maria Krcha-Radecka (ihr Großonkel). Diese Seite dient ausschließlich der Information — Gemälde von Emil Krcha stehen auf krcha.art nicht zum Verkauf.",
            ],
            "fr": [
                "Emil Krcha (né en 1894 à Kałusz, mort en 1972 à Cracovie) – peintre post-impressionniste polonais, pédagogue, cofondateur du groupe «Zwornik», professeur à Wrocław et à l’Académie des Beaux-Arts de Cracovie.",
                "Frère du grand-père de Maria Krcha-Radecka (son grand-oncle). Cette page est purement informative — les tableaux d’Emil Krcha ne sont pas à vendre sur krcha.art.",
            ],
            "zh": [
                "Emil Krcha（1894年生于卡卢什，1972年卒于克拉科夫）——波兰后印象派画家、教育家、「Zwornik」艺术团体联合创始人，弗罗茨瓦夫与克拉科夫美术学院教授。",
                "他是 Maria Krcha-Radecka 祖父的兄弟（叔祖父）。本页仅供资料介绍，krcha.art 不出售 Emil Krcha 的画作。",
            ],
        },
        "h2_bio": {
            "pl": "Życiorys",
            "en": "Biography",
            "de": "Biografie",
            "fr": "Biographie",
            "zh": "生平",
        },
        "h2_work": {
            "pl": "Twórczość i wystawy",
            "en": "Work and exhibitions",
            "de": "Werk und Ausstellungen",
            "fr": "Œuvre et expositions",
            "zh": "创作与展览",
        },
        "h2_family": {
            "pl": "Pokrewieństwo z Marią Krcha i informacja o ofercie",
            "en": "Family connection to Maria Krcha and offer notice",
            "de": "Verwandtschaft mit Maria Krcha und Hinweis zum Angebot",
            "fr": "Lien familial avec Maria Krcha et mention sur l’offre",
            "zh": "与 Maria Krcha 的亲属关系及说明",
        },
        "h2_combos": {
            "pl": "Kompozycje z kadrami obrazów Emila Krcha i Marii Krcha",
            "en": "Compositions pairing frames by Emil Krcha and Maria Krcha",
            "de": "Kompositionen aus Bildausschnitten von Emil Krcha und Maria Krcha",
            "fr": "Compositions mêlant des cadres d’Emil Krcha et de Maria Krcha",
            "zh": "Emil Krcha 与 Maria Krcha 画作画面组合",
        },
        "combos_lead": {
            "pl": "Poniższe zestawienia to graficzne inspiracje (dyptyki i przenikanie) złożone z prawdziwych kadrów obrazów Emila Krcha i prac Marii Krcha. Nie są wspólną ofertą ani nowymi dziełami podszywającymi się pod oryginał.",
            "en": "The pairings below are graphic inspirations (diptychs and an overlay) combining frames from paintings by Emil Krcha and works by Maria Krcha. They are not a joint offer or original works for sale.",
            "de": "Die folgenden Zusammenstellungen sind grafische Inspirationen (Diptychen und Überblendung) aus Bildausschnitten von Emil Krcha und Maria Krcha. Sie sind kein gemeinsames Angebot.",
            "fr": "Les compositions ci-dessous sont des inspirations graphiques (diptyques et fondu) associant des cadres d’Emil Krcha et de Maria Krcha. Elles ne constituent pas une offre commune.",
            "zh": "以下图像是将 Emil Krcha 与 Maria Krcha 画作真实画面并置或叠映的视觉灵感，并非联合出售或原作。",
        },
        "h2_sources": {
            "pl": "Źródła i katalogi",
            "en": "Sources and catalogues",
            "de": "Quellen und Kataloge",
            "fr": "Sources et catalogues",
            "zh": "资料来源与目录",
        },
    },
}

# /techniki/ — one block per technique. "page" = sub-page with works (or None),
# "anchor" = home anchor when works exist only on the home page.
TECH_BLOCKS = [
    {
        "id": "olej",
        "h2": {"pl": "Malarstwo olejne", "en": "Oil painting", "de": "Ölmalerei", "fr": "Peinture à l’huile", "zh": "油画"},
        "text_key": "bio.p3",  # reuse the biography sentence about glazing
        "page": "olej",
    },
    {
        "id": "akryl",
        "h2": {"pl": "Malarstwo akrylowe", "en": "Acrylic painting", "de": "Acrylmalerei", "fr": "Peinture acrylique", "zh": "丙烯画"},
        "text": {
            "pl": "Farby akrylowe schną szybko i dają równe, kryjące barwy; można nimi malować na płótnie, desce i papierze.",
            "en": "Acrylic paints dry quickly and give even, opaque colour; they can be used on canvas, board and paper.",
            "de": "Acrylfarben trocknen schnell und ergeben gleichmäßige, deckende Farben; sie lassen sich auf Leinwand, Holz und Papier verwenden.",
            "fr": "Les peintures acryliques sèchent vite et donnent des couleurs uniformes et couvrantes ; on les utilise sur toile, panneau et papier.",
            "zh": "丙烯颜料干燥快，色彩均匀且覆盖力强，可用于画布、木板和纸张。",
        },
        "page": None,
    },
    {
        "id": "pastel-olejny",
        "h2": {"pl": "Pastel olejny", "en": "Oil pastel", "de": "Ölpastell", "fr": "Pastel gras", "zh": "油画棒"},
        "text": {
            "pl": "Pastel olejny to kolorowe sztyfty pigmentu w oleistym spoiwie: dają gęste, kryjące kreski i można je mieszać na papierze.",
            "en": "Oil pastels are sticks of pigment in an oily binder: they give dense, opaque strokes and can be blended on paper.",
            "de": "Ölpastelle sind Farbstifte aus Pigment in öligem Bindemittel: Sie liefern dichte, deckende Striche und lassen sich auf Papier vermischen.",
            "fr": "Le pastel gras est un bâtonnet de pigment dans un liant huileux : il donne des traits denses et couvrants et se mélange sur le papier.",
            "zh": "油画棒是以油性黏合剂固定颜料的色棒，笔触浓厚、覆盖力强，可在纸上混色。",
        },
        "page": None,
    },
    {
        "id": "pastel-suchy",
        "h2": {"pl": "Pastel suchy", "en": "Soft pastel", "de": "Trockenpastell", "fr": "Pastel sec", "zh": "软粉彩"},
        "text": {
            "pl": "Pastel suchy to sprasowany pigment w sztyfcie: daje miękkie, matowe barwy, które można rozcierać.",
            "en": "Soft pastel is pressed pigment in stick form: it gives soft, matt colour that can be blended by rubbing.",
            "de": "Trockenpastell ist gepresstes Pigment in Stiftform: Es ergibt weiche, matte Farben, die sich verreiben lassen.",
            "fr": "Le pastel sec est du pigment pressé en bâtonnet : il donne des couleurs douces et mates que l’on peut estomper.",
            "zh": "软粉彩是压制成条的颜料，色彩柔和、哑光，可以揉擦晕染。",
        },
        "page": None,
    },
    {
        "id": "akwarela",
        "h2": {"pl": "Akwarela", "en": "Watercolour", "de": "Aquarell", "fr": "Aquarelle", "zh": "水彩"},
        "text": {
            "pl": "Akwarela to farby wodne na papierze: przejrzyste, lekkie plamy barwy. W pracach Marii często łączy się z kredką, ołówkiem lub tuszem.",
            "en": "Watercolour is water-based paint on paper: transparent, light washes of colour. In Maria’s works it is often combined with crayon, pencil or ink.",
            "de": "Aquarell ist wasserbasierte Farbe auf Papier: durchsichtige, leichte Farbflächen. In Marias Arbeiten verbindet es sich oft mit Farbstift, Bleistift oder Tusche.",
            "fr": "L’aquarelle est une peinture à l’eau sur papier : des lavis transparents et légers. Dans les œuvres de Maria, elle s’associe souvent au crayon de couleur, au crayon ou à l’encre.",
            "zh": "水彩是纸上的水性颜料，色块通透轻盈。在 Maria 的作品中，水彩常与彩铅、铅笔或墨水结合。",
        },
        "page": "akwarela",
    },
    {
        "id": "monotypia",
        "h2": {"pl": "Monotypia i grafika", "en": "Monotype and graphic art", "de": "Monotypie und Grafik", "fr": "Monotype et arts graphiques", "zh": "单版画与版画"},
        "text": {
            "pl": "Monotypia to technika graficzna, w której powstaje jeden, niepowtarzalny odbitek. W pracach Marii łączy się z akwarelą: odbitki liści i akwarela.",
            "en": "Monotype is a graphic art technique that produces a single, unique print. In Maria’s works it is combined with watercolour: leaf prints and watercolour.",
            "de": "Die Monotypie ist eine grafische Technik, die einen einzigen, unwiederholbaren Abdruck ergibt. In Marias Arbeiten verbindet sie sich mit Aquarell: Blattdrucke und Aquarell.",
            "fr": "Le monotype est une technique des arts graphiques qui donne une seule épreuve unique. Dans les œuvres de Maria, il s’associe à l’aquarelle : empreintes de feuilles et aquarelle.",
            "zh": "单版画是一种版画技法，每次只得到一幅独一无二的印迹。在 Maria 的作品中，它与水彩结合：叶印与水彩。",
        },
        "page": "monotypia",
    },
    {
        "id": "tusz",
        "h2": {"pl": "Tusz", "en": "Ink", "de": "Tusche", "fr": "Encre", "zh": "水墨"},
        "text": {
            "pl": "Tusz to płynny pigment do rysowania piórkiem i pędzlem. W pracach Marii pojawia się w rysunkach i kolażach oraz w ilustracjach (akwarela i tusz).",
            "en": "Ink is a liquid pigment for drawing with pen and brush. In Maria’s works it appears in drawings and collages and in illustrations (watercolour and ink).",
            "de": "Tusche ist ein flüssiges Pigment zum Zeichnen mit Feder und Pinsel. In Marias Arbeiten erscheint sie in Zeichnungen und Collagen sowie in Illustrationen (Aquarell und Tusche).",
            "fr": "L’encre est un pigment liquide pour dessiner à la plume et au pinceau. Dans les œuvres de Maria, elle apparaît dans des dessins et collages et dans des illustrations (aquarelle et encre).",
            "zh": "墨水是用笔和毛笔绘制的液态颜料。在 Maria 的作品中，它出现在素描与拼贴，以及插图（水彩与水墨）里。",
        },
        "page": None,
        "anchor": "#rysunki",
    },
]
NO_WORKS_YET = {
    "pl": "Prac w tej technice nie pokazujemy jeszcze na stronie.",
    "en": "Works in this technique are not shown on the site yet.",
    "de": "Arbeiten in dieser Technik zeigen wir auf der Seite noch nicht.",
    "fr": "Les œuvres dans cette technique ne sont pas encore présentées sur le site.",
    "zh": "本站暂未展示该技法的作品。",
}
WORKS_LINK_PREFIX = {
    "pl": "Prace na stronie:",
    "en": "Works on the site:",
    "de": "Arbeiten auf der Seite:",
    "fr": "Œuvres sur le site :",
    "zh": "本站作品：",
}
INK_LINK_LABEL = {
    "pl": "Tusz, kolaż i punkt zbiegu (strona główna)",
    "en": "Ink, collage and vanishing point (home page)",
    "de": "Tusche, Collage und Fluchtpunkt (Startseite)",
    "fr": "Encre, collage et point de fuite (page d’accueil)",
    "zh": "水墨、拼贴与灭点（首页）",
}

SKIP_CONTENT = {
    "pl": "Przejdź do treści",
    "en": "Skip to content",
    "de": "Zum Inhalt springen",
    "fr": "Aller au contenu",
    "zh": "跳到正文",
}
MENU_ARIA = {
    "pl": "Menu stron",
    "en": "Page menu",
    "de": "Seitenmenü",
    "fr": "Menu des pages",
    "zh": "页面菜单",
}
BREADCRUMB_ARIA = {"pl": "Okruszki", "en": "Breadcrumb", "de": "Brotkrumen", "fr": "Fil d’Ariane", "zh": "面包屑"}
PERSON_SAMEAS = [
    "https://www.linkedin.com/in/maria-krcha-714723140",
    "https://encyklopediateatru.pl/osoby/63515/maria-krcha",
]
ALUMNI = ["Politechnika Krakowska", "Akademia Sztuk Pięknych w Krakowie"]


# ---------------------------------------------------------------- Emil Krcha (/emil-krcha/)
EMIL_SAMEAS = [
    "https://pl.wikipedia.org/wiki/Emil_Krcha",
    "https://desa.pl/pl/artysci/emil-krcha/",
    "https://artinfo.pl/artysci/emil-krcha",
    "https://viaf.org/viaf/26894306",
    "https://isni.org/isni/0000000051029947",
    "https://dbn.bn.org.pl/descriptor-details/9810537394205606",
]
EMIL_JOB = {
    "pl": "Malarz postimpresjonista, profesor ASP w Krakowie i PWSSP we Wrocławiu",
    "en": "Post-impressionist painter, professor of fine arts",
    "de": "Postimpressionistischer Maler, Professor für Bildende Kunst",
    "fr": "Peintre post-impressionniste, professeur aux Beaux-Arts",
    "zh": "后印象派画家、美术学院教授",
}
EMIL_BIO_LINK_DESC = {
    "pl": "zobacz pełny biogram malarza (1894–1972) i źródła.",
    "en": "read the full biography of the painter (1894–1972) and sources.",
    "de": "zur vollständigen Biografie des Malers (1894–1972) und Quellen.",
    "fr": "voir la biographie complète du peintre (1894–1972) et les sources.",
    "zh": "查看画家完整生平（1894–1972）与资料来源。",
}
EMIL_BIO_PARAS = {
    "pl": [
        "Emil Krcha urodził się w 1894 roku w Kałuszu, a zmarł w 1972 roku w Krakowie. W sierpniu 1914 roku wstąpił do I Brygady Legionów Polskich (nosił pseudonim «Korsak»); od 1916 roku służył w armii austriackiej, pod koniec 1917 roku w Polskim Korpusie Posiłkowym, a w 1918 roku przeszedł do rezerwy.",
        "W latach 1919–1925 studiował malarstwo w Akademii Sztuk Pięknych w Krakowie w pracowniach Teodora Axentowicza, Stanisława Kamockiego i Ignacego Pieńkowskiego. Dzięki stypendium rządowemu kontynuował naukę w Paryżu (1925 oraz 1927–1931) i odbył podróże artystyczne do Holandii oraz Belgii. W 1931 roku miał pierwszą wystawę indywidualną w paryskiej galerii Leopolda Zborowskiego.",
        "Od 1922 roku należał do Związku Polskich Artystów Plastyków. Był współzałożycielem Zrzeszenia Artystów Plastyków «Zwornik» (1928), z którym wystawiał w latach 1929–1933. Przed wojną mieszkał w Krzemieńcu — uczył rysunku w miejscowym liceum i zorganizował Rysunkowe Ognisko Wakacyjne — a w 1943 roku przeniósł się do Krakowa.",
        "W 1945 roku zamieszkał we Wrocławiu, gdzie obok Eugeniusza Gepperta współorganizował Państwową Wyższą Szkołę Sztuk Pięknych i objął w niej stanowisko profesora. W 1950 roku wrócił do Krakowa, gdzie wykładał na Akademii Sztuk Pięknych. Poza malarstwem zajmował się także muzyką — ukończył studia muzyczne u prof. Kazimierza Skarżyńskiego i był wiolonczelistą.",
    ],
    "en": [
        "Emil Krcha was born in 1894 in Kałusz and died in 1972 in Kraków. During the First World War he served in the Polish Legions (under the pseudonym ‘Korsak’) before entering the reserve in 1918.",
        "Between 1919 and 1925 he studied painting at the Academy of Fine Arts in Kraków under Teodor Axentowicz, Stanisław Kamocki and Ignacy Pieńkowski. Supported by a government scholarship, he continued his studies in Paris (1925 and 1927–1931) and travelled to the Netherlands and Belgium. In 1931 he held his first solo exhibition at Leopold Zborowski’s gallery in Paris.",
        "He joined the Association of Polish Visual Artists in 1922 and co-founded the ‘Zwornik’ artists’ group (1928), exhibiting with it between 1929 and 1933. Before the Second World War he lived in Krzemieniec, teaching drawing at the local lyceum and organizing a summer drawing centre; in 1943 he moved to Kraków.",
        "In 1945 he settled in Wrocław, where alongside Eugeniusz Geppert he co-organized the State Higher School of Fine Arts and served as professor. In 1950 he returned to Kraków to lecture at the Academy of Fine Arts. Beyond painting, he was an accomplished cellist who completed music studies under Prof. Kazimierz Skarżyński.",
    ],
    "de": [
        "Emil Krcha wurde 1894 in Kałusz geboren und starb 1972 in Krakau. Von 1919 bis 1925 studierte er Malerei an der Akademie der Bildenden Künste in Krakau bei Teodor Axentowicz, Stanisław Kamocki und Ignacy Pieńkowski.",
        "Dank eines Regierungsstipendiums setzte er sein Studium in Paris fort (1925 sowie 1927–1931) und reiste in die Niederlande und nach Belgien. 1931 fand seine erste Einzelausstellung in der Pariser Galerie von Leopold Zborowski statt.",
        "Er war Mitbegründer der Künstlergruppe «Zwornik» (1928) und lehrte vor dem Zweiten Weltkrieg Zeichnen in Krzemieniec. 1943 zog er nach Krakau.",
        "1945 ging er nach Breslau, wo er neben Eugeniusz Geppert die Staatliche Hochschule für Bildende Künste mitaufbaute und als Professor wirkte. 1950 kehrte er nach Krakau zurück und lehrte an der Kunstakademie. Neben der Malerei war er ausgebildeter Cellist.",
    ],
    "fr": [
        "Emil Krcha est né en 1894 à Kałusz et mort en 1972 à Cracovie. De 1919 à 1925, il étudia la peinture à l’Académie des Beaux-Arts de Cracovie dans les ateliers de Teodor Axentowicz, Stanisław Kamocki et Ignacy Pieńkowski.",
        "Grâce à une bourse gouvernementale, il poursuivit ses études à Paris (1925 et 1927–1931) et voyagea aux Pays-Bas et en Belgique. En 1931, il présenta sa première exposition personnelle à la galerie de Léopold Zborowski à Paris.",
        "Cofondateur du groupe d’artistes «Zwornik» (1928), il enseigna le dessin à Krzemieniec avant la Seconde Guerre mondiale, puis s’installa à Cracovie en 1943.",
        "En 1945, il participa avec Eugeniusz Geppert à la fondation de l’École supérieure des Beaux-Arts de Wrocław, où il fut professeur. En 1950, il revint enseigner à l’Académie des Beaux-Arts de Cracovie. Il était également violoncelliste diplômé.",
    ],
    "zh": [
        "Emil Krcha 于1894年生于卡卢什，1972年卒于克拉科夫。1919至1925年间，他在克拉科夫美术学院师从 Teodor Axentowicz、Stanisław Kamocki 和 Ignacy Pieńkowski 研习绘画。",
        "凭借政府奖学金，他于1925年及1927至1931年赴巴黎深造，并游历荷兰与比利时。1931年，他在巴黎 Leopold Zborowski 画廊举办首次个展。",
        "他是「Zwornik」艺术团体（1928年）的联合创始人，战前曾在克热梅涅茨任教，1943年移居克拉科夫。",
        "1945年，他与 Eugeniusz Geppert 在弗罗茨瓦夫共同筹建国立高等美术学院并担任教授；1950年返回克拉科夫美术学院执教。绘画之外，他亦是一位训练有素的大提琴手。",
    ],
}
EMIL_WORK_PARAS = {
    "pl": [
        "Tworzył techniką olejną i akwarelą — przede wszystkim pejzaże, sceny rodzajowe oraz martwe natury. Jego obrazy wyróżnia ściszony, harmonijny koloryt w ciepłych tonacjach, zróżnicowana faktura malarska i uproszczone, niekiedy prymitywizowane formy. Krytycy wskazują w twórczości Emila Krcha wpływy malarstwa holenderskiego i flamandzkiego oraz polskiej sztuki ludowej (w tym huculskiej).",
        "Swoje prace prezentował na wystawach zbiorowych i indywidualnych, m.in. w Towarzystwie Przyjaciół Sztuk Pięknych w Krakowie (1932, 1949), we Lwowie (1933), w poznańskim Salonie 33 (1934, 1937), we Wrocławiu (1960) i w Olsztynie (1961). Po śmierci artysty odbyły się wystawy jego dorobku m.in. w Bydgoszczy (1978), Wrocławiu (1979) i Sanoku (1985).",
    ],
    "en": [
        "He painted in oil and watercolour, focusing on landscapes, genre scenes and still lifes characterized by muted, harmonious warm tones, varied painterly texture and simplified forms. Critics note influences from Dutch and Flemish painting as well as Polish folk art.",
        "He exhibited widely in Poland and abroad, including at the Society of Friends of Fine Arts in Kraków (1932, 1949), Lwów (1933), Poznań (1934, 1937), Wrocław (1960) and Olsztyn (1961), with posthumous retrospectives in Bydgoszcz (1978), Wrocław (1979) and Sanok (1985).",
    ],
    "de": [
        "Er malte in Öl und Aquarell — vor allem Landschaften, Genreszenen und Stillleben in gedämpfter, harmonischer warmer Farbigkeit mit differenzierter Faktur und vereinfachten Formen, inspiriert von der niederländischen Malerei und polnischer Volkskunst.",
        "Seine Werke wurden u. a. in Krakau (1932, 1949), Lemberg (1933), Posen (1934, 1937), Breslau (1960) und Allenstein (1961) gezeigt, sowie postum in Bromberg (1978), Breslau (1979) und Sanok (1985).",
    ],
    "fr": [
        "Il peignit à l’huile et à l’aquarelle des paysages, scènes de genre et natures mortes aux teintes chaudes et harmonieuses, marqués par l’art néerlandais et l’art populaire polonais.",
        "Ses œuvres furent exposées à Cracovie (1932, 1949), Lwów (1933), Poznań (1934, 1937), Wrocław (1960) et Olsztyn (1961), ainsi que lors de rétrospectives posthumes à Bydgoszcz (1978), Wrocław (1979) et Sanok (1985).",
    ],
    "zh": [
        "他以油画与水彩创作风景、风俗画与静物，色调柔和温暖、笔触层次丰富、造型简练，融合了尼德兰绘画与波兰民间艺术的影响。",
        "他的作品曾在克拉科夫（1932、1949）、利沃夫（1933）、波兹南（1934、1937）、弗罗茨瓦夫（1960）及奥尔什丁（1961）展出，逝世后亦在比得哥什（1978）、弗罗茨瓦夫（1979）和萨诺克（1985）举办回顾展。",
    ],
}
EMIL_FAMILY_PARAS = {
    "pl": [
        "Emil Krcha (1894–1972) był bratem dziadka krakowskiej malarki i scenografki Marii Krcha-Radeckiej, czyli jej dziadkiem stryjecznym. Obie postacie łączy tradycja rodzinna i krakowskie środowisko Akademii Sztuk Pięknych.",
        "W ofercie galerii krcha.art znajdują się wyłącznie reprodukcje prac Marii Krcha (podpis «M. Krcha»). Obrazy Emila Krcha nie są przedmiotem sprzedaży.",
    ],
    "en": [
        "Emil Krcha (1894–1972) was the brother of Kraków painter and stage designer Maria Krcha-Radecka’s grandfather (her great-uncle). Both share the family artistic tradition and the Kraków Academy of Fine Arts.",
        "The krcha.art gallery offers exclusively reproductions of works by Maria Krcha (signed ‘M. Krcha’). Paintings by Emil Krcha are not for sale.",
    ],
    "de": [
        "Emil Krcha (1894–1972) war der Bruder des Großvaters der Krakauer Malerin und Bühnenbildnerin Maria Krcha-Radecka (ihr Großonkel).",
        "Im Angebot von krcha.art befinden sich ausschließlich Reproduktionen von Werken Maria Krchas (Signatur «M. Krcha»). Gemälde von Emil Krcha stehen nicht zum Verkauf.",
    ],
    "fr": [
        "Emil Krcha (1894–1972) était le frère du grand-père de la peintre et scénographe cracovienne Maria Krcha-Radecka (son grand-oncle).",
        "La galerie krcha.art propose uniquement des reproductions d’œuvres de Maria Krcha (signature «M. Krcha»). Les tableaux d’Emil Krcha ne sont pas à vendre.",
    ],
    "zh": [
        "Emil Krcha（1894–1972）是克拉科夫画家与舞台美术家 Maria Krcha-Radecka 祖父的兄弟（叔祖父）。",
        "krcha.art 画廊仅提供 Maria Krcha 作品的复制品（署名「M. Krcha」），Emil Krcha 的画作不予出售。",
    ],
}
EMIL_COMBOS = [
    {
        "img": "/zasoby-w42/inspiracje/combo-dyptyk-strypa-rzeka.jpg",
        "title": {
            "pl": "Dyptyk: Strypa i Rzeka",
            "en": "Diptych: Strypa and River",
            "de": "Diptychon: Strypa und Fluss",
            "fr": "Diptyque : Strypa et Rivière",
            "zh": "双联画：斯特雷帕河与河流",
        },
        "alt": {
            "pl": "Kompozycja dyptykowa: po lewej kadr z obrazu «Pejzaż znad Strypy» Emila Krcha (1894–1972), po prawej «Rzeka» Marii Krcha",
            "en": "Diptych composition: left frame from ‘Landscape by the Strypa’ by Emil Krcha (1894–1972), right ‘River’ by Maria Krcha",
            "de": "Diptychon-Komposition: links Ausschnitt aus «Landschaft an der Strypa» von Emil Krcha (1894–1972), rechts «Fluss» von Maria Krcha",
            "fr": "Composition en diptyque : à gauche cadre de «Paysage de la Strypa» d’Emil Krcha (1894–1972), à droite «Rivière» de Maria Krcha",
            "zh": "双联画组合：左为 Emil Krcha（1894–1972）《斯特雷帕河风景》画面，右为 Maria Krcha《河流》",
        },
        "cap": {
            "pl": "Po lewej kadr z obrazu «Pejzaż znad Strypy» Emila Krcha (1894–1972); po prawej «Rzeka» Marii Krcha. Inspiracja graficzna, nie oferta sprzedaży.",
            "en": "Left: frame from ‘Landscape by the Strypa’ by Emil Krcha (1894–1972); right: ‘River’ by Maria Krcha. Graphic inspiration, not for sale.",
            "de": "Links: Ausschnitt aus «Landschaft an der Strypa» von Emil Krcha (1894–1972); rechts: «Fluss» von Maria Krcha. Grafische Inspiration.",
            "fr": "À gauche : cadre de «Paysage de la Strypa» d’Emil Krcha (1894–1972) ; à droite : «Rivière» de Maria Krcha. Inspiration graphique.",
            "zh": "左：Emil Krcha（1894–1972）《斯特雷帕河风景》画面；右：Maria Krcha《河流》。视觉灵感，非售品。",
        },
    },
    {
        "img": "/zasoby-w42/inspiracje/combo-dyptyk-kazimierz-sukiennice.jpg",
        "title": {
            "pl": "Dyptyk: Kazimierz i Sukiennice",
            "en": "Diptych: Kazimierz and the Cloth Hall",
            "de": "Diptychon: Kazimierz und Tuchhallen",
            "fr": "Diptyque : Kazimierz et la Halle aux Draps",
            "zh": "双联画：卡齐米日与纺织会馆",
        },
        "alt": {
            "pl": "Kompozycja dyptykowa: po lewej kadr z pejzażu Kazimierza Dolnego Emila Krcha (1894–1972), po prawej «Sukiennice» Marii Krcha",
            "en": "Diptych composition: left frame from Kazimierz Dolny landscape by Emil Krcha (1894–1972), right ‘Cloth Hall’ by Maria Krcha",
            "de": "Diptychon-Komposition: links Ausschnitt einer Landschaft aus Kazimierz Dolny von Emil Krcha (1894–1972), rechts «Tuchhallen» von Maria Krcha",
            "fr": "Composition en diptyque : à gauche paysage de Kazimierz Dolny d’Emil Krcha (1894–1972), à droite «Halle aux Draps» de Maria Krcha",
            "zh": "双联画组合：左为 Emil Krcha（1894–1972）卡齐米日风景画面，右为 Maria Krcha《纺织会馆》",
        },
        "cap": {
            "pl": "Po lewej kadr z pejzażu Kazimierza Dolnego Emila Krcha (1894–1972); po prawej «Sukiennice» Marii Krcha. Inspiracja graficzna, nie oferta sprzedaży.",
            "en": "Left: frame from Kazimierz Dolny landscape by Emil Krcha (1894–1972); right: ‘Cloth Hall’ by Maria Krcha. Graphic inspiration, not for sale.",
            "de": "Links: Ausschnitt aus Kazimierz Dolny von Emil Krcha (1894–1972); rechts: «Tuchhallen» von Maria Krcha. Grafische Inspiration.",
            "fr": "À gauche : paysage de Kazimierz Dolny d’Emil Krcha (1894–1972) ; à droite : «Halle aux Draps» de Maria Krcha. Inspiration graphique.",
            "zh": "左：Emil Krcha（1894–1972）卡齐米日风景画面；右：Maria Krcha《纺织会馆》。视觉灵感，非售品。",
        },
    },
    {
        "img": "/zasoby-w42/inspiracje/combo-dyptyk-kwiaty-maki.jpg",
        "title": {
            "pl": "Dyptyk: kwiaty Emila i Maki Marii",
            "en": "Diptych: Emil’s flowers and Maria’s Poppies",
            "de": "Diptychon: Blumen von Emil und Mohn von Maria",
            "fr": "Diptyque : Fleurs d’Emil et Coquelicots de Maria",
            "zh": "双联画：Emil 的花卉与 Maria 的虞美人",
        },
        "alt": {
            "pl": "Kompozycja dyptykowa: po lewej kadr kwiatów w glinianym dzbanku Emila Krcha (1894–1972), po prawej monotypia «Maki» Marii Krcha",
            "en": "Diptych composition: left flowers in a clay jug by Emil Krcha (1894–1972), right monotype ‘Poppies’ by Maria Krcha",
            "de": "Diptychon-Komposition: links Blumen im Tonkrug von Emil Krcha (1894–1972), rechts Monotypie «Mohn» von Maria Krcha",
            "fr": "Composition en diptyque : à gauche fleurs dans un pichet d’Emil Krcha (1894–1972), à droite monotype «Coquelicots» de Maria Krcha",
            "zh": "双联画组合：左为 Emil Krcha（1894–1972）陶罐花卉画面，右为 Maria Krcha 单版画《虞美人》",
        },
        "cap": {
            "pl": "Po lewej kwiaty w glinianym dzbanku Emila Krcha (1894–1972); po prawej monotypia «Maki» Marii Krcha. Inspiracja graficzna, nie oferta sprzedaży.",
            "en": "Left: flowers in a clay jug by Emil Krcha (1894–1972); right: monotype ‘Poppies’ by Maria Krcha. Graphic inspiration, not for sale.",
            "de": "Links: Blumen im Tonkrug von Emil Krcha (1894–1972); rechts: Monotypie «Mohn» von Maria Krcha. Grafische Inspiration.",
            "fr": "À gauche : fleurs dans un pichet d’Emil Krcha (1894–1972) ; à droite : monotype «Coquelicots» de Maria Krcha. Inspiration graphique.",
            "zh": "左：Emil Krcha（1894–1972）陶罐花卉画面；右：Maria Krcha 单版画《虞美人》。视觉灵感，非售品。",
        },
    },
    {
        "img": "/zasoby-w42/inspiracje/combo-przenikanie-jesien-krokusy.jpg",
        "title": {
            "pl": "Przenikanie: Jesień i krokusy",
            "en": "Overlay: Autumn and Crocuses",
            "de": "Überblendung: Herbst und Krokusse",
            "fr": "Fondu : Automne et Crocus",
            "zh": "叠映：秋色与番红花",
        },
        "alt": {
            "pl": "Graficzne przenikanie kadrów: «Jesień» Emila Krcha (1894–1972) i «Pejzaż z krokusami» Marii Krcha",
            "en": "Graphic overlay combining ‘Autumn’ by Emil Krcha (1894–1972) and ‘Landscape with Crocuses’ by Maria Krcha",
            "de": "Grafische Überblendung von «Herbst» von Emil Krcha (1894–1972) und «Landschaft mit Krokussen» von Maria Krcha",
            "fr": "Fondu graphique de «Automne» d’Emil Krcha (1894–1972) et «Paysage aux crocus» de Maria Krcha",
            "zh": "画面叠映：Emil Krcha（1894–1972）《秋》与 Maria Krcha《番红花风景》",
        },
        "cap": {
            "pl": "Graficzne przenikanie dwóch oryginałów: «Jesień» Emila Krcha (1894–1972) i «Pejzaż z krokusami» Marii Krcha. Inspiracja, nie oferta sprzedaży.",
            "en": "Graphic overlay of ‘Autumn’ by Emil Krcha (1894–1972) and ‘Landscape with Crocuses’ by Maria Krcha. Inspiration, not for sale.",
            "de": "Grafische Überblendung von «Herbst» von Emil Krcha (1894–1972) und «Landschaft mit Krokussen» von Maria Krcha.",
            "fr": "Fondu graphique de «Automne» d’Emil Krcha (1894–1972) et «Paysage aux crocus» de Maria Krcha.",
            "zh": "画面叠映：Emil Krcha（1894–1972）《秋》与 Maria Krcha《番红花风景》。灵感展示，非售品。",
        },
    },
]
EMIL_SOURCES = [
    ("Wikipedia — Emil Krcha", "https://pl.wikipedia.org/wiki/Emil_Krcha"),
    ("DESA Unicum — Emil Krcha", "https://desa.pl/pl/artysci/emil-krcha/"),
    ("Artinfo.pl — Emil Krcha", "https://artinfo.pl/artysci/emil-krcha"),
    ("Biblioteka Narodowa (DBN) — Emil Krcha", "https://dbn.bn.org.pl/descriptor-details/9810537394205606"),
]
