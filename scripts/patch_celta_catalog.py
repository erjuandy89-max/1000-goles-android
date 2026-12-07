#!/usr/bin/env python3
"""Celta: register sourced candidates, never use partial goals as totals."""
from pathlib import Path
import json
import re
import sys
import unicodedata

ROWS = json.loads(r'''[{"name":"Iago Aspas","val":"225","aliases":["I. Aspas"],"source":"history"},{"name":"Ramón Polo","val":"159-166","aliases":["Moncho Polo","Polo"],"source":"history"},{"name":"Manuel Copena","val":"140-161","aliases":["Nolete","Manuel Copena Nolete"],"source":"history"},{"name":"Rogelio Tapia","val":"103-119","aliases":["Rogelio"],"source":"history"},{"name":"Manuel Hermida","val":"113","aliases":["Hermidita","Hermida"],"source":"history"},{"name":"Vladimir Gudelj","val":"113","aliases":["Vlado Gudelj","Gudelj"],"source":"history"},{"name":"Pichi Lucas","val":"93","aliases":["Lucas"],"source":"history"},{"name":"Aleksandr Mostovoy","val":"72","aliases":["Aleksandr Mostovoi","Alexander Mostovoi","Mostovoy"],"source":"history"},{"name":"Mauro","val":"69","aliases":[],"source":"history"},{"name":"Pahiño","val":"56-60","aliases":[],"source":"world"},{"name":"Francisco Roig","val":"53-56","aliases":["Roig"],"source":"world"},{"name":"Nolito","val":"52","aliases":["Manuel Agudo Durán"],"source":"world"},{"name":"Juan Sánchez","val":"51","aliases":[],"source":"world"},{"name":"Juan del Pino","val":"49","aliases":["Del Pino"],"source":"world"},{"name":"Adolfo Atienza","val":"47","aliases":["Atienza"],"source":"world"},{"name":"Catanha","val":"46","aliases":[],"source":"world"},{"name":"Pablo Olmedo","val":"45","aliases":["Olmedo"],"source":"world"},{"name":"Peixe","val":"44","aliases":[],"source":"world"},{"name":"Agustín","val":"42","aliases":[],"source":"world"},{"name":"Santi Mina","val":"42","aliases":[],"source":"world"},{"name":"Carlos Torres","val":"41","aliases":[],"source":"world"},{"name":"Valery Karpin","val":"39","aliases":["Valeriy Karpin","Valeri Karpin"],"source":"world"},{"name":"Juan Aretio","val":"38","aliases":["Aretio"],"source":"world"},{"name":"Juan Fernández","val":"37","aliases":[],"source":"world"},{"name":"David Rodríguez","val":"36","aliases":[],"source":"world"},{"name":"Jiménez","val":"36","aliases":[],"source":"world"},{"name":"Fabián Orellana","val":"36","aliases":["Orellana"],"source":"world"},{"name":"Edu","val":"35","aliases":[],"source":"world"},{"name":"Fernando Baiano","val":"33","aliases":["Baiano"],"source":"world"},{"name":"Fabián Canobbio","val":"32","aliases":["Néstor Canobbio","Canobbio"],"source":"world"},{"name":"Jesús Perera","val":"31","aliases":["Perera"],"source":"world"},{"name":"Gustavo López","val":"31","aliases":[],"source":"world"},{"name":"Maxi Gómez","val":"30","aliases":["Maximiliano Gómez"],"source":"world"},{"name":"Juan Vázquez","val":"30","aliases":[],"source":"world"},{"name":"Benni McCarthy","val":"30","aliases":["Benny McCarthy"],"source":"world"},{"name":"Haim Revivo","val":"30","aliases":[],"source":"world"},{"name":"Retamar","val":"29","aliases":[],"source":"world"},{"name":"Mecarle","val":"29","aliases":[],"source":"world"},{"name":"Borja Iglesias","val":"29","aliases":[],"source":"world"},{"name":"Jesuli","val":"29","aliases":[],"source":"world"},{"name":"Sobrado","val":"23","aliases":[],"source":"world"},{"name":"Quique de Lucas","val":"23","aliases":["Enrique de Lucas","De Lucas"],"source":"world"},{"name":"Juanín","val":"22","aliases":[],"source":"world"},{"name":"John Guidetti","val":"22","aliases":[],"source":"world"},{"name":"Doblas","val":"22","aliases":[],"source":"world"},{"name":"Williot Swedberg","val":"22","aliases":["W. Swedberg"],"source":"world"},{"name":"Brais Méndez","val":"22","aliases":[],"source":"world"},{"name":"Gausí","val":"21","aliases":["Gausi"],"source":"world"},{"name":"Julio Prieto","val":"19","aliases":[],"source":"world"},{"name":"Roberto Trashorras","val":"19","aliases":["Trashorras"],"source":"world"},{"name":"Milorad Ratković","val":"19","aliases":[],"source":"world"},{"name":"Castro","val":"19","aliases":[],"source":"world"},{"name":"Luboslav Penev","val":"18","aliases":["Lyuboslav Penev","Penev"],"source":"world"},{"name":"Anastasios Douvikas","val":"18","aliases":["Tasos Douvikas","A. Douvikas"],"source":"world"},{"name":"Jørgen Strand Larsen","val":"18","aliases":["Strand Larsen","J. Strand Larsen"],"source":"world"},{"name":"Gabriel Lezcano","val":"18","aliases":[],"source":"world"},{"name":"Pione Sisto","val":"18","aliases":[],"source":"world"},{"name":"Álex López","val":"18","aliases":[],"source":"world"},{"name":"Losada","val":"17","aliases":[],"source":"world"},{"name":"Michu","val":"17","aliases":[],"source":"world"},{"name":"Amarildo","val":"16","aliases":[],"source":"world"},{"name":"Savo Milošević","val":"16","aliases":[],"source":"world"},{"name":"Charles Dias","val":"16","aliases":["Charles"],"source":"world"},{"name":"Jandro","val":"16","aliases":[],"source":"world"},{"name":"Amoedo","val":"15","aliases":[],"source":"world"},{"name":"Ferran Jutglà","val":"15","aliases":["Ferrán Jutglà","F. Jutglà"],"source":"world"},{"name":"Mario Bermejo","val":"15","aliases":["Bermejo"],"source":"world"},{"name":"Pablo Durán","val":"15","aliases":["P. Durán"],"source":"world"},{"name":"Mori","val":"14","aliases":[],"source":"world"},{"name":"Sanromán","val":"14","aliases":[],"source":"world"},{"name":"Daniel Wass","val":"14","aliases":[],"source":"world"},{"name":"Baltazar","val":"34+","aliases":[],"source":"world"},{"name":"Zoran Marić","val":"13","aliases":[],"source":"world"},{"name":"Chicha","val":"12","aliases":[],"source":"world"},{"name":"Kamel Ghilas","val":"12","aliases":[],"source":"world"},{"name":"Joaquín Larrivey","val":"12","aliases":[],"source":"world"},{"name":"Hugo Mallo","val":"12","aliases":[],"source":"world"},{"name":"Mario Turdó","val":"11","aliases":[],"source":"world"},{"name":"Goran Milojević","val":"11","aliases":[],"source":"world"},{"name":"Dinei","val":"11","aliases":[],"source":"world"},{"name":"Gabri Veiga","val":"11","aliases":[],"source":"world"},{"name":"Joan Tomás","val":"11","aliases":[],"source":"world"},{"name":"Cerda","val":"11","aliases":[],"source":"world"},{"name":"Cesáreo Rivera","val":"17+","aliases":["Rivera"],"source":"world"},{"name":"Azpeitia","val":"11","aliases":[],"source":"world"},{"name":"Stjepan Andrijašević","val":"10","aliases":[],"source":"world"},{"name":"José Ignacio","val":"10","aliases":[],"source":"world"},{"name":"Hugo Álvarez","val":"10","aliases":["H. Álvarez"],"source":"world"},{"name":"Vágner","val":"10","aliases":[],"source":"world"},{"name":"Augusto Fernández","val":"10","aliases":[],"source":"world"},{"name":"Mazinho","val":"10","aliases":[],"source":"world"},{"name":"Pablo Hernández","val":"10","aliases":[],"source":"world"},{"name":"Abel Fernández","val":"82+","aliases":[],"source":"world"},{"name":"Moisés","val":"9","aliases":[],"source":"world"},{"name":"Brandãozinho II","val":"9","aliases":[],"source":"world"},{"name":"Nenê","val":"9","aliases":[],"source":"world"},{"name":"Mosquera","val":"9","aliases":[],"source":"world"},{"name":"Jorge Larena","val":"9","aliases":[],"source":"world"},{"name":"Dani Abalo","val":"9","aliases":[],"source":"world"},{"name":"Merino","val":"9","aliases":[],"source":"world"},{"name":"Goran Đorović","val":"9","aliases":[],"source":"world"},{"name":"Juanfran García","val":"9","aliases":["Juanfran"],"source":"world"},{"name":"Gustavo Cabral","val":"9","aliases":[],"source":"world"},{"name":"Nicha","val":"10","aliases":[],"source":"season"},{"name":"Vicente Cupóns","val":"6","aliases":[],"source":"season"},{"name":"Escobar","val":"6","aliases":[],"source":"season"},{"name":"Lolo Gómez","val":"36","aliases":[],"source":"season"},{"name":"Elizondo","val":"12","aliases":[],"source":"season"},{"name":"Abásolo","val":"9","aliases":[],"source":"season"},{"name":"Polito","val":"9","aliases":[],"source":"season"},{"name":"Germán","val":"6","aliases":[],"source":"season"},{"name":"Téllez","val":"6","aliases":[],"source":"season"},{"name":"Pintos","val":"6","aliases":[],"source":"season"},{"name":"Goyarán","val":"6","aliases":[],"source":"season"},{"name":"Del Cura","val":"6","aliases":[],"source":"season"},{"name":"Carlos Fenoy","val":"5","aliases":[],"source":"season"},{"name":"Culafic","val":"12","aliases":[],"source":"season"},{"name":"Carlos Suárez","val":"20","aliases":[],"source":"season"},{"name":"Mercader","val":"13","aliases":[],"source":"season"},{"name":"Cortés","val":"9","aliases":[],"source":"season"},{"name":"Fabiano","val":"10","aliases":[],"source":"season"},{"name":"Rafinha Alcántara","val":"8","aliases":["Rafinha"],"source":"season"},{"name":"Fran Beltrán","val":"8","aliases":[],"source":"season"},{"name":"Óscar Mingueza","val":"6","aliases":[],"source":"season"},{"name":"Denis Suárez","val":"5","aliases":[],"source":"league"},{"name":"Emre Mor","val":"1","aliases":[],"source":"league"},{"name":"Okay Yokuşlu","val":"","aliases":[],"source":"unverified"},{"name":"Stanislav Lobotka","val":"","aliases":[],"source":"unverified"},{"name":"Nemanja Radoja","val":"1","aliases":[],"source":"league"},{"name":"Renato Tapia","val":"","aliases":[],"source":"unverified"},{"name":"Joseph Aidoo","val":"","aliases":[],"source":"unverified"},{"name":"Néstor Araújo","val":"","aliases":[],"source":"unverified"},{"name":"Jeison Murillo","val":"","aliases":[],"source":"unverified"},{"name":"Jonny Castro","val":"3","aliases":["Jonny"],"source":"league"},{"name":"Sergi Gómez","val":"","aliases":[],"source":"unverified"},{"name":"Andreu Fontàs","val":"","aliases":["Andreu Fontás"],"source":"unverified"},{"name":"Facundo Roncaglia","val":"","aliases":[],"source":"unverified"},{"name":"Carles Pérez","val":"","aliases":[],"source":"unverified"},{"name":"Franco Cervi","val":"","aliases":[],"source":"unverified"},{"name":"Miguel Baeza","val":"","aliases":[],"source":"unverified"},{"name":"Thiago Galhardo","val":"","aliases":[],"source":"unverified"},{"name":"Gonçalo Paciência","val":"","aliases":[],"source":"unverified"},{"name":"Javi Galán","val":"","aliases":[],"source":"unverified"},{"name":"Kevin Vázquez","val":"","aliases":[],"source":"unverified"},{"name":"Carl Starfelt","val":"","aliases":[],"source":"unverified"},{"name":"Marcos Alonso","val":"","aliases":[],"source":"unverified"},{"name":"Sergio Carreira","val":"","aliases":[],"source":"unverified"},{"name":"Javi Rodríguez","val":"","aliases":[],"source":"unverified"},{"name":"Mihailo Ristić","val":"","aliases":[],"source":"unverified"},{"name":"Unai Núñez","val":"","aliases":[],"source":"unverified"},{"name":"Carlos Domínguez","val":"","aliases":[],"source":"unverified"},{"name":"Luca de la Torre","val":"","aliases":[],"source":"unverified"},{"name":"Jonathan Bamba","val":"","aliases":[],"source":"unverified"},{"name":"Tadeo Allende","val":"","aliases":[],"source":"unverified"},{"name":"Tasio","val":"","aliases":[],"source":"unverified"},{"name":"Claudio Beauvue","val":"","aliases":[],"source":"unverified"},{"name":"Giuseppe Rossi","val":"","aliases":[],"source":"unverified"},{"name":"Theo Bongonda","val":"","aliases":[],"source":"unverified"},{"name":"Dejan Dražić","val":"","aliases":[],"source":"unverified"},{"name":"David Costas","val":"","aliases":[],"source":"unverified"},{"name":"David Juncà","val":"","aliases":[],"source":"unverified"},{"name":"Róbert Mazáň","val":"","aliases":[],"source":"unverified"},{"name":"Andrew Hjulsager","val":"","aliases":[],"source":"unverified"},{"name":"Mathias Jensen","val":"","aliases":[],"source":"unverified"},{"name":"Sofiane Boufal","val":"","aliases":[],"source":"unverified"},{"name":"Wesley Hoedt","val":"","aliases":[],"source":"unverified"},{"name":"Lucas Olaza","val":"","aliases":[],"source":"unverified"},{"name":"Bicho","val":"","aliases":[],"source":"unverified"},{"name":"Toni Rodríguez","val":"","aliases":[],"source":"unverified"},{"name":"Borja Oubiña","val":"5","aliases":[],"source":"league"},{"name":"Jonathan Vila","val":"","aliases":[],"source":"unverified"},{"name":"Roberto Lago","val":"6","aliases":[],"source":"league"},{"name":"David Català","val":"","aliases":[],"source":"unverified"},{"name":"Cristian Bustos","val":"","aliases":[],"source":"unverified"},{"name":"Natxo Insa","val":"","aliases":[],"source":"unverified"},{"name":"Enrique de Lucas","val":"","aliases":["Quique de Lucas"],"source":"unverified"},{"name":"Dani Aquino","val":"","aliases":[],"source":"unverified"},{"name":"Dimitrios Papadopoulos","val":"","aliases":[],"source":"unverified"},{"name":"Gastón Cellerino","val":"","aliases":[],"source":"unverified"},{"name":"Arturo","val":"","aliases":[],"source":"unverified"},{"name":"Antonio Núñez","val":"","aliases":[],"source":"unverified"},{"name":"Jorge Otero","val":"","aliases":[],"source":"unverified"},{"name":"Míchel Salgado","val":"","aliases":[],"source":"unverified"},{"name":"Claude Makélélé","val":"","aliases":[],"source":"unverified"},{"name":"Peter Luccin","val":"","aliases":[],"source":"unverified"},{"name":"Sylvinho","val":"","aliases":[],"source":"unverified"},{"name":"Fernando Cáceres","val":"3","aliases":[],"source":"league"},{"name":"Eduardo Berizzo","val":"","aliases":[],"source":"unverified"},{"name":"Juan Velasco","val":"","aliases":[],"source":"unverified"},{"name":"Ángel López","val":"","aliases":[],"source":"unverified"},{"name":"Giovanella","val":"","aliases":[],"source":"unverified"},{"name":"José Manuel Pinto","val":"0","aliases":[],"source":"league"},{"name":"Atilano Vecino","val":"","aliases":[],"source":"unverified"},{"name":"Vicente Álvarez","val":"","aliases":[],"source":"unverified"},{"name":"Manolo Rodríguez","val":"","aliases":[],"source":"unverified"},{"name":"Patxi Villanueva","val":"","aliases":[],"source":"unverified"},{"name":"Pepe Villar","val":"","aliases":[],"source":"unverified"},{"name":"Herminio González","val":"","aliases":[],"source":"unverified"},{"name":"Luis Villar","val":"","aliases":[],"source":"unverified"},{"name":"Talal El Karkouri","val":"","aliases":[],"source":"unverified"}]''')
REVIEW_ONLY = set(["Peixe","Agustín","Jiménez","Edu","Retamar","Mecarle","Sobrado","Juanín","Doblas","Castro","Losada","Mori","Chicha","Cerda","Azpeitia","Moisés","Mosquera","Merino","Nicha","Escobar","Elizondo","Abásolo","Polito","Germán","Téllez","Pintos","Goyarán","Del Cura","Culafic","Mercader","Cortés","Tasio","Bicho","Arturo","Manolo Rodríguez","Talal El Karkouri","Enrique de Lucas","José Manuel Pinto","Dani Aquino","Toni Rodríguez"])
CONFIRMED = json.loads(r'''{"Manuel Hermida":[113,"https://rccelta.es/equipo/actualidad/iago-aspas-alcanza-los-250-partidos-con-el-rc-celta/","verified"],"Vladimir Gudelj":[113,"https://rccelta.es/equipo/actualidad/iago-aspas-supera-la-leyenda-de-vlado-gudelj/","verified"],"Nolito":[52,"https://rccelta.es/club/actualidad/el-celtismo-se-despide-este-domingo-de-un-dos-nosos-eternas-gracias-nolito/","verified"],"Catanha":[46,"https://www.transfermarkt.pe/celta-vigo/toptorschuetzen/verein/940","manual"]}''')
HISTORY = "https://www.vigoe.es/deportes/celta/los-numeros-de-una-leyenda-el-ciclon-aspas-adelanta-a-hermidita-y-a-gudelj/"
WORLD = "https://www--worldfootball--net.c.hs-data.com/teams/te355/celta-de-vigo/records-all-time-goals/"
LEAGUE = "https://app-statbunker.statbunker.com/alltimestats/AllTimeLeadingScorers?club_id=140&comp_code=LL"
ANNEX = "https://es.wikipedia.org/wiki/Real_Club_Celta_de_Vigo"
BDF = "https://telestats.net/teams/celta-vigo/"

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
    assert re.search(r"const CATALOG_LENGTH="+str(before)+r";",html)
    club=next(c for c in clubs if "celta" in key(c["name"]))
    players=club["players"]
    initial=len(players)
    existing={}
    for p in players:
        for name in [p["name"],*(p.get("searchAliases") or [])]:
            existing.setdefault(key(name),[]).append(p)
    assert len(ROWS)==200 and len({key(r["name"]) for r in ROWS})==200
    added=matched=confirmed=new_confirmed=pending=0
    review=[]
    processed=set()
    for rank,row in enumerate(ROWS,1):
        name,val,aliases,source=row["name"],row["val"],row["aliases"],row["source"]
        original=int(val) if val.isdigit() else val or None
        url=HISTORY if source=="history" else WORLD if source=="world" else LEAGUE if source=="league" else ANNEX if source=="season" else None
        matches={id(p):p for alias in [name,*aliases] for p in existing.get(key(alias),[])}
        p=next(iter(matches.values()),None) if len(matches)==1 else None
        if len(matches)>1 or name in ("Enrique de Lucas","Peixe","José Manuel Pinto","Talal El Karkouri") or (name in REVIEW_ONLY and p is None) or (p is not None and id(p) in processed):
            review.append({"rank":rank,"name":name,"reportedGoals":original,"status":"pending_identity_or_alias","sourceUrl":url})
            continue
        accepted=name in CONFIRMED
        if accepted:
            goals,url,status=CONFIRMED[name]
            scope="official_total"
            note="Total oficial publicado por el club." if status=="verified" else "Total oficial publicado por investigación histórica; fuente secundaria."
        else:
            goals,status=original,"pending"
            scope="editorial_provisional" if source=="history" else "unverified" if source=="unverified" else "partial_competitions"
            note="Cifra histórica pendiente de resolución." if source=="history" else "Identidad y total oficial pendientes de cotejo individual." if source=="unverified" else "Registro de cobertura parcial; no equivale al total oficial."
        candidate={"reportedGoals":goals,"originalReportedGoals":original,"scope":scope,"status":status,"sourceUrl":url,"sourceTitle":"RC Celta" if status=="verified" else "Investigación histórica / estadísticas"}
        verification={"status":status,"scope":scope,"checkedAt":"2026-12-07","note":note,"sourceUrl":url,"sourceTitle":candidate["sourceTitle"]}
        if name=="Iago Aspas":
            candidate["lastClubPublishedTotal"]=220
            candidate["lastClubPublishedSource"]="https://rccelta.es/equipo/actualidad/dia-de-navidad-feliz-para-el-celtismo-iago-aspas-renueva-hasta-2026/"
            candidate["sourceUrl"]=WORLD
        if name in ("Ramón Polo","Manuel Copena","Rogelio Tapia"):
            candidate["alternateSourceUrl"]="https://mexpedia.org/index.php/Anexo%3AEstad%C3%ADsticas_del_Real_Club_Celta_de_Vigo"
        if name=="Aleksandr Mostovoy":
            candidate["scope"]="published_database_total"
            verification["scope"]="published_database_total"
            verification["note"]="Total de la base Worldfootball, pendiente de corroboración independiente."
        if p is not None:
            matched+=1
            p["editorialGoalCandidate"]=candidate
            if accepted:
                confirmed+=1
                p["clubGoals"]=goals
                p["clubGoalVerification"]=verification
                p["catalogStatus"]="Total oficial publicado" if status=="verified" else "Total histórico publicado"
            p["searchAliases"]=list(dict.fromkeys([*(p.get("searchAliases") or []),name,*aliases]))
        else:
            p={"id":f"celta-hist-{rank:03d}","name":name,"pos":"—","era":"Histórico o reciente · fechas pendientes",
                "clubGoals":goals if accepted else None,"careerGoals":None,
                "clubGoalVerification":verification,"careerGoalVerification":{"status":"not_assessed"},
                "editorialGoalCandidate":candidate,"searchAliases":aliases,
                "catalogStatus":"Total oficial publicado" if status=="verified" else "Total histórico publicado" if accepted else "Goles oficiales pendientes · "+note}
            players.append(p)
            added+=1
            confirmed+=int(accepted)
            new_confirmed+=int(accepted)
            pending+=int(not accepted)
        processed.add(id(p))
        for alias in [name,*aliases]:
            bucket=existing.setdefault(key(alias),[])
            if not any(x is p for x in bucket):
                bucket.append(p)
    total=sum(len(c["players"]) for c in clubs)
    assert total==before+added and len(players)==initial+added
    assert added+matched+len(review)==200
    assert len({p["id"] for p in players})==len(players)
    new=html[:start]+json.dumps(clubs,ensure_ascii=False,separators=(",",":")).replace("</","<\\/")+html[end:]
    new,n=re.subn(r"const CATALOG_LENGTH="+str(before)+r";",f"const CATALOG_LENGTH={total};",new)
    assert n==1
    check=json.JSONDecoder().raw_decode(new[new.index(marker)+len(marker):])[0]
    assert sum(len(c["players"]) for c in check)==total
    path.write_text(new,encoding="utf-8")
    (root/"docs"/"CELTA_PENDIENTES_IDENTIDAD.json").write_text(json.dumps(review,ensure_ascii=False,indent=2),encoding="utf-8")
    print(f"OK Celta: {added} altas, {matched} existentes, {len(review)} en revisión, {confirmed} totales publicados ({new_confirmed} nuevas), {pending} altas pendientes, {len(players)} fichas Celta, {total} fichas globales")

if __name__=="__main__":
    patch(Path(sys.argv[1]))
