#!/usr/bin/env python3
"""Add Real Sociedad editorial records; retain existing verified figures and IDs."""
from pathlib import Path
import json
import re
import sys
import unicodedata

ROWS = """Jesús María Satrústegui|162
Mikel Oyarzabal|136*
Ignacio Alcorta «Cholín»|127-135
Roberto López Ufarte|129
Sebastián Ontoria|114
Francisco Bienzobas|107
Darko Kovačević|107
Pedro «Pello» Uralde|100
José Mari Bakero|91
José Mari Pérez|84
Meho Kodro|81
Epifanio Fernández «Epi»|81
Jesús María Zamora|79-80
Dionisio Urreisti|78
Imanol Agirretxe|75
Xabi Prieto|74
Carlos Vela|73
José Antonio Arzak|70
Ángel Paz|69
Willian José|62
Óscar de Paula|60
Nihat Kahveci|58
Antoine Griezmann|53
Javier de Pedro|52
Marco Antonio Boronat|49
Santiago Idígoras|46
Silvestre Igoa|70
Fernando Terán|68
Pedrín|66
José Caeiro|56+
Alexander Isak|44
Pedro María Laguardia|42
Loren Juarros|41
Adolfo Sarasqueta|40
José María Araquistáin|39
John Aldridge|37
Valeri Karpin|37
Iñigo Idiakez|36
Ignacio Bidegain|36
Txiki Begiristain|35
Periko Alonso|35
José María Castivia|35
Gaztelu|33
Brais Méndez|33
Mikel Aranburu|32
Rafael Mendiluce|32
Juanmi Jiménez|31
Ander Barrenetxea|31*
Luis Pérez Pascual|28
Iñigo Díaz de Cerio|27
Gică Craioveanu|27
Mikel Merino|27
Takefusa Kubo|26*
Juan Cacho|26
José Antonio Urtiaga|26
Eustaquio Zubillaga|25
Alexander Sørloth|24
Orri Óskarsson|23*
Adnan Januzaj|23
José Diego Álvarez|23
Urtizberea|22
Barinaga|22
David Zurutuza|22
Carmelo Amas|22
Ignacio Kortabarria|22
Enrique Silvestre|21
Oceano da Cruz|20
Edgaras Jankauskas|19
Jon Andoni Larrañaga|19
Agustín Gajate|19
Alberto Górriz|18
Portu|18
Insausti|17
Ricardo Muruzábal|17
Iñigo Martínez|17
Bittor Alkiza|17
Rafael Alsúa|37+
Loinaz|16
Rivera Masón|16
Igor Gabilondo|16
Juan María Mujika|16
Martín Marculeta|16
Arregui|15
Gallastegui|15
Luka Sučić|15*
Dmitri Khokhlov|15
José Antonio Corcuera|15
Chivero|14
Fermín Gordejuela|14
Luciano Murillo|14
Ucelay|13
Kiriki|13
Tere|13
Carlos Xavier|13
Gonzalo «Chori» Castro|13
Javi Gracia|13
Sergio Canales|12-13
Carlos Basabe|12
Dalian Atkinson|12
Carlos Bueno|12
Gonçalo Guedes|12*
Aritz Elustondo|12
Miguel Ángel Fuentes|12
Sebastián Abreu|11
Jon Andoni Goikoetxea|11
Jon Ansotegi|11
Asier Illarramendi|11
Jokin Uria|11
Salva Iriarte|11
Martín Zubimendi|10
José Antonio Pikabea|10
Mikel Labaka|10
Xabi Alonso|10
Gari Uranga|9
José María Galardi|9
Ignacio Echarri|7
Alberto de la Bella|8
Gorka Elustondo|8
José Luis Lema|8
Imanol Alguacil|7
Igor Jauregi|7
Rubén Pardo|7
Andoni Imaz|7
Patri Eguidazu|7
Jonathas de Jesus|7
Raúl Tamudo|7
Martin Ødegaard|7
Diego Ifrán|7
José Javier Barkero|7
Lutxo Iturrino|7
David Silva|7
Genaro Celayeta|6
Mikel González|6
Andoni Elizondo|6
Robin Le Normand|6
Juan Ignacio Lasa|6
Alberto Albístegi|6
Miguel Ayestarán|6
Belauste|6
Víctor Casadesús|6
Custodio Bienzobas|6
Ángel Segurola|6
Ramón Aznar|6
Andrija Delibašić|6
Robert Navarro|6
Ángel Ortega|6
Elías Querejeta|6
Sheraldo Becker|6
Luiz Alberto|6
Igor Zubeldia|5
Agustín Aranzábal|5
José María Lumbreras|5
José Javier Zubillaga|5
Amadeo Labarta|3
Aitor López Rekarte|4
Markel Bergara|4
Peporro|4
Beñat Turrientes|4*
Mikel Alonso|4
Carlos Martínez|3
Dani Estrada|3
Diego Rivas|3
Luis López Rekarte|3
Gerardo García|3
Mikel Lasa|3
Salvador Artigas|3
Yuri Berchiche|3
Iñaki Alaba|3
Francisco Gorriti|4+
Alberto Ormaetxea|2
Julio Olaizola|2
Aihen Muñoz|2*
Tomás Orbegozo|2
Jon Aramburu|2*
Ander Guevara|2
Kiko Zúñiga|2
Jon Martín|2*
Xabier Guruzeta|2
Claudio Bravo|1
José María Marculeta|1
Fernando Murillo|1
José María Izaga|1
José Antonio Irulegui|1
José Luis Maiztegui|1
Joseba Zaldua|1
Javier Garrido|1
Esteban Granero|1
Eceiza|12
Chechu|12
Tolete|12
Emiliano Garmendia|11
Juan Manuel Villa|10
Marcial Arbiza|10
Rafael Iriondo|10
Jesús María Arambarri|10
Iñaki Alkiza|10
Luis Echeveste|10
Chipia|22+
Vicente Unamuno|13+
Miguel Unzueta|4+"""
EXISTING = {"José Mari Bakero":"José María Bakero","Juanmi Jiménez":"Juanmi","Ander Barrenetxea":"A. Barrenetxea","Beñat Turrientes":"B. Turrientes","Yuri Berchiche":"Yuri"}
ALIASES = {
    "Ignacio Alcorta «Cholín»": ["Cholín", "Ignacio Alcorta"],
    "Pedro «Pello» Uralde": ["Pello Uralde", "Pedro Uralde"],
    "Epifanio Fernández «Epi»": ["Epi"],
    "Gonzalo «Chori» Castro": ["Chori Castro", "Gonzalo Castro"],
    "Loren Juarros": ["Loren"],
    "Txiki Begiristain": ["Aitor Begiristain"],
    "Periko Alonso": ["Miguel Ángel Alonso"],
    "Javier de Pedro": ["Javi de Pedro", "De Pedro"],
    "José Javier Barkero": ["Barkero"],
    "Jonathas de Jesus": ["Jonathas"],
    "Oceano da Cruz": ["Oceano"],
    "Gică Craioveanu": ["Gheorghe Craioveanu"],
}
# Single-name historical records and suspicious identities must not get a score until resolved.
AMBIGUOUS = {"Pedrín", "Urtizberea", "Barinaga", "Insausti", "Loinaz", "Arregui", "Gallastegui", "Chivero", "Ucelay", "Kiriki", "Tere", "Belauste", "Peporro", "Eceiza", "Chechu", "Tolete", "Chipia", "José María Araquistáin", "Rafael Iriondo", "José María Marculeta", "Vicente Unamuno"}
STATS = "https://txuriurdinak.com/app-historia-real-sociedad/"
CLUB = "https://www.realsociedad.eus/es/club/historia"

def key(name):
    return "".join(c for c in unicodedata.normalize("NFKD", name).casefold() if c.isalnum())

def patch(root):
    path = root / "app/src/main/assets/index.html"
    html = path.read_text(encoding="utf-8")
    marker = "const CLUBS_DB="
    start = html.index(marker) + len(marker)
    clubs, consumed = json.JSONDecoder().raw_decode(html[start:])
    end = start + consumed
    assert html[end:].startswith(";")
    before = sum(len(c["players"]) for c in clubs)
    assert before == 6163, before
    club = next(c for c in clubs if c["id"] == "real_sociedad")
    players = club["players"]
    old_len = len(players)
    assert old_len == 83
    existing = {key(p["name"]):p for p in players}
    for p in players:
        for alias in p.get("searchAliases", []):
            existing.setdefault(key(alias), p)
    rows = [line.split("|") for line in ROWS.splitlines()]
    assert len(rows) == 200 and len({key(n) for n,_ in rows}) == 200
    added = matched = pending = enriched = 0
    for rank, (name, value) in enumerate(rows, 1):
        p = existing.get(key(EXISTING.get(name, name)))
        minimum = value.endswith("+")
        active = value.endswith("*")
        raw = value.rstrip("+*")
        goals = int(raw) if raw.isdigit() else raw
        uncertain = minimum or active or name in AMBIGUOUS or not raw.isdigit()
        candidate = {"reportedGoals":goals, "scope":"partial_competitions" if minimum else "editorial_provisional",
                     "status":"pending", "sourceTitle":"Recopilación editorial del 07/12/2026", "sourceUrl":STATS}
        if p is not None:
            matched += 1
            if p.get("clubGoals") is None and not uncertain:
                p["clubGoals"] = goals
                p["clubGoalVerification"] = {"status":"manual","scope":"editorial_provisional","checkedAt":"2026-12-07",
                     "sourceTitle":"Recopilación editorial, pendiente de cotejo individual","sourceUrl":STATS}
                p["catalogStatus"] = "Recopilación provisional · pendiente de cotejo"
                enriched += 1
            p["editorialGoalCandidate"] = candidate
            continue
        note = ("Cifra parcial; no equivale al total oficial." if minimum else
                "Cifra de jugador activo pendiente de actualización." if active else
                "Identidad histórica por contrastar." if name in AMBIGUOUS else
                "Fuentes discrepan sobre el total." if not raw.isdigit() else
                "Total de la recopilación anterior; pendiente de cotejo individual.")
        p = {
            "id": f"realsociedad-hist-{rank:03d}", "name": name, "pos": "—",
            "era": "Histórico o reciente · fechas pendientes",
            "clubGoals": None if uncertain else goals, "careerGoals": None,
            "clubGoalVerification": {
                "status": "pending" if uncertain else "manual",
                "scope": "partial_competitions" if minimum else "editorial_provisional",
                "checkedAt": "2026-12-07", "note": note,
                "sourceTitle": "Recopilación editorial Real Sociedad (provisional)", "sourceUrl": STATS,
            },
            "careerGoalVerification": {"status": "not_assessed"},
            "editorialGoalCandidate": candidate,
            "catalogStatus": "Goles oficiales pendientes · " + note if uncertain else "Recopilación provisional · pendiente de cotejo",
            "searchAliases": ALIASES.get(name, []),
        }
        players.append(p)
        existing[key(name)] = p
        added += 1
        pending += int(uncertain)
    total = sum(len(c["players"]) for c in clubs)
    assert (added, matched, total) == (157, 43, 6320), (added, matched, total)
    assert len({p["id"] for p in players}) == len(players)
    new = html[:start] + json.dumps(clubs, ensure_ascii=False, separators=(",",":")).replace("</","<\\/") + html[end:]
    new, n = re.subn(r"const CATALOG_LENGTH=6163;", f"const CATALOG_LENGTH={total};", new)
    assert n == 1
    path.write_text(new, encoding="utf-8")
    check = json.JSONDecoder().raw_decode(new[new.index(marker)+len(marker):])[0]
    assert sum(len(c["players"]) for c in check) == total
    print(f"OK Real Sociedad: {added} altas, {matched} existentes ({enriched} cifras provisionales completadas), {pending} nuevas pendientes, {total} fichas")
if __name__ == "__main__":
    patch(Path(sys.argv[1]))
