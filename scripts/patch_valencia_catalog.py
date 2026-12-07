#!/usr/bin/env python3
"""Merge editorial Valencia records without overwriting checked totals or losing IDs.
League-only figures and ambiguous identities are retained as candidates, not as scores.
"""
from pathlib import Path
import json
import re
import sys
import unicodedata

ROWS = """Mundo Suárez|265
Waldo Machado|160
Mario Kempes|149
Fernando Gómez Colomer|142
David Villa|129
Juan Costa|121
Amadeo Ibáñez|119
Silvestre Igoa|118
Manuel Badenes|112
Epifanio Fernández «Epi»|106
Vicente Seguí|99
Guillermo Gorostiza|96
Luboslav Penev|88
José Claramunt|77
Roberto Soldado|82
Pasieguito|85
Claudio "Piojo" López|72
Roberto Fernández|70
Predrag Mijatović|68
Miguel Ángel Angulo|67
Vicente Guillot|66-67
Dani Parejo|64
Antonio Fuertes Pascual|62
Jesús Ansola|61
Óscar Rubén Valdez|61
Gaizka Mendieta|59
Rodrigo Moreno|59
Rubén Baraja|58
Enrique Saura|58
Héctor Núñez|54-55
Vicente Rodríguez|52
Juan Sánchez|52
Jonas Gonçalves|51-52
Mista|50
Hugo Duro|47*
Juan Mata|46
Vicente Asensi|46
Carlos Arroyo|44
Enrique Buqué|44
Paco Alcácer|43
Santi Mina|42
Quino Sierra|41
Eloy Olaya|38-41
José Vilanova|33-39
Quiliano Gago|38-39
Faas Wilkes|38
Adrian Ilie|38
Gonçalo Guedes|36
Carlos Soler|36
Javier Subirats|36
Pablo Aimar|34
Fernando Morientes|34
Daniel Solsona|32-33
Darío Felman|32
David Silva|32
Roberto Gil|32
Paquito García|31
Joaquín Sánchez|30
Sofiane Feghouli|30
John Carew|28
Costa Font|26
Walter|26
Quique Sánchez Flores|25
Pablo Hernández|25
Gálvez|25
Mañó|25
Ricardo Alós|24
Kevin Gameiro|24
Salif Keïta|23
Aritz Aduriz|23
Maxi Gómez|23
Pablo Piatti|23
Francisco Rufete|23
Wilmar Cabrera|22
Johnny Rep|22
Diego López|21*
Miguel Tendillo|20
Paredes|20
Fernando Morena|20
Goran Vlaović|20
Simone Zaza|19
José Forment|19
José Sánchez Lage|19
Morera|18
Álvaro Negredo|18
Carlos Diarte|18
Nikola Žigić|17
Sergio Manzanera|17
Frank Arnesen|16
Machado|16?
Mena|16
Joël|16
Torredeflot|16
Ficha|16
Poli|16
José Aveiro|15
Pla|15
Kurt Welzl|15
Fenoll|15
Tino Costa|15
Javier Farinós|15
Luis Jesús Navarro|15
Juan Cruz Sol|15
Marco Di Vaio|14
Sócrates Belenguer|14
Ángel Castellanos|14
Roberto Ayala|12
José Luis Gayà|12*
Viola|12
Carlos Marchena|11
Éver Banega|11
Antonio Poyatos|11
Denis Cheryshev|11
Pablo Rodríguez|11
Mouctar Diakhaby|11*
Vicente Navarro|10
Cabillo|10
Leandro Machado|10
Oleg Salenko|10
Enric Cuxart|10
Severiano Goiburu|10
Miguel Adorno|10
Salvador Ribes|10
Ricardo Costa|10
Manolo Botubot|10
Vicente Iborra (1932)|9
Picolín|9
Ricardo Oliveira|9
Ariel Ortega|9
Nelson Valdez|9
Jesús García Pitarch|9
Gabi Moya|9
Manu Vallejo|9
Enrique Claramunt|9
Ferran Torres|9
Javi Guerra (1982)|9
David Navarro|9
Daniel Wass|9
Tomás González|9
David Albelda|9
Leopoldo Capillas|8
Justin Kluivert|8-9
Vicente Hernández|8
Diego Alonso|8
Samuel Lino|8
Gerard López|8
Luis Rioja|8*
André Gomes|8
Adil Rami|8
Raúl Albiol|8
Gabriel Paulista|8
Voro|8
Paco Camarasa|8
José Nebot|7
Vicente Jara|7
Luis Coll|7
Edinson Cavani|7
Salva Ballesta|7
Geoffrey Kondogbia|7
Arturo Montesinos «Montes»|90+
Antonio Puchades|6
Romário|6
Jordi Alba|6
Ricardo Arias|6
Shkodran Mustafi|6
Luciano Vietto|5
Yunus Musah|5
Patxi Ferreira|5"""
LEAGUE_MINIMA = """Juan Planelles|12
Rainer Bonhof|10
Fernando Giner|12
Juan José Urruti|8
Nando|7
Luis Flores|6
Leonardo|7
Álvaro Cervera|5
Valeri Karpin|6
Enrique Romero|5
Jocelyn Angloma|5
Miroslav Đukić|4
Kily González|8
Mauricio Pellegrino|5
Stefan Schwarz|4
Jérémy Mathieu|6
Nicolás Otamendi|6
Munir El Haddadi|6
Ezequiel Garay|6
Nani|5
Carlos Iturraspe|5
Simón Lecue|4
Rabah Madjer|4
Santiago Idígoras|4
Juan Antonio Pizzi|4
Zlatko Zahovič|3
Emiliano Moretti|4
Mario Regueiro|3
Hélder Postiga|3
Eduardo Vargas|3
Dorlan Pabón|3
Mario Suárez|3"""
OFFICIAL = {
    "Mundo Suárez": (265, "https://www.laliga.com/noticias/jugadores-historicos-valencia-cf"),
    "Waldo Machado": (160, "https://ciberche.net/histoche/jugador?player=324"),
    "Mario Kempes": (149, "https://www.valenciacf.com/se-cumplen-50-anos-del-debut-de-la-leyenda-mario-alberto-kempes-con-el-valencia-cf"),
    "Fernando Gómez Colomer": (142, "https://www.valenciacf.com/public/Attachment/2025/12/estadoinformacionnofinanciera_24_25.pdf#page=12"),
    "David Villa": (129, "https://www.valenciacf.com/es-david-villa-un-delantero-de-leyenda-2023-12-121"),
    "Pasieguito": (85, "https://www.valenciacf.com/los-nietos-de-pasieguito-ponen-voz-a-la-leyenda-valencianista-en-el-centenario-de-su-nacimiento"),
    "José Claramunt": (77, "https://www.valenciacf.com/public/Attachment/2025/12/estadoinformacionnofinanciera_24_25.pdf#page=12"),
    "Antonio Puchades": (6, "https://www.valenciacf.com/public/Attachment/2025/12/estadoinformacionnofinanciera_24_25.pdf#page=12"),
}
EXISTING = {
    "Mouctar Diakhaby": "M. Diakhaby",
    "Juan Cruz Sol": "Juan Sol",
    "José Luis Gayà": "José Gayà",
}
ALIASES = {
    "Mundo Suárez": ["Mundo", "Edmundo Suárez"],
    "Waldo Machado": ["Waldo"],
    "Mario Kempes": ["Mario Alberto Kempes", "Kempes"],
    "Fernando Gómez Colomer": ["Fernando Gómez", "Fernando"],
    "Epifanio Fernández «Epi»": ["Epi", "Epifanio Fernández"],
    "Claudio \"Piojo\" López": ["Claudio López", "Piojo López"],
    "Pasieguito": ["Bernardino Pérez Elizarán"],
    "Antonio Fuertes Pascual": ["Fuertes", "Antonio Fuertes"],
    "Jonas Gonçalves": ["Jonas"],
    "Juan Cruz Sol": ["Juan Cruz Sol", "Sol"],
    "José Luis Gayà": ["José Luis Gayà", "Gayà"],
    "Mouctar Diakhaby": ["Mouctar Diakhaby", "Diakhaby"],
    "Diego López": ["Diego López Noguerol"],
    "Arturo Montesinos «Montes»": ["Montes", "Arturo Montesinos"],
    "Mista": ["Miguel Ángel Ferrer"],
    "Voro": ["Salvador González"],
    "Gabi Moya": ["Gabriel Moya"],
    "José Sánchez Lage": ["Sánchez Lage"],
    "Eloy Olaya": ["Eloy"],
    "Munir El Haddadi": ["Munir"],
    "Leonardo": ["Leonardo Araújo"],
}
# Ambiguous surname only: keep in review records, not selectable as a second player.
AMBIGUOUS = {"Machado", "Walter", "Morera", "Paredes", "Pla", "Poli", "Ficha", "Mena", "Joël", "Costa Font"}
SOURCE_LEAGUE = "https://en.wikipedia.org/wiki/List_of_Valencia_CF_players"
SOURCE_EDITORIAL = "Recopilación editorial del 07/12/2026; no cotejada individualmente"

def key(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s).casefold() if c.isalnum())

def patch(root):
    path = root / "app/src/main/assets/index.html"
    html = path.read_text(encoding="utf-8")
    marker = "const CLUBS_DB="
    start = html.index(marker) + len(marker)
    clubs, consumed = json.JSONDecoder().raw_decode(html[start:])
    end = start + consumed
    assert html[end:].startswith(";")
    before = sum(len(c["players"]) for c in clubs)
    assert before == 5578, before
    club = next(c for c in clubs if c["id"] == "valencia_cf")
    players = club["players"]
    existing = {key(p["name"]): p for p in players}
    rows = [(n,v,False) for n,v in (line.split("|") for line in ROWS.splitlines())]
    rows += [(n,v,True) for n,v in (line.split("|") for line in LEAGUE_MINIMA.splitlines())]
    assert len(rows) == 200 and len({key(n) for n,_,_ in rows}) == 200
    added = matched = held = pending = 0
    review = []
    for rank,(name,value,league) in enumerate(rows,1):
        p = existing.get(key(EXISTING.get(name,name)))
        official = OFFICIAL.get(name)
        record = {"name": name, "reportedGoals": value, "scope": "league_minimum" if league else "editorial_provisional",
                  "status": "pending", "checkedAt": "2026-12-07"}
        if league:
            record["sourceUrl"] = SOURCE_LEAGUE
        if name in AMBIGUOUS:
            review.append(record)
            held += 1
            continue
        if p is None:
            p = {"id": f"valencia-hist-{rank:03d}", "name": name, "pos": "—",
                 "era": "Histórico · fechas pendientes", "clubGoals": None, "careerGoals": None,
                 "clubGoalVerification": {"status": "pending"}, "careerGoalVerification": {"status":"not_assessed"}}
            players.append(p)
            added += 1
        else:
            matched += 1
        p["searchAliases"] = list(dict.fromkeys(p.get("searchAliases", []) + ALIASES.get(name, [])))
        p["editorialGoalCandidate"] = record
        previous = p.get("clubGoalVerification", {})
        if official:
            if p.get("clubGoals") is not None and p["clubGoals"] != official[0]:
                p["previousClubGoalRecord"] = {"goals":p["clubGoals"],"verification":previous}
            p["clubGoals"] = official[0]
            p["clubGoalVerification"] = {"status":"source_checked","scope":"official_first_team_all_competitions",
                "checkedAt":"2026-12-07","timeBasis":"completed_club_spell","sourceUrl":official[1],
                "sourceTitle":"Valencia CF / LaLiga / Ciberche"}
            p["catalogStatus"] = "Goles oficiales documentados"
        elif p.get("clubGoals") is not None:
            # Preserve previously recorded totals, including more recent active-player data.
            continue
        elif not league and value.isdigit():
            p["clubGoals"] = int(value)
            p["clubGoalVerification"] = {"status":"manual","scope":"official_first_team_all_competitions",
                "checkedAt":"2026-12-07","sourceTitle":SOURCE_EDITORIAL}
            p["catalogStatus"] = "Recopilación provisional · pendiente de cotejo individual"
        else:
            p["catalogStatus"] = "Goles totales pendientes · cifra parcial o discrepante"
            pending += 1
    club["editorialUnresolvedGoals"] = review
    total = sum(len(c["players"]) for c in clubs)
    assert added + matched + held == len(rows)
    assert (added, matched, held, total) == (152, 38, 10, 5730), (added, matched, held, total)
    assert len({p["id"] for p in players}) == len(players)
    new = html[:start] + json.dumps(clubs, ensure_ascii=False, separators=(",",":")).replace("</","<\\/") + html[end:]
    new, n = re.subn(r"const CATALOG_LENGTH=5578;", f"const CATALOG_LENGTH={total};", new)
    assert n == 1
    path.write_text(new, encoding="utf-8")
    # Verify the generated data and JS constant agree, including the Levante patch.
    check = path.read_text(encoding="utf-8")
    decoded = json.JSONDecoder().raw_decode(check[check.index(marker)+len(marker):])[0]
    assert sum(len(c["players"]) for c in decoded) == total
    assert f"const CATALOG_LENGTH={total};" in check
    print(f"OK Valencia: {len(rows)} registros, {added} altas, {matched} existentes, {held} identidades pendientes, {pending} cifras parciales nuevas, {total} fichas")
if __name__ == "__main__":
    patch(Path(sys.argv[1]))
