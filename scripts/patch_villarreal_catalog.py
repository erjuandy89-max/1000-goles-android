#!/usr/bin/env python3
"""Add the 200 Villarreal editorial records without changing existing scores."""
from pathlib import Path
import json
import re
import sys
import unicodedata

ROWS = """Gerard Moreno|132
Adriano García|106
Giuseppe Rossi|82
José Forment|72-88
Diego Herrero|62
Diego Forlán|59
Santi Cazorla|57
Cédric Bakambu|48
Juan Román Riquelme|46
Víctor Fernández|44
Carlos Bacca|43
Manu Trigueros|38
Samuel Chukwueze|37
Ikechukwu Uche|36
Jorge López|35
Nilmar|34
Cani|33
Marcos Senna|33
Moisés García|32
Bruno Soriano|32
Ayoze Pérez|30
Gică Craioveanu|30
Joseba Llorente|29
Alexander Sørloth|26
Álex Baena|26
Nihat Kahveci|25
José Luis Morales|25
José Mari Romero|25
Guayre Betancor|25
Arnaut Danjuma|24
Karl Toko Ekambi|24
Sonny Anderson|24
Jérémy Perbet|22
Yéremy Pino|22
Paco Alcácer|21
Martín Palermo|21
Marco Ruben|21
Luciano Vietto|20
Georges Mikautadze|20
Guillermo Franco|20
Joan Capdevila|19
Moi Gómez|19
Giovani dos Santos|18
Robert Pirés|18
Manuel Alfaro de la Torre|17
Dani Parejo|17
Nicola Sansone|16
Nicolas Pépé|14
Rodolfo Arruabarrena|14
Nicolas Jackson|13
Jonathan Pereira|13
Pape Gueye|13
Alfonso Pedraza|13
Jon Dahl Tomasson|12
Roberto Soldado|12
Alberto Moleiro|12
Santi Comesaña|12
Étienne Capoue|12
Javi Calleja|12
Pau Torres|12
Thierno Barry|11
Denis Cheryshev|11
Borja Valero|11
Samu Castillejo|11
Mario Gaspar|11
Fer Niño|10
Tani Oluwaseyi|10
Roberto Soriano|10
Tajon Buchanan|9
Pablo Fornals|9
Gonzalo Rodríguez|9
Luciano Figueroa|8
Juan Pablo Sorín|8
Dani Raba|8
Fabricio Fuentes|8
Roger García|8
Alberto Moreno|8
Boulaye Dia|7
Adrián López|7
Walter Gaitán|7
Hernán Pérez|7
Juliano Belletti|7
Diego Cagna|7
Matías Fernández|7
Javi Gracia|7
Jonathan dos Santos|7
Josico|7
Mateo Musacchio|7
Alexandre Pato|6
Léo Baptistão|6
Denis Suárez|6
Ilias Akhomach|6
Héctor Font|6
Francis Coquelin|6
Jaume Costa|6
Enes Ünal|5
Ariel Ibagaza|5
Unai|5
Jesús Galván Carrillo|5
Vicente Iborra|5
Juan Foyth|5
Quique Álvarez|5
Alberto Saavedra|4
Nadal (histórico)|38
Ramón Planelles|33
Eusebio Pérez Gramaje|29
Font de Mora|23
Falomir|4
Pascual Donat|4
Javi Venta|3
Vilar|58
Chato González|40
Motilla|36
Causanilles|27
Marenyá|27
Cayetano|24
Marco I|24
Franch|22
Pardo|22
Palau|21
Boyero|20
Planes|20
Sirera|20
Chesa|19
Honorio|19
Paco Salillas|28
Pedro Alcañiz|17
García Pitarch|14
Antonio Burguete|13
Casco|12
Dos Santos (histórico)|12
Cazaurang|12
Peñarroja I|12
Salgado|12
Tobalo|12
Díaz Roig|11
Galiñanes|11
Montalvo|11
Alberto|10
Goterris|10
Sanchis|10
Linares|10
Miguel Ángel Angulo|9
Edu Arnau|9
Alías|9
Monllor|9
Mateu|9
Sánchez|9
Pedraza (histórico)|9
Quico|8
Reyes|8
Gancedo|8
Benito|8
Cesáreo|8
Loren|8
Maño|8
Luis Moreno|8
Quemades|8
Sancho I|8
Sanmillán|8
Serrano|8
Agraz|7
Balbastre|7
Catalán|7
Cifre|7
Latorre|7
Mario Vega|7
Navarro|7
Navarro I|7
Navarro Lomas|7
Portolés|7
A. Díaz|7
Cornago|6
Eres|6
Roberto|6
Manolo Salvador|6
Clares|6
Copoví|6
Garrido Siero|6
Luiche|6
Monfi|6
Muñoz|6
Pablo|6
Parada|6
Verdú|6
Alexandre|5
Arroyo|5
Thomas Christiansen|5
Maestre|5
Viñals|5
Erro|5
Felipe|5
Manolet|5
Masiá|5
Montero|5
Pepe Sastre|5
Rafa I|5
Rafa II|5
Santiago|5
Segarra|5"""
EXISTING = {"Alberto Moleiro":"A. Moleiro"}
ALIASES = {
    "José Forment": ["Forment"],
    "Diego Herrero": ["Diego (histórico)"],
    "Manuel Alfaro de la Torre": ["Manuel Alfaro", "Alfaro"],
    "Jesús Galván Carrillo": ["Jesús Galván", "Galván"],
    "Gică Craioveanu": ["Gheorghe Craioveanu", "Craioveanu"],
    "Víctor Fernández": ["Víctor"],
    "Moisés García": ["Moisés"],
    "José Mari Romero": ["José Mari"],
    "Guayre Betancor": ["Guayre"],
    "Guillermo Franco": ["Guille Franco"],
    "Josico": ["José Joaquín Moreno"],
    "Alexandre Pato": ["Pato"],
    "Juliano Belletti": ["Belletti"],
}
# Single-name historical records are retained, but do not get a playable score until identity is confirmed.
AMBIGUOUS = {"Unai", "Nadal (histórico)", "Falomir", "Font de Mora"}
HISTORY = "https://www.vila-real.es/portal/RecursosWeb/DOCUMENTOS/1/0_45832_1.pdf"
STATS = "https://www--worldfootball--net.c.hs-data.com/teams/te2102/villarreal-cf/records-all-time-goals/"

def key(name):
    return "".join(c for c in unicodedata.normalize("NFKD", name).casefold() if c.isalnum())

# Independently checked completed first-team spells. Do not promote editorial candidates.
OFFICIAL = {
    "Diego Forlán": (59, "2004–2007", "es/forlan-un-goleador-de-oro/"),
    "Giuseppe Rossi": (82, "2007–2013", "es/los-10-futbolistas-extranjeros-con-mas-partidos-en-la-historia-del-villarreal-cf/"),
    "Santi Cazorla": (57, "2003–2011; 2018–2020", "eternos/"),
    "Bruno Soriano": (31, "2006–2020", "eternos/"),
    "Marcos Senna": (33, "2002–2013", "es/marcos-senna-ya-tiene-su-azulejo-en-el-passeig-groc/"),
    "Juan Román Riquelme": (45, "2003–2007", "es/los-10-futbolistas-extranjeros-con-mas-partidos-en-la-historia-del-villarreal-cf/"),
    "Mario Gaspar": (11, "2009–2022", "es/mario-se-desvincula-del-villarreal/"),
    "Manu Trigueros": (38, "2012–2024", "es/manu-trigueros-adios-a-una-leyenda/"),
    "Samuel Chukwueze": (37, "2018–2023", "es/los-10-futbolistas-extranjeros-con-mas-partidos-en-la-historia-del-villarreal-cf/"),
    "Yeremy Pino": (22, "2020–2025", "es/comunicado-oficial-yeremy-pino/"),
    "Carlos Bacca": (43, "2017–2021", "es/los-10-futbolistas-extranjeros-con-mas-partidos-en-la-historia-del-villarreal-cf/"),
    "Rodolfo Arruabarrena": (14, "2000–2007", "es/los-10-futbolistas-extranjeros-con-mas-partidos-en-la-historia-del-villarreal-cf/"),
    "Gonzalo Rodríguez": (9, "2004–2012", "es/los-10-futbolistas-extranjeros-con-mas-partidos-en-la-historia-del-villarreal-cf/"),
    "Mateo Musacchio": (7, "2009–2017", "es/los-10-futbolistas-extranjeros-con-mas-partidos-en-la-historia-del-villarreal-cf/"),
    "Étienne Capoue": (12, "2021–2024", "es/los-10-futbolistas-extranjeros-con-mas-partidos-en-la-historia-del-villarreal-cf/"),
    "Robert Pirés": (18, "2006–2010", "es/los-10-futbolistas-extranjeros-con-mas-partidos-en-la-historia-del-villarreal-cf/"),
    "Víctor Fernández": (44, "2000–2004", "es/victor-fernandez-el-primer-fichaje-top/"),
    "Dani Parejo": (17, "2020–2026", "https://villarrealcf.es/en/thanks-dani/"),
    "Cédric Bakambu": (47, "2015–2018", "https://villarrealcf.es/es/diez-recuerdos-de-una-decada-imborrable/"),
    "Adriano García": (106, "Años 80 y 90", "https://villarrealcf.es/gerard-moreno-maximo-goleador-historico-del-villarreal-cf-2/"),
    "Roberto Soriano": (10, "2016–2018", "https://www.fotmob.com/players/181995/roberto-soriano"),
    "Filip Jørgensen": (0, "2020–2024", "https://www.fotmob.com/es/players/1200984/filip-jorgensen"),
    "Nicolas Jackson": (13, "2021–2023", "https://www.fotmob.com/es/players/1197347/nicolas-jackson"),
    "Alexander Sørloth": (26, "2023–2024", "https://www.fotmob.com/es/players/440330/alexander-sorloth"),
    "Pau Torres": (12, "2016–2023", "https://www.fotmob.com/es/players/792645/pau-torres"),
    "Pablo Fornals": (9, "2017–2019", "https://www.fotmob.com/es/players/683450/pablo-fornals"),
    "Álex Baena": (26, "2020–2025", "https://www.fotmob.com/news/14ad4s6ks23g1zhaldshciw5k-atletico-bolster-attacking-ranks-baena-signing-from-villarreal"),
    "Quique Álvarez": (5, "2000–2007", "https://www.vila-real.es/portal/RecursosWeb/DOCUMENTOS/1/0_45832_1.pdf#page=220"),
    "Josico": (7, "2002–2008", "https://www.vila-real.es/portal/RecursosWeb/DOCUMENTOS/1/0_45832_1.pdf#page=220"),
    "Javi Venta": (3, "2002–2010; 2012–2013", "https://www.vila-real.es/portal/RecursosWeb/DOCUMENTOS/1/0_45832_1.pdf#page=220"),
}

OFFICIAL_NOTES = {
    "Dani Parejo": "16 antes de su último partido; marcó el 24/05/2026: https://cadenaser.com/nacional/2026/05/24/villarreal-5-1-atletico-de-madrid-resumen-resultado-y-goles-del-partido-de-la-jornada-38-de-laliga-ea-sports-cadena-ser/",
    "Cédric Bakambu": "El club contabiliza 47; worldfootball y la historia municipal contabilizan 48. Se prioriza el total del club.",
    "Adriano García": "Récord histórico anterior; incluye categorías inferiores del primer equipo, no del filial.",
    "Roberto Soriano": "Coincide con worldfootball.net (73 partidos, 10 goles).",
    "Filip Jørgensen": "44 partidos y cero goles con el primer equipo; excluido Villarreal B.",
    "Nicolas Jackson": "Coincide con worldfootball.net (48 partidos, 13 goles).",
    "Alexander Sørloth": "Coincide con worldfootball.net (41 partidos, 26 goles).",
    "Pau Torres": "Coincide con worldfootball.net para el primer equipo.",
    "Pablo Fornals": "Coincide con worldfootball.net (96 partidos, 9 goles).",
    "Álex Baena": "Balance final de 148 partidos en todas las competiciones; coincide con worldfootball.net.",
    "Quique Álvarez": "Coincide con worldfootball.net.",
    "Josico": "Coincide con worldfootball.net.",
    "Javi Venta": "Coincide con Transfermarkt: https://www.transfermarkt.es/fc-villarreal/rekordspieler/verein/1050",
    "Víctor Fernández": "44 en todas las competiciones según el club; 39 solo en Liga.",
}

def apply_official(players):
    for name, (goals, era, source) in OFFICIAL.items():
        matches = [p for p in players if key(name) in {key(p["name"]), *(key(a) for a in p.get("searchAliases", []))}]
        assert len(matches) == 1, (name, len(matches))
        p = matches[0]
        p["clubGoals"] = goals
        p["era"] = era
        p["clubGoalVerification"] = {
            "status": "source_checked",
            "scope": "official_first_team_all_competitions",
            "checkedAt": "2026-12-08",
            "timeBasis": "completed_club_spell",
            "sourceUrl": source if source.startswith("https://") else "https://villarrealcf.es/" + source,
            "sourceTitle": "Fuente contrastada · " + name,
            "note": OFFICIAL_NOTES.get(name, "Total oficial del primer equipo publicado por el club; etapa finalizada."),
        }
        p["catalogStatus"] = "Goles oficiales del club contrastados con fuente"
        p.pop("editorialGoalCandidate", None)
        assert p["clubGoals"] == goals and p["clubGoalVerification"]["status"] == "source_checked"
    print(f"OK Villarreal: {len(OFFICIAL)} totales contrastados; fichas existentes actualizadas")

def patch(root):
    path = root / "app/src/main/assets/index.html"
    html = path.read_text(encoding="utf-8")
    marker = "const CLUBS_DB="
    start = html.index(marker) + len(marker)
    clubs, consumed = json.JSONDecoder().raw_decode(html[start:])
    end = start + consumed
    assert html[end:].startswith(";")
    before = sum(len(c["players"]) for c in clubs)
    assert before == 5894, before
    club = next(c for c in clubs if c["id"] == "hist_villarreal_cf")
    players = club["players"]
    original = json.dumps(players, ensure_ascii=False, sort_keys=True)
    old_len = len(players)
    assert old_len == 86
    existing = {key(p["name"]) for p in players}
    for p in players:
        existing.update(key(alias) for alias in p.get("searchAliases", []))
    rows = [line.split("|") for line in ROWS.splitlines()]
    assert len(rows) == 200 and len({key(n) for n,_ in rows}) == 200
    added = skipped = partial = 0
    for rank, (name, value) in enumerate(rows, 1):
        if key(EXISTING.get(name, name)) in existing:
            skipped += 1
            continue
        minimum = rank > 110
        uncertain = minimum or name in AMBIGUOUS or not value.isdigit()
        goals = int(value) if value.isdigit() else value
        note = ("Cifra parcial por categoría; no equivale al total oficial." if minimum else
                "Identidad o total discrepante pendiente de contraste." if uncertain else
                "Total publicado en la recopilación anterior; pendiente de cotejo individual.")
        source = HISTORY if minimum or rank in {2,4,5} or 104 <= rank <= 110 else STATS
        p = {
            "id": f"villarreal-hist-{rank:03d}", "name": name, "pos": "—",
            "era": "Histórico o reciente · fechas pendientes",
            "clubGoals": None if uncertain else goals, "careerGoals": None,
            "clubGoalVerification": {
                "status": "pending" if uncertain else "manual",
                "scope": "partial_competitions" if minimum else "editorial_provisional",
                "checkedAt": "2026-12-07", "note": note,
                "sourceTitle": "Recopilación editorial Villarreal (provisional)", "sourceUrl": source,
            },
            "careerGoalVerification": {"status": "not_assessed"},
            "editorialGoalCandidate": {"reportedGoals": goals, "scope": "partial_competitions" if minimum else "editorial_provisional", "status": "pending"},
            "catalogStatus": "Goles oficiales pendientes · " + ("cifra parcial" if minimum else "identidad o total por confirmar") if uncertain else "Recopilación provisional · pendiente de cotejo",
            "searchAliases": ALIASES.get(name, []),
        }
        players.append(p)
        existing.add(key(name))
        added += 1
        partial += int(uncertain)
    total = sum(len(c["players"]) for c in clubs)
    assert (added, skipped, total) == (156, 44, 6050), (added, skipped, total)
    assert json.dumps(players[:old_len], ensure_ascii=False, sort_keys=True) == original
    assert len({p["id"] for p in players}) == len(players)
    apply_official(players)
    new = html[:start] + json.dumps(clubs, ensure_ascii=False, separators=(",",":")).replace("</","<\\/") + html[end:]
    new, n = re.subn(r"const CATALOG_LENGTH=5894;", f"const CATALOG_LENGTH={total};", new)
    assert n == 1
    path.write_text(new, encoding="utf-8")
    check = json.JSONDecoder().raw_decode(new[new.index(marker)+len(marker):])[0]
    assert sum(len(c["players"]) for c in check) == total
    print(f"OK Villarreal: {added} altas, {skipped} existentes intactos, {partial} pendientes, {total} fichas")
if __name__ == "__main__":
    patch(Path(sys.argv[1]))
