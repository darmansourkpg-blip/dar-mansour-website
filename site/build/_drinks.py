# -*- coding: utf-8 -*-
"""Wine pairing list & Mansour Bar cocktail list (verbatim from website content)."""

# ---- WINE ----
# group: (title, [cards]) ; card: dict
WINE_FEATURE = {
    "name": "Maynard's Fine Tawny Porto",
    "origin": "Portugal · Glass (10cl) 290 · Bottle 2350",
    "grapes": "",
    "pairing": "Berber's Lamb Tajine (prunes &amp; almonds)",
    "desc": "Smooth, amber and rich — a silk-sweet, surprising match that enhances the spices and deep savoury flavours of this unique tajine. “Unexpected? Yes. A revelation? Absolutely.”",
}

WINE_GROUPS = [
    ("Red Wines", [
        {"name":"LES SOLTICES Cuvée Tradition","origin":"France · House · Glass (12cl) 220 · Bottle 1250","grapes":"Grenache, Syrah",
         "pairing":"Fez Tajine","desc":"A medium ruby with red berries aroma. Medium-bodied, fruity and velvety finesse."},
        {"name":"PIETRAME Montepulciano d'Abruzzo DOP","origin":"Italy · 1480","grapes":"Montepulciano",
         "pairing":"Rabat Tajine","desc":"Ruby red with red fruits, violets and herbs aromas. Full-flavoured, with soft silky tannins and a long finish."},
        {"name":"CELLIERS DES PRINCES Sceau du Prince, Côtes-du-Rhône AOP","origin":"France · 1580","grapes":"Grenache, Syrah, Mourvèdre",
         "pairing":"Tanjia Marrakchia","desc":"Ruby red with purple glints. Red fruits aromas and spicy overtones. Smooth, supple and fruit-forward with silky tannins."},
        {"name":"BURGO VIEJO Rioja Crianza DOC","origin":"Spain · 1750","grapes":"Tempranillo",
         "pairing":"Tajine Berber","desc":"Ruby red with black fruits and vanilla notes. Powerful, complex and silky on the palate."},
        {"name":"CELLIERS DES PRINCES Blason du Prince, Châteauneuf-du-Pape AOC","origin":"France · 3850","grapes":"Grenache, Syrah, Mourvèdre, Cinsault",
         "pairing":"Tanjia Marrakchia","desc":"Ruby red with red currant, red cherries and black berries with spicy overtones. Balanced palate with elegant, silky tannins."},
    ]),
    ("White Wines", [
        {"name":"FAMILIA CORREA LISONI, Central Valley DO","origin":"Chile · House · Glass (12cl) 220 · Bottle 1250","grapes":"Chardonnay",
         "pairing":"Chefchaouen Tajine","desc":"Gold yellow with tropical fruits and fresh apple notes. Easy drinking, soft with balanced acidity."},
        {"name":"UBY N3 Côtes de Gascogne IGP","origin":"France · 1650","grapes":"Colombard, Sauvignon Blanc",
         "pairing":"Fez Tajine","desc":"Pale yellow with exotic and citrus fruit aromas. Lively attack, pleasing with lemony notes."},
        {"name":"JEAN-MARC BROCARD Petit Chablis AOC","origin":"France · 2950","grapes":"Chardonnay",
         "pairing":"Oualidia Tajine","desc":"Straw yellow with green glints. Lime, passionfruit and grapefruit notes. A clean and crisp palate with a wonderful streak of mineral acidity."},
    ]),
    ("Rosé Wines", [
        {"name":"LES PINS D'AUBANE","origin":"France · House · Glass (12cl) 220 · Bottle 1250","grapes":"Cinsault, Syrah",
         "pairing":"Couscous Darna","desc":"Salmon pink with red berries aromas. Velvety mouthfeel and tasty, with some liquorice in the finish."},
        {"name":"CUVÉE DÉSIR, Côtes de Provence Rosé AOP","origin":"France · 1900","grapes":"Grenache, Syrah, Cinsault",
         "pairing":"Couscous Beldi","desc":"Light pink with orange hints. Red fruits give way to peach and pear. Fresh, supple, with a peachy finish."},
    ]),
]

# ---- COCKTAILS ----  group: (title, tagline, [items]) ; item: (name, price, desc)
COCKTAILS = [
    ("Mansour Signatures", "Inspiration everywhere — just look around.", [
        ("Man'Groni","350","A refined twist on the classic Negroni: dry vermouth infused with olive oil, balanced with gin and Campari for a smooth, savoury finish."),
        ("Rock the Kasbah","280","A Margarita with tequila, orange liqueur and our homemade Ras El Hanout syrup, bringing warm Moroccan spices to a timeless classic."),
        ("My name is Berber, James Berber!","280","Our Moroccan take on the Dirty Martini: vodka and extra-dry vermouth infused with olive oil for a silky, savoury and unexpectedly smooth finish."),
        ("A Camel in Zen Beach","280","A refreshing Daiquiri of white rum, rich date syrup and fresh lime — tropical freshness meets the natural sweetness of Moroccan dates."),
    ]),
    ("Mansour Classics", "To live without restrictions.", [
        ("Mojito","250","White rum, fresh lime, mint leaves, brown sugar, soda water."),
        ("Piña Colada","250","White &amp; dark rum, pineapple juice, coconut cream, brown sugar."),
        ("Margarita","250","Tequila, orange liqueur, fresh lime. (Spicy version on request.)"),
        ("Negroni","320","Dry gin, Campari, red martini."),
    ]),
    ("Oasis Pitcher · 1 Litre", "Stay wild and free.", [
        ("Lost in Eden","780","A creamy Brazilian lemonade with white rum, fresh lime, condensed milk and fresh mint — perfect for sharing."),
    ]),
    ("Nightcap Pleasures", "Live life to the fullest.", [
        ("Coquito","180","White rum, condensed milk, coconut cream, vanilla syrup, cinnamon."),
        ("Espresso Martini","290","Vodka, coffee liqueur, vanilla syrup, espresso."),
        ("Caramelito Martini","290","Vodka, coffee liqueur, salted caramel syrup, espresso."),
        ("Tulum Martini","290","Tequila, coffee liqueur, agave syrup, espresso."),
        ("Daiquiri Martini","290","White rum, coffee liqueur, vanilla syrup, espresso."),
        ("Chocolate Cookie Martini","290","Vodka, coffee liqueur, chocolate-cookie syrup, espresso."),
        ("Irish Martini","320","Baileys, vodka, espresso."),
        ("Very Special Martini","340","Cognac VS, vodka, coffee liqueur, espresso."),
    ]),
    ("Free-Spirits — No Alcohol", "Believe in your own magic!", [
        ("Mansour's Jasminade","120 / 420","The infamous Jasminade — jasmine tea, orange blossom water, lemon, honey and fresh mint. (Glass / 1 litre.)"),
        ("Mojito for Beginners","120","Fresh mint, fresh lime, brown sugar, soda water — for sober souls."),
        ("Soft Drinks","60","Sprite, Coca-Cola, Coke Zero, Tonic, Soda or Mineral Water."),
    ]),
]

# simple price lists (name, price) with a heading
COCKTAIL_LISTS = [
    ("Long Drinks", [("Cuba Libre","240"),("Gin Tonic","240"),("Whisky Coca","240"),("Vodka Lime","240")]),
    ("Aperitifs", [("Leo","100"),("Pastis","180"),("Martini Red","250"),("Martini Extra Dry Vermouth","250"),("Campari","250"),
                   ("House Red Wine (Les Soltices)","220"),("House White Wine (Familia Correa Lisoni)","220"),("House Rosé Wine (Les Pins d'Aubane)","220"),
                   ("Fine Tawny Porto (Maynard's)","290")]),
    ("Spirits", [("Premium Vodka Hlibny Dar","220"),("Traditional Rum Chauvet (White or Dark)","220"),
                 ("Tequila José Cuervo","220"),("Gin Gordon's","220"),("Whisky Red Label","220")]),
    ("Digestifs", [("Homemade Infused Salted Caramel Vodka","150"),("Limoncello","190"),("Kahlúa","220"),("Baileys","220"),
                   ("Cognac VS","360")]),
]


def render_wine_feature():
    f = WINE_FEATURE
    return f'''    <div class="drink-group reveal">
      <span class="drink-group__title">Start with the Unexpected</span>
      <div class="wine-card wine-card--feature">
        <div class="wine-card__head">
          <span class="wine-card__name">{f['name']} <span class="wine-card__origin">— {f['origin']}</span></span>
        </div>
        <p class="wine-card__meta"><b>Pairs with:</b> {f['pairing']}</p>
        <p class="wine-card__meta">{f['desc']}</p>
      </div>
    </div>'''


def render_wine_groups():
    out = []
    for title, cards in WINE_GROUPS:
        rows = []
        for c in cards:
            grapes = f'<b>Grapes:</b> {c["grapes"]} &nbsp;·&nbsp; ' if c["grapes"] else ""
            price = c["origin"].split("·",1)[1].strip() if "·" in c["origin"] else ""
            rows.append(f'''        <div class="wine-card">
          <div class="wine-card__head">
            <span class="wine-card__name">{c['name']}<br><span class="wine-card__origin">{c['origin']}</span></span>
          </div>
          <p class="wine-card__meta">{grapes}<b>Pairs with:</b> {c['pairing']}</p>
          <p class="wine-card__meta">{c['desc']}</p>
        </div>''')
        out.append(f'''    <div class="drink-group reveal">
      <span class="drink-group__title">{title}</span>
{chr(10).join(rows)}
    </div>''')
    return "\n".join(out)


def render_cocktails():
    out = []
    for title, tagline, items in COCKTAILS:
        rows = []
        for name, price, desc in items:
            rows.append(f'''        <div class="menu-item">
          <div class="menu-item__head">
            <span class="menu-item__name">{name}</span>
            <span class="menu-item__leader"></span>
            <span class="menu-item__price">{price}</span>
          </div>
          <p class="menu-item__desc">{desc}</p>
        </div>''')
        out.append(f'''    <div class="drink-group reveal">
      <span class="drink-group__title">{title}</span>
      <p style="color:var(--muted);font-style:italic;margin:-.6rem 0 1rem;">{tagline}</p>
{chr(10).join(rows)}
    </div>''')
    # simple lists
    for title, items in COCKTAIL_LISTS:
        rows = []
        for name, price in items:
            rows.append(f'''        <div class="menu-item">
          <div class="menu-item__head">
            <span class="menu-item__name">{name}</span>
            <span class="menu-item__leader"></span>
            <span class="menu-item__price">{price}</span>
          </div>
        </div>''')
        out.append(f'''    <div class="drink-group reveal">
      <span class="drink-group__title">{title}</span>
{chr(10).join(rows)}
    </div>''')
    return "\n".join(out)
