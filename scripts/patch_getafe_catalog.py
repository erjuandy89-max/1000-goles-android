#!/usr/bin/env python3
"""Register the 200 Getafe records; retain existing totals and separate partial history."""
from pathlib import Path
import json
import re
import sys
import unicodedata

ROWS = """Antonio Rivera Mínguez|81
Jorge Molina|52
Ángel Rodríguez|46
Jaime Mata|46
Borja Mayoral|46
Enes Ünal|40
Manu del Moral|39
Sebastián Martínez «Sebas I»|36
Roberto Soldado|33
Dani Güiza|30
Miku Fedor|28
Javier Casquero|28
Pedro León|25
Mauro Arambarri|22
Miguel Ángel Carrilero «Míchel»|22
Juan Albín|21
Sergio Pachón|20
Álvaro Vázquez|19
Gică Craioveanu|19
Diego Castro|19
Vivar Dorado|19
Adrián Colunga|18
Jaime Gavilán|18
Parrado|17
Riki|15
Ángel Lafita|15
Pablo Sarabia|15
Veljko Paunović|14
Mariano Pernía|14
Ikechukwu Uche|13-14
Esteban Granero|13
Pedro Ríos|13
Maikel Naujoks|12
Alberto Ruiz|12
Dani Parejo|11
Mason Greenwood|10
Kaiku|10
Alexis Ruano|10
Martín Satriano|9
Rubén de la Red|9
Stefan Šćepović|9
Nemanja Maksimović|9
Pablo Hernández|8
Juanmi Latasa|8
Abdelaziz Barrada|8
Nano Rivas|8
Francisco Portillo|8
Ciprian Marica|7
Munir El Haddadi|7
Luis López|7
Rubén Pulido|7
Cosmin Contra|7
Mario Cotelo|7
Ilshat Faizulin|6
Braulio Nóbrega|6
Dani Pacheco|6
Nacho Pérez|6
Juan Cala|6
Carles Aleñá|6
Chuli|5
Juan Carlos Gómez Díaz|5
Juanmi Jiménez|5
Alejandro Faurlín|5
Ramón Terrats|5
Gari Uranga|5
Christantus Uche|5
Sergio Escudero|5
Leandro Cabrera|5
Sebastián Trigo|4
Borja Francisco García Martín|4
Markel Bergara|4
Paco Alcácer|4
Miguel Ángel|4
Lisandro López|4
Sandro Ramírez|4
Emiliano Velázquez|4
Óscar Rodríguez|4
Abdoul Yoda|4
Mario Martín|4
Pablo Redondo|4
Amath Ndiaye|4
Gastón Álvarez|4
Gabriel Vidal Nova|4
Marc Cucurella|4
Rafa López|4
Mehdi Lacen|4
Daniel «Cata» Díaz|4
Damián Suárez|4
Adrián Sardinero|3
Álvaro Rodríguez|3
Kenedy|3
Dimitri Foulquier|3
Carles Pérez|3
Adri Liso|3
Javier Arizmendi|3
Emiliano Buendía|3
Mariano Juan|3
Álvaro Jiménez|3
David Timor|3
Domingos Duarte|3
Diego Rivas|3
Juan Rodríguez|3
Antonio Martín Rubio|49
Alberto Corona|48
Jesús Rebollo|42
Luis Sánchez Duque|32
Nacho Sierra|20+
Julián Romero|18+
Pepe Mel|17+
Goran Stojiljković|15
Andrés Curiel|13+
Iñaqui Cenzano|11+
Juan Valera|3
Allan Nyom|3
Mané|3
David Belenguer|3
Robert Fernández (1972)|2
Nano (1982)|2
Javi Muñoz|2
Carlos Guerrero|2
Gonzalo (1970)|2
Māris Verpakovskis|2
Darío Poveda|2
Álvaro Medrán|2
Daniel Komé|2
Cucho Hernández|2
Moi Gómez|2
David Cubillo|2
Yordi|2
Hugo (1980)|2
Paul Anton|2
Gabi Fernández|2
Carlos Vigaray|2
Víctor Rodríguez|2
Fredy Hinestroza|2
Stefan Mitrović|2
Derek Boateng|2
Manuel Tena|2
Omar Alderete|2
Mathías Olivera|2
Fabio Celestini|2
Juan Iglesias|2
José Antonio Serrano|1
Chencho|1
Totó|1
Edu Martínez|1
Ángel Carretero|1
Jorge Montes|1
Copito|1
Javi Jiménez|1
José Luis Peña|1
Rober Ibáñez|1
Peter Etebo|1
Samu Sáiz|1
Míchel Herrero|1
Federico Fernández|1
John Patrick|1
Antonio Estévez|1
Carlos Mozos|1
Jean Dika Dika|1
Joffre Guerrón|1
Jordi Martín|1
Dragan Glogovac|1
Javi Rey|1
Raúl Albiol|1
Takefusa Kubo|1
Facundo Castillón|1
Javi Pineda|1
Alberto Villa|1
Peter Federico|1
David Fuster|1
Baba Diawara|1
Coba da Costa|1
Jason Remeseiro|1
Nicolás Gorosito|1
Manuel Cabezas|1
Sergio Mora|5
Javier Camuñas|8
Borja Fernández|1
Pedro Largo|1
Lucas Licht|1
Miguel Marcos «Míchel»|1
Daniel Marín|1
Iván Amaya|1
Alfredo Santaelena|1
Fayçal Fajr|1
Kepa Blanco|2
Luis Milla|2
Miguel Torres|1
Iván Marcano|1
Víctor Sánchez|1
Alberto Aguilar|1
Vitorino Antunes|1
Hugo Duro|1
Alberto Lopo|1
Álvaro Arroyo|1
Djené Dakonam|1
Sammir|1
Kiko Femenía|1
Bertuğ Yıldırım|3"""
EXISTING = {"Miguel Ángel Carrilero «Míchel»":"Míchel","Christantus Uche":"C. Uche","Juanmi Jiménez":"Juanmi","Takefusa Kubo":"Take Kubo","Mathías Olivera":"M. Olivera","Cucho Hernández":"Cucho"}
ALIASES = {
    "Antonio Rivera Mínguez": ["Antonio José Rivera Mínguez", "Antonio Rivera"],
    "Sebastián Martínez «Sebas I»": ["Sebas I"],
    "Miguel Ángel Carrilero «Míchel»": ["Miguel Ángel Carrilero"],
    "Miku Fedor": ["Miku", "Nicolás Fedor"],
    "Gică Craioveanu": ["Gheorghe Craioveanu"],
    "Daniel «Cata» Díaz": ["Cata Díaz", "Daniel Díaz"],
    "Juanmi Latasa": ["Juan Miguel Latasa", "Latasa"],
    "Juan Carlos Gómez Díaz": ["Juan Carlos"],
    "Gabriel Vidal Nova": ["Gabriel Vidal", "Vidal"],
    "Miguel Marcos «Míchel»": ["Miguel Marcos Madera"],
}
UNCERTAIN = {"Sebastián Martínez «Sebas I»", "Miguel Ángel Carrilero «Míchel»", "Parrado", "Kaiku", "Luis López", "Alberto Ruiz", "Maikel Naujoks", "Juan Carlos Gómez Díaz", "Sebastián Trigo", "Borja Francisco García Martín", "Miguel Ángel", "Gabriel Vidal Nova"}
HISTORY = "https://getafeweb.mforos.com/302419/13243060-caer-a-los-infiernos-y-no-morir-en-el-intento-principios-de-los-anos-80/?pag=2"
STATS = "Recopilación editorial Getafe CF, 07/12/2026; pendiente de cotejo individual"
RIVERA = "https://es.wikipedia.org/wiki/Antonio_Jos%C3%A9_Rivera_Minguez"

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
    assert before == 6491, before
    club = next(c for c in clubs if c["id"] == "hist_getafe_cf")
    players = club["players"]
    assert len(players) == 72
    existing = {key(p["name"]):p for p in players}
    for p in players:
        for alias in p.get("searchAliases", []):
            existing.setdefault(key(alias), p)
    rows = [line.split("|") for line in ROWS.splitlines()]
    assert len(rows) == 200 and len({key(n) for n,_ in rows}) == 200
    added = matched = pending = enriched = 0
    for rank, (name, value) in enumerate(rows, 1):
        p = existing.get(key(EXISTING.get(name, name)))
        historic = 103 <= rank <= 112
        minimum = rank >= 113 or value.endswith("+") or historic
        raw = value.rstrip("+")
        goals = int(raw) if raw.isdigit() else raw
        uncertain = minimum or name in UNCERTAIN or not raw.isdigit()
        note = ("Registro histórico parcial; confirmar etapa en el Getafe CF desde 1983, sin mezclar el antiguo Getafe Deportivo." if historic else
                "Cifra parcial; no equivale al total oficial." if minimum else
                "Identidad, competición o cifra pendiente de cotejo." if uncertain else
                "Total provisional de la recopilación anterior, pendiente de cotejo individual.")
        candidate = {"reportedGoals":goals, "scope":"partial_competitions" if minimum else "editorial_provisional",
                     "status":"pending", "sourceTitle":STATS}
        verification = {"status":"pending" if uncertain else "manual",
                        "scope":"partial_competitions" if minimum else "editorial_provisional",
                        "checkedAt":"2026-12-07","note":note,"sourceTitle":STATS}
        if name == "Antonio Rivera Mínguez":
            verification["sourceUrl"] = RIVERA
            verification["note"] = "Registro histórico publicado de 81 goles entre 1987 y 1993; fuente secundaria."
        if historic and rank in {103,104,105,106}:
            candidate["sourceUrl"] = HISTORY
        if p is not None:
            matched += 1
            p["editorialGoalCandidate"] = candidate
            if p.get("clubGoals") is None and not uncertain:
                p["clubGoals"] = goals
                p["clubGoalVerification"] = verification
                p["catalogStatus"] = "Recopilación provisional · pendiente de cotejo"
                enriched += 1
            continue
        p = {"id": f"getafe-hist-{rank:03d}", "name": name, "pos": "—",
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
    assert (added, matched, total) == (165, 35, 6656), (added, matched, total)
    assert len({p["id"] for p in players}) == len(players)
    new = html[:start] + json.dumps(clubs, ensure_ascii=False, separators=(",",":")).replace("</","<\\/") + html[end:]
    new, n = re.subn(r"const CATALOG_LENGTH=6491;", f"const CATALOG_LENGTH={total};", new)
    assert n == 1
    path.write_text(new, encoding="utf-8")
    check = json.JSONDecoder().raw_decode(new[new.index(marker)+len(marker):])[0]
    assert sum(len(c["players"]) for c in check) == total
    print(f"OK Getafe: {added} altas, {matched} existentes ({enriched} cifras provisionales completadas), {pending} altas pendientes, {total} fichas")
if __name__ == "__main__":
    patch(Path(sys.argv[1]))
