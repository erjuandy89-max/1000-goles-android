#!/usr/bin/env python3
"""Espanyol: 200 candidates from historical and partial competition sources."""
from pathlib import Path
import json
import re
import sys
import unicodedata

ROWS = json.loads(r'''[{"name":"Rafael Marañón","val":"144","aliases":["Marañón","Rafa Marañón"],"source":"history"},{"name":"Raúl Tamudo","val":"140-141","aliases":[],"source":"history"},{"name":"Julián Arcas","val":"103","aliases":["Arcas"],"source":"history"},{"name":"Ángel Calvo","val":"85","aliases":["Calvo Olascoaga"],"source":"history"},{"name":"Gabriel Jorge","val":"74-80","aliases":["Jorge"],"source":"history"},{"name":"Michel Pineda","val":"73","aliases":["Michel Pineda Ozaeta"],"source":"history"},{"name":"Javier Marcet","val":"68","aliases":["Marcet"],"source":"history"},{"name":"Rosendo Hernández","val":"65","aliases":[],"source":"history"},{"name":"Luis García Fernández","val":"60-62","aliases":["Luis García"],"source":"history"},{"name":"José María García Lavilla","val":"59","aliases":["José María"],"source":"history"},{"name":"Javi Puado","val":"59","aliases":["Javier Puado"],"source":"history"},{"name":"Edelmiro Lorenzo","val":"58","aliases":["Edelmiro"],"source":"history"},{"name":"Orlando Giménez","val":"57","aliases":["Orlando Ramón Giménez","Orlando Jiménez"],"source":"history"},{"name":"José María Rodilla","val":"54","aliases":["Rodilla"],"source":"history"},{"name":"Jordi Lardín","val":"53","aliases":["Lardín"],"source":"history"},{"name":"Pitus Prat","val":"52","aliases":["José Prat"],"source":"history"},{"name":"Sergio García","val":"50","aliases":[],"source":"history"},{"name":"Raúl de Tomás","val":"45","aliases":[],"source":"history"},{"name":"Juan María Amiano","val":"41","aliases":["Juan Mari Amiano","Amiano"],"source":"world"},{"name":"Gerard Moreno","val":"39","aliases":[],"source":"world"},{"name":"Daniel Solsona","val":"39","aliases":["Solsona"],"source":"world"},{"name":"José Egea","val":"36","aliases":["Egea Gómez"],"source":"world"},{"name":"Óscar Coll","val":"36","aliases":[],"source":"world"},{"name":"Roberto Martínez","val":"36","aliases":[],"source":"world"},{"name":"José Juncosa","val":"34","aliases":["Juncosa"],"source":"world"},{"name":"Francisco Iriondo","val":"33","aliases":["Iriondo"],"source":"world"},{"name":"Martin Braithwaite","val":"32","aliases":[],"source":"world"},{"name":"Miguel Ángel Benítez","val":"32","aliases":["Miguel Benítez"],"source":"world"},{"name":"Moisés Arteaga","val":"32","aliases":["Arteaga"],"source":"world"},{"name":"Martínez Catalá","val":"31","aliases":["Vicente Martínez Català"],"source":"world"},{"name":"Antonio Camps","val":"31","aliases":["Camps"],"source":"world"},{"name":"Xavier Escaich","val":"30","aliases":["Escaich"],"source":"world"},{"name":"Josep Mauri Carbonell","val":"29","aliases":["Mauri"],"source":"world"},{"name":"Cristhian Stuani","val":"29","aliases":[],"source":"world"},{"name":"Manuel Cuesta","val":"29","aliases":["Manolín Cuesta"],"source":"world"},{"name":"Tintín Márquez","val":"29","aliases":["Bartolomé Márquez"],"source":"world"},{"name":"Carmelo Amas Méndez","val":"28","aliases":["Amas"],"source":"world"},{"name":"Josep Artigas","val":"28","aliases":["Artigas"],"source":"world"},{"name":"John Lauridsen","val":"28","aliases":[],"source":"world"},{"name":"Pichi Alonso","val":"27","aliases":[],"source":"world"},{"name":"Índio","val":"26","aliases":["Indio"],"source":"world"},{"name":"Maxi Rodríguez","val":"26","aliases":["Maximiliano Rodríguez"],"source":"world"},{"name":"Sergi Darder","val":"25","aliases":[],"source":"world"},{"name":"Walter Pandiani","val":"24","aliases":[],"source":"world"},{"name":"Felipe Caicedo","val":"24","aliases":[],"source":"world"},{"name":"Cayetano Ré","val":"24","aliases":[],"source":"world"},{"name":"Joan Verdú","val":"24","aliases":["Verdú"],"source":"world"},{"name":"Sastre","val":"24","aliases":["José Sastre"],"source":"world"},{"name":"Borja Iglesias","val":"23","aliases":[],"source":"world"},{"name":"Florin Răducioiu","val":"23","aliases":[],"source":"world"},{"name":"Crisanto Bosch","val":"23","aliases":["Bosch"],"source":"world"},{"name":"Francisco López Alfaro","val":"23","aliases":[],"source":"world"},{"name":"Ferran Corominas","val":"23","aliases":["Coro"],"source":"world"},{"name":"Antonio Cruellas","val":"22","aliases":["Cruellas"],"source":"world"},{"name":"Jeremías","val":"22","aliases":[],"source":"world"},{"name":"Roberto Fernández","val":"22","aliases":["Roberto"],"source":"world"},{"name":"Constantin Gâlcă","val":"22","aliases":[],"source":"world"},{"name":"Dani Osvaldo","val":"21","aliases":["Daniel Osvaldo","Pablo Daniel Osvaldo"],"source":"world"},{"name":"Carlos Caszely","val":"21","aliases":[],"source":"world"},{"name":"Juan Benavídez","val":"20","aliases":["Juan Armando Benavídez"],"source":"world"},{"name":"Nicolas Ouédec","val":"20","aliases":[],"source":"world"},{"name":"Carlos Torres","val":"20","aliases":[],"source":"world"},{"name":"Roger García","val":"20","aliases":[],"source":"world"},{"name":"Martín Posse","val":"20","aliases":[],"source":"world"},{"name":"Toni Velamazán","val":"19","aliases":[],"source":"world"},{"name":"Eduardo Olivas Torrent","val":"18","aliases":["Olivas"],"source":"world"},{"name":"Lluís González Pujol","val":"18","aliases":["Lluís"],"source":"world"},{"name":"Leo Baptistão","val":"18","aliases":[],"source":"world"},{"name":"Piquín","val":"18","aliases":["José Luis Piquín"],"source":"world"},{"name":"Manuel Zúñiga","val":"18","aliases":["Zúñiga"],"source":"world"},{"name":"Julio Gonzalvo Falcón","val":"17","aliases":["Gonzalvo"],"source":"world"},{"name":"Joselu","val":"17","aliases":["Joselu Mato"],"source":"world"},{"name":"Álvaro Vázquez","val":"17","aliases":["Álvaro"],"source":"world"},{"name":"Ernesto Valverde","val":"17","aliases":[],"source":"world"},{"name":"Martín Ventolrà","val":"16","aliases":["Martín Vantolrà"],"source":"world"},{"name":"Ígor Kornéyev","val":"16","aliases":["Igor Korneev"],"source":"world"},{"name":"Antonio Segarra Nubo","val":"16","aliases":["Segarra"],"source":"world"},{"name":"José María Ruiz Esgleas","val":"16","aliases":["Ruiz"],"source":"world"},{"name":"Quique de Lucas","val":"16","aliases":["De Lucas"],"source":"world"},{"name":"Wu Lei","val":"16","aliases":["Lei Wu"],"source":"world"},{"name":"Antonio Chas","val":"15","aliases":["Chas"],"source":"world"},{"name":"Juan Eduardo Esnáider","val":"15","aliases":[],"source":"world"},{"name":"Rafael de Diego","val":"15","aliases":["De Diego"],"source":"world"},{"name":"Ismael Urzaiz","val":"15","aliases":[],"source":"world"},{"name":"Marcial Pina","val":"15","aliases":[],"source":"world"},{"name":"Nico Melamed","val":"15","aliases":[],"source":"world"},{"name":"Mauricio Pochettino","val":"15","aliases":[],"source":"world"},{"name":"Ubaldo Redó Manlleu","val":"14","aliases":["Redó"],"source":"world"},{"name":"Rafael Grau Ferrer","val":"14","aliases":["Grau"],"source":"world"},{"name":"Miralles","val":"14","aliases":["Ramón Miralles"],"source":"world"},{"name":"Cándido Gardoy Martín","val":"14","aliases":["Macala"],"source":"world"},{"name":"Pablo Piatti","val":"14","aliases":[],"source":"world"},{"name":"Pere Milla","val":"14","aliases":[],"source":"world"},{"name":"Juan Martínez Vilaseca","val":"14","aliases":["Joan Martínez Vilaseca"],"source":"world"},{"name":"Diego Orejuela","val":"14","aliases":[],"source":"world"},{"name":"Wolfram Wuttke","val":"13","aliases":[],"source":"world"},{"name":"Andini Murúa Zenarruzabeitia","val":"13","aliases":["Murúa"],"source":"world"},{"name":"Paco Flores","val":"13","aliases":[],"source":"world"},{"name":"Iván Alonso","val":"13","aliases":[],"source":"world"},{"name":"Hernán Pérez","val":"13","aliases":[],"source":"world"},{"name":"Sebastián Losada","val":"8","aliases":[],"source":"1987-88"},{"name":"Javier Zubillaga","val":"2","aliases":[],"source":"1987-88"},{"name":"Edu Mauri","val":"2","aliases":[],"source":"1987-88"},{"name":"Iñaki","val":"1","aliases":[],"source":"1987-88"},{"name":"Josep Gallart","val":"1","aliases":[],"source":"1987-88"},{"name":"Juvencio Osorio","val":"3","aliases":[],"source":"1975-76"},{"name":"Luis César Ortiz Aquino","val":"2","aliases":[],"source":"1975-76"},{"name":"Juan Verdugo","val":"1","aliases":[],"source":"1975-76"},{"name":"José Fernando Ferrer","val":"1","aliases":[],"source":"1975-76"},{"name":"Manuel Fernández","val":"1","aliases":[],"source":"1975-76"},{"name":"Nenad Pralija","val":"3","aliases":[],"source":"1996-97"},{"name":"Luis Cembranos","val":"3","aliases":[],"source":"1996-97"},{"name":"Javi García","val":"3","aliases":[],"source":"1996-97"},{"name":"José Cobos","val":"1","aliases":[],"source":"1996-97"},{"name":"Cristóbal Parralo","val":"1","aliases":[],"source":"1996-97"},{"name":"Recaman","val":"4","aliases":[],"source":"1958-59"},{"name":"Eduardo Vílchez","val":"3","aliases":[],"source":"1958-59"},{"name":"Ángel Aguirre","val":"3","aliases":[],"source":"1958-59"},{"name":"José Ribera","val":"2","aliases":[],"source":"1958-59"},{"name":"Manu Morlanes","val":"2","aliases":[],"source":"league"},{"name":"István Szolnok","val":"1","aliases":[],"source":"1958-59"},{"name":"Luis Muñoz","val":"1","aliases":[],"source":"1958-59"},{"name":"Emilio Gámiz","val":"1","aliases":[],"source":"1958-59"},{"name":"Manolín Fernández","val":"4","aliases":[],"source":"1934-35"},{"name":"José Espada","val":"3","aliases":[],"source":"1934-35"},{"name":"Cristóbal Martí","val":"1","aliases":[],"source":"1934-35"},{"name":"O'Donell Lorenzo","val":"1","aliases":[],"source":"1934-35"},{"name":"Jorge Quesada","val":"1","aliases":[],"source":"1934-35"},{"name":"Juan Manuel Tartilán","val":"2","aliases":[],"source":"1966-67"},{"name":"Ramoní","val":"1","aliases":[],"source":"1966-67"},{"name":"Urbano Ortega","val":"3","aliases":[],"source":"1980-81"},{"name":"Secundino Ayfuch","val":"3","aliases":[],"source":"1980-81"},{"name":"Melcíades Morel","val":"3","aliases":[],"source":"1980-81"},{"name":"Higinio Vilches","val":"2","aliases":[],"source":"1980-81"},{"name":"Jorge Carreño","val":"1","aliases":[],"source":"1980-81"},{"name":"Francisco Palencia","val":"6","aliases":[],"source":"2001-02"},{"name":"Antonio Pacheco","val":"3","aliases":[],"source":"2001-02"},{"name":"Álex Fernández","val":"2","aliases":[],"source":"2001-02"},{"name":"Alberto Lopo","val":"1","aliases":[],"source":"2001-02"},{"name":"Cătălin Munteanu","val":"1","aliases":[],"source":"2001-02"},{"name":"Pablo Rotchen","val":"1","aliases":[],"source":"2001-02"},{"name":"Ricardo Cavas","val":"1","aliases":[],"source":"2001-02"},{"name":"Óscar García","val":"1","aliases":[],"source":"2001-02"},{"name":"David López","val":"10","aliases":[],"source":"league"},{"name":"Víctor Sánchez","val":"10","aliases":[],"source":"league"},{"name":"José Callejón","val":"10","aliases":[],"source":"league"},{"name":"Sergio Tejera","val":"1","aliases":[],"source":"league"},{"name":"Leandro Cabrera","val":"8","aliases":["L. Cabrera"],"source":"league"},{"name":"Carlos Romero","val":"8","aliases":[],"source":"league"},{"name":"Diego Colotto","val":"7","aliases":[],"source":"league"},{"name":"Kike García","val":"7","aliases":[],"source":"league"},{"name":"Héctor Moreno","val":"7","aliases":[],"source":"league"},{"name":"Kalu Uche","val":"5","aliases":[],"source":"league"},{"name":"Román Martínez","val":"5","aliases":["Román Fernando Martínez"],"source":"league"},{"name":"Valdo","val":"5","aliases":[],"source":"league"},{"name":"Philippe Coutinho","val":"5","aliases":[],"source":"league"},{"name":"Esteban Granero","val":"5","aliases":[],"source":"league"},{"name":"Jhon Córdoba","val":"4","aliases":[],"source":"league"},{"name":"Iván de la Peña","val":"4","aliases":[],"source":"league"},{"name":"Marco Asensio","val":"4","aliases":["M. Asensio"],"source":"league"},{"name":"Thievy Bifouma","val":"4","aliases":[],"source":"league"},{"name":"Nenê","val":"4","aliases":[],"source":"league"},{"name":"Albert Riera","val":"4","aliases":[],"source":"league"},{"name":"Mario Hermoso","val":"4","aliases":["M. Hermoso"],"source":"league"},{"name":"Edu Expósito","val":"4","aliases":[],"source":"league"},{"name":"Lucas Vázquez","val":"3","aliases":[],"source":"league"},{"name":"Vladimir Weiss","val":"3","aliases":[],"source":"league"},{"name":"Nicolás Pareja","val":"3","aliases":[],"source":"league"},{"name":"Adrià Pedrosa","val":"3","aliases":[],"source":"league"},{"name":"Bernardo Espinosa","val":"3","aliases":[],"source":"league"},{"name":"Marc Roca","val":"3","aliases":[],"source":"league"},{"name":"Sergio Sánchez","val":"3","aliases":[],"source":"league"},{"name":"Mubarak Wakaso","val":"3","aliases":[],"source":"league"},{"name":"Javi Márquez","val":"3","aliases":[],"source":"league"},{"name":"Pape Diop","val":"3","aliases":[],"source":"league"},{"name":"Roberto Rosales","val":"3","aliases":[],"source":"league"},{"name":"José Manuel Jurado","val":"3","aliases":[],"source":"league"},{"name":"Marc Navarro","val":"3","aliases":[],"source":"league"},{"name":"Raúl Baena","val":"2","aliases":[],"source":"league"},{"name":"Javi López","val":"2","aliases":[],"source":"league"},{"name":"Abraham González","val":"2","aliases":["Abraham"],"source":"league"},{"name":"Dídac Vilà","val":"2","aliases":[],"source":"league"},{"name":"Diego Reyes","val":"2","aliases":[],"source":"league"},{"name":"Jesús Dátolo","val":"2","aliases":[],"source":"league"},{"name":"Adrián Embarba","val":"2","aliases":["Adri Embarba"],"source":"league"},{"name":"Pablo Zabaleta","val":"1","aliases":[],"source":"league"},{"name":"Marc Torrejón","val":"1","aliases":[],"source":"league"},{"name":"Ewerthon","val":"1","aliases":[],"source":"league"},{"name":"Ben Sahar","val":"1","aliases":[],"source":"league"},{"name":"Rui Fonte","val":"1","aliases":[],"source":"league"},{"name":"Ernesto Galán","val":"1","aliases":[],"source":"league"},{"name":"Cristian Gómez","val":"1","aliases":[],"source":"league"},{"name":"Fernando Marqués","val":"1","aliases":[],"source":"league"},{"name":"Javi Fuego","val":"1","aliases":["Javier Fuego"],"source":"league"},{"name":"José Gragera","val":"1","aliases":[],"source":"league"},{"name":"Bryan Zaragoza","val":"1","aliases":[],"source":"league"},{"name":"Marcos Fernández","val":"1","aliases":[],"source":"league"},{"name":"Álex Calatrava","val":"1","aliases":[],"source":"league"},{"name":"Miguel Ángel Rubio","val":"1","aliases":[],"source":"league"},{"name":"Charles Pickel","val":"1","aliases":[],"source":"league"}]''')
REVIEW_ONLY = set(["Iñaki","Manuel Fernández","Javi García","Recaman","José Ribera","Luis Muñoz","Ramoní","Álex Fernández","Óscar García"])
CONFIRMED = json.loads(r'''{"Rafael Marañón":[144,"https://www.rcdespanyol.com/es/noticia/chen-nombra-oficialmente-los-embajadores-sociales-del-espanyol/7284","verified"],"Raúl Tamudo":[140,"https://www.rcdespanyol.com/es/noticia/la-previa-del-espanyolrayo/12157","verified"],"Jordi Lardín":[53,"https://www.transfermarkt.es/espanyol-barcelona/topTorschuetzen/verein/714","manual"],"Sergio García":[50,"https://www.transfermarkt.es/espanyol-barcelona/topTorschuetzen/verein/714","manual"],"Raúl de Tomás":[45,"https://www.transfermarkt.es/espanyol-barcelona/topTorschuetzen/verein/714","manual"]}''')
HISTORY = "https://wikipedia-proxy.gypsop.tech/es/wiki/Anexo%3AEstad%C3%ADsticas_del_Real_Club_Deportivo_Espanyol"
WORLD = "https://www--worldfootball--net.c.hs-data.com/teams/te560/rcd-espanyol/records-all-time-goals/"
LEAGUE = "https://dev.statbunker.com/alltimestats/AllTimeLeadingScorers?club_id=141&comp_code=LL"

def key(s):
    return "".join(c for c in unicodedata.normalize("NFKD",s).casefold() if c.isalnum())

def patch(root):
    path=root/"app/src/main/assets/index.html"
    html=path.read_text(encoding="utf-8")
    marker="const CLUBS_DB="
    start=html.index(marker)+len(marker)
    clubs,consumed=json.JSONDecoder().raw_decode(html[start:])
    end=start+consumed
    assert html[end:].startswith(";")
    before=sum(len(c["players"]) for c in clubs)
    assert before==7165,before
    club=next(c for c in clubs if c["id"]=="hist_rcd_espanyol")
    players=club["players"]
    assert len(players)==72,len(players)
    # Kumbulla was already duplicated in the base catalogue. Preserve the existing
    # positive score without asserting that it is verified, and retain the other ID.
    duplicates=[p for p in players if key(p["name"])==key("M. Kumbulla")]
    assert len(duplicates)>=1
    canonical=max(duplicates,key=lambda p: p.get("clubGoals") if isinstance(p.get("clubGoals"),int) else -1)
    removed=0
    for duplicate in duplicates:
        if duplicate is canonical:
            continue
        canonical["legacyDuplicateIds"]=list(dict.fromkeys([*(canonical.get("legacyDuplicateIds") or []),duplicate["id"]]))
        canonical["searchAliases"]=list(dict.fromkeys([*(canonical.get("searchAliases") or []),*(duplicate.get("searchAliases") or [])]))
        players.remove(duplicate)
        removed+=1
    canonical["searchAliases"]=list(dict.fromkeys([*(canonical.get("searchAliases") or []),"Marash Kumbulla"]))
    existing={}
    for p in players:
        for name in [p["name"],*(p.get("searchAliases") or [])]:
            existing.setdefault(key(name),p)
    assert len(ROWS)==200 and len({key(r["name"]) for r in ROWS})==200
    added=matched=confirmed=pending=0
    review=[]
    processed=set()
    for rank,row in enumerate(ROWS,1):
        name,val,aliases,source=row["name"],row["val"],row["aliases"],row["source"]
        original=int(val) if val.isdigit() else val
        url=HISTORY if source=="history" else WORLD if source=="world" else LEAGUE if source=="league" else "https://mundial.club/club/espanyol/season/"+source
        matches={id(existing[k]):existing[k] for k in [key(n) for n in [name,*aliases]] if k in existing}
        assert len(matches)<=1,(name,[p["name"] for p in matches.values()])
        p=next(iter(matches.values()),None)
        if name in REVIEW_ONLY and p is None:
            review.append({"rank":rank,"name":name,"reportedGoals":original,"status":"pending_identity","sourceUrl":url})
            continue
        accepted=name in CONFIRMED
        if accepted:
            goals,url,status=CONFIRMED[name]
            scope="official_total"
            note="Total oficial publicado por el club." if status=="verified" else "Total coincidente en las recopilaciones históricas y Transfermarkt."
        else:
            goals,status=original,"pending"
            scope="editorial_provisional" if source=="history" else "partial_competitions"
            note="Total histórico pendiente de cotejo individual." if source=="history" else "Registro de cobertura parcial; no equivale al total oficial." if source in ("world","league") else "Goles de Liga de una temporada ("+source+"); no equivale al total oficial."
        candidate={"reportedGoals":goals,"originalReportedGoals":original,"scope":scope,"status":status,"sourceUrl":url,"sourceTitle":"RCD Espanyol" if status=="verified" else "Recopilación histórica / estadísticas"}
        verification={"status":status,"scope":scope,"checkedAt":"2026-12-07","note":note,"sourceUrl":url,"sourceTitle":candidate["sourceTitle"]}
        if status=="manual":
            candidate["alternateSourceUrl"]=HISTORY
        if p is not None:
            assert id(p) not in processed,(name,p["name"])
            matched+=1
            p["editorialGoalCandidate"]=candidate
            if accepted:
                confirmed+=1
                p["clubGoals"]=goals
                p["clubGoalVerification"]=verification
                p["catalogStatus"]="Total oficial publicado" if status=="verified" else "Total histórico corroborado"
            p["searchAliases"]=list(dict.fromkeys([*(p.get("searchAliases") or []),name,*aliases]))
        else:
            p={"id":f"espanyol-hist-{rank:03d}","name":name,"pos":"—","era":"Histórico o reciente · fechas pendientes",
                "clubGoals":goals if accepted else None,"careerGoals":None,
                "clubGoalVerification":verification,"careerGoalVerification":{"status":"not_assessed"},
                "editorialGoalCandidate":candidate,"searchAliases":aliases,
                "catalogStatus":"Total oficial publicado" if status=="verified" else "Total histórico corroborado" if accepted else "Goles oficiales pendientes · "+note}
            players.append(p)
            added+=1
            confirmed+=int(accepted)
            pending+=int(not accepted)
        processed.add(id(p))
        for alias in [name,*aliases]:
            existing.setdefault(key(alias),p)
    total=sum(len(c["players"]) for c in clubs)
    assert total==before-removed+added, (before,removed,added,total)
    assert added+matched+len(review)==200
    assert len({p["id"] for p in players})==len(players)
    new=html[:start]+json.dumps(clubs,ensure_ascii=False,separators=(",",":")).replace("</","<\\/")+html[end:]
    new,n=re.subn(r"const CATALOG_LENGTH=7165;",f"const CATALOG_LENGTH={total};",new)
    assert n==1
    check=json.JSONDecoder().raw_decode(new[new.index(marker)+len(marker):])[0]
    assert sum(len(c["players"]) for c in check)==total
    path.write_text(new,encoding="utf-8")
    (root/"docs"/"ESPANYOL_PENDIENTES_IDENTIDAD.json").write_text(json.dumps(review,ensure_ascii=False,indent=2),encoding="utf-8")
    print(f"OK Espanyol: {added} altas, {matched} existentes, {len(review)} en revisión, {confirmed} totales contrastados, {pending} altas pendientes, {total} fichas")

if __name__=="__main__":
    patch(Path(sys.argv[1]))
