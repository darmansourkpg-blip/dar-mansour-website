# M2 — 11 guides actifs · DECISION PACKS + ANALYSE DE CORPUS

| | |
|---|---|
| Statut | **ANALYSE / PRÉPARATION DE DÉCISION** — aucune modification de production |
| Baseline | **2026-09-30**, revérifiée le **2026-12-15** · `origin/main` |
| A1 | **LIVE et GELÉ** |
| Best Cafés | **M2 CONTROL — ZERO CHANGES** ⚠️ voir la réserve au §13 |
| Décision éditoriale | **Bruno + ChatGPT.** Toute proposition ici est `PROPOSED — NOT APPROVED` |
| Reconstruit le | **2026-12-15** après perte du conteneur de session |

Baseline technique : `docs/seo/m2-12-guides-execution-matrix.md`. **Non dupliquée ici.**

---

## 1. Méthodologie et limites de preuve

**Sources lues :** les 12 sources de `origin/main` intégralement · graphe de liens internes
reconstruit par script · titres dupliqués détectés sur tout le corpus · champs `Getting there` /
`Location` extraits fiche par fiche · recherches web des 29–30/09 · évidences M0/M1, documents M2,
Editorial Master et blueprint A1.

**Limite SERP.** Recherches faites **hors Thaïlande** : ni AI Overview, ni pack local, ni PAA, ni
classement réel. Utilisables pour **vocabulaire, entités et indices d'intention** — **pas** comme
preuve de classement.

**`UNAVAILABLE`** — GSC au **niveau requête**. **Aucun volume de recherche n'est avancé.**

### ⚠️ Corrections à mes propres conclusions antérieures

Cette passe a obligé à corriger quatre constats de la matrice du 30/09. Ils étaient faux ou
surévalués, et auraient conduit à des interventions inutiles.

| Constat antérieur | Ce que dit la source | Conséquence |
|---|---|---|
| « Where to Stay manque d'un cadre de décision par zone » | La page a **déjà** `Choose Your Area First`, `Best Hotels by Travel Style`, `Best Hotels for Couples`, `When to Go, and West vs East Coast` | **H2 `Which Area Suits Your Trip` retiré** — doublon |
| « Best Thai à restructurer par type » | **Déjà** structurée ainsi : `Best Authentic` · `Contemporary Thai` · `Southern Thai Specialities` · `Regional Thai` · `Local Favourites & Neighbourhood Kitchens` | **Proposition retirée** |
| « Romantic : ajouter un H2 occasion » | **Déjà** `Candlelit & Intimate`, `Best Chef's Table for Couples`, `Sunset & Beachfront Romance`, `Best for a Honeymoon` | **Retiré** |
| « Hin Kong : 6 fiches mal localisées » | **Faux.** Ces 5 fiches sont dans `Great Restaurants Just Minutes from Hin Kong`, et leur `Getting there` indique correctement Sri Thanu | **Rien à corriger sur ce point** |

**Le corpus est en meilleur état que les audits précédents ne le laissaient croire.** Le sprint change
de nature : **moins de construction, plus de densité de preuve et de vérification.**

### Formules answer-first déjà variées — rien à uniformiser

`Straight to it` (Hin Kong, Romantic, Cafés) · `Quick answer` (Sri Thanu) · `The quick version`
(Things to Do) · `In a hurry?` (Breakfast) · `What are the best…?` (Thai, Restaurants) ·
`Where should you stay?` (Where to Stay) · `The Short Answer` (Thong Sala).
**La règle de variation est déjà respectée.**

---

## 2. WHERE TO STAY

**A · État** — 4 423 mots · 13 H2 / 7 H3 / 18 H4 · 22 FAQ · **1 image** · 12 sortants · 9 entrants ·
title 56 · meta 158.

**B · Ouverture — `ALREADY EXTRACTIBLE`**
> « Most guides tell you which hotel to book. We'd start one step earlier: **choosing the right area
> matters more than choosing the right hotel.** »
> « **Where should you stay in Koh Phangan?** Stay in **Sri Thanu** for wellness, **Hin Kong** for
> sunsets and food, **Thong Nai Pan** for quiet luxury… »

Puis `Editor's Choice`, `Quick Picks`, `The Best-Rated Stays at a Glance`. **Trois dispositifs
d'extraction existent déjà. Aucun quatrième n'est proposé.**

**C · Intention** — choisir **la zone** avant l'hôtel. Secondaires : couples, familles, premier
séjour, budget, mobilité.

**D · Langue** — `QUERY-SUPPORTED` : best area · couples · families · first time · walkable · without
a motorbike. `SEMANTIC` : zone ↔ mobilité ↔ services ; Sri Thanu · Haad Rin · Thong Nai Pan · Baan Tai ·
Haad Yao · Haad Salad · Chaloklum. `COMPETITOR-LED` : « party area », « backpacker ».
`DAR MANSOUR / LOCAL` : **quelles zones se vivent à pied**, vécu et non déduit.

**E · Déjà bien fait** — la thèse « la zone avant l'hôtel » est juste et différenciante · 7 zones
traitées · types de voyageurs **déjà couverts** (`couples` ×17, `families` ×11, `digital nomad` ×10) ·
22 FAQ, le plus du corpus · ouest vs est traité.

**F · Le seul vrai manque : la mobilité comme critère de choix.** `walkable` **×1**, `first time`
**×1** sur 4 423 mots. La SERP place la marche au cœur du choix, et **A1 publié documente exactement
cela**. La page répond déjà au « quelle zone » mais **pas** au « quelle zone si je ne conduis pas ».

**G · Preuve** — `FH-V` : Sri Thanu et Haad Rin praticables à pied ; marche = courtes distances ; taxi
au-delà *(A1 Q9/Q17, publié)*. `NEEDS-FH` : une zone à **déconseiller** sans scooter ; une zone pour
un **premier séjour**. `EXT` : la SERP confirme indépendamment pour Haad Rin.

**H · Entités** — aucune contradiction détectée.

**I · Liens** — **Where to Stay → A1 = `BASELINE`, ne pas toucher.** `KEEP` partout, aucun ajout.

**J · Images** — 1. Une image utile montrerait **la différence de caractère entre deux zones**.
`ASSET: UNKNOWN`.

**K · `PROPOSED — NOT APPROVED`**
**P-WS-1 · La mobilité comme attribut de la décision de zone, pas comme section autonome.** Ajouter,
**dans chaque bloc de zone existant**, une ligne *« Without a scooter: … »*. Aucun nouveau H2, aucun
tableau imposé. Purpose : `DECISION USEFULNESS` + `ENTITY ASSOCIATION` + `EXTRACTION`.
Risque : **faible**. **Bloqué sur les deux questions `NEEDS-FH`.**

**L · À ne pas toucher** — title et meta (`KEEP / INVESTIGATE`) · `Choose Your Area First` · les
22 FAQ · l'ouverture · le lien A1 · la structure par zone.

---

## 3. BEST THAI

**A · État** — 2 243 mots · 11 H2 / 5 H3 / 9 H4 · 9 FAQ · **0 image** · 5 sortants · 6 entrants.

**B · Ouverture — `ALREADY EXTRACTIBLE`** — *« What are the best Thai restaurants in Koh Phangan? »*
suivi de trois adresses nommées avec leur registre.

**C · Intention** — choisir **quel type** de cuisine thaïe.

**D · Langue** — `QUERY-SUPPORTED` : authentic · local · **cheap · affordable · night market**.
`SEMANTIC` : home-style · contemporary · southern · Isan. `COMPETITOR-LED` : décomptes.
`DAR MANSOUR / LOCAL` : ce que vaut réellement chaque adresse — **l'atout de Jae**.

**E · Déjà bien fait** — **déjà organisée par type** · explique que la cuisine thaïe n'est pas un
style unique (sud, nord, Isan), distinction que les listes concurrentes n'ont pas.
**La structure n'est pas le problème.**

**F · Manque : densité de preuve.** 9 « Why we love it » génériques, et **aucun repère de prix** —
uniquement des paliers `฿`, alors que la langue de recherche est saturée de « cheap ».

**G · Preuve** — `FH-G` : 9 adresses connues. `NEEDS-FH` : style, **plat représentatif**, **ordre de
prix constaté**, raison d'y aller, pour 4–5 adresses. `UNSUPPORTED` : tout prix chiffré aujourd'hui.

**H · Entités** — fiches partagées avec Thong Sala, Hin Kong, Sri Thanu, Best Restaurants.
Complémentaire. Aucune contradiction de zone.

**I · Liens** — 6 entrants, 2ᵉ plus faible. `Thai → Breakfast` en **dernière ligne (216/217)** :
`REPOSITION`. Aucun ajout.

**J · Images** — 0. Une image utile : **un plat réellement identifiable**. `ASSET: NO` pour les tiers.

**K · `PROPOSED — NOT APPROVED`**
**P-TH-1 · Densité de preuve sur 4–5 adresses** : style + plat + repère de prix + raison d'y aller.
Purpose : `FIRST-HAND DIFFERENTIATION` + `SEO` + `EXTRACTION`. **Strictement bloqué** sur la réponse
de Jae. **Sans elle : aucune intervention.**

**L · À ne pas toucher** — la structure par type · l'ouverture · le titre · l'explication régionale.

---

## 4. ROMANTIC DINNER

**A · État** — 1 319 mots, **le plus court** · 11 H2 / 6 H3 · 7 FAQ · **0 image** · 5 sortants ·
5 entrants.

**B · Ouverture — `ALREADY EXTRACTIBLE`** — *« Straight to it: for a candlelit, riad-style dinner,
Dar Mansour; for a chef-led garden tasting, Dear Phangan; for French cooking on the sand, L'Alcove… »*

**C · Intention** — choisir **le bon cadre** pour une soirée à deux.

**D · Langue** — `QUERY-SUPPORTED` : romantic dinner · couples · sunset dinner. `SEMANTIC` :
candlelit · beachfront · garden · honeymoon · anniversary. `DAR MANSOUR / LOCAL` : le cadre concret.

**E · Déjà bien fait** — la déclaration de transparence est exemplaire *(« our own table is one of
them »)* · structure par **type d'expérience** · `Best for a Honeymoon` · `Practical Tips`.

**F · Manque : densité, pas structure** — 1 319 mots pour 6 tables, **0 image** sur le sujet le plus
visuel du corpus, et p08 jamais retrouvé en GEO.

**G · Preuve** — `FH-V` : les descriptions de cadre déjà écrites (jardin de papayers, tables presque
sur le sable) sont concrètes et vérifiables. `NEEDS-FH` : le détail qu'on ne voit qu'en y dînant —
bruit, moustiques, moment où la lumière bascule, espacement des tables.

**H · Entités** — `Bluerama` est `Nai Wok` dans l'Editorial Master et « Wok Tum » ailleurs — §15.

**I · Liens — le point faible** — **3 sortants seulement, groupés lignes 137–141 sur 154.** Et
**16 mentions de « Hin Kong » sans un seul lien**. `ADD` : Romantic → Hin Kong, en contexte L'Alcove /
CINTAMANI. ⚠️ **C'est bien un nouveau lien entrant vers Hin Kong**, et il est compté comme tel.

**J · Images** — `PROPOSED` : une table réellement dressée, en soirée. Démontre **l'intimité et
l'échelle d'une salle**. `ASSET: YES` pour Dar Mansour ; `NO` pour les tables tierces.

**K · `PROPOSED — NOT APPROVED`**
**P-RD-1 · Densité de preuve par fiche.** Risque : **c'est la page où la tentation d'inventer est la
plus forte.** Rien sans matière.
**P-RD-2 · Lien contextuel Romantic → Hin Kong.** Risque : faible.
**P-RD-3 · 1 image**, uniquement avec un visuel dont le lieu est certain.

**L · À ne pas toucher** — **aucun nouveau H2** · la transparence · `Straight to it` · title et meta.

---

## 5. SRI THANU

**A · État** — 3 963 mots · 14 H2 / 23 H4 · 8 FAQ · **1 image** · 7 sortants · **11 entrants**.

**B · Ouverture — `ALREADY EXTRACTIBLE`** — *« Quick answer: in Sri Thanu, eat at Restaurant Sunshine
for authentic Thai, Umami for Japanese, Deli Devi for a healthy café… »*

**C · Intention** — où manger à Sri Thanu · secondaire : à quoi ressemble vraiment le village.

**D · Langue** — `QUERY-SUPPORTED` : sri thanu restaurants · yoga · wellness. `SEMANTIC` : village ↔
densité ↔ marche ↔ Hin Kong. `COMPETITOR-LED` : cliché « wellness hub ». `DAR MANSOUR / LOCAL` :
usage quotidien réel.

**E · Déjà bien fait** — `Where to Eat After Yoga`, `Best Cafés for Digital Nomads`,
`Mama Market & Casual Eats`, `Great Restaurants Just Minutes from Sri Thanu` : la page dépasse déjà la
liste de restaurants. Nomme Orion Healing, Wonderland, Samma Karuna.

**F · Manque** — tout est cadré « nourriture ». La **praticabilité à pied** et l'**usage quotidien**
sont absents.

**G · Preuve** — `FH-V` : vivable sans scooter *(A1 Q9)*. `FH-G` : 23 adresses. `NEEDS-FH` : ce qu'on
fait à pied en une journée.

**H · Entités — deux anomalies réelles**
- **`Restaurant Sunshine`** et **`Deli Devi`** portent `Getting there: between Thong Sala and
  Chaloklum` — **hors de Sri Thanu**, alors qu'ils sont dans le corps du guide, pas dans la section
  « minutes away ». **À arbitrer.**
- **`Grasshopper Beach Bar`** : `Directly on Zen Beach`, classé `Zen Beach` dans l'Editorial Master.

**I · Liens** — **`Sri Thanu → A1` : `ADD` conditionnel.** La ligne 239 dit *« barely five minutes
away, in neighbouring Hin Kong »*. ⚠️ **« five minutes away » ne suffit pas** : le lien n'est légitime
que si la phrase est enrichie d'un propos de **mobilité**. **Sinon, `DO NOT ADD`.**
`Sri Thanu → Beaches` en dernière ligne : `REPOSITION` possible.

**J · Images** — 1. Une image utile : **la rue principale**, qui démontre la densité et la
praticabilité à pied. `ASSET: UNKNOWN`.

**K · `PROPOSED — NOT APPROVED`**
**P-ST-1 · Couche « usage du village »** : densité, marche, rapport à Hin Kong. Risque : faible.
**P-ST-2 · Lien Sri Thanu → A1**, **seulement** si P-ST-1 crée le contexte de mobilité.
**P-ST-3 · Arbitrer Restaurant Sunshine et Deli Devi.** Risque : moyen.

**L · À ne pas toucher** — title / meta · `Quick answer` · les sections yoga et nomades · la section
« minutes away », bonne convention.

---

## 6. BEST RESTAURANTS

**A · État** — **9 949 mots** · 17 H2 / 24 H3 / 48 H4 · 13 FAQ · **1 image** · 16 sortants ·
11 entrants · **7 851 impressions, 34 clics, CTR 0,43 %, position 8,63**.

**B · Ouverture — `ALREADY EXTRACTIBLE`, et abondamment** — *« What are the best restaurants…? »* +
`Editor's Choice` + `Looking for… Our Recommendation` (tableau) + `How to Choose the Right Restaurant`.
➡️ **Aucun bloc de réponse supplémentaire n'est proposé.** La proposition du 30/09 est **retirée** :
elle ferait doublon avec les Quick Picks.

**C · Intention** — choisir une table selon cuisine, zone, occasion.

**E · Déjà bien fait** — couverture supérieure aux concurrents · par expérience **et** cuisine **et**
zone · 13 FAQ · auteur nommé · méthodologie affichée · 11 zones.

**F · Manque** — **48 « Why we love it »**, soit 38 % du corpus, en une ligne générique chacune ·
**1 image pour 48 fiches** · title annonçant `40+`.

**G · Preuve** — `FH-G` : 48 adresses. `NEEDS-FH` : le détail distinctif par fiche — mais **48 fiches
ne se documentent pas en deux jours**. Traiter par lots, en commençant par les Quick Picks.

**H · Entités** — pivot du corpus, fiches partagées avec 6 autres guides. Aucune contradiction.

**I · Liens** — 16 sortants, 11 entrants, sain. Les sortants en fin appartiennent au bloc de zones et
au pied de page : **convention du corpus, pas un défaut**. `KEEP`.

**J · Images** — `PROPOSED` : 2–3 dans les sections de zone. Démontre **le caractère d'une zone de
restauration**. `ASSET: YES` pour Hin Kong et Thong Sala ; `UNKNOWN` ailleurs.

**K · `PROPOSED — NOT APPROVED`**
**P-BR-1 · Title + meta approuvés** — **perdus avec le conteneur, à réappliquer** : voir §22.
**P-BR-2 · Réduire les « Why we love it » sur les Quick Picks d'abord.** Risque : moyen.
**P-BR-3 · 2–3 images de zone.** Risque : faible.

**L · À ne pas toucher** — **ne pas allonger, ne pas restructurer, ne pas ajouter de fiches** · aucun
bloc de réponse supplémentaire · les H2/H3 · les 13 FAQ.

---

## 7. HIN KONG

**A · État** — 3 362 mots · 13 H2 / 20 H4 · 8 FAQ · **0 image** · 7 sortants · **11 entrants** ·
**864 impressions, CTR 2,31 % — le meilleur du corpus**.

**B · Ouverture — `ALREADY EXTRACTIBLE`** — `Straight to it` nommant 6 tables.

**D · Langue** — `DAR MANSOUR / LOCAL` : **notre propre zone** — le plus fort avantage propriétaire.

**E · Déjà bien fait** — meilleur CTR du corpus · structure par type · `Local Tips` ·
`A Perfect Food Day` · `Great Restaurants Just Minutes from Hin Kong`, section honnête qui évite
précisément la confusion de zone.

**F · ⚠️ Correction majeure.** J'avais annoncé **6 fiches mal localisées. C'est faux.** Foxxy's,
The Lakehouse, Umami, Mama Market et Oh My Burger sont dans la section **« Just Minutes from
Hin Kong »**, et leur `Getting there` indique correctement **Sri Thanu**. **Aucune correction de zone
n'est requise.** Deux points mineurs : `Dear Phangan` = *« on the road to Wok Tum towards Hin Kong »*
(imprécis, pas faux) et **`Mama Market` vs `Mama Market Sri Thanu`**.

**G · Preuve** — `FH-V` : les détails d'accès déjà écrits (« a short stroll south of L'Alcove ») sont
du vécu. `NEEDS-FH` : rien de bloquant.

**H · Entités** — **12 établissements partagés avec Sri Thanu** — complémentarité assumée, §14.

**I · Liens** — **11 entrants : ne rien ajouter**, sauf P-RD-2, **compté comme nouveau lien entrant**.
`REPOSITION` : Breakfast → Hin Kong (302/303), Thong Sala → Hin Kong (352/370).

**J · Images** — 0, alors que c'est notre zone. `PROPOSED` : la baie ou la rue des restaurants.
Démontre **que tout est à quelques minutes**. **`ASSET: YES`** — `aerial-view-hin-kong-beach`,
`hin-kong-beach-sunset`.

**K · `PROPOSED — NOT APPROVED`** — **P-HK-1** 1 image de zone (`ASSET: YES`) ·
**P-HK-2** harmoniser `Mama Market` · **P-HK-3** préciser Dear Phangan (Wok Tum). Risques faibles.

**L · À ne pas toucher** — **le title** : CTR 2,31 %, il fonctionne · la structure · la section
« minutes away » · **aucun lien entrant hors P-RD-2**.

---

## 8. THINGS TO DO

**A · État** — 4 688 mots · 19 H2 / 7 H3 · 13 FAQ · **0 image** · 12 sortants · **5 entrants, le
minimum du corpus** · **2 223 impressions, 9 clics, CTR 0,40 %**.

**B · Ouverture — `ALREADY EXTRACTIBLE`** — *« The quick version — … go far beyond the Full Moon
Party: explore Mae Haad and Koh Ma, hike Bottle Beach Viewpoint or Khao Ra, visit Than Sadet… »*

**D · Langue** — `QUERY-SUPPORTED` : things to do · beyond the full moon party · **waterfall**.
`SEMANTIC` : Khao Ra · Koh Ma · Than Sadet · **Phaeng · Wang Sai · Than Prawet**.

**E · Déjà bien fait** — le cadrage `beyond the Full Moon Party` **est déjà dans le title et le H2** ·
sections numérotées avec ancres · Than Sadet en section propre · `viewpoint` ×19, `snorkel` ×16,
`kayak` ×10.

**F · Manque : entités, pas contenu** — `Phaeng`, `Wang Sai`, `Than Prawet` = **0 occurrence dans tout
le corpus**. Une page qui traite les cascades sans nommer la plus connue de l'île est mal associée à
la requête. **5 entrants** seulement, sur le hub naturel du cluster découverte.

**G · Preuve** — `EXT` : les trois cascades existent. `NEEDS-FH` : **l'équipe les connaît-elle ?**
Si oui → enrichissement d'entité avec accès réel. **Si non → on ne les nomme pas.**

**I · Liens** — **`ADD`** : Beaches → Things to Do et Sunset → Things to Do en contexte.
**Things to Do → A1 = `BASELINE`.**

**J · Images** — 0 pour 19 H2. `PROPOSED` : un point de vue ou un sentier. Démontre **l'effort réel
d'accès**. `ASSET: UNKNOWN`.

**K · `PROPOSED — NOT APPROVED`** — **P-TD-1** nommer les cascades, **conditionnel** (risque moyen) ·
**P-TD-2** 2 liens entrants contextuels · **P-TD-3** **title `KEEP / INVESTIGATE`, ne pas changer**.

**L · À ne pas toucher** — le title · l'ouverture · la numérotation et les ancres · les 13 FAQ · A1.

---

## 9. BREAKFAST & BRUNCH

**A · État** — 2 622 mots · 11 H2 / 18 H4 · 8 FAQ · **0 image** · 5 sortants · 8 entrants.

**B · Ouverture — `ALREADY EXTRACTIBLE`** — *« In a hurry? … Bubba's Coffee for an all-round morning
and Foxxy's for brunch to Indigo for coffee… »*

**C · Intention** — **`FOOD-FIRST`**, par opposition à Best Cafés (`COFFEE-FIRST`).

**E · Déjà bien fait** — `Where to Have Breakfast Around Koh Phangan` applique le pattern « by area » ·
`Bakeries & Artisan Pastries` · `Healthy & Plant-Based` · `A Perfect Morning`.

**F · ⚠️ Le vrai problème est une frontière d'intention.** Breakfast contient
**`## Best Specialty Coffee in Koh Phangan`** et **`## Best Cafés for Digital Nomads in Koh Phangan`**.
**Ces deux titres existent aussi dans Best Cafés.** `Best Specialty Coffee in Koh Phangan` est un
**H2 strictement identique sur deux pages — le seul du corpus**. Et **6 fiches sont communes**.
La séparation `FOOD-FIRST` / `COFFEE-FIRST` **n'est pas tenue dans la structure actuelle**.
Second manque : 18 fiches, 18 « Why we love it » quasi interchangeables.

**G · Preuve** — `FH-G` : 18 adresses. `NEEDS-FH` : **un plat réellement connu** pour 3–4 fiches.

**I · Liens** — `Breakfast → Hin Kong` en **dernière ligne (302/303)** : `REPOSITION`.

**J · Images** — 0. `PROPOSED` : une assiette réellement servie. **`ASSET: UNKNOWN`** — un visuel
`breakfast-and-brunch-koh-phangan` existe mais **son lieu n'est pas établi. Ne pas l'attribuer.**

**K · `PROPOSED — NOT APPROVED`**
**P-BB-1 · Clarifier la frontière avec Best Cafés — ⚠️ côté Breakfast uniquement.** Best Cafés est
gelée. Risque : **moyen** — décision d'architecture, à trancher par Bruno + ChatGPT.
**P-BB-2 · Densité de preuve sur 3–4 fiches.** Bloqué.
**P-BB-3 · `REPOSITION` du lien Hin Kong.**

**L · À ne pas toucher** — le title · `In a hurry?` · le pattern « by area » · **toute la page
Best Cafés**.

---

## 10. BEST BEACHES

**A · État** — 7 211 mots · 21 H2 / 23 H3 · **20 FAQ** · **2 images** · 11 sortants · 7 entrants.

**B · Ouverture — `ALREADY EXTRACTIBLE`, la meilleure du corpus**
> « there is no single "best" one … **choose the beach that matches the kind of day you want.** »

Puis `Quick Picks: Which Beach Is Right for You?`, `Choose Your Beach First`,
`Koh Phangan's Coastlines at a Glance`, `Compare Koh Phangan's Best Beaches`,
`Plan Your Beach Day at a Glance`, `How We Selected These Beaches`.
➡️ **Cinq dispositifs de décision. Aucun ajout structurel n'est proposé.**

**D · Langue** — `SEMANTIC` : côtes ouest/nord/est/sud · **Haad Yao ouest vs Haad Yao East** · Koh Ma ·
sandbar.

**E · Déjà bien fait** — par côte **et** par catégorie · 20 FAQ · refus explicite du classement
1-à-20 · tableau comparatif · lien A1 en contexte Bottle Beach.

**F · ⚠️ Correction de mon alerte du 30/09 — les 47 « snorkel ».** J'avais annoncé « 47 passages à
purger ». **C'était surévalué.** L'écrasante majorité sont des **libellés de navigation et des
recommandations** — `Best for snorkelling | Mae Haad` — et non des affirmations d'observation
sous-marine. Elles relèvent de `EXT` : le récif de Koh Ma est largement documenté. Restent quelques
formulations conditionnelles, du type *« After several days of calm weather, visibility can be
excellent »* — déjà couvertes par un conditionnel.
**Le travail est une vérification ciblée, pas une purge.**

**G · Preuve** — `EXT` : récif de Koh Ma, sandbar, accès Bottle Beach *(cohérent avec A1)*.
`FH-G` : plages connues. `NEEDS-FH` : lesquelles ont été **réellement nagées avec masque**.
`UNSUPPORTED` : aucune affirmation sous-marine catégorique détectée.

**H · Entités** — ⚠️ **`Haad Yao` ouest vs `Haad Yao East`** : le corpus ne traite que l'ouest, mais
les destinations longtail de l'est en portent le nom.

**I · Liens** — **Best Beaches → A1 = `BASELINE`.** `ADD` : Beaches → Things to Do en contexte.

**J · Images** — 2 pour 23 plages. **`ASSET: YES` et identifiables** : `haad-yao-beach`,
`koh-ma-sandbar-mae-haad`, `bottle-beach-longtail-boat`, `bottle-beach-viewpoint`, `zen-beach-sunset`,
`hin-kong-beach-sunset`. Démontre **l'accès et le caractère réels d'une plage**.

**K · `PROPOSED — NOT APPROVED`** — **P-BE-1** audit ciblé des formulations sous-marines (risque
moyen : retirer une information juste serait un dommage) · **P-BE-2** lever l'ambiguïté Haad Yao ·
**P-BE-3** 2–3 images depuis les assets identifiés (**risque faible, assets confirmés**).

**L · À ne pas toucher** — **aucune section structurelle nouvelle** · les 5 dispositifs · les 20 FAQ ·
le title · le lien A1.

---

## 11. THONG SALA

**A · État** — 4 116 mots · 17 H2 / 31 H3 · 7 FAQ · **0 image** · 8 sortants · 8 entrants · meta 160.

**B · Ouverture — `ALREADY EXTRACTIBLE`** — *« Most visitors first discover Thong Sala through its
ferry terminal … That's a mistake. »* Puis **`## The Short Answer`** et `## Thong Sala at a Glance`.

**C · Intention** — où manger à Thong Sala. **L'élargissement en guide généraliste est interdit.**

**E · Déjà bien fait** — le cadre d'arrivée est **déjà** l'angle d'ouverture · `Eat Like a Local` ·
`Street Food & Night Markets` · 31 fiches.

**F · Manque** — 0 image pour la zone la plus **visuelle** du corpus · CTR 0,77 % · lien Hin Kong
enfoui.

**G · Preuve** — `FH-V` : le cadre d'arrivée est du vécu résident. `NEEDS-FH` : la bonne heure
d'arrivée au marché du soir.

**H · Entités** — ⚠️ **`Ban Tai Night Market`** est localisé **Baan Tai** : vérifier qu'aucun guide ne
l'attribue à Thong Sala.

**I · Liens** — `REPOSITION` : Thong Sala → Hin Kong (352/370).

**J · Images** — `PROPOSED` : le marché du soir en activité. Démontre **le caractère de hub
alimentaire compact**, ce qui justifie l'angle entier de la page. **`ASSET: YES` —
`thong-sala-night-market-koh-phangan`.**

**K · `PROPOSED — NOT APPROVED`** — **P-TS-1** 1 image de marché (**asset confirmé, risque faible**) ·
**P-TS-2** `REPOSITION` du lien Hin Kong · **P-TS-3** cohérence transport avec A1.

**L · À ne pas toucher** — **ne pas élargir** : ni banques, ni services, ni locations · le title ·
`The Short Answer` · les 31 fiches.

---

## 12. BEST SUNSET

**A · État** — 3 258 mots · 9 H2 / 17 H3 · 6 FAQ · **7 images — le mieux doté du corpus** ·
9 sortants · 9 entrants.

**B · Ouverture** — **s'ouvre sur une image** de Hin Kong Beach au coucher du soleil, puis
`Sunset Quick Picks` et **`What Time Is Sunset in Koh Phangan?`** — réponse factuelle directe, le
meilleur exemple d'extractabilité du corpus.

**E · Déjà bien fait** — **la seule page conforme sur les images** · `Sunset on the Beach` /
`Sunset from Above` / `Worth the Journey` : segmentation par **effort d'accès**, absente ailleurs ·
`How to Enjoy Sunset Like a Local` · `From Sunset to Slow Evenings` la relie au dîner.

**F · Manque** — **aucun identifié.**

**G · Preuve** — `FH-V` : orientation, horaires, accès. **Modèle de conformité du corpus.**

**I · Liens** — 9/9. `ADD` possible : Sunset → Things to Do en contexte.

**J · Images** — **7. Ne rien ajouter.**

**K · `MINIMAL INTERVENTION`** — seuls contrôles : cohérence factuelle, cohérence d'accès avec A1,
absence d'affirmation non soutenue. **Aucun changement de title, de meta, de H2, aucun tableau, aucun
bloc GEO.** **Le seul vrai risque serait d'y toucher.**

**L · À ne pas toucher** — tout.

---

## 13. BEST CAFÉS — `M2 CONTROL — ZERO CHANGES`

| | |
|---|---|
| URL | `/journal-best-cafes-koh-phangan.html` |
| seo_title | `Best Cafés in Koh Phangan \| Specialty Coffee (2026)` (51) · meta 153 |
| Crawl connu | non recrawlée depuis le 20/08/2026 — ce qui faisait sa valeur de témoin |
| Structure | 2 765 mots · 9 H2 / 8 H3 / 9 H4 · 10 FAQ · **0 image de corps** · 6 sortants · 7 entrants |

**`M2 CONTROL — ZERO CHANGES`** — ni copie, ni title, ni meta, ni H1, ni H2/H3, ni FAQ, ni liens, ni
images, ni terminologie. **Pas de « petite optimisation inoffensive ».**

⚠️ **Les liens sortants de Best Cafés ne doivent pas être repositionnés** : trois sont en fin de page
(`Restaurants` 271/272, `Sunset` 271/272, `ThongSala` 238/272). **Ils restent tels quels.**

### ⚠️ Réserve découverte le 2026-12-15 — le témoin n'est plus strictement intact

La **PR #149** a **remplacé l'image hero** de Best Cafés par un double espresso, après la déclaration
de contrôle du 30/09. C'est le **seul des 12 guides modifié** depuis la baseline.

Le changement est **cosmétique** — image de hero, pas de corps, pas de structure, pas de title, pas de
lien — mais il doit être connu de quiconque s'appuie sur cette page comme référence de
non-intervention. **Le reste de la page est inchangé et la valeur de témoin demeure largement**, à
condition de dater cette modification dans toute lecture ultérieure.

---

## 14. Cannibalisation et recouvrement

| Paire | Nature | Constat | Action |
|---|---|---|---|
| **Best Cafés ↔ Breakfast** | ⚠️ **Cannibalisation réelle** | **`## Best Specialty Coffee in Koh Phangan` identique sur les deux pages** — seul doublon exact du corpus. Breakfast porte aussi `Best Cafés for Digital Nomads`. **6 fiches communes** | **À trancher par Bruno + ChatGPT.** Clarification **par Breakfast**, jamais par le témoin |
| **Hin Kong ↔ Sri Thanu** | Complémentarité **assumée** | **12 établissements communs**, mais les sections `Great Restaurants Just Minutes from…` déclarent le chevauchement | **Convention saine. Ne rien changer** |
| **Best Restaurants ↔ guides de zone** | Hiérarchie normale | pivot ↔ zones | `KEEP` |
| **Best Beaches ↔ Things to Do** | Léger recouvrement | Mae Haad/Koh Ma, Bottle Beach, Than Sadet sous des angles différents | Harmless. Renforcer le maillage |
| **Romantic ↔ Best Restaurants** | Intention distincte | 2 fiches communes | `KEEP` |
| **Best Sunset ↔ Best Beaches** | Recouvrement d'entités | Zen Beach, Leela, Secret Beach, Mae Haad | Angles distincts. Harmless |
| **Sri Thanu ↔ Best Cafés** | ⚠️ à surveiller | Sri Thanu porte `Best Cafés for Digital Nomads` | Témoin gelé : **ne rien faire pendant M2** |

**Aucune suppression de contenu n'est proposée.**

---

## 15. Cohérence des entités

| # | Anomalie | Où | Gravité | Action |
|---|---|---|---|---|
| **E1** | **`Mama Market`** vs **`Mama Market Sri Thanu`** — même lieu, deux noms | Hin Kong, Sri Thanu, Best Restaurants | **Moyenne** | Harmoniser |
| **E2** | **`Restaurant Sunshine`** et **`Deli Devi`** : `Getting there` = *« between Thong Sala and Chaloklum »*, mais dans le **corps** du guide Sri Thanu | Sri Thanu | **Moyenne** | Arbitrer |
| **E3** | **`Haad Yao` ouest vs `Haad Yao East`** | Best Beaches, contenu longtail | **Moyenne** | Lever explicitement |
| **E4** | **`Dear Phangan`** : *« on the road to Wok Tum towards Hin Kong »* | 4 guides | **Faible** | Préciser Wok Tum |
| **E5** | **`Bluerama`** : `Nai Wok` vs « Wok Tum » | Romantic, Best Restaurants, Sunset | **Faible** | Vérifier |
| **E6** | **`Grasshopper Beach Bar`** : `Zen Beach` et non `Sri Thanu` | 3 guides | **Faible** | Cohérence de zone |
| **E7** | **`Ban Tai Night Market`** localisé Baan Tai | Best Restaurants | **Faible** | Vérifier |

⚠️ **L'anomalie annoncée le 30/09 — « 6 fiches de Hin Kong mal localisées » — n'existe pas.**
Vérification faite fiche par fiche : ces fiches sont dans « Just Minutes from Hin Kong » et leur
`Getting there` est exact. **Rien à corriger.**

---

## 16. Répétition

| Motif | Ampleur | Où ça nuit vraiment |
|---|---|---|
| **« Why we love it »** | **127 occurrences** | **Best Restaurants 48** (38 %) · Sri Thanu 23 · Hin Kong 20 · Breakfast 18 · Thai 9 · Cafés 9 *(gelé)* |
| Louange générique | diffuse | Breakfast : 18 fiches quasi interchangeables |
| Fiches répétées entre guides | 47 établissements sur ≥ 2 guides | **Pas un défaut** — c'est l'architecture zone ↔ pivot |
| Formules answer-first | **déjà variées** | **Rien à faire** |

**Où ça nuit réellement** : à l'**extractabilité** (48 phrases interchangeables ne donnent aucune
prise) et à la **crédibilité**. **Priorité** : Best Restaurants, **et seulement les Quick Picks**.
**Ne pas remplacer 127 occurrences par un autre libellé répété.**

---

## 17. Architecture des liens internes

**Entrants** : A1 **3** *(baseline)* · Romantic 5 · Things to Do 5 · Thai 6 · Cafés 7 · Beaches 7 ·
Breakfast 8 · Thong Sala 8 · Sunset 9 · Where to Stay 9 · Best Restaurants 11 · Hin Kong 11 ·
Sri Thanu 11.

**Lecture :** beaucoup de liens en fin de fichier appartiennent au bloc **« Continue the journey »**,
une **convention du corpus**, pas un défaut. Seuls les liens **contextuels** mal placés sont signalés.

| Source → Cible | Contexte | Action | Raison |
|---|---|---|---|
| Where to Stay → A1 · Things to Do → A1 · Best Beaches → A1 | en production | **`BASELINE — DO NOT COUNT AS M2`** | déjà en ligne |
| **Romantic → Hin Kong** | **inexistant** — 16 mentions sans lien | **`ADD`** ⚠️ **nouveau lien entrant** | L'Alcove et CINTAMANI y sont décrits |
| **Sri Thanu → A1** | inexistant | **`ADD` conditionnel** | **seulement si** P-ST-1 crée un contexte de mobilité |
| Breakfast → Hin Kong | l. **302/303** | `REPOSITION` | contextuel, dernière ligne |
| Thong Sala → Hin Kong | l. 352/370 | `REPOSITION` | idem |
| Thai → Breakfast | l. 216/217 | `REPOSITION` | idem |
| Sri Thanu → Beaches | l. 346/347 | `REPOSITION` | idem |
| **Beaches → Things to Do** · **Sunset → Things to Do** | pied de page | **`ADD`** contextuel | Things to Do n'a que 5 entrants |
| Best Cafés → * | 3 liens en fin | **`KEEP` — TÉMOIN GELÉ** | interdiction absolue |

**Aucun quota.** Hin Kong ne reçoit **qu'un** nouveau lien, assumé comme tel.

---

## 18. CARTE DES OPPORTUNITÉS FIRST-HAND

| # | Guide | Information | Pourquoi important | Décision améliorée | Incopiable car | Statut | Valeur |
|---|---|---|---|---|---|---|---|
| **F1** | Where to Stay | Zone(s) à **déconseiller** sans scooter | Critère de choix dans la SERP, absent de la page | « puis-je séjourner sans conduire ? » | Suppose d'avoir vécu la contrainte à l'année | `NEEDS-FH` Q1 | **HIGH** |
| **F2** | Where to Stay | Zone pour un **premier séjour** | `first time` ×1 sur 4 423 mots | premier arbitrage | Jugement, pas donnée | Q2 | **HIGH** |
| **F3** | Best Thai | Style + **plat** + **prix** pour 4–5 adresses | SERP saturée de « cheap » | quoi commander, quel budget | **Connaissance de Jae** | Q3 | **HIGH** |
| **F4** | Things to Do | **Phaeng, Wang Sai, Than Prawet** connues ? | 0 occurrence dans le corpus | quelle cascade vaut le trajet | Accès réel, saison | Q5 | **HIGH** |
| **F5** | Best Beaches | Plages **réellement nagées avec masque** | Sépare `FH-V` de `EXT` | crédibilité du conseil | Ne s'invente pas | Q6 | **HIGH** |
| **F6** | Breakfast | **Un plat connu** pour 3–4 fiches | 18 descriptions interchangeables | quoi commander | Vécu | Q4 | **MEDIUM** |
| **F7** | Romantic | Détail qu'on ne voit qu'en y dînant | Page la plus courte, 0 image | quelle table pour quelle soirée | Se vit | Q7 | **MEDIUM** |
| **F8** | Sri Thanu | Ce qu'on fait **à pied** en une journée | Transforme une liste en guide de quartier | séjour sans scooter | Usage quotidien | — | **MEDIUM** |
| **F9** | Thong Sala | **Heure d'arrivée** au marché | Détail d'usage jamais publié | quand y aller | Résidence | — | **MEDIUM** |
| **F10** | Best Restaurants | Détail distinctif, **par lots de 5** | 48 fiches | choisir dans une longue liste | Vécu | — | **MEDIUM** |
| **F11** | Hin Kong | Ce qui distingue deux voisins de plage | Notre propre zone | choisir entre 5 tables côte à côte | **Notre rue** | `FH-G` | **MEDIUM** |
| **F12** | Corpus | Les **5 établissements de la SERP** absents | Dots Coffee · Bake Sense · Ying Ying's · Nahm Talay · Mama Pooh's | couverture | — | Q8 | **LOW** |
| **F13** | Where to Stay | Détail constaté dans un hébergement | 25 fiches sans info propriétaire | — | — | — | **LOW** |

---

## 19. CARTE DES IMAGES

| Guide | Section | Ce que l'image montre | Ce qu'elle prouve | Asset |
|---|---|---|---|---|
| **Thong Sala** | Street Food & Night Markets | le marché du soir en activité | **le hub alimentaire compact** — l'angle de la page | **YES** |
| **Hin Kong** | ouverture | la baie, la rue des restaurants | **tout est à quelques minutes** | **YES** |
| **Best Beaches** | Bottle Beach · Mae Haad · Haad Yao | accès bateau, sandbar, plage | **la réalité de l'accès** | **YES** |
| **Best Restaurants** | 2–3 zones | le caractère d'une zone | **où l'on dîne, pas juste chez qui** | partiel |
| **Romantic** | une fiche | une table dressée en soirée | **l'intimité et l'échelle d'une salle** | **YES** (DM) / **NO** (tiers) |
| **Sri Thanu** | ouverture | la rue principale | **densité et praticabilité à pied** | UNKNOWN |
| **Things to Do** | point de vue / sentier | le terrain | **l'effort réel d'accès** | UNKNOWN |
| **Where to Stay** | comparaison | deux zones contrastées | **pourquoi la zone prime sur l'hôtel** | UNKNOWN |
| **Breakfast** | une fiche | une assiette servie | ce qu'on y mange | **UNKNOWN — ne pas attribuer** |
| **Best Sunset** | — | — | **7 images : ne rien ajouter** | — |
| **Best Cafés** | — | — | **TÉMOIN GELÉ** | — |

---

## 20. Carte terminologie / intention

| Territoire | Page propriétaire | À ne pas laisser déborder |
|---|---|---|
| `specialty coffee` · `roaster` · **`work` · `wifi` · `digital nomad`** | **Best Cafés** *(gelée)* | ⚠️ **Breakfast empiète déjà** |
| `breakfast` · `brunch` · `bakery` | Breakfast | doit rester `FOOD-FIRST` |
| `hin kong` · `beachfront dining` · `sunset dinner` | Hin Kong | Sri Thanu ne revendique pas les tables de plage |
| `sri thanu` · `yoga` · `wellness` · `village` | Sri Thanu | Hin Kong ne revendique pas le wellness |
| `romantic` · `candlelit` · `honeymoon` | Romantic Dinner | Best Restaurants garde une section sans profondeur |
| `sunset` · heure · orientation | Best Sunset | Best Beaches parle plage, pas heure |
| `beaches` · `snorkelling` | Best Beaches | Things to Do renvoie plutôt que traite |
| `waterfall` · `viewpoint` · `hike` | Things to Do | — |
| `area` · `where to stay` · **`walkable`** | Where to Stay | **la mobilité reste un attribut** ; A1 garde le transport |
| transport, prix, permis | **A1 — gelé** | aucun guide ne redit A1 |

---

## 21. Matrice consolidée — `PROPOSED — NOT APPROVED`

| Guide | Keep | Corriger | Enrichir | Restructurer ? | First-hand | Images | Liens | Risque |
|---|---|---|---|---|---|---|---|---|
| **Where to Stay** | title, FAQ, zones | — | mobilité **en attribut** | **NON** | **F1, F2** | 1 (UNKNOWN) | KEEP | **ÉLEVÉ** |
| **Best Thai** | structure, title | — | 4–5 fiches | **NON** | **F3 — bloquant** | 0 (NO) | 1 REPOSITION | Faible |
| **Romantic** | H2, transparence, title | — | densité de cadre | **NON** | F7 | 1 (YES, DM) | **1 ADD** | Moyen |
| **Sri Thanu** | title, yoga | **E2, E6** | usage du village | NON | F8 | 1 (UNKNOWN) | 1 ADD cond., 1 REPOS. | Moyen |
| **Best Restaurants** | tout sauf title/meta | — | Quick Picks d'abord | **NON** | F10 | 2–3 (partiel) | KEEP | Moyen |
| **Hin Kong** | **title (CTR 2,31 %)** | **E1, E4** | — | NON | F11 | 1 (**YES**) | aucun ajout | Faible |
| **Things to Do** | **title**, ancres | — | **entités cascades** | NON | **F4 — bloquant** | 1 (UNKNOWN) | **2 ADD** | Moyen |
| **Breakfast** | title, by area | — | 3–4 fiches | ⚠️ **frontière Cafés** | F6 | 0 (**ne pas attribuer**) | 1 REPOSITION | **Moyen** |
| **Best Beaches** | **5 dispositifs**, 20 FAQ | **E3** | — | **NON** | **F5** | 2–3 (**YES**) | 1 ADD | Moyen |
| **Thong Sala** | title, 31 fiches | **E7** | — | **NON** | F9 | 1 (**YES**) | 1 REPOSITION | Faible |
| **Best Sunset** | **tout** | — | — | **NON** | — | **0** | 1 ADD optionnel | **Y toucher serait le risque** |
| **Best Cafés** | **TOUT** | — | — | **NON** | — | **0** | **KEEP** | **ZERO CHANGES** |

---

## 22. Questions first-hand `HIGH VALUE` — non résolues

**Aucune ne demande si un lieu a été visité.**

1. **Where to Stay — F1.** Quelle zone **déconseilleriez-vous sans scooter**, et pourquoi ?
2. **Where to Stay — F2.** Quelle zone pour un **premier séjour** ?
3. **Best Thai — F3.** Pour **4–5 adresses que Jae connaît bien** : style · **plat représentatif** ·
   **ordre de prix constaté** · raison d'y aller. ⚠️ **Sans réponse, aucune intervention.**
4. **Breakfast — F6.** Pour 3–4 fiches : **un plat réellement connu**.
5. **Things to Do — F4.** **Phaeng, Wang Sai, Than Prawet** : connues ? **Si non, nous ne les nommons
   pas.**
6. **Best Beaches — F5.** Quelles plages **réellement nagées avec un masque** ?
7. **Romantic — F7.** Pour 2–3 tables : le détail qu'on ne voit qu'en y dînant.
8. **Corpus — F12.** **Dots Coffee · Bake Sense · Ying Ying's · Nahm Talay · Mama Pooh's** : connues ?

### Et une action technique en attente, indépendante des questions

**Best Restaurants title + meta.** Validés, appliqués localement le 29/09, **jamais déployés, puis
perdus avec le conteneur**. Production porte toujours `40+ Local Picks`. **À réappliquer** :
```
seo_title   Best Restaurants in Koh Phangan: A Local Guide (2026)
description The best restaurants in Koh Phangan, area by area — Dear Phangan for chef-led dining,
            Mama KOP for beachfront Thai, L'Alcove for French on the sand, and more.
```

---

## 23. `POST-M2 OPPORTUNITIES — DO NOT IMPLEMENT`

| # | Sujet | Constat | Pourquoi gelé |
|---|---|---|---|
| **PM-1** | **Best Cafés — « cafés to work from »** | Sous-genre entier (Workmode, Year Disrupted, **Meagan Lyn — dans notre liste off-site D**). Vocabulaire `wifi`, `work from`, `co-working`. Notre page : `work` ×16, `nomad` ×7, **`wifi` = 0** | **Témoin M2. ZERO CHANGES** |
| **PM-2** | **Dots Coffee · Bake Sense** | Entités récurrentes, **absentes du corpus** | Témoin gelé + règle de visite |
| **PM-3** | **Best Cafés — 0 image de corps** | Même défaut que 6 autres guides | Témoin gelé |
| **PM-4** | **Frontière Cafés ↔ Breakfast** | `Best Specialty Coffee in Koh Phangan` **identique sur les deux pages** | Ne se résout proprement qu'en touchant les deux |
| **PM-5** | **Ying Ying's · Nahm Talay · Mama Pooh's** | Adresses thaïes récurrentes, absentes | Dépend de Q8 |
| **PM-6** | **Grab / Bolt indisponibles** | **Déjà traité dans A1** | A1 gelé ; ne pas dupliquer |
| **PM-7** | **Destinations longtail est** | Recoupent Best Beaches | Vérification externe requise |
