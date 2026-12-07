#!/usr/bin/env python3
"""Register the 200 Elche records; preserve existing scores and mark partial data."""
from pathlib import Path
import json
import re
import sys
import unicodedata

ROWS = """Juan Francisco Martínez «Nino»|135
Andrés Domínguez «Pierita»|130
Manuel García Peral «Nolet»|106
Juan Ángel Romero|84
Luciano Sánchez «Vavá»|64
Francisco Lahuerta|54
José Antonio Ñíguez «Boria»|53
Claudio Barragán|52
Juan Carlos Lezcano|44
César Rodríguez Álvarez|42
Juan Gómez Voglino|42
Enric Cuxart|42
Marcelo Trobbiani|40
Eloy Jiménez|39
Ángel Rodríguez|33
Fidel Chaves|31
Pere Milla|29
Moisés García León|28
Sory Kaba|28
Cayetano Ré|28
Edu Albácar|27
Jorge Molina|27
Sergio León|26
José Enrique Cardona|26
Miquel Sitjà|26
Juan Manuel Asensi|24
Lucas Boyé|23
Mariano Armentano|23
Vicente Pascual «Pauet»|23
Vicente Mir|22
Miguel Ángel López-Cedrón|22
Jonathas de Jesus|21
Juan Gualberto Casco|21
Mario Finarolli|20
Tete Morente|20
Mourad El Ghezouani|18
Andrés del Campo «Santos»|17
Jordi Xumetra|17
Ferrán Corominas «Coro»|17
José Manuel Meca García|15
Roberto Peragón|15
Rubén Suárez|15
Raúl Ivars|15
Josan Ferrández|15
Juan Antonio Anquela|15
Benjamín Martínez «Benja»|14
Antonio Fuertes|14
Félix Palomares|13
Gonzalo Verdú|13
Milivoj Bračun|13
Gastón Casas|12
Miguel Linares|12
Rubén Cano|12
Serrano|12
Dennis Șerban|11
David Fuster|11
Nicki Bille Nielsen|11
Óscar Plano|11
Saúl Fernández|11
Nicolás Fernández Mercau|11
Iván Sánchez|11
André Silva|10
Cristo|10
Ezequiel Ponce|10
Melenchón|10
Vicente Iborra Richart|10
Fernando Usero|10
Aníbal Montero|10
Agustín Álvarez|9
Yacine Qasmi|9
Germán Valera|9
Nicolás Castro|9
Miguel Gómez Burgos «Curro»|9
Benja Belmar|9
Tomasz Frankowski|8
Antonio Illán|8
Rafa Mir|8
Manuel García Campos|8
Nano|8
Antonio Oviedo|8
Ariel Zárate|8
David Generelo|8
Sergio Pelegrín|8
Dani Borreguero|8
Juan Carlos Heredia|7
Luis Felipe Saavedra|7
Richmond Boakye|7
Álvaro Rodríguez|7
Eulogio Martínez|7
Guillermo Fernández|7
Jesús Perera|7
Guido Carrillo|7
Raúl Martín|7
Jaime Cano|7
Pelayo Novo|7
Manuel Sánchez|7
Alfredo Sánchez|7
Fer Niño|6
Changui|6
Xavi Torres|6
Edu García|6
Juli|6
Hernández Aliaga|6
Ramón Alfonseda|6
Héctor Ramos|6
David Lombán|6
Rodrigo Mendoza|6
Rodri Campoy|6
Tito Vilanova|6
Javi Flores|6
Adam Boayar|5
Antón García|5
Armando|5
Miguel Palanca|5
Pedro Bigas|5
Xabier Etxeita|5
Fernando Niño Bejarano|5
Tomeu Llompart|4
Gilberto Yearwood|4
Pere Martí|4
Diego Trotta|4
Damián Suárez|3
Luis Gil Torres|3
Enzo Roco|2
José Antonio Morante «Lico»|4
Carlos Bellvís|4
Juan Cruz|1
Gerard Gumbau|1
Álvaro Giménez|2
Juan Martínez Martínez|1
Alfonso del Barrio|3
David Cuéllar|4
Javier Bellido Plaza|3
Óscar Rubio|1
José Salinas|2
Samuel Llorca|3
Sergio Mantecón|4
Raúl Guti|3
José Acciari|3
Juanmi Gelabert|1
Aleix Febas|3
Juan Redondo|3
Héctor Berenguel|2
Ángel Pérez García|5
Juan Antonio López Moreno|2
Francisco Ballester|1
David Affengruber|1
Diego González Polanco|1
Carles Gil|5
Ricardo González Rotela|1
Johan Mojica|2
Víctor Rodríguez|4
Aarón Ñíguez|1
Cristian Herrera|4
Garry Rodrigues|3
Fayçal Fajr|1
John Donald|1
Mario Pašalić|3
Javi Márquez|2
Pedro Mosquera|1
Manu del Moral|2
Dani Calvo|2
Emiliano Rigoni|1
Martim Neto|2
Álex Collado|1
Adrià Pedrosa|1
Darío Benedetto|2
Grady Diangana|1
Pol Lirola|1
Kike Pérez|2
José Ángel Carmona|1
Héctor Fort|1
Cristian Săpunaru|1
Lucas Olaza|1
Curro Montoya|1
Philippe Toledo|4
Katxorro|3
Alberto Ruiz|2
Txiki|3
Jorge Azkoitia|2
Fernando Fajardo|4
Óscar Díaz|4
Gifton Noel-Williams|4
Juan Cobo|4
José Vega|3
Carlos Luna|3
Walter Coelho|2
Iván Bolado|2
Dani Benítez|1
Raúl Fuster|2
Gastón Caprari|1
Iban Zubiaurre|1
Martí Crespí|4
Óscar Trejo|4
Thiago Carleto|2
Jandro|2
David Sánchez|2
Kike Mateo|3
Álex Moreno|2
Fabián Ruiz|1"""
EXISTING = {"Juan Francisco Martínez «Nino»":"Nino Martínez","Nicolás Fernández Mercau":"Nico Fernández Mercau","André Silva":"André Da Silva","Ezequiel Ponce":"E. Ponce","Pedro Bigas":"P. Bigas","José Salinas":"J. Salinas","Grady Diangana":"G. Diangana","José Ángel Carmona":"Carmona"}
ALIASES = {
    "Juan Francisco Martínez «Nino»": ["Nino", "Juan Francisco Martínez Modesto"],
    "Andrés Domínguez «Pierita»": ["Pierita", "Andrés Domínguez"],
    "Manuel García Peral «Nolet»": ["Nolet", "Manuel García Peral"],
    "Luciano Sánchez «Vavá»": ["Vavá", "Luciano Sánchez"],
    "José Antonio Ñíguez «Boria»": ["Boria"],
    "Vicente Pascual «Pauet»": ["Pauet"],
    "Andrés del Campo «Santos»": ["Santos"],
    "Ferrán Corominas «Coro»": ["Coro", "Ferrán Corominas"],
    "José Manuel Meca García": ["Meca", "José Manuel Meca"],
    "Benjamín Martínez «Benja»": ["Benja", "Benjamín Martínez"],
    "Miguel Gómez Burgos «Curro»": ["Curro", "Miguel Gómez Burgos"],
    "José Antonio Morante «Lico»": ["Lico"],
    "John Donald": ["John Nwankwo"],
    "Fernando Niño Bejarano": ["Fernando Niño (padre)"],
}
# The first three totals were attributed to the club documentation service.
OFFICIAL = {"Juan Francisco Martínez «Nino»", "Andrés Domínguez «Pierita»", "Manuel García Peral «Nolet»"}
UNCERTAIN = {"Claudio Barragán", "Marcelo Trobbiani", "Serrano", "Cristo", "Melenchón", "Nano", "Benja Belmar", "Vicente Iborra Richart", "Juan Gómez Voglino"}
CLUB = "https://www.elchecf.es/"
STATS = "Recopilación editorial del Elche CF, 07/12/2026; pendiente de cotejo individual"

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
    assert before == 6320, before
    club = next(c for c in clubs if c["id"] == "ampl_elche_cf")
    players = club["players"]
    assert len(players) == 58
    existing = {key(p["name"]):p for p in players}
    for p in players:
        for alias in p.get("searchAliases", []):
            existing.setdefault(key(alias), p)
    rows = [line.split("|") for line in ROWS.splitlines()]
    assert len(rows) == 200 and len({key(n) for n,_ in rows}) == 200
    added = matched = pending = enriched = 0
    for rank, (name, value) in enumerate(rows, 1):
        p = existing.get(key(EXISTING.get(name, name)))
        minimum = rank > 110
        uncertain = minimum or name in UNCERTAIN
        goals = int(value)
        official = name in OFFICIAL
        note = ("Total atribuido al servicio de documentación del club en la recopilación anterior." if official else
                "Cifra parcial por competición o temporada; no equivale al total oficial." if minimum else
                "Discrepancias o identidad pendiente de contraste." if uncertain else
                "Total provisional de la recopilación anterior, pendiente de cotejo individual.")
        candidate = {"reportedGoals":goals, "scope":"partial_competitions" if minimum else "editorial_provisional",
                     "status":"pending", "sourceTitle":STATS}
        verification = {"status":"pending" if uncertain else "manual",
                        "scope":"partial_competitions" if minimum else "editorial_provisional",
                        "checkedAt":"2026-12-07","note":note,
                        "sourceTitle": "Servicio de documentación del Elche CF (referencia de la recopilación)" if official else STATS}
        if official:
            verification["sourceUrl"] = CLUB
        if p is not None:
            matched += 1
            p["editorialGoalCandidate"] = candidate
            if p.get("clubGoals") is None and not uncertain:
                p["clubGoals"] = goals
                p["clubGoalVerification"] = verification
                p["catalogStatus"] = "Recopilación provisional · pendiente de cotejo"
                enriched += 1
            if name in ALIASES:
                p["searchAliases"] = list(dict.fromkeys(p.get("searchAliases", []) + ALIASES[name]))
            continue
        p = {"id": f"elche-hist-{rank:03d}", "name": name, "pos": "—",
             "era": "Histórico o reciente · fechas pendientes",
             "clubGoals": None if uncertain else goals, "careerGoals": None,
             "clubGoalVerification": verification,
             "careerGoalVerification": {"status":"not_assessed"},
             "editorialGoalCandidate": candidate,
             "catalogStatus": "Goles oficiales pendientes · " + note if uncertain else "Recopilación provisional · pendiente de cotejo",
             "searchAliases": ALIASES.get(name, [])}
        players.append(p)
        existing[key(name)] = p
        added += 1
        pending += int(uncertain)
    total = sum(len(c["players"]) for c in clubs)
    assert (added, matched, total) == (171, 29, 6491), (added, matched, total)
    assert len({p["id"] for p in players}) == len(players)
    new = html[:start] + json.dumps(clubs, ensure_ascii=False, separators=(",",":")).replace("</","<\\/") + html[end:]
    new, n = re.subn(r"const CATALOG_LENGTH=6320;", f"const CATALOG_LENGTH={total};", new)
    assert n == 1
    path.write_text(new, encoding="utf-8")
    check = json.JSONDecoder().raw_decode(new[new.index(marker)+len(marker):])[0]
    assert sum(len(c["players"]) for c in check) == total
    print(f"OK Elche: {added} altas, {matched} existentes ({enriched} cifras provisionales completadas), {pending} altas pendientes, {total} fichas")
if __name__ == "__main__":
    patch(Path(sys.argv[1]))
