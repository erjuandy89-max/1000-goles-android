#!/usr/bin/env python3
"""Racing: preserve 200 editorial candidates, distinguish confirmed total from partial data."""
from pathlib import Path
import json
import re
import sys
import unicodedata

ROWS = """Óscar Rodríguez López|235-236|Óscar Rodríguez;Óscar
José Saras|147|Saras;José Saras Zubizarreta
Enrique Larrinaga|89|Larrínaga;Enrique Larrínaga
Julián Álvarez Ricondo|85|Julián Álvarez;Terín
Telete|79|Francisco Clemente González San Esteban
José Álvarez Loredo|78|Loredo
Quique Setién|77-78|Enrique Setién Solar
Aitor Aguirre|68-69|Aitor Martín Aguirre
Pablo Pombo|65|Pombo
Abel Fernández Valencia|62-63|Abel Fernández;Abel
Salvador Frechoso|61|Moro;Salvador Frechoso Aja
Cisco|60|Francisco González Aguirrebengoa
Isidro Ruiz|58|Isidro Ruiz Fernández
Antonio Chas|57|Chas;Antonio Chas Veira
Benito Ballent|56|Benito Ballent Rodrigo
Antonio Gento|53|Gento III
Manuel Cabello|50|Manuel Cabello Carbonell
Rafael Alsúa|47|Alsúa
Vicente Gómez-Acebo|42
José Manuel Benito|42|Pin;José Manuel Benito Entrialgo
Luis Echeveste|40-41
Manuel Gómez|40|Manuel Gómez Martínez
Francisco León|40|Francisco León Fandós
Mariano Pérez Retamar|40|Retamar
Juan Carlos de Diego|38-39
Julio Santamaría|37
Joseíto|35-37|José Iglesias Fernández
José María Arteche|34
Celestino Llona|34
Francisco Sampedro|34
Orlando Jiménez|33|Orlando Ramón Jiménez Álvarez;Orlando Giménez
Juan Carlos Verón|33
Vladimir Beschastnykh|32-33|Vladimir Bestchastnykh
Francisco Javier Aguilar|29|Javier Aguilar
Mohamed Mahjoub|29
Salva Ballesta|29|Salva
Alfonso Alarcón|28
Juan Carlos Pedraza|28
Fernando Correa|27
Miro Suárez|27|Edelmiro Suárez Vázquez
Quique Estebaranz|27
Emilio Ruiz Toro|27
Mutiu Adepoju|26
Nando Yosu|26|Fernando Trío Zabala;Yosu
Francisco Antonio Docal|25
Antonio Cladera|23
Magritas|23
Manuel Martínez Cosín|23
Dmitri Popov|23
Rafael Zuviría|23
Andrés Martín|49
Javi Guerrero|45
Dani Aquino|40
Pedro Munitis|40|Munitis
Mamadou Koné|34
Mohammed Tchité|33
Juan Carlos Arana|31|Arana
Rodolfo Bodipo|28
Cedric Omoigui|27
Nikola Žigić|24|Nikola Zigic
Íñigo Vicente|24
Mario Regueiro|23
Dmitri Radchenko|22
Gerard Fernández|20|Peque;Peque Fernández
Yossi Benayoun|20
Gonzalo Colsa|20
Asier Villalibre|18
Óscar Serrano|17
Javier Mazzoni|16
Jon Ander Pérez|16
Álvaro Cejudo|16
Ezequiel Garay|16
Borja Granero|16
Alan Campbell|15
Abdón Prats|14
Víctor Sánchez del Amo|14
Santiago Vázquez|14
Pablo Torre|14
Tuto Sañudo|14
Milucho|13
Cristhian Stuani|13
Jairo Samperio|13|Jairo
Javi Soria|13
Yassir Zabiri|12
Cuca|12
David Villabona|12
Jesús Merino|15|Jesús Merino Landaluce
Toni Grande|11
Revuelta|11|Apolinar Revuelta Salcines
Cidón|11|Valentín Cidón Manso
Claudio Arzeno|11
Víctor Diego|10
Patrick Soko|10
David Aganzo|10
Mohamed Coulibaly|10
Santiago Zubieta|10
José Emilio Amavisca|10|Amavisca
Marco Sangalli|10
Ismael Ruiz|10
Fernando Morán|14
Paco Machín|9
Antoñito|9
Markus Rosenberg|9
Jeremy Arévalo|9
Odriozola|9|Edu Odriozola;Eduardo Odriozola Rucoba
Jon Karrikaburu|9
Sergio Canales|9
Bolaño|9
Borja Lázaro|8
Dani Segovia|8
Cristian Álvarez|8|Cristian Osvaldo Álvarez Reyes
Baragaño|8
César Díaz|8
Álvaro Peña|8
Álvaro Cervera|8
Dioni Villalba|13
Vivar Dorado|25
Miguel Muñoz|19|Miguel Muñoz Mozún
Miguel Bernal|18
Carlos Santillana|16|Santillana
Julio Gento|15
Ángel de Juana|13|Geli
Tasio Esteban|8
Juan Carlos Pérez|8
Pachín|7
José Ángel Rojo|7
Juanpe Ramírez|7
Quinito|6
Txema Alonso|6
David Miguélez|6
Juanma Delgado|6
Sergio Ruiz|8
José Moratón|6
Aritz Aldasoro|5
Héber Pena|5
Gabriel Schürrer|5
Sergio Matabuena|5
Jordi Figueras|5
Washington Tais|4
Iñaki Sáenz|4
Diego Mateo|4
Marcelo Espina|4
Christian Fernández|8|Bolaño;Christian Fernández Salas
Luis Fernández|3
Mehdi Nafti|3
Ayoze Díaz|3
Pablo Pinillos|3
Marc Torrejón|3
Iñaki Bollaín|3
Luis Diego López|3|Diego López Breijo;Diego López
Javier Manjarín|3
Adrián González|3
Fausto Tienza|3
Saúl García|2
Mikel Santamaría|2
Fede Castaños|2
Julen Castañeda|2
Aitor Buñuel|2
Óscar Gil|2|Óscar Gil Osés
Rubén González Alves|2|Rubén Alves
Andreu Guerao|2
Pablo Alfaro|2
Manolo Preciado|2
Oriol Lozano|1
César Caneda|1
Andrei Zygmantovich|1
Sergio Lloret|1
Juanjo Expósito|8
Mehdi Lacen|4
Pape Diop|2
Jonatan Valle|5
Kennedy Bakircioglu|6
Iván Bolado|6
Giovani dos Santos|5
Ariel Nahuelpán|5
Aldo Duscher|5
Ebi Smolarek|4
Jorge López|4
Henrique Adriano|3
Toni Moral|2
Juan Valera|2
Peter Luccin|2
Iván Marcano|2
Xisco Jiménez|2
Álex Geijo|2
Bernardo Espinosa|2
Lautaro Acosta|2
Jordi López|1
César Navas|1
Sergio Orteman|1
Pablo Álvarez|1
Nasief Morris|1
Pablo Rodríguez|7
Abdoul Karim Yoda|8
Enzo Lombardo|6
Roko Baturina|4
Matheus Aiás|3
Lago Junior|1
Clément Michelin|2
Nico Hidalgo|2"""
HISTORY = "https://racingalpoder.wordpress.com/aximos-goleadores-en-la-historia-del-racing/"
TOP = "https://www.racinguismo.com/2019/12/top-10-racing-maximos-goleadores.html"
CENTENARY = "https://elpais.com/deportes/2013/02/21/actualidad/1361463594_203601.html"
OCT = "https://www.realracingclub.es/octubre"
OSCAR = "https://www.realracingclub.es/noticias/las-penas-aupa-racing-y-el-cachopo-entregan-a-andres-el-trofeo-oscar-como-maximo-goleador-del-racing"
WORLD = "https://www--worldfootball--net.c.hs-data.com/teams/te1517/racing-santander/records-all-time-goals/"
LEAGUE = "https://telestats.net/teams/racing-santander/"
# Only activate totals explicitly stated by the club or corroborated by two historical publications.
CONFIRMED = {
    "Óscar Rodríguez López": (236, OSCAR, "Club: 236 tantos en 211 partidos oficiales.", "verified"),
    "José Saras": (151, OCT, "Club: 151 tantos; corrige la cifra histórica de 147.", "verified"),
    "Quique Setién": (78, OCT, "Club: 78 tantos en 368 partidos.", "verified"),
    "Julián Álvarez Ricondo": (85, TOP, "Coincide con la recopilación del centenario publicada en El País.", "manual"),
    "Abel Fernández Valencia": (62, TOP, "Coincide con la recopilación histórica del centenario de la RFEF.", "manual"),
}
# The two archives conflict on these official-competition totals, so preserve alternatives.
DISPUTED = {"Enrique Larrinaga":[89,90], "Telete":[78,79], "José Álvarez Loredo":[77,78], "Aitor Aguirre":[68,69], "Pablo Pombo":[65,67]}
# Independently observed competition-coverage figures, not official totals.
PARTIAL = {"Andrés Martín":49,"Javi Guerrero":45,"Dani Aquino":40,"Pedro Munitis":39,
"Mamadou Koné":33,"Mohammed Tchité":33,"Juan Carlos Arana":31,"Rodolfo Bodipo":28,
"Cedric Omoigui":27,"Nikola Žigić":24,"Íñigo Vicente":24,"Mario Regueiro":23,
"Dmitri Radchenko":22,"Gerard Fernández":20,"Yossi Benayoun":20,"Rafael Zuviría":22}
# A second row is an alias of Christian Fernández, not a second player.
REVIEW_ONLY = {"Bolaño"}
IDENTITY_SOURCES = {
    "Odriozola": ("https://www.bdfutbol.com/es/e/e2a29.html", 11, "Segunda División"),
    "Cidón": ("https://www.bdfutbol.com/e/e1a29.html", 11, "Primera División"),
    "Revuelta": ("https://www.bdfutbol.com/es/e/ecop29.html", 0, "Copa"),
    "Cuca": ("https://www.bdfutbol.com/es/t/t1935-3629.html", 8, "Primera 1935/36"),
    "Milucho": ("https://www.bdfutbol.com/es/t/t1935-3629.html", 13, "Primera 1935/36"),
    "Cristian Álvarez": ("https://www.bdfutbol.com/j/j462.html", None, "Identidad confirmada"),
    "Óscar Gil": ("https://webdelracing.com/jugador.php?id=420", 2, "Temporada 2018/19, Liga/Copa/promoción"),
    "Miguel Muñoz": ("https://www.bdfutbol.com/es/j/j7442.html?p=stats", 19, "Segunda División"),
    "Rubén González Alves": ("https://www.bdfutbol.com/es/e/e2a29.html", 2, "Segunda División"),
    "Pablo Rodríguez": ("https://www.realracingclub.es/noticias/cinco-futbolistas-finalizan-su-periodo-de-cesion-en-el-real-racing-club", 7, "Liga 2024/25, fuente oficial"),
    "Christian Fernández": ("https://webdelracing.com/jugador.php?id=62", 13, "2006/07–2011/12, Liga/Copa; otras etapas pendientes"),
    "Jon Karrikaburu": ("https://www.realracingclub.es/noticias/cinco-futbolistas-finalizan-su-periodo-de-cesion-en-el-real-racing-club", 8, "Liga 2024/25, fuente oficial"),
}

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
    assert before == 6816, before
    club = next(c for c in clubs if c["id"] == "hist_racing_de_santander")
    players = club["players"]
    assert len(players) == 52, len(players)
    # Preexisting duplicate of Gerard Fernández: retain the populated Peque record.
    duplicate = next(p for p in players if p["name"] == "Peque Fernández")
    canonical = next(p for p in players if p["name"] == "Peque")
    assert duplicate.get("clubGoals") is None and canonical.get("clubGoals") == 20
    canonical["searchAliases"] = list(dict.fromkeys([*(canonical.get("searchAliases") or []), "Peque Fernández", "Gerard Fernández", "Gerard Fernández Castellano"]))
    canonical["legacyDuplicateIds"] = [duplicate["id"]]
    players.remove(duplicate)
    existing = {}
    for p in players:
        for name in [p["name"], *(p.get("searchAliases") or [])]:
            existing.setdefault(key(name), p)
    rows = [line.split("|") for line in ROWS.splitlines()]
    assert len(rows) == 200 and len({key(r[0]) for r in rows}) == 200
    added = matched = verified = pending = 0
    review = []
    processed = set()
    for rank,row in enumerate(rows,1):
        name,value = row[:2]
        aliases = row[2].split(";") if len(row)>2 else []
        original = int(value) if value.isdigit() else value
        matches = {id(existing[k]):existing[k] for k in [key(n) for n in [name,*aliases]] if k in existing}
        assert len(matches)<=1,(name,[p["name"] for p in matches.values()])
        p = next(iter(matches.values()),None)
        if name in REVIEW_ONLY and p is None:
            review.append({"rank":rank,"name":name,"reportedGoals":original,"status":"duplicate_alias","canonicalName":"Christian Fernández","sourceUrl":"https://es.wikipedia.org/wiki/Christian_Fern%C3%A1ndez_Salas"})
            continue
        accepted = name in CONFIRMED
        if accepted:
            goals,url,note,status = CONFIRMED[name]
            scope = "official_total"
            title = "Real Racing Club · historia oficial" if status=="verified" else "Racinguismo y recopilación histórica del centenario"
        elif name in DISPUTED:
            goals,url,note,status = DISPUTED[name],TOP,"Totales históricos discrepantes; no activar sin resolución.","pending"
            scope,title = "conflicting_historical_totals","Racinguismo / centenario"
        elif name in IDENTITY_SOURCES:
            url, partial, covered = IDENTITY_SOURCES[name]
            goals = original if partial is None else partial
            note, status = "Identidad confirmada. Cobertura: "+covered+"; no equivale al total oficial.", "pending"
            scope,title = "partial_competitions","Ficha estadística o fuente del club"
        elif name == "Rafael Zuviría":
            goals,url,note,status = [22,23],WORLD,"Discrepancia entre registro parcial y recopilación histórica; cotejo pendiente.","pending"
            scope,title = "conflicting_historical_totals","Worldfootball / recopilación histórica"
        elif rank<=50:
            goals,url,note,status = original,HISTORY,"Recopilación histórica de 2010; cifra pendiente de cotejo.","pending"
            scope,title = "editorial_provisional","Recopilación histórica Racing"
        elif name in PARTIAL:
            goals,url,note,status = PARTIAL[name],WORLD,"Cobertura parcial de competiciones; no equivale al total oficial.","pending"
            scope,title = "partial_competitions","Worldfootball · registro parcial"
        else:
            goals,url,note,status = original,None,"Cifra de la recopilación editorial anterior; falta cotejo individual de identidad, etapa y total oficial.","pending"
            scope,title = "editorial_provisional","Recopilación editorial del 07/12/2026"
        candidate={"reportedGoals":goals,"originalReportedGoals":original,"scope":scope,"status":status,"sourceTitle":title}
        verification={"status":status,"scope":scope,"checkedAt":"2026-12-07","note":note,"sourceTitle":title}
        if url:
            candidate["sourceUrl"]=url
            verification["sourceUrl"]=url
        if name in DISPUTED:
            candidate["alternateSourceUrl"]=CENTENARY
        if accepted and status=="manual":
            candidate["alternateSourceUrl"]=CENTENARY if name=="Julián Álvarez Ricondo" else "https://rfef.es/sites/default/files/pdf/revista/revista_163_0.pdf#page=25"
        if p is not None:
            assert id(p) not in processed,(name,p["name"])
            matched += 1
            p["editorialGoalCandidate"]=candidate
            if accepted:
                if p.get("clubGoals") != goals:
                    verified += 1
                p["clubGoals"]=goals
                p["clubGoalVerification"]=verification
                p["catalogStatus"]="Total oficial publicado" if status=="verified" else "Total histórico corroborado"
            p["searchAliases"]=list(dict.fromkeys([*(p.get("searchAliases") or []),name,*aliases]))
        else:
            p={"id":f"racing-hist-{rank:03d}","name":name,"pos":"—",
                "era":"Histórico o reciente · fechas pendientes",
                "clubGoals":goals if accepted else None,"careerGoals":None,
                "clubGoalVerification":verification,"careerGoalVerification":{"status":"not_assessed"},
                "editorialGoalCandidate":candidate,"searchAliases":aliases,
                "catalogStatus":"Total oficial publicado" if status=="verified" else "Total histórico corroborado" if accepted else "Goles oficiales pendientes · "+note}
            players.append(p)
            added += 1
            verified += int(accepted)
            pending += int(not accepted)
        processed.add(id(p))
        for alias in [name,*aliases]:
            existing.setdefault(key(alias),p)
    assert added+matched+len(review)==200
    total=sum(len(c["players"]) for c in clubs)
    assert (added,matched,len(review),total)==(179,20,1,6994),(added,matched,len(review),total)
    assert len({p["id"] for p in players})==len(players)
    new=html[:start]+json.dumps(clubs,ensure_ascii=False,separators=(",",":")).replace("</","<\\/")+html[end:]
    new,n=re.subn(r"const CATALOG_LENGTH=6816;",f"const CATALOG_LENGTH={total};",new)
    assert n==1
    check=json.JSONDecoder().raw_decode(new[new.index(marker)+len(marker):])[0]
    assert sum(len(c["players"]) for c in check)==total
    path.write_text(new,encoding="utf-8")
    (root/"docs"/"RACING_PENDIENTES_IDENTIDAD.json").write_text(json.dumps(review,ensure_ascii=False,indent=2),encoding="utf-8")
    print(f"OK Racing: {added} altas, {matched} existentes, {len(review)} en revisión, 1 duplicado previo eliminado, {verified} totales incorporados, {pending} altas pendientes, {total} fichas")

if __name__=="__main__":
    patch(Path(sys.argv[1]))
