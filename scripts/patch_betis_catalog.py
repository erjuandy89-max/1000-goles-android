#!/usr/bin/env python3
"""Add missing Real Betis club records; never change existing player entries."""
from pathlib import Path
import json
import re
import sys
import unicodedata

ROWS = """Rubén Castro|148
Francisco González «Paquirri»|115
Rogelio Sosa|92
Manuel Domínguez|99
Hipólito «Poli» Rincón|93
Alfonso Pérez|80
Ángel Martín «Saro»|80
Jorge Molina|77
Fernando Ansola|69
Joaquín Sánchez|66
Joaquín Sierra «Quino»|66
José Cabrera|63
Enrique Garrido|62
Pepe Mel|59
Julio Cardeñosa|58
Eduardo Anzarda|58
Victorio Unamuno|56
Borja Iglesias|52
Adolfo Martín|52
Ramón Blanco «Roldán»|51
Pepe González|49
Luis del Sol|48
Gabriel Humberto Calderón|48
Eduardo Sobrado|48
Javier López|46
Finidi George|44
Rafael Gordillo|44
Antonio Peña|44
Hugo Cabezas|44
Antonio Carrasco|44
Ángel Cuéllar|41
Luis Aragonés|41
Andrés Aranda|41
Erasmo Fernández|41
Edu Schmidt|40
Antonio Pallarés|40
Ricardo Oliveira|39
Sergio Canales|39
Enrique Morán|39
José Pineda|39
Carlos Diarte|38
Jordi Vila|38
Daniel Aquino|38
José Caballero|37
Achille Emaná|36
Simón Lecue|35
Joaquín Parra|34
Manuel Pérez «Macario»|34
Fernando Fernández|34
Manuel Nogueras «Manolín»|34
Ángel Lavín «Gelo»|34
Jesús María Landa|33
Gabino Rodríguez|31
Juanmi Jiménez|31
Willian José|31
Alexis Trujillo|30
Paco León|30
Antonio Benítez|30
Paco Machín|30
Rafael del Pozo|30
Pedro González «Timimi»|30
Antonio Álvarez|30
Loren Morón|29
Nabil Fekir|29
José Patricio|29
José Vergara|27
Marcos Assunção|27
Pier Luigi Cherubino|27
Antonio Biosca|26
Dani Martín (delantero)|26
Esteban Areta|25
José Peñafuerte|25
León Lasa|24
Cristian Tello|24
Oli|23
Sebastián Alabanda|23
José Antonio Eulate|22
Toni Sanabria|22
Sergio García|22
Carmelo Navarro|21
Gabi Amato|21
Gastón Casas|21
Robert Jarni|21
Juan Antonio García Soriano|21
Juan Sabas|21
Heliodoro Castaño|21
Máximo Benito|20
Yanko Daucik|20
Sebastián Cruzado «Chano»|20
Mariano Pavone|20
Attila Ladinszky|20
Juanito Gutiérrez|20
Juan José Cañas|20
Jesús Capitán «Capi»|20
José García «Botella»|20
Giovani Lo Celso|24
Ez Abde|24
Robert de Pinho|22
Isco Alarcón|18
Cucho Hernández|18
Antony|18
Alfredo Rojas|18
Jonathan Pereira|16
Ayoze Pérez|15
Rafael Sóbis|15
Aitor Ruibal|14
Beñat Etxebarria|14
Wojciech Kowalczyk|14
Pablo Fornals|14
Arzu|13
Sergio León|13
Benjamín Zarandona|13
Denílson|13
János Kuszmann|13
Salva Sevilla|12
Marc Bartra|12
Roberto Ríos|11
Luis Miguel Gail|11
Mark González|10
Cédric Bakambu|9
Vali Gasimov|9
José Ramón Romo|9
Dorlan Pabón|8
William Carvalho|8
Guido Rodríguez|8
David Rivas|8
Iulian Filipescu|8
Faruk Hadžibegić|8
Vlada Stošić|8
Aïssa Mandi|7
Roque Santa Cruz|7
Juan Miranda|7
Tomás Olías|7
João Tomás|7
Dani Ceballos|7
Germán Pezzella|6
Risto Vidaković|6
José Antonio Ruiz Palacios|6
Zouhair Feddal|5
Álex Moreno|5
Junior Firpo|5
Antolín Ortega|5
Andrés Guardado|5
Melli|5
Ito|5
Juanma Gómez|5
Trifon Ivanov|5
Emerson Royal|4
Diego Rodríguez Fernández|4
Fernando Varela|4
Antonio Casado Ruiz|4
Rodri Sánchez|4
José Díaz Calleja|4
Juan Antonio Ureña|4
Juan Merino|3
Francisco Bizcocho|3
Al-Lal Mohamed Amar|3
Iriney|3
Carlos Peruena|3
Bruno González|3
Antonio Reyes González|3
Alfred N'Diaye|3
Álvaro Cejudo|3
Patricio Yáñez|3
Roberto López Ufarte|3
Iván Pérez|3
Toni Prats|2
Julio García Fernández|2
Fernando Vega|2
Alberto Rivera|2
Héctor Bellerín|2
Damià Abella|2
Nenad Bjelica|2
Miroslav Karhan|2
Luiz Henrique|2
Cedrick Mabwati|2
Víctor Ruiz|2
Ryad Boudebouz|2
Sidnei|2
Jonas Martin|2
Luciano Monzón|2
Rafa Navarro|2
Cristiano Piccini|2
Petros|2
Luis Fernández Gutiérrez|1
Eusebio Ríos|1
Nacho Pérez Santamaría|1
David Belenguer|1
Nélson Marcos|1
Rafael Jacques|1
Michal Bílek|1
Celso Ayala|1
José Perdomo|1
Albert Nađ|1
Chimy Ávila|1
Léo Baptistão|1
Marc Roca|1
Assane Diao|1
Rodrigo Riquelme|1
Natan|1"""
EXISTING = {"Hipólito «Poli» Rincón": "Poli Rincón", "Jesús Capitán «Capi»": "Capi", "Denílson": "Denílson de Oliveira", "Cucho Hernández": "Cucho"}
ALIASES = {
    "Francisco González «Paquirri»": ["Paquirri", "Francisco González"],
    "Ángel Martín «Saro»": ["Saro"],
    "Joaquín Sierra «Quino»": ["Quino", "Joaquín Sierra"],
    "Ramón Blanco «Roldán»": ["Roldán"],
    "Gabriel Humberto Calderón": ["Gabriel Calderón", "Calderón"],
    "Edu Schmidt": ["Edu"],
    "Manuel Pérez «Macario»": ["Macario"],
    "Manuel Nogueras «Manolín»": ["Manolín"],
    "Ángel Lavín «Gelo»": ["Gelo"],
    "Pedro González «Timimi»": ["Timimi"],
    "Dani Martín (delantero)": ["Daniel Martín Alexandre", "Dani"],
    "Oli": ["Oliverio Álvarez"],
    "Gabi Amato": ["Gabriel Amato", "Amato"],
    "Sebastián Cruzado «Chano»": ["Chano"],
    "José García «Botella»": ["Botella"],
    "Toni Sanabria": ["Antonio Sanabria", "Sanabria"],
    "Pier Luigi Cherubino": ["Pier"],
    "Arzu": ["Arturo García Muñoz"],
    "Melli": ["Juan Alberto Andreu"],
    "Ito": ["Antonio Álvarez Pérez"],
    "Robert de Pinho": ["Robert"],
    "Rafael Sóbis": ["Rafael Sobis"],
    "Nélson Marcos": ["Nelson"],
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
    assert html[end:].startswith(";")
    before = sum(len(c["players"]) for c in clubs)
    assert before == 5730, before
    club = next(c for c in clubs if c["id"] == "real_betis")
    players = club["players"]
    original = json.dumps(players, ensure_ascii=False, sort_keys=True)
    old_len = len(players)
    assert old_len == 68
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
        goals = int(value)
        minimum = rank > 95
        note = ("Cifra parcial de la recopilación anterior; no equivale al total oficial."
                if minimum else "Total histórico provisional de la recopilación anterior, sin cotejo individual.")
        if name == "Rogelio Sosa":
            note += " 101 publicados menos 9 del campeonato de reservas."
        source = ("https://www.manquepierda.com/historiarealbetis/" if not minimum
                  else "https://www.transfermarkt.es/real-betis-sevilla/topTorschuetzen/verein/150")
        p = {
            "id": f"betis-hist-{rank:03d}", "name": name, "pos": "—",
            "era": "Histórico o reciente · fechas pendientes",
            "clubGoals": None if minimum else goals, "careerGoals": None,
            "clubGoalVerification": {
                "status": "pending" if minimum else "manual",
                "scope": "partial_competitions" if minimum else "official_first_team_all_competitions",
                "checkedAt": "2026-12-07", "note": note,
                "sourceTitle": "Recopilación editorial Betis (provisional)", "sourceUrl": source,
            },
            "careerGoalVerification": {"status": "not_assessed"},
            "editorialGoalCandidate": {"reportedGoals": goals, "scope": "partial_competitions" if minimum else "editorial_provisional", "status": "pending"},
            "catalogStatus": "Goles oficiales pendientes · cifra parcial" if minimum else "Recopilación provisional · pendiente de cotejo",
            "searchAliases": ALIASES.get(name, []),
        }
        players.append(p)
        existing.add(key(name))
        added += 1
        partial += int(minimum)
    total = sum(len(c["players"]) for c in clubs)
    assert (added, skipped, total) == (164, 36, 5894), (added, skipped, total)
    assert json.dumps(players[:old_len], ensure_ascii=False, sort_keys=True) == original
    assert len({p["id"] for p in players}) == len(players)
    new = html[:start] + json.dumps(clubs, ensure_ascii=False, separators=(",",":")).replace("</","<\\/") + html[end:]
    new, n = re.subn(r"const CATALOG_LENGTH=5730;", f"const CATALOG_LENGTH={total};", new)
    assert n == 1
    path.write_text(new, encoding="utf-8")
    check = json.JSONDecoder().raw_decode(new[new.index(marker)+len(marker):])[0]
    assert sum(len(c["players"]) for c in check) == total
    print(f"OK Betis: {added} altas, {skipped} existentes intactos, {partial} cifras parciales, {total} fichas")
if __name__ == "__main__":
    patch(Path(sys.argv[1]))
