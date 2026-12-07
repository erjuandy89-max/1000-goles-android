#!/usr/bin/env python3
"""Add the 170 Athletic Club records, preserving existing identities and verified totals."""
from pathlib import Path
import json
import re
import sys
import unicodedata

ROWS = """Telmo Zarra|335
Agustín Sauto «Bata»|209
Guillermo Gorostiza|200
Dani Ruiz-Bazán|199
José Iraragorri|184
José Luis Panizo|184
Aritz Aduriz|172
Eneko Arieta I|165
Agustín «Piru» Gaínza|149
Victorio Unamuno I|135
José Luis Artetxe|135
Ismael Urzaiz|129
Fidel Uriarte|121
Fernando Llorente|118
Manu Sarabia|118
Carlos Ruiz|118
Rafael Iriondo|116
Julen Guerrero|116
Iñaki Williams|118*
Joseba Etxeberria|104
Venancio Pérez|93
José Ángel «Cuco» Ziganda|91
Raúl García Escudero|84
Rafael Moreno «Pichichi»|83
Félix Marcaida|83
Antón Arieta II|82
Iker Muniain|76
Estanislao Argote|76
Mauricio Ugartemendia «Mauri»|72
José Argoitia|68
Ignacio Uribe|68
Txetxu Rojo|67
Koldo Aguirre|63
Francisco Yeste|59
Santiago Ezquerro|57
Markel Susaeta|56
Txema Noriega|56
Francisco Gárate|55
Ernesto Valverde|49
Oihan Sancet|50
Gorka Guruzeta|48*
Hermenegildo Elices|45
Andoni Goikoetxea|44
Aitor Larrazábal|43
Ander Garitano|42
Ignacio Agirrezabala «Chirri II»|42
José María Maguregui|41
Pedro Uralde|41
Ramón de la Fuente «Lafuente»|40
Armando Merodio|39
Óscar de Marcos|39
Andoni Iraola|38
Ismael Urtubi|37
Mikel San José|37
Nico Williams|37*
Álex Berenguer|36*
Javier Irureta|29
Julio Salinas|29
Iñaki Churruca|26
Javi Martínez|26
Tiko|26
Carlos García|25
Gaizka Toquero|24
Igor Gabilondo|24
Miguel Ángel Sola|24
Endika Guarrotxena|23
José María Lasa|23
Ricardo Mendiguren|23
Carlos Gurpegui|22
Genar Andrinúa|21
Agustín Guisasola|21
Félix Zubiaga|21
Asier Villalibre|21
Ibai Gómez|18
Iñigo Liceranzu|18
Asier del Horno|18
Javi Luke|18
José Ramón Gallego|17
José María Igartua|16
Juan María Zorriqueta|16
David López|16
Yuri Berchiche|15*
Roberto Etxebarria|15
Mikel Rico|14
Patxi Ferreira|14
Pablo Orbaiz|13
Miguel de Andrés|12
Jesús María Lacruz|12
Javi González|12
José Ángel Rojo|12
Ángel María Villar|11
Josu Urrutia|11
Patxi Salinas|11
Beñat Etxebarria|11
Ander Herrera|11
Bittor Alkiza|10
Jesús Garay|10
Mikel Vesga|10
Aymeric Laporte|10*
José María Amorrortu|10
Isidoro Urra|10
Iñaki Sáez|8
Dani Vivian|8*
Manolín|8
Iñigo Martínez|8
Xabi Etxeita|8
Xabier Eskurza|8
José Ramón Alexanko|8
Sabin Merino|8
Iñigo Larrainzar|7
Santiago Urquiaga|7
Aitor Paredes|7*
José Ramón Betzuen|7
Óscar Tabuenka|7
Canito|6
Rafael Alkorta|6
Nando González|6
Luis Prieto|6
Unai Gómez|6*
Mikel Jauregizar|6*
Koldo Etxeberria|5
Yeray Álvarez|5*
Luis de la Fuente|5
Fernando Tirapu|5
Ander Capa|5
Jon Aurtenetxe|5
Javi Eraso|5
Iñigo Lekue|4
Jesús Aranguren|4
Daniel Astrain|4
Aitor Karanka|4
Luis Fernando|4
Fernando Amorebieta|4
Serafín Areta|4
José Muguerza|3
Ander Iturraspe|3
Manuel Etura|3
Andoni Lakabeg|3
Felipe Guréndez|3
Unai Núñez|3
Juan Garizurieta|3
Óscar Vales|2
José María Núñez|2
Eduardo Estíbariz|2
Aitor Ocio|2
Iñigo Ruiz de Galarreta|2*
José María Orúe|1
Mikel Balenziaga|1
Isaac Oceja|1
Javier Escalza|1
Ander Murillo|1
Jon Andoni Goikoetxea|1
Ustaritz|1
Dani García|1
Ager Aketxe|1
José María Belauste|19
Domingo «Txomin» Acedo|15
Ramón Belauste|8
Félix Sesúmaga|5
José Laca|23+
Juan Antonio «Travieso»|14+
Sandalio Areta|9+
Manuel Suárez|24+
José Ayarza|14+
Javier Ormaza|16+
Charles Simmons|4+
Martyn Veitch|3+
Remigio Iza|2+
Juan Astorquia|2+
Alejandro Rego|1*"""
EXISTING = {"Eneko Arieta I":"Eneko Arieta","Agustín «Piru» Gaínza":"Agustín Gaínza","Victorio Unamuno I":"Victorio Unamuno","Carlos Ruiz":"Carlos Ruiz Herrero","Raúl García Escudero":"Raúl García","Rafael Moreno «Pichichi»":"Pichichi","Carlos Gurpegui":"Carlos Gurpegi","David López":"David López Moreno","Yuri Berchiche":"Yuri","Xabi Etxeita":"Xabier Etxeita","Mikel Jauregizar":"M. Jauregizar","Yeray Álvarez":"Yeray","Iñigo Ruiz de Galarreta":"I. Ruiz de Galarreta","Alejandro Rego":"Rego"}
ALIASES = {
    "Agustín Sauto «Bata»": ["Bata", "Agustín Sauto"],
    "José Ángel «Cuco» Ziganda": ["Ziganda", "Cuco Ziganda", "José Ángel Ziganda"],
    "Antón Arieta II": ["Arieta II", "Antón Arieta"],
    "Mauricio Ugartemendia «Mauri»": ["Mauri"],
    "Txetxu Rojo": ["Rojo I", "José Francisco Rojo"],
    "Francisco Yeste": ["Fran Yeste", "Yeste"],
    "Ignacio Agirrezabala «Chirri II»": ["Chirri II", "Ignacio Agirrezabala"],
    "Ramón de la Fuente «Lafuente»": ["Lafuente"],
    "Javier Irureta": ["Jabo Irureta", "Irureta"],
    "Tiko": ["Roberto Martínez Rípodas"],
    "José Ángel Rojo": ["Rojo II"],
    "José Ramón Alexanko": ["Alexanko", "Alexanco"],
    "Domingo «Txomin» Acedo": ["Txomin Acedo", "Domingo Acedo"],
    "Juan Antonio «Travieso»": ["Travieso"],
    "José María Belauste": ["Belauste"],
    "Ustaritz": ["Ustaritz Aldekoaotalora"],
}
RANKING = "https://www.athletic-club.eus/noticias/2024/05/11/inaki-williams-alcanza-los-100-goles-con-el-athletic-club/"
STATS = "https://www.athletic-club.eus/estadisticas/"
SANCET = "https://www.athletic-club.eus/jugadores/oihan-sancet-tirapu/"
AMBIGUOUS = {"Manolín", "Canito", "Luis Fernando", "Javi Luke"}

def key(name):
    return "".join(c for c in unicodedata.normalize("NFKD", name).casefold() if c.isalnum())

def verified(goals, source, note):
    return {"status":"source_checked", "scope":"official_first_team_all_competitions",
            "checkedAt":"2026-12-07", "sourceTitle":"Athletic Club · archivo oficial",
            "sourceUrl":source, "note":note}

def patch(root):
    path = root / "app/src/main/assets/index.html"
    html = path.read_text(encoding="utf-8")
    marker = "const CLUBS_DB="
    start = html.index(marker) + len(marker)
    clubs, consumed = json.JSONDecoder().raw_decode(html[start:])
    end = start + consumed
    assert html[end:].startswith(";")
    before = sum(len(c["players"]) for c in clubs)
    assert before == 6050, before
    club = next(c for c in clubs if c["id"] == "athletic_club")
    players = club["players"]
    old_len = len(players)
    assert old_len == 88
    existing = {key(p["name"]):p for p in players}
    for p in players:
        for alias in p.get("searchAliases", []):
            existing.setdefault(key(alias), p)
    rows = [line.split("|") for line in ROWS.splitlines()]
    assert len(rows) == 170 and len({key(n) for n,_ in rows}) == 170
    added = skipped = partial = updated = 0
    for rank, (name, value) in enumerate(rows, 1):
        p = existing.get(key(EXISTING.get(name, name)))
        minimum = value.endswith("+")
        active = value.endswith("*")
        goals = int(value.rstrip("+*"))
        if p is not None:
            skipped += 1
            if name == "Oihan Sancet":
                new_total = 50
                source = SANCET
                note = "Suma de goles de las temporadas oficiales del primer equipo 2019/20–2026/27: 1+2+6+10+6+17+6+2; excluye Bilbao Athletic."
            elif name in {"Eneko Arieta I", "José Luis Panizo"} and p.get("clubGoalVerification",{}).get("status") != "source_checked":
                new_total = goals
                source = RANKING
                note = "Clasificación oficial publicada el 11/05/2024."
            else:
                continue
            if p.get("clubGoals") != new_total:
                p["previousClubGoalRecord"] = {"goals":p.get("clubGoals"), "verification":p.get("clubGoalVerification")}
                p["clubGoals"] = new_total
                p["clubGoalVerification"] = verified(new_total, source, note)
                p["catalogStatus"] = "Goles oficiales documentados"
                updated += 1
            continue
        uncertain = minimum or active or name in AMBIGUOUS
        is_verified = rank <= 20 and not uncertain
        note = ("Cifra parcial; no equivale al total oficial." if minimum or active else
                "Identidad histórica por contrastar." if uncertain else
                "Clasificación oficial publicada el 11/05/2024." if is_verified else
                "Total de la recopilación anterior; pendiente de cotejo individual.")
        source = RANKING if is_verified else STATS
        p = {
            "id": f"athletic-hist-{rank:03d}", "name": name, "pos": "—",
            "era": "Histórico o reciente · fechas pendientes",
            "clubGoals": None if uncertain else goals, "careerGoals": None,
            "clubGoalVerification": verified(goals, source, note) if is_verified else {
                "status": "pending" if uncertain else "manual",
                "scope": "partial_competitions" if minimum or active else "editorial_provisional",
                "checkedAt": "2026-12-07", "note": note,
                "sourceTitle": "Recopilación editorial Athletic (provisional)", "sourceUrl": source,
            },
            "careerGoalVerification": {"status": "not_assessed"},
            "editorialGoalCandidate": {"reportedGoals": goals, "scope": "partial_competitions" if minimum or active else "editorial_provisional", "status": "source_checked" if is_verified else "pending"},
            "catalogStatus": "Goles oficiales documentados" if is_verified else "Goles oficiales pendientes · " + ("cifra parcial" if minimum or active else "identidad por confirmar") if uncertain else "Recopilación provisional · pendiente de cotejo",
            "searchAliases": ALIASES.get(name, []),
        }
        players.append(p)
        existing[key(name)] = p
        added += 1
        partial += int(uncertain)
    total = sum(len(c["players"]) for c in clubs)
    assert (added, skipped, total, updated) == (113, 57, 6163, 3), (added, skipped, total, updated)
    assert len({p["id"] for p in players}) == len(players)
    new = html[:start] + json.dumps(clubs, ensure_ascii=False, separators=(",",":")).replace("</","<\\/") + html[end:]
    new, n = re.subn(r"const CATALOG_LENGTH=6050;", f"const CATALOG_LENGTH={total};", new)
    assert n == 1
    path.write_text(new, encoding="utf-8")
    check = json.JSONDecoder().raw_decode(new[new.index(marker)+len(marker):])[0]
    assert sum(len(c["players"]) for c in check) == total
    print(f"OK Athletic: {added} altas, {skipped} existentes ({updated} actualizados), {partial} nuevas pendientes, {total} fichas")
if __name__ == "__main__":
    patch(Path(sys.argv[1]))
