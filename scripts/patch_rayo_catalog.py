#!/usr/bin/env python3
"""Rayo: preserve editorial candidates separately from verified all-competition goals."""
from pathlib import Path
import json
import re
import sys
import unicodedata

ROWS = """Potele|67|José González;José González de la Vieja
Míchel Sánchez|67|Míchel;Miguel Ángel Sánchez Muñoz
José Agustín Soto|64|Soto;José Agustín Soto García
Piti|57|Francisco Medina Luna
Antonio Illán|56|Illán;Antonio Illán Serrano
Bolo|54|Jon Pérez Bolo;Jon Andoni Pérez Alonso
Álvaro García|52|Álvaro García Rivera
Raúl de Tomás|46|Raúl de Tomás Gómez
Óscar Trejo|45|Óscar Guido Trejo
Félix Bardera|43|Felines;Félix Bardera Sierra
Guilherme de Cássio|43|Guilherme;Guilherme de Cássio Alves
Isi Palazón|38|Isaac Palazón Camacho
Sergio Pachón|35|Pachón
Adrián Embarba|35|Embarba
Luis Cembranos|33
Ignacio Bordóns|32|Bordóns
Alberto Bueno|29
Sergio Camello|29
Jorge de Frutos|29
David Aganzo|28|Aganzo
Elvir Bolić|28|Elvir Bolic
Antonio Calderón|27
Hollaus|26
Geni|26
Rubén Cano|25
José María Botella|25
Aráez|24
Juan José Collantes|24|Collantes
Iznata|24
Javi Guerra|24
Bebé|24|Tiago Manuel Dias Correia
Emiliano Armenteros|22
Roberto Peragón|22|Peragón
Onésimo Sánchez|22|Onésimo
Fernando Morena|21
Lorenzo Benito|21
Emiliano Jiménez Santos|21|Emiliano
Eliseo Salamanca Franco|21|Salamanca
Alvarito|32
Coke Andújar|20|Coke;Jorge Andújar Moreno
Diego Klimowicz|18
Francisco Javier Aguilar|18|Javier Aguilar
Miguel Albiol|18
Azcona|17
Hugo Sánchez|17
Michu|17|Miguel Pérez Cuesta
Daniel Aquino|16
Rafael García Cortés|16
Enrique Fernández Francisco|16|Francisco
Francisco Moya Gómez|16|Moya
Carlos Llorens|16
Andrija Delibašić|15|Andrija Delibasic
Manucho|15
Javi Rey|15
Toni Polster|14|Anton Polster
Rubén Castro|14
Leo Baptistão|14|Léo Baptistão;Leonardo Carrilho Baptistão
Oswaldo González|14
Óscar González|13
Miku Fedor|13|Miku;Nicolás Fedor
Jesús Landáburu|13
Santi Comesaña|13|Santiago Comesaña
Elías Benito Pozo|13
Joaquín Larrivey|12
Radamel Falcao|12|Falcao;Radamel Falcao García
José María Quevedo|12|Quevedo
Francisco Tanco|17
Mario Suárez|12
Randy Nteka|12
Florian Lejeune|12
Luis Marián Díaz|12
Raúl Tamudo|11
Manuel Canabal|11|Canabal
Alexandre Alemão|11|Alemão
Jozabed Sánchez|11|Jozabed
Sergi Guardiola|11
Andrés Martín|11
Pathé Ciss|11
Unai López|11
Feliciano Rivilla|11
Diego Costa|10-12|Diego da Silva Costa
José Ángel Pozo|10
Pablo Sanz|10
Alejandro Catena|10|A. Catena;Catena
Antonio Amaya|10
Santiago Pozo Alonso|10
Manuel Clares|9
Néstor Susaeta|9
Stjepan Andrijašević|9|Stjepan Andrijasevic
Álex Moreno|9
Lass Bangoura|9
Roberto Trashorras|9|Trashorras
Jean-François Hernández|9
Ezequiel Castillo|9
Julio Álvarez|8
Jordi de Quintana|8
Francisco Portillo Sánchez|8
Jaime Fernández Marín|8
Juan Villar|7
Leonardo Biagini|7
Antoñín|7
Fran Pérez|7
Alejandro Domínguez|7|Chori Domínguez;Alejandro Chori Domínguez
Jordi Ferrón|7
Yacine Qasmi|7
Josip Višnjić|7|Josip Visnjic
Leonardo Ulloa|6
Juan Sabas|6|Sabas
Pedro Riesco|6
Míchel Carrilero|6|Miguel Ángel Carrilero González
Patrick Ebert|6
Gaël Kakuta|6
Iñaki Azkoitia|6
Sergio Corino|6
Miguel Uceda|14
José Manuel García Castro|6
Crescencio Álvarez Ortega|6
Jonathan Viera|5
Iñigo Idiakez|5
Juanito|5
Diego Aguirre|5
Jofre Mateu|5
Pablo Gómez|5
Pedro Díaz|5
Alfonso Espino|5|Pacha Espino
Andrei Rațiu|5|Andrei Ratiu
Fran García|5
José María Movilla|5|Movilla
Ángel Alcázar|5
Óscar Valentín|5
Jesús Diego Cota|5|Cota
José Luis Salcedo Nieto|5
Ximo Enguix|5
Francisco Javier Díez Valentín|5|Díez
Ángel Luis Morón Romero|13
Rubén Omar Favret|5|Favret
Tito|5|Roberto Román Triguero
Rubén Rochina|4
Juan Ramón López Muñiz|4|Muñiz
Esteban Saveljich|4
Raúl Baena|4
Abdul Mumin|3
Pablo Hernández|3
Alejandro Gálvez|3
Iago Falqué|3
Álvaro Medrán|3
Franco Vázquez|3
Luis Advíncula|3
Eduardo Estíbariz|3
Ricardo Perdomo|3
Juan Ramón Comas|3
Mauricio Rey Moreno|3|Mauri
Pepe Mejías|3
Manuel Peñalva|3
Antonino Domínguez Barco|3|Nino
Moisés Arteaga|3
Josemi López|3
Borja García|3
Edu Albacar|3
Eduardo Rodríguez|3
Antonio Orejuela|3
Dmitri Radchenko|3|Dmitri Radchenko
David Cubillo|3
Juan Gabriel Martín Arranz|3
Joaquín Enrique González Robles|3
Francisco Ramón Mate Rodríguez|3|Mate;Maté
Diego Torres|3
Saúl Ñíguez|2
José Carlos Fernández|2|José Carlos
Nery Castillo|2
Nobel Mendy|2
Zé Castro|2
Diego Llorente|2
Pep Chavarría|2
Hélder Baptista|2
Diego Mainz|2
Salvador Funet Sardina|2
Alejandro Arribas|2
José María Avizanda Glaría|2|Flaco
Emiliano Velázquez|2
Santiago Bartolomé Rial|2|Rial
Roberto Barbero Sánchez|2|Roberto
Miguel Hernández|2
Máximo Hernández|1
Iván Balliu|1
David Cobeño|1|Cobeño
Javi Fuego|1
José Manuel Casado|1|Casado
Iriney Santos|1|Iriney
Nacho Martínez|1
José Antonio Dorado|1|Chechu Dorado
Abdoulaye Ba|1
Adrià Pedrosa|1
Kike Pérez|1
Anaitz Arbilla|1
Jorge Morcillo|1
Mikel Labaka|1
Sergio Koke|1|Koke
Alberto Perea|1
Emiliano Insúa|1"""
HISTORY = "https://pasionporelrayo.com/maximos-goleadores-historicos-del-rayo-vallecano/"
ANNEX = "https://es.wikipedia.org/wiki/Anexo:Máximos_goleadores_del_Rayo_Vallecano_de_Madrid"
BDF = "https://www.bdfutbol.com/es/e/egols5.html"
AS = "https://as.com/futbol/fotorrelato/las-estrellas-que-han-jugado-en-el-rayo-vallecano-f202605-f/"
EFE = "https://www.mundodeportivo.com/futbol/rayo-vallecano/20210914/1001688129/cunningham-falcao-estrellas-gol-rayo-vallecano.html"
SER = "https://cadenaser.com/nacional/2026/05/17/oscar-trejo-se-despide-de-vallecas-cadena-ser/"
TRANSFER = "https://www.transfermarkt.es/rayo-vallecano/toptorschuetzen/verein/367"
COBENO = "https://as.com/futbol/cobeno-y-su-gol-al-elche-antes-mis-hijos-lo-veian-un-monton-en-youtube-n/"
# Published career totals for the first team, excluding partial league-only figures.
CONFIRMED = {
    "Potele": (67,HISTORY,ANNEX), "Míchel Sánchez": (67,HISTORY,ANNEX),
    "José Agustín Soto": (64,HISTORY,ANNEX), "Piti": (57,HISTORY,ANNEX),
    "Antonio Illán": (56,HISTORY,ANNEX), "Bolo": (54,HISTORY,ANNEX),
    "Raúl de Tomás": (46,HISTORY,TRANSFER), "Óscar Trejo": (45,SER,TRANSFER),
    "Félix Bardera": (43,HISTORY,ANNEX), "Guilherme de Cássio": (43,HISTORY,EFE),
    "Radamel Falcao": (12,AS,TRANSFER), "Diego Costa": (10,AS,EFE),
    "David Cobeño": (1,COBENO,BDF),
    "Emiliano Jiménez Santos": (31,"https://www.rprengel.de/e/egols5.html?col=gols&sort=desc",ANNEX),
    "Enrique Fernández Francisco": (31,BDF,ANNEX),
}
# Incomplete identities stay in review rather than creating potentially duplicate players.
REVIEW_ONLY = {"Juanito"}
IDENTIFIED = {
    "Francisco Moya Gómez": (17,"https://www.rprengel.de/e/egols5.html?col=hd&sort=desc"),
    "Eliseo Salamanca Franco": (21,BDF),
    "Francisco Javier Díez Valentín": (6,"https://www.rprengel.de/e/egols5.html?col=pgols&sort=desc"),
    "Rubén Omar Favret": (9,BDF),
    "Antonino Domínguez Barco": (None,"https://www.bdfutbol.com/t/t1958-595.html?t=plantilla"),
    "Francisco Ramón Mate Rodríguez": (8,BDF),
    "José María Avizanda Glaría": (2,"https://quickersports.com/football/encyclopaedia/played-for/rayo-vallecano?hl=es"),
    "Santiago Bartolomé Rial": (None,"https://www.bdfutbol.com/es/j/j5113.html"),
    "Roberto Barbero Sánchez": (2,"https://www.soccerdbdata.com/?ts=9039&view=xteam"),
    "Mauricio Rey Moreno": (8,"https://www.bdfutbol.com/e/elig5.html"),
}
CONFLICTS = {
    "Dmitri Radchenko": ([1,3],EFE,"https://es.besoccer.com/jugador/trayectoria/radchenko-258475"),
    "Toni Polster": ([14,15],EFE,BDF),
    "Fernando Morena": ([20,21],EFE,BDF),
    "Álvaro García": ([50,51,52],HISTORY,"https://as.com/futbol/primera/alvaro-rey-de-vallecas-f202612-n/"),
}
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
    assert before==6994,before
    club=next(c for c in clubs if c["id"]=="hist_rayo_vallecano")
    players=club["players"]
    assert len(players)==51,len(players)
    existing={}
    for p in players:
        for name in [p["name"],*(p.get("searchAliases") or [])]:
            existing.setdefault(key(name),p)
    rows=[line.split("|") for line in ROWS.splitlines()]
    assert len(rows)==200 and len({key(r[0]) for r in rows})==200
    added=matched=confirmed=pending=0
    review=[]
    processed=set()
    for rank,row in enumerate(rows,1):
        name,value=row[:2]
        aliases=row[2].split(";") if len(row)>2 else []
        original=int(value) if value.isdigit() else value
        matches={id(existing[k]):existing[k] for k in [key(n) for n in [name,*aliases]] if k in existing}
        assert len(matches)<=1,(name,[p["name"] for p in matches.values()])
        p=next(iter(matches.values()),None)
        if name in REVIEW_ONLY and p is None:
            review.append({"rank":rank,"name":name,"reportedGoals":original,"status":"pending_identity","sourceForReview":BDF})
            continue
        accepted=name in CONFIRMED
        if accepted:
            goals,url,alt=CONFIRMED[name]
            scope,status,note="official_total","manual","Total del primer equipo contrastado en fuentes publicadas; no certificado por el club."
        elif name in CONFLICTS:
            goals,url,alt=CONFLICTS[name]
            scope,status,note="conflicting_totals","pending","Cifras discrepantes o de fechas distintas; no activar un nuevo total."
        elif name in IDENTIFIED:
            partial,url=IDENTIFIED[name]
            goals,alt=original if partial is None else partial,None
            scope,status,note="partial_competitions","pending","Identidad contrastada; cifra de cobertura parcial o pendiente de cotejo."
        else:
            goals,url,alt=original,None,None
            scope,status,note="editorial_provisional","pending","Recopilación anterior; falta cotejo individual de identidad, etapa y goles oficiales."
        candidate={"reportedGoals":goals,"originalReportedGoals":original,"scope":scope,"status":status,"sourceTitle":"Fuentes estadísticas y prensa" if url else "Recopilación editorial del 07/12/2026"}
        verification={"status":status,"scope":scope,"checkedAt":"2026-12-07","note":note,"sourceTitle":candidate["sourceTitle"]}
        if url:
            candidate["sourceUrl"]=url
            verification["sourceUrl"]=url
        if alt:
            candidate["alternateSourceUrl"]=alt
        if p is not None:
            assert id(p) not in processed,(name,p["name"])
            matched+=1
            p["editorialGoalCandidate"]=candidate
            if accepted:
                confirmed+=1
                p["clubGoals"]=goals
                p["clubGoalVerification"]=verification
                p["catalogStatus"]="Total histórico contrastado"
            p["searchAliases"]=list(dict.fromkeys([*(p.get("searchAliases") or []),name,*aliases]))
        else:
            p={"id":f"rayo-hist-{rank:03d}","name":name,"pos":"—","era":"Histórico o reciente · fechas pendientes",
               "clubGoals":goals if accepted else None,"careerGoals":None,
               "clubGoalVerification":verification,"careerGoalVerification":{"status":"not_assessed"},
               "editorialGoalCandidate":candidate,"searchAliases":aliases,
               "catalogStatus":"Total histórico contrastado" if accepted else "Goles oficiales pendientes · "+note}
            players.append(p)
            added+=1
            confirmed+=int(accepted)
            pending+=int(not accepted)
        processed.add(id(p))
        for alias in [name,*aliases]:
            existing.setdefault(key(alias),p)
    total=sum(len(c["players"]) for c in clubs)
    assert (added,matched,len(review),total)==(171,28,1,7165),(added,matched,len(review),total)
    assert added+matched+len(review)==200
    assert len({p["id"] for p in players})==len(players)
    new=html[:start]+json.dumps(clubs,ensure_ascii=False,separators=(",",":")).replace("</","<\\/")+html[end:]
    new,n=re.subn(r"const CATALOG_LENGTH=6994;",f"const CATALOG_LENGTH={total};",new)
    assert n==1
    check=json.JSONDecoder().raw_decode(new[new.index(marker)+len(marker):])[0]
    assert sum(len(c["players"]) for c in check)==total
    path.write_text(new,encoding="utf-8")
    (root/"docs"/"RAYO_PENDIENTES_IDENTIDAD.json").write_text(json.dumps(review,ensure_ascii=False,indent=2),encoding="utf-8")
    print(f"OK Rayo: {added} altas, {matched} existentes, {len(review)} en revisión, {confirmed} totales contrastados, {pending} altas pendientes, {total} fichas")

if __name__=="__main__":
    patch(Path(sys.argv[1]))
