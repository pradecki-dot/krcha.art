# -*- coding: utf-8 -*-
"""SEO content for krcha.art: terms, home head texts, sub-page texts (5 languages).

Used by tools/build_lang.py. Nothing here is executed on its own.
Rules: the surname Krcha is never declined; only facts already on the page
(plus the technique list confirmed by the owner) are used.
"""
from __future__ import annotations

LANGS = ["pl", "en", "de", "fr", "zh"]

# Page ids -> slug per language (path without leading/trailing slash).
PAGE_IDS = ["olej", "akwarela", "monotypia", "techniki", "bio"]
PAGE_SLUG = {
    "olej": {"pl": "obrazy-olejne", "en": "oil-paintings", "de": "oelgemaelde", "fr": "peintures-a-l-huile", "zh": "youhua"},
    "akwarela": {"pl": "akwarela", "en": "watercolours", "de": "aquarelle", "fr": "aquarelles", "zh": "shuicai"},
    "monotypia": {"pl": "monotypia", "en": "monotype", "de": "monotypie", "fr": "monotype", "zh": "danbanhua"},
    "techniki": {"pl": "techniki", "en": "techniques", "de": "techniken", "fr": "techniques", "zh": "jifa"},
    "bio": {"pl": "o-artystce", "en": "about-the-artist", "de": "ueber-die-kuenstlerin", "fr": "a-propos-de-l-artiste", "zh": "guanyu-yishujia"},
}
LANG_PREFIX = {"pl": "", "en": "/en", "de": "/de", "fr": "/fr", "zh": "/zh"}


def page_path(page: str, lang: str) -> str:
    return f"{LANG_PREFIX[lang]}/{PAGE_SLUG[page][lang]}/"


# Sitemap lastmod (bump when content changes).
LASTMOD = "2026-12-02"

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
