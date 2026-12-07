#!/usr/bin/env python3
"""Merge the 112 Levante entries into the unpacked Android offline catalog.
Editorial numbers remain provisional except directly documented official totals.
No other club, career total, existing player ID, or squad membership is changed.
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

ROWS = """Vicente Latorre|113
Pascual Escrivá|104
José Luis Morales|83
Vicente Morera|76
Roger Martí|75
José Paredes|75
Vicente Fayos|74
Martínez Catalá|71
Pascual «Pato» Botella|60
Paco Salillas|51
Quini|47
Wanderley|47
Enrique Salvador|44*
Rubén Suárez|39
Serafín García|36*
Mustapha Riga|30
Ernesto Domínguez|28*
Roger Brugué|28
García Mulet|27*
Torrents|25*
Enis Bardhi|24
Edwin Congo|22
David Barral|21
Iván Romero|21
Juanlu|21
Picazo|21*
Carlos Espí|20
Gustavo Reggi|20
Kaiku|20*
Cícero Ramalho|20*
Alberto Rivera|19
José Campaña|19
Félix Ettien|18
Pepín|18*
Arouna Koné|17
Gonzalo Melero|17
Mohamed Bouldini|16
Dani Gómez|16
Vicente Iborra|16
Álex Geijo|15
Felipe Caicedo|14
Gabriel Amato|14
Borja Mayoral|14
José Javier Barkero|14
Víctor Casadesús|14
Coke Andújar|14
Carlos Álvarez|14
Jason Remeseiro|13
Jorge de Frutos|13
Dela|13
Javi Guerra|12
Vladimir Manchev|12
Jofre Mateu|12
Pablo Martínez|12
David Aganzo|11
Roberto Soldado|11
Roa|11
Cristhian Stuani|10
Roberto Peragón|10
Sergio León|10
Ian Harte|10
Rubén Rochina|10
Nabil El Zhar|10
Iñaki Descarga|10
Obafemi Martins|9
Deyverson|9
Giorgi Kochorashvili|9
Valdo|9
Xisco Nadal|9
Rubén García|9
Karl Etta Eyong|8
Emmanuel Boateng|8
Limones|8
Lima|8
Alexis Suárez|8
Sergio García|7
Vicente Rodríguez|7
Rafa Jordà|7
Fernando Sales|7
Joni Montiel|7
Míchel Herrero|7
Tomàs|7
Aurelio|7
Juanma|7
Giuseppe Rossi|6
Pedro Vega|6
Pedro Ríos|6
Xisco Muñoz|6
Alberto Saavedra|6
Álvaro|6
Chema Rodríguez|6
Diego Camacho|6
Sergio Postigo|6
Kalu Uche|5
Álex Forés|5
Ángel Rodríguez|5
Andreas Ivanschitz|5
Víctor Camarasa|5
Pape Diop|5
Alejandro Cantero|5
Xavi Torres|5
Ivi López|5
Olivier Kapo|5
Carmelo González|5
Rober Ibáñez|5
Jorge Pina|5
Josemi|5
Chota|5
Félix|5
Rivera Masón|5
Tena|5
Vall|5"""
HISTORY = "https://www.mundolevanteud.com/2024/12/los-maximos-goleadores-historia-levante-ud.html"
STATS = "https://www.worldfootball.net/teams/levante-ud/10/"
OFFICIAL = {
    "Vicente Latorre": "https://museo.levanteud.com/2023/05/31/donacion-de-vicente-latorre/",
    "José Luis Morales": "https://www.levanteud.com/noticias/el-levante-ud-y-jose-morales-separan-sus-caminos",
}
EXISTING_ALIASES = {"Giorgi Kochorashvili": "G. Kochorashvili", "Karl Etta Eyong": "Etta Eyong"}
SEARCH_ALIASES = {
    "Dela": ["Adrián de la Fuente", "De la Fuente"],
    "Pascual «Pato» Botella": ["Pato Botella", "Pascual Botella", "Pato"],
    "Giorgi Kochorashvili": ["G. Kochorashvili", "Kochorashvili"],
    "Karl Etta Eyong": ["Etta Eyong"],
    "Coke Andújar": ["Coke"],
    "José Javier Barkero": ["Barkero"],
    "Jason Remeseiro": ["Jason"],
    "Jofre Mateu": ["Jofre"],
    "Vicente Iborra": ["Iborra"],
    "Iñaki Descarga": ["Descarga"],
    "Roberto Peragón": ["Peragón"],
    "Álex Geijo": ["Geijo"],
    "Míchel Herrero": ["Míchel"],
    "Chema Rodríguez": ["Chema"],
    "Ángel Rodríguez": ["Ángel"],
    "Carmelo González": ["Carmelo"],
}
def key(name):
    return "".join(c for c in unicodedata.normalize("NFKD", name).casefold() if c.isalnum())

def patch(root):
    path = root / "app/src/main/assets/index.html"
    html = path.read_text(encoding="utf-8")
    marker = "const CLUBS_DB="
    start = html.index(marker) + len(marker)
    clubs, consumed = json.JSONDecoder().raw_decode(html[start:])
    end = start + consumed
    assert html[end:].startswith(";"), "Unexpected catalog boundary"
    old_count = sum(len(c["players"]) for c in clubs)
    assert old_count == 5488, f"Unexpected base catalog: {old_count}"
    club = next(c for c in clubs if c["id"] == "ampl_levante_ud")
    players = club["players"]
    existing = {key(p["name"]): p for p in players}
    assert len(existing) == len(players)
    rows = [line.split("|") for line in ROWS.splitlines()]
    assert len(rows) == 112 and len({key(n) for n, _ in rows}) == 112
    added = updated = 0
    for rank, (name, value) in enumerate(rows, 1):
        minimum = value.endswith("*")
        goals = int(value.rstrip("*"))
        p = existing.get(key(EXISTING_ALIASES.get(name, name)))
        if p is None:
            p = {"id": f"levante-hist-{rank:03d}", "name": name, "pos": "—",
                 "era": "Histórico · fechas pendientes", "careerGoals": None,
                 "careerGoalVerification": {"status": "not_assessed"}}
            players.append(p)
            added += 1
        else:
            updated += 1
        aliases = SEARCH_ALIASES.get(name, [])
        p["searchAliases"] = list(dict.fromkeys(p.get("searchAliases", []) + aliases))
        previous = p.get("clubGoalVerification", {})
        if previous.get("status") == "source_checked" and name not in OFFICIAL:
            continue
        if p.get("clubGoals") is not None:
            p["previousClubGoalRecord"] = {"goals": p["clubGoals"], "verification": previous}
        verified = name in OFFICIAL
        note = ("Mínimo de Liga de la recopilación; otras competiciones pendientes."
                if minimum else "Cifra de la recopilación del 07/12/2026, pendiente de cotejo individual.")
        if verified:
            note = "Total publicado por el club o su museo oficial."
        if name == "Vicente Latorre":
            note += " El registro alternativo de Mundo Levante UD indica 112."
        source = OFFICIAL.get(name, HISTORY if rank <= 12 else
                              "https://www--worldfootball--net.c.hs-data.com/teams/te1207/levante-ud/records-all-time-goals/")
        if minimum:
            source = "https://www.cuadernosdefutbol.com/2022/02/los-equipos-de-la-liga-levante-union-deportiva/"
        p["clubGoals"] = goals
        p["clubGoalVerification"] = {
            "status": "source_checked" if verified else "manual",
            "scope": "league_minimum" if minimum else "official_first_team_all_competitions",
            "checkedAt": "2026-12-07",
            "sourceTitle": "Levante UD / Museo oficial" if verified else "Recopilación editorial Levante UD (provisional)",
            "sourceUrl": source, "note": note,
        }
        p["catalogStatus"] = ("Goles oficiales publicados por el club" if verified else
                              "Mínimo de Liga · pendiente" if minimum else "Goles de club · recopilación provisional")
    total = sum(len(c["players"]) for c in clubs)
    assert (added, updated, total) == (90, 22, 5578), (added, updated, total)
    assert len({p["id"] for p in players}) == len(players)
    new = html[:start] + json.dumps(clubs, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + html[end:]
    new, n = re.subn(r"const CATALOG_LENGTH=5488;", f"const CATALOG_LENGTH={total};", new)
    assert n == 1
    path.write_text(new, encoding="utf-8")
    print(f"OK Levante: {added} altas, {updated} existentes, {total} fichas en el catálogo")
if __name__ == "__main__":
    patch(Path(sys.argv[1]))
