# M2 — 12 guides · BASELINE TECHNIQUE POST-A1

| | |
|---|---|
| Baseline gelée le | **2026-09-30** · **revérifiée le 2026-12-15** |
| État de référence | production, lu sur `origin/main` |
| Reconstruit le | **2026-12-15** — document recréé après perte du conteneur de session |
| Statut des recommandations | **Remplacées par `docs/seo/m2-11-guides-decision-packs.md`**, qui corrige quatre de ses constats |

> **Lecture.** Ce document reste la **référence de mesure** : baseline chiffrée, confirmation de
> l'état post-A1, méthode et limites de preuve. Ses *recommandations* ont été revues et pour
> plusieurs **retirées** après lecture ligne à ligne des sources — voir les Decision Packs.

---

## 1. Confirmation de la baseline post-A1

Vérifié par lecture de `origin/main`, **sans aucune modification de production** :

| Élément | Vérification | Statut |
|---|---|---|
| A1 en ligne | `535d8a6` — PR #148 ; `site/content/journal/how-to-get-around-koh-phangan.md` ; 5 images | ✅ **LIVE** |
| Where to Stay → A1 | contexte *« Rent a scooter … if you'd rather not ride »* | ✅ **BASELINE** |
| Things to Do → A1 | bloc *« Getting around — »* | ✅ **BASELINE** |
| Best Beaches → A1 | contexte accès Bottle Beach | ✅ **BASELINE** |
| Sri Thanu → A1 | absent | ⬜ opportunité conditionnelle |

**Ces trois liens ne sont pas des interventions M2.** Ni reproposés, ni déplacés, ni comptés.

### ⚠️ Écart de production — intervention Best Restaurants non déployée

`origin/main` porte **toujours** `seo_title: 'Best Restaurants in Koh Phangan: 40+ Local Picks (2026)'`.

Le changement validé avait été appliqué localement le 29/09 (`09bca94`) mais **jamais poussé ni
déployé** — et il a été **perdu avec le conteneur**. La baseline CTR **0,43 % est intacte** et
l'intervention **reste à exécuter**.

### ⚠️ Mouvement de production depuis la baseline — un seul guide touché

Entre `535d8a6` (30/09) et aujourd'hui, `main` a reçu les PR #149 à #152. **Sur les 12 guides, un
seul fichier a changé** : `best-cafes-koh-phangan.md`, via **PR #149 — remplacement de l'image hero**
par un double espresso.

**Conséquence méthodologique à assumer : le témoin M2 n'est plus strictement intact.** Le changement
est cosmétique — image de hero, pas de corps, pas de structure, pas de title — mais il doit être
connu de quiconque s'appuie sur Best Cafés comme référence de non-intervention.

**La baseline des 11 guides actifs reste donc valide**, et a été **recomptée le 15/12 à l'identique**.

---

## 2. Baseline — état production

| Guide | mots | H2 | H3 | H4 | FAQ | img corps | sortants | entrants | « Why we love it » | seo_title (car.) | meta (car.) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Romantic Dinner | 1 319 | 11 | 6 | 0 | 7 | **0** | 5 | 5 | 0 | 48 | 155 |
| Best Thai | 2 243 | 11 | 5 | 9 | 9 | **0** | 5 | 6 | 9 | 58 | 157 |
| Breakfast & Brunch | 2 622 | 11 | 6 | 18 | 8 | **0** | 5 | 8 | 18 | 59 | 152 |
| Hin Kong | 3 362 | 13 | 0 | 20 | 8 | **0** | 7 | 11 | 20 | 54 | 149 |
| Sri Thanu | 3 963 | 14 | 0 | 23 | 8 | 1 | 7 | 11 | 23 | 55 | 148 |
| Best Beaches | 7 211 | 21 | 23 | 0 | 20 | 2 | 11 | 7 | 0 | 50 | 140 |
| Thong Sala | 4 116 | 17 | 31 | 0 | 7 | **0** | 8 | 8 | 0 | 57 | 160 |
| Best Sunset | 3 258 | 9 | 17 | 0 | 6 | **7** | 9 | 9 | 0 | 58 | 146 |
| Where to Stay | 4 423 | 13 | 7 | 18 | 22 | 1 | 12 | 9 | 0 | 56 | 158 |
| Things to Do | 4 688 | 19 | 7 | 0 | 13 | **0** | 12 | 5 | 0 | 51 | 156 |
| Best Restaurants | 9 949 | 17 | 24 | 48 | 13 | 1 | 16 | 11 | **48** | 55 | 157 |
| Best Cafés | 2 765 | 9 | 8 | 9 | 10 | **0** | 6 | 7 | 9 | 51 | 153 |

**Confirmations :** 7 guides sur 12 à **0 image de corps** · Best Restaurants **1 image pour
48 fiches** · « Why we love it » **127 occurrences**.

⚠️ **Ces volumes sont supérieurs aux relevés de septembre** : la PR #147 (navigation par ancres) a
augmenté le volume de toutes les pages. **Les anciens chiffres ne sont plus la référence.**

### Métriques GSC disponibles — niveau page uniquement

Best Restaurants 7 851 impr. / 34 clics / **0,43 %** / pos. 8,63 · Things to Do 2 223 / 9 / **0,40 %** ·
Hin Kong 864 / **2,31 %** · Where to Stay position **20,1 → 32,0** · Thong Sala **0,77 %**.

**Données marquées `UNAVAILABLE`, jamais inventées :**
- **GSC au niveau requête** — aucun export accessible dans cette session.
- **Audits SERP** de `where to stay`, `things to do` et de la requête marque — captures non fournies ;
  les trois `INVESTIGATE` du journal restent ouverts.
- **Benchmark photo concurrent** chiffré.

---

## 3. Méthode et limites de preuve

**Consulté** : les 12 sources de `origin/main` intégralement · comptage d'entités par script ·
recherches web des 29–30/09 sur cinq intentions · évidences M0/M1 et documents M2 versionnés.

⚠️ **Limite.** Les constats SERP viennent d'un **moteur interrogé hors Thaïlande**. Ce ne sont pas des
captures géolocalisées : ni AI Overview, ni pack local, ni PAA, ni classement réel. Utilisables pour
le **vocabulaire et les entités** ; **insuffisants pour arbitrer un title sur une SERP saturée** —
d'où le maintien en `INVESTIGATE` de Where to Stay, Things to Do et la requête marque.

**Aucun volume de recherche n'est avancé.** « Demande » signifie toujours **estimation qualitative**.

**Preuve directe par guide** : Where to Stay, Things to Do, Best Thai, Best Cafés / Breakfast →
recherche du 30/09. Les huit autres → **inférence sémantique et évidence d'article**.

---

## 4. Ce que le sprint coûtera en mesure

Exécuter onze pages dans la même fenêtre **rend l'attribution page par page impossible**, et ce
document ne prétendra pas le contraire plus tard.

**Restera mesurable** : performance avant/après par page · mouvement du corpus · CTR · évolution des
requêtes · maillage · crawl et indexation · retrieval GEO au prochain round · comportement du témoin.
**Ne sera pas mesurable** : l'effet propre d'une intervention isolée. **Aucune causalité
expérimentale ne sera revendiquée.**
