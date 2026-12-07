#!/usr/bin/env python3
"""Alavés: register sourced candidates, never use partial goals as totals."""
from pathlib import Path
import json
import re
import sys
import unicodedata

ROWS = json.loads(r'''[{"name":"Manuel Serrano","val":"67","aliases":["Manolo Serrano"],"source":"history"},{"name":"Julio Remacha","val":"59","aliases":["Remacha","Julio Aznar Remacha"],"source":"history"},{"name":"Vicente Echeandía","val":"56","aliases":["Echeandía","Vicente Arregui Echeandía"],"source":"history"},{"name":"Rubén Navarro","val":"52","aliases":[],"source":"history"},{"name":"Manuel Olivares","val":"50","aliases":["Manolo Olivares","Manuel Olivares Lapeña","Olivares"],"source":"history"},{"name":"Eliseo Salamanca","val":"44","aliases":["Salamanca"],"source":"history"},{"name":"José Antonio Hormaeche","val":"40","aliases":["Hormaeche","José Antonio Chopitea Hormaeche"],"source":"history"},{"name":"Javi Moreno","val":"38-39","aliases":["Javier Moreno","Javier Moreno Valera"],"source":"history"},{"name":"Baltasar Albéniz","val":"38","aliases":["Albéniz"],"source":"history"},{"name":"Joselu Mato","val":"36","aliases":["Joselu"],"source":"history"},{"name":"Pablo Gómez","val":"33","aliases":[],"source":"history"},{"name":"Borja Viguera","val":"46","aliases":["Viguera"],"source":"database"},{"name":"Magno Mocelin","val":"28","aliases":["Magno"],"source":"database"},{"name":"Iván Alonso","val":"26","aliases":[],"source":"database"},{"name":"Rodolfo Bodipo","val":"24","aliases":["Bodipo"],"source":"database"},{"name":"Toni Martínez","val":"24","aliases":["Antonio Martínez López"],"source":"database"},{"name":"Jito","val":"23","aliases":["Juan José Carricondo Pérez"],"source":"database"},{"name":"Martín Astudillo","val":"22","aliases":["Astudillo"],"source":"database"},{"name":"Luis Rioja","val":"22","aliases":[],"source":"database"},{"name":"Eugenio Suárez Santos","val":"22","aliases":["Geni"],"source":"database","identityUrl":"https://centenario.alaves.com/jugadores/"},{"name":"Nenê","val":"21","aliases":[],"source":"database"},{"name":"Lucas Boyé","val":"19","aliases":[],"source":"database"},{"name":"Quique de Lucas","val":"19","aliases":["Enrique de Lucas","De Lucas"],"source":"database"},{"name":"Manu Barreiro","val":"18","aliases":[],"source":"database"},{"name":"Kike García","val":"18","aliases":[],"source":"database"},{"name":"Miguel Echaniz","val":"18","aliases":["Echániz"],"source":"database"},{"name":"Manuel Alejandro García Sánchez","val":"19","aliases":["Manu García"],"source":"database","identityUrl":"https://manugarcia19.com/la-despedida/"},{"name":"Wilson Jones","val":"17","aliases":[],"source":"database"},{"name":"Sendoa Agirre","val":"17","aliases":["Sendoa"],"source":"database"},{"name":"Carlos Vicente","val":"17","aliases":[],"source":"database"},{"name":"Ibai Gómez","val":"17","aliases":[],"source":"database"},{"name":"John Aloisi","val":"16","aliases":[],"source":"database"},{"name":"Lucas Pérez","val":"15","aliases":[],"source":"database"},{"name":"Édgar Méndez","val":"15","aliases":[],"source":"database"},{"name":"Munir El Haddadi","val":"14","aliases":["Munir"],"source":"database"},{"name":"Julio Salinas","val":"12","aliases":[],"source":"database"},{"name":"Gaizka Toquero","val":"12","aliases":["Toquero"],"source":"database"},{"name":"Daniel García Rodríguez","val":"12","aliases":["Toti"],"source":"database","identityUrl":"https://centenario.alaves.com/jugadores/?orderby=q"},{"name":"Rubén Sobrino","val":"12","aliases":[],"source":"database"},{"name":"Toni Moral","val":"12","aliases":[],"source":"database"},{"name":"Víctor Laguardia","val":"12","aliases":["Laguardia"],"source":"database"},{"name":"David Aganzo","val":"11","aliases":[],"source":"database"},{"name":"Jordi Cruyff","val":"11","aliases":[],"source":"database"},{"name":"Primi Ruiz","val":"10","aliases":[],"source":"database"},{"name":"Julián Cerdà Vicente","val":"10","aliases":["Juli"],"source":"database","identityUrl":"https://centenario.alaves.com/jugadores/"},{"name":"José Antonio Ucelay","val":"9","aliases":[],"source":"database"},{"name":"Mariano Díaz","val":"9","aliases":["Mariano"],"source":"database"},{"name":"Jonathan Calleri","val":"9","aliases":[],"source":"database"},{"name":"Javi Guerra","val":"9","aliases":[],"source":"database"},{"name":"Ion Vélez","val":"9","aliases":[],"source":"database"},{"name":"John Guidetti","val":"9","aliases":[],"source":"database"},{"name":"Jurica Vučko","val":"9","aliases":[],"source":"database"},{"name":"Nahuel Tenaglia","val":"9","aliases":["N. Tenaglia"],"source":"database"},{"name":"Irureta","val":"8","aliases":[],"source":"database"},{"name":"Samu Aghehowa","val":"8","aliases":["Samu Omorodion"],"source":"database"},{"name":"Christian Santos","val":"8","aliases":[],"source":"database"},{"name":"Mamadou Sylla","val":"8","aliases":[],"source":"database"},{"name":"Deyverson","val":"8","aliases":[],"source":"database"},{"name":"Cosmin Contra","val":"8","aliases":[],"source":"database"},{"name":"Pablo Casar","val":"8","aliases":[],"source":"database"},{"name":"Abde Rebbach","val":"8","aliases":["Abderrahmane Rebbach"],"source":"database"},{"name":"Raúl García Carnero","val":"8","aliases":[],"source":"database"},{"name":"Ibon Begoña","val":"8","aliases":[],"source":"database"},{"name":"Fernando Sañudo","val":"7","aliases":[],"source":"database"},{"name":"Gerard López","val":"7","aliases":[],"source":"database"},{"name":"Arthur","val":"7","aliases":[],"source":"database"},{"name":"Asier Villalibre","val":"7","aliases":[],"source":"database"},{"name":"Xeber Alkain","val":"7","aliases":[],"source":"database"},{"name":"Kiko","val":"7","aliases":[],"source":"database"},{"name":"Óscar Azkoitia","val":"7","aliases":[],"source":"database"},{"name":"Llorens","val":"7","aliases":[],"source":"database"},{"name":"Hermes Desio","val":"7","aliases":[],"source":"database"},{"name":"Edu Alonso","val":"7","aliases":[],"source":"database"},{"name":"Óscar Téllez","val":"7","aliases":[],"source":"database"},{"name":"Adrian Ilie","val":"6","aliases":[],"source":"database"},{"name":"Pape Thiaw","val":"6","aliases":[],"source":"database"},{"name":"Fabricio Coloccini","val":"6","aliases":[],"source":"database"},{"name":"Simón Lecue","val":"6","aliases":[],"source":"database"},{"name":"Ivan Tomić","val":"6","aliases":[],"source":"database"},{"name":"Carlos Protesoni","val":"6","aliases":["Carlos Benavídez","Carlos Nahuel Benavídez Protesoni","C. Protesoni","C. Benavídez","Protesoni"],"source":"database"},{"name":"Delfí Geli","val":"6","aliases":[],"source":"database"},{"name":"Jon Guridi","val":"6","aliases":[],"source":"database"},{"name":"Gonzalo Escalante","val":"5","aliases":[],"source":"database"},{"name":"Juan Epitié","val":"5","aliases":[],"source":"database"},{"name":"Ranko Despotović","val":"5","aliases":[],"source":"database"},{"name":"Joan Jordán","val":"5","aliases":[],"source":"database"},{"name":"Borja Bastón","val":"5","aliases":[],"source":"database"},{"name":"Bartholomew Ogbeche","val":"5","aliases":[],"source":"database"},{"name":"Meho Kodro","val":"5","aliases":[],"source":"database"},{"name":"Manuel Canabal","val":"5","aliases":[],"source":"database"},{"name":"Guzmán Casaseca","val":"5","aliases":[],"source":"database"},{"name":"Jony Rodríguez","val":"5","aliases":["Jony"],"source":"database"},{"name":"Sívori","val":"5","aliases":[],"source":"database"},{"name":"Miguel Antonio Ibarra","val":"5","aliases":[],"source":"database"},{"name":"Miguel","val":"5","aliases":[],"source":"database"},{"name":"Kiko Femenía","val":"5","aliases":[],"source":"database"},{"name":"Pere Pons","val":"5","aliases":[],"source":"database"},{"name":"Héctor Carpintero","val":"5","aliases":[],"source":"database"},{"name":"Roberto Turiel","val":"5","aliases":[],"source":"database"},{"name":"Tomás Pina","val":"5","aliases":[],"source":"database"},{"name":"Antonio Karmona","val":"5","aliases":[],"source":"database"},{"name":"Ermedin Demirović","val":"4","aliases":[],"source":"database"},{"name":"Emilio Arbaizar","val":"4","aliases":[],"source":"database"},{"name":"Gabri Gómez","val":"4","aliases":[],"source":"database"},{"name":"Igor Martínez","val":"4","aliases":[],"source":"database"},{"name":"Jiří Jarošík","val":"4","aliases":[],"source":"database"},{"name":"Rodrigo Ely","val":"5","aliases":[],"source":"database"},{"name":"Enrique Bolado","val":"2","aliases":[],"source":"archive"},{"name":"Vicente Elorriaga","val":"2","aliases":[],"source":"archive"},{"name":"Alfredo Contrasta","val":"2","aliases":[],"source":"archive"},{"name":"Juan Gorospe","val":"5","aliases":[],"source":"archive"},{"name":"Kaiku","val":"1","aliases":[],"source":"archive"},{"name":"Francisco Javier Erdocia","val":"3","aliases":[],"source":"archive"},{"name":"José María Erezuma","val":"5","aliases":[],"source":"archive"},{"name":"Cándido Urretavizcaya","val":"3","aliases":[],"source":"archive"},{"name":"David López (años 30)","val":"2","aliases":[],"source":"archive"},{"name":"Ricardo Undabarrena","val":"2","aliases":[],"source":"archive"},{"name":"Euskalduna","val":"1","aliases":[],"source":"archive"},{"name":"Jesús Sarmentón","val":"1","aliases":[],"source":"archive"},{"name":"Juanito (años 30)","val":"3","aliases":[],"source":"archive"},{"name":"Víctor Olano","val":"2","aliases":[],"source":"archive"},{"name":"Paco (años 30)","val":"2","aliases":[],"source":"archive"},{"name":"Fernando Aramburu (años 30)","val":"2","aliases":[],"source":"archive"},{"name":"Román Ibarraran","val":"2","aliases":[],"source":"archive"},{"name":"José Trillo","val":"1","aliases":[],"source":"archive"},{"name":"Alejandro Jáuregui","val":"1","aliases":[],"source":"archive"},{"name":"Jacinto Crespo","val":"1","aliases":[],"source":"archive"},{"name":"Juan Quincoces","val":"1","aliases":[],"source":"archive"},{"name":"José Ignacio Murúa","val":"1","aliases":[],"source":"archive"},{"name":"Megino","val":"1","aliases":[],"source":"archive"},{"name":"Jorge Valdano","val":"21","aliases":[],"source":"archive"},{"name":"Juan Señor","val":"17","aliases":[],"source":"archive"},{"name":"José Luis Pinedo Urrecho","val":"13","aliases":["Urrecho"],"source":"archive","identityUrl":"https://www.soccerdbdata.com/?ts=9040&view=xteam"},{"name":"Ibón Múgica Amuchástegui","val":"12","aliases":["Amuchástegui"],"source":"archive","identityUrl":"https://www.soccerdbdata.com/?ts=9040&view=xteam"},{"name":"Dacosta","val":"1","aliases":[],"source":"archive"},{"name":"Iñaki Berruet Mitxelena","val":"1","aliases":["Berruet"],"source":"archive","identityUrl":"https://quickersports.com/football/encyclopaedia/from/spain/deportivo-alaves?hl=es"},{"name":"Ángel Luis Camacho","val":"1","aliases":[],"source":"archive"},{"name":"Pedro Riesco","val":"5","aliases":[],"source":"archive"},{"name":"Calderón (2008/09)","val":"1","aliases":[],"source":"archive"},{"name":"Edu Albacar","val":"3","aliases":[],"source":"archive"},{"name":"Emilio Sánchez","val":"3","aliases":[],"source":"archive"},{"name":"Garitano","val":"2","aliases":[],"source":"archive"},{"name":"Moreno (2008/09)","val":"2","aliases":[],"source":"archive"},{"name":"Cuevas","val":"3","aliases":[],"source":"archive"},{"name":"Almirón","val":"1","aliases":[],"source":"archive"},{"name":"Juanjo","val":"4","aliases":[],"source":"archive"},{"name":"Óscar de Marcos","val":"3","aliases":[],"source":"archive"},{"name":"Nacho Garro","val":"1","aliases":[],"source":"archive"},{"name":"Pedraza","val":"1","aliases":[],"source":"archive"},{"name":"Galarraga","val":"3","aliases":[],"source":"archive"},{"name":"Bea","val":"2","aliases":[],"source":"archive"},{"name":"Igartua","val":"6","aliases":[],"source":"archive"},{"name":"Gregory","val":"1","aliases":[],"source":"archive"},{"name":"Sandino","val":"5","aliases":[],"source":"archive"},{"name":"Juan Morgado","val":"3","aliases":[],"source":"archive"},{"name":"Quiles","val":"2","aliases":[],"source":"archive"},{"name":"Luis López Rekarte","val":"1","aliases":[],"source":"archive"},{"name":"Ocenda","val":"5","aliases":[],"source":"archive"},{"name":"Sánchez Martín","val":"1","aliases":[],"source":"archive"},{"name":"Gómez de Segura","val":"1","aliases":[],"source":"archive"},{"name":"Chechu","val":"1","aliases":[],"source":"archive"},{"name":"Óscar Rubio","val":"1","aliases":[],"source":"archive"},{"name":"Javi Hernández","val":"2","aliases":[],"source":"archive"},{"name":"Luciano","val":"1","aliases":[],"source":"archive"},{"name":"Jagoba Beobide","val":"1","aliases":[],"source":"archive"},{"name":"Jonan García","val":"2","aliases":[],"source":"archive"},{"name":"Juan Manuel Delgado Lloria","val":"7","aliases":["Juanma"],"source":"archive","identityUrl":"https://www.lapreferente.com/E4237C4204-16/deportivo-alaves-sad"},{"name":"Miki","val":"1","aliases":[],"source":"archive"},{"name":"Asier Barahona","val":"3","aliases":["Barahona"],"source":"archive","identityUrl":"https://www.transfermarkt.mx/deportivo-alaves/rueckennummern/verein/1108"},{"name":"Laborda","val":"5","aliases":[],"source":"archive"},{"name":"Goyarán I","val":"17","aliases":[],"source":"archive"},{"name":"Carlos Sáenz-Izquierdo Larrauri","val":"6","aliases":["Larrauri"],"source":"archive","identityUrl":"https://www.soccerdbdata.com/?ts=8634&view=xteam"},{"name":"Jesús María Arambarri","val":"7","aliases":[],"source":"archive"},{"name":"Benito Alonso Frechilla","val":"7","aliases":[],"source":"archive"},{"name":"José Miguel Uriona","val":"6","aliases":[],"source":"archive"},{"name":"Dani Bouzas","val":"4","aliases":[],"source":"archive"},{"name":"Mikel Rico","val":"4","aliases":[],"source":"archive"},{"name":"Pedro (1996/97)","val":"3","aliases":[],"source":"archive"},{"name":"Pedro Alberto","val":"3","aliases":[],"source":"archive"},{"name":"Cuesta","val":"3","aliases":[],"source":"archive"},{"name":"Diego Segura","val":"2","aliases":[],"source":"archive"},{"name":"Romerito","val":"2","aliases":[],"source":"archive"},{"name":"Ruano","val":"2","aliases":[],"source":"archive"},{"name":"Raúl Llorente","val":"2","aliases":[],"source":"archive"},{"name":"Castells","val":"2","aliases":[],"source":"archive"},{"name":"Codina","val":"5","aliases":[],"source":"archive"},{"name":"Joseba Arriaga","val":"7","aliases":[],"source":"archive"},{"name":"Cudi","val":"2","aliases":[],"source":"archive"},{"name":"Bastida","val":"2","aliases":[],"source":"archive"},{"name":"Méndez","val":"2","aliases":[],"source":"archive"},{"name":"Ožegović","val":"2","aliases":[],"source":"archive"},{"name":"José Mari (1996/97)","val":"2","aliases":[],"source":"archive"},{"name":"Francisco Macanás","val":"1","aliases":[],"source":"archive"},{"name":"Fernando Montejo","val":"1","aliases":[],"source":"archive"},{"name":"José María Frutos","val":"1","aliases":[],"source":"archive"},{"name":"Ángel Sabino Álava","val":"1","aliases":[],"source":"archive"},{"name":"Salva Sevilla","val":"3","aliases":[],"source":"archive"},{"name":"Toni Moya","val":"3","aliases":[],"source":"archive"},{"name":"Jason Remeseiro","val":"2","aliases":["Jason"],"source":"archive"},{"name":"Rober González","val":"2","aliases":[],"source":"archive"}]''')
REVIEW_ONLY = set(["Geni","Nenê","Toti","Juli","Irureta","Arthur","Kiko","Llorens","Sívori","Miguel","Kaiku","David López (años 30)","Euskalduna","Juanito (años 30)","Paco (años 30)","Fernando Aramburu (años 30)","Megino","Urrecho","Amuchástegui","Dacosta","Berruet","Calderón (2008/09)","Garitano","Moreno (2008/09)","Cuevas","Almirón","Juanjo","Pedraza","Galarraga","Bea","Igartua","Gregory","Sandino","Quiles","Ocenda","Sánchez Martín","Gómez de Segura","Chechu","Javi Hernández","Luciano","Juanma (2012/13)","Miki","Barahona","Laborda","Goyarán I","Larrauri","Pedro (1996/97)","Pedro Alberto","Cuesta","Romerito","Ruano","Castells","Codina","Cudi","Bastida","Méndez","Ožegović","José Mari (1996/97)","Manu García","Juan Quincoces","Javi Guerra","Raúl García Carnero","Gerard López"])
CONFIRMED = json.loads(r'''{"Joselu Mato":[36,"https://es.wikipedia.org/wiki/Joselu","manual"],"Jorge Valdano":[21,"https://www.eitb.eus/es/radio/radio-vitoria/programas/radio-vitoria-deportes/radio-vitoria-deportes-actualidad/detalle/7791623/jorge-valdano-siento-alaves-es-mi-casa/","manual"],"Rubén Navarro":[52,"https://www--livefutbol--com.c.hs-data.com/teams/te327/cd-alaves/","manual"],"Manuel Alejandro García Sánchez":[19,"https://manugarcia19.com/la-despedida/","manual"],"Jonathan Calleri":[9,"https://fbref.com/en/players/6922f806/all_comps/Jonathan-Calleri-Stats---All-Competitions","manual"]}''')
HISTORY = "https://es.wikipedia.org/wiki/Deportivo_Alav%C3%A9s"
WORLD = "https://www--livefutbol--com.c.hs-data.com/teams/te327/cd-alaves/"
LEAGUE = "https://www.transfermarkt.co.uk/deportivo-alaves/topTorschuetzen/verein/1108"
ANNEX = "https://www.noticiasdealava.eus/alaves/2023/11/03/karrikaburu-entra-historia-alaves-7466513.html"
BDF = "https://www.bdfutbol.com/"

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
    club=next(c for c in clubs if "alaves" in key(c["name"]))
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
        original=int(val) if val.isdigit() else val
        url=HISTORY if source=="history" else WORLD if source=="database" else None
        matches={id(p):p for alias in [name,*aliases] for p in existing.get(key(alias),[])}
        p=next(iter(matches.values()),None) if len(matches)==1 else None
        if len(matches)>1 or name in REVIEW_ONLY or (p is not None and id(p) in processed):
            review.append({"rank":rank,"name":name,"reportedGoals":original,"status":"pending_identity_or_alias","sourceUrl":url})
            continue
        accepted=name in CONFIRMED
        if accepted:
            goals,url,status=CONFIRMED[name]
            scope="official_total"
            note="Total oficial publicado por el club." if status=="verified" else "Total oficial publicado por investigación histórica; fuente secundaria."
        else:
            goals,status=original,"pending"
            scope="editorial_provisional" if source=="history" else "partial_competitions"
            note="Cifra histórica pendiente de resolución." if source=="history" else "Cifra de la recopilación anterior, no verificada individualmente; no equivale al total oficial."
        candidate={"reportedGoals":goals,"originalReportedGoals":original,"scope":scope,"status":status,"sourceUrl":url,"sourceTitle":"Deportivo Alavés" if status=="verified" else "Investigación histórica / estadísticas"}
        verification={"status":status,"scope":scope,"checkedAt":"2026-12-07","note":note,"sourceUrl":url,"sourceTitle":candidate["sourceTitle"]}
        if name=="Manuel Olivares":
            candidate["alternateReportedGoals"]=[97,99]
            candidate["alternateSourceUrls"]=["https://www.noticiasdealava.eus/alaves/2024/09/03/goles-primer-partido-alaves-primera-8648518.amp.html","https://www.noticiasdealava.eus/alaves/2025/02/16/kike-garcia-deja-huella-historia-9285308.html"]
        if name=="Manuel Serrano":
            candidate["alternateReportedGoals"]=[66,67]
            candidate["alternateSourceUrls"]=["https://www.eitb.eus/es/radio/radio-vitoria/programas/radio-vitoria-deportes/radio-vitoria-deportes-actualidad/detalle/7791730/manolo-serrano-se-necesitan-aficiones-alaves/","https://as.com/futbol/2021/01/21/reportajes/1611262410_114783.html"]
        if name=="Borja Viguera":
            candidate["alternateReportedGoals"]=[46,47]
            candidate["alternateSourceUrls"]=[LEAGUE,"https://www.laligaennumeros.es/2021/07/numeros-alaves-primera.html"]
        if name=="Joselu Mato":
            candidate["alternateSourceUrl"]="https://www.zerozero.com.ve/equipo/alaves/37/jugadores"
        if name=="Rubén Navarro":
            candidate["alternateSourceUrl"]="https://www.laligaennumeros.es/2021/07/numeros-alaves-primera.html"
        if name=="Jorge Valdano":
            candidate["alternateSourceUrl"]="https://www.zerozero.com.ve/equipo/alaves/37/jugadores"
        if row.get("identityUrl"):
            candidate["identitySourceUrl"]=row["identityUrl"]
        if name=="Manuel Alejandro García Sánchez":
            candidate["alternateSourceUrl"]="https://www.europapress.es/deportes/futbol-00162/noticia-alaves-confirma-salidas-cuatro-cedidos-peleteiro-20210526120439.html"
        if name=="Jonathan Calleri":
            candidate["alternateSourceUrl"]="https://as.com/resultados/ficha/deportista/jonathan_calleri/29605/"
        if name=="Carlos Protesoni":
            candidate["identitySourceUrl"]="https://as.com/futbol/protesoni-se-vincula-dos-temporadas-mas-con-el-alaves-f202606-n/"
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
            p={"id":f"alaves-hist-{rank:03d}","name":name,"pos":"—","era":"Histórico o reciente · fechas pendientes",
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
    (root/"docs"/"ALAVES_PENDIENTES_IDENTIDAD.json").write_text(json.dumps(review,ensure_ascii=False,indent=2),encoding="utf-8")
    print(f"OK Alavés: {added} altas, {matched} existentes, {len(review)} en revisión, {confirmed} totales publicados ({new_confirmed} nuevas), {pending} altas pendientes, {len(players)} fichas Alavés, {total} fichas globales")

if __name__=="__main__":
    patch(Path(sys.argv[1]))
