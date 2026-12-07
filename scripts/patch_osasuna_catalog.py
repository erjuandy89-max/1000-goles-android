#!/usr/bin/env python3
"""Osasuna: retain 200 editorial candidates and distinguish official totals from partial data."""
from pathlib import Path
import json
import re
import sys
import unicodedata

ROWS = """Julián Vergara|240-260|Vergara
José Manuel Echeverría|107-140|José Manuel Echeverría Salaverría;Echeverría
Sabino Andonegui|127-133|Andonegui
Juan Jesús Ostívar|116|Ostívar
Patxi Iriguíbel|103-105|Iriguíbel
Ante Budimir|100|A. Budimir
José Ángel Ziganda|63|Cuco Ziganda;Ziganda
Jan Urban|58
Iván Rosado|37
John Aloisi|34
Walter Pandiani|31
Patxi Puñal|29|Francisco Puñal
Pierre Webó|27
Valdo Lopes|23|Valdo
Savo Milošević|22
Roberto Torres|57
Enrique Martín Monreal|34|Martín Monreal
Rubén García|32
Javad Nekounam|30
Patxi Rípodas|28
Miguel Ángel Sola|27
Nino|27|Juan Francisco Martínez Modesto
Chimy Ávila|23|Ezequiel Ávila
Kike Sola|19|Enrique Sola
Oriol Riera|17
Juan Villar|15
Raúl García Escudero|14|Raúl García
Oier Sanjurjo|14|Oier
David García|13
Xisco Jiménez|13|Xisco
Miguel Flaño|12
Kike Barja|12
Kenan Kodro|12
Álvaro Cejudo|11
Dady Fernandes|11|Dady
Unai García|11
Sergio León|10
Fran Mérida|10
Jaroslav Plašil|9
Carlos Aranda|9
Juanfran Torres|9
Krisztián Vadócz|9
César Cruchaga|9
Masoud Shojaei|8
Jon Moncayola|7|J. Moncayola
Emiliano Armenteros|7
Kike García|7
Ibrahima Baldé|7
Javier Camuñas|7
Lucas Torró|7
David Rodríguez|7
Miguel de las Cuevas|7
Aimar Oroz|6
Moi Gómez|6
Víctor Muñoz|6
Dejan Lekić|6
Mikel Merino|6
Enric Gallego|6
Jonathan Calleri|5
Brandon Thomas|5
Facundo Roncaglia|5
Íñigo Pérez|5
Raoul Loé|5
Roberto Ibáñez|5
Alejandro Catena|5|A. Catena;Catena
Darko Brašanac|4
Aridane Hernández|4
Álex Berenguer|4
Matej Pučko|4
Quique González|4
Ez Abde|4
Iker Muñoz|4
José Arnáiz|4
Lolo|4|Manuel Ortiz Toribio
Alejandro Arribas|3
Javier Acuña|3
Roland Lamah|3
Adrián López|3
Héctor Font|3
Javier Portillo|3
Carlos Vela|3
Abel Bretones|3
Javier Flaño|3
Marc Cardona|3
Urko Vera|3
Javi García|2
Roversio|2
Enzo Boyomo|2
Nacho Monreal|2
Fernando Soriano|2
Javi Martínez Calvo|2
Jhon Mondragón|2
Borja Lasso|2
Carlos Clerc|2
Manuel Onwu|2
Nikola Vujadinović|2
Sebas Coris|2
Aitor Buñuel|1
David Timor|1
Francisco Silva|1
Paco Bienzobas|10
Julio Iturralde|8
Catachú|6
José Glaría|11|José Glaría Jordán;Glaría I
Pablo Recalde|18
Adolfo Marañón|25
José Luis Areta|21
Enrique Cerdán|12
Alberto Albístegui|14
Isidro Esquisabel|2
Serafín|2
Miguel Chapela|9
Hormaeche|19
Enrique Silvestre|10
Maxi Rodríguez (años 60)|5
Fernando Serena|10
Antonio Iznata|3
José María Zamacona|3
Carlos García|1
Eloy|1
Ignacio Beitia|1
Francisco Javier Bayona|10
Dioni (años 80)|4
José María Lumbreras|2
Juan Emilio Macua|1
Clemente Iriarte|1
Julio Pejenaute|4
Julián Serrano|1
Eugenio Bustingorri|9
Jon Andoni Goikoetxea|12|Goikoetxea
Javier Castañeda|1
Iñaki Ibáñez|2
Jesús Orejuela|4
Benito|1
Michael Pedersen|1
Jacek Ziober|10
Javi Luke|3
Ángel Miguel Merino|13
Martín Domínguez|5
Javi Sánchez Jara|3
César Palacios|1
Thomas Christiansen|1
Predrag Spasić|3
José Mari|3
Txomin Larrainzar|1
Francisco Madariaga|9
Pauet|5
Jesús María Echeverría|5
José Vila|7
Alfonso Navarro|3
Aquilino Blanco|2
Sebastián Fustero|2
José Ignacio Zubeldia|2
Francisco Glaría|3|Francisco Glaría Jordán
Pedro Onaíndia|2
Félix Tere|1
Manuel González|2
Félix Ruiz|14
Antonio Sánchez|2
Enrique Pachín|1|Pachín
Andrés Manceñido|3
Ignacio Zoco|4
José Antonio Soroa|1
Josep Fusté|10
Luis Ribada|6
Chechu|2
Santiago Esparza|2
Jaime Arechavaleta|1
José Luis Sarabia|2
Michael Robinson|5
Pizo Gómez|7
Andrés Sabido|1
Pedro Arozarena|1
Cholo|8
Iñigo Larrainzar|6
Álex Fernández|5
Mariano Armentano|6
Sabino Sánchez|3
Leonel Gancedo|2
José Manuel Mateo|2
Gerardo García|2
Alfredo Sánchez|1
Alfonso Vera|1
Francisco Jusué|1
José Manuel Yanguas|1
Richard Morales|9|Chengue Morales
Moha|3
Juanma Ortiz|2
David López|6|David López Moreno
Iñaki Muñoz|6
Pablo García|1
Roberto Soldado|11
Carlos Cuéllar|1
Goran Čaušić|1
Miguel Olavide|1
Roman Kosecki|8
Albert Aguilà|7
José Javier Pascual|2
Pepín Salcedo|2
Roberto Elvira|2"""
CONFIRMED = json.loads(r'''{"Sabino Andonegui":[127,"https://www.osasuna.es/anos-50","verified"],"Ante Budimir":[100,"https://www.osasuna.es/camiseta-budimir-100goles-osasuna","verified"],"José Ángel Ziganda":[63,"https://as.com/futbol/primera/ziganda-el-madrid-no-le-ha-cogido-el-pulso-a-la-temporada-n/","manual"],"Jan Urban":[58,"https://www.noticiasdenavarra.com/osasuna/2022/10/22/budimir-empieza-6145623.html","manual"],"Roberto Torres":[60,"https://www.noticiasdenavarra.com/osasuna/2023/01/01/roberto-torres-despide-osasuna-arropado-6326199.amp.html","manual"],"Juan Jesús Ostívar":[116,"https://www.diariodenavarra.es/noticias/deportes/futbol/osasuna/2026/12/06/leyenda-budimir-llega-100-goles-osasuna-844962-32.html","manual"],"Pierre Webó":[27,"https://www.noticiasdenavarra.com/osasuna/2022/10/22/budimir-empieza-6145623.html","manual"],"Javad Nekounam":[31,"https://www.noticiasdenavarra.com/osasuna/2022/10/22/budimir-empieza-6145623.html","manual"]}''')
REVIEW_ONLY = set(["Serafín","Hormaeche","Maxi Rodríguez (años 60)","Carlos García","Eloy","Dioni (años 80)","Benito","José Mari","Pauet","Chechu","Cholo","Manuel González","Antonio Sánchez","Álex Fernández","Gerardo García","Javi García","Jhon Mondragón","Miguel Ángel Sola","Jesús María Echeverría"])
HISTORY = "https://www.diariodenavarra.es/noticias/deportes/futbol/osasuna/2026/12/06/leyenda-budimir-llega-100-goles-osasuna-844962-32.html"
LEAGUE = "https://telestats.net/teams/osasuna/"
ARCHIVE = "https://www.bdfutbol.com/e/e2a27.html"
ANNEX = "https://mexpedia.org/index.php/Anexo%3AEstad%C3%ADsticas_del_Club_Atl%C3%A9tico_Osasuna"
CONFLICTS = {"Julián Vergara":[170,187,"240-260"],"José Manuel Echeverría":[107,140],"Patxi Iriguíbel":[103,105]}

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
    club=next(c for c in clubs if c["id"]=="hist_ca_osasuna")
    players=club["players"]
    initial=len(players)
    removed=0
    # Consolidate only explicitly identified aliases already present in this club.
    for names in [("Kike Sola","Enrique Sola"),("Alejandro Catena","A. Catena","Catena")]:
        group=[p for p in players if key(p["name"]) in {key(n) for n in names}]
        if len(group)<2:
            continue
        canonical=max(group,key=lambda p:p.get("clubGoals") if isinstance(p.get("clubGoals"),int) else -1)
        for dup in group:
            if dup is canonical:
                continue
            canonical["legacyDuplicateIds"]=list(dict.fromkeys([*(canonical.get("legacyDuplicateIds") or []),dup["id"]]))
            canonical["searchAliases"]=list(dict.fromkeys([*(canonical.get("searchAliases") or []),dup["name"],*(dup.get("searchAliases") or [])]))
            players.remove(dup)
            removed+=1
        canonical["searchAliases"]=list(dict.fromkeys([*(canonical.get("searchAliases") or []),*names]))
    existing={}
    for p in players:
        for name in [p["name"],*(p.get("searchAliases") or [])]:
            existing.setdefault(key(name),p)
    rows=[line.split("|") for line in ROWS.splitlines()]
    assert len(rows)==200 and len({key(r[0]) for r in rows})==200
    added=matched=confirmed=pending=new_confirmed=0
    review=[]
    processed=set()
    for rank,row in enumerate(rows,1):
        name,val=row[:2]
        aliases=row[2].split(";") if len(row)>2 else []
        original=int(val) if val.isdigit() else val
        matches={id(existing[k]):existing[k] for k in [key(n) for n in [name,*aliases]] if k in existing}
        p=next(iter(matches.values()),None) if len(matches)==1 else None
        if len(matches)>1 or (name in REVIEW_ONLY and p is None) or (p is not None and id(p) in processed):
            review.append({"rank":rank,"name":name,"reportedGoals":original,"aliases":aliases,"status":"pending_identity_or_alias","sourceForReview":ARCHIVE})
            continue
        accepted=name in CONFIRMED
        if accepted:
            goals,url,status=CONFIRMED[name]
            scope="official_total"
            note="Total oficial publicado por el club." if status=="verified" else "Total del primer equipo publicado por prensa; no certificado por el club."
        elif name in CONFLICTS:
            goals,url,status=CONFLICTS[name],HISTORY,"pending"
            scope,note="conflicting_historical_totals","Distintas coberturas históricas; no se asigna un total."
        else:
            goals,url,status=original,None,"pending"
            scope,note="editorial_provisional","Cifra recopilada anteriormente; identidad, etapa y total oficial pendientes de cotejo individual."
        candidate={"reportedGoals":goals,"originalReportedGoals":original,"scope":scope,"status":status,"sourceTitle":"CA Osasuna" if status=="verified" else "Prensa histórica" if url else "Recopilación editorial del 07/12/2026"}
        verification={"status":status,"scope":scope,"checkedAt":"2026-12-07","note":note,"sourceTitle":candidate["sourceTitle"]}
        if url:
            candidate["sourceUrl"]=url
            verification["sourceUrl"]=url
        else:
            candidate["sourceForReview"]=LEAGUE if rank<=100 else ARCHIVE
        if name=="Sabino Andonegui":
            candidate["alternateReportedGoals"]=133
            candidate["alternateSourceUrl"]=HISTORY
        if p is not None:
            matched+=1
            p["editorialGoalCandidate"]=candidate
            if accepted:
                confirmed+=1
                p["clubGoals"]=goals
                p["clubGoalVerification"]=verification
                p["catalogStatus"]="Total oficial publicado" if status=="verified" else "Total histórico publicado en prensa"
            p["searchAliases"]=list(dict.fromkeys([*(p.get("searchAliases") or []),name,*aliases]))
        else:
            p={"id":f"osasuna-hist-{rank:03d}","name":name,"pos":"—","era":"Histórico o reciente · fechas pendientes",
                "clubGoals":goals if accepted else None,"careerGoals":None,
                "clubGoalVerification":verification,"careerGoalVerification":{"status":"not_assessed"},
                "editorialGoalCandidate":candidate,"searchAliases":aliases,
                "catalogStatus":"Total oficial publicado" if status=="verified" else "Total histórico publicado en prensa" if accepted else "Goles oficiales pendientes · "+note}
            players.append(p)
            added+=1
            confirmed+=int(accepted)
            new_confirmed+=int(accepted)
            pending+=int(not accepted)
        processed.add(id(p))
        for alias in [name,*aliases]:
            existing.setdefault(key(alias),p)
    total=sum(len(c["players"]) for c in clubs)
    assert total==before-removed+added and len(players)==initial-removed+added
    assert added+matched+len(review)==200
    assert len({p["id"] for p in players})==len(players)
    new=html[:start]+json.dumps(clubs,ensure_ascii=False,separators=(",",":")).replace("</","<\\/")+html[end:]
    new,n=re.subn(r"const CATALOG_LENGTH="+str(before)+r";",f"const CATALOG_LENGTH={total};",new)
    assert n==1
    check=json.JSONDecoder().raw_decode(new[new.index(marker)+len(marker):])[0]
    assert sum(len(c["players"]) for c in check)==total
    path.write_text(new,encoding="utf-8")
    (root/"docs"/"OSASUNA_PENDIENTES_IDENTIDAD.json").write_text(json.dumps(review,ensure_ascii=False,indent=2),encoding="utf-8")
    print(f"OK Osasuna: {added} altas, {matched} existentes, {len(review)} en revisión, {removed} duplicados previos, {confirmed} totales publicados ({new_confirmed} nuevas fichas), {pending} altas pendientes, {len(players)} fichas Osasuna, {total} fichas globales")

if __name__=="__main__":
    patch(Path(sys.argv[1]))
