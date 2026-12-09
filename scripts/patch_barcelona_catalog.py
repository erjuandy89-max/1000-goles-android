#!/usr/bin/env python3
"""FC Barcelona senior first-team goals; retain unconfirmed totals as candidates only."""
from pathlib import Path
import json,re,sys,unicodedata

ROWS=json.loads(r'''[{"name":"Lionel Messi","goals":672,"aliases":["Leo Messi","Messi"]},{"name":"César Rodríguez","goals":232,"aliases":["César","César Rodríguez Álvarez"]},{"name":"Luis Suárez Díaz","goals":198,"aliases":["Luis Alberto Suárez Díaz","Luis Suárez (Uruguay)","Luis Suárez"]},{"name":"Ladislao Kubala","goals":194,"aliases":["László Kubala","Kubala"]},{"name":"Josep Samitier","goals":184,"aliases":["Samitier","José Samitier"]},{"name":"Josep Escolà","goals":167,"aliases":["Escolà","José Escolà"]},{"name":"Paulino Alcántara","goals":143,"aliases":["Alcántara"]},{"name":"Samuel Eto'o","goals":130,"aliases":["Eto'o","Samuel Etoo"]},{"name":"Rivaldo","goals":130,"aliases":["Vítor Borba Ferreira"]},{"name":"Mariano Martín","goals":128,"aliases":["Mariano Martín Alonso"]},{"name":"Ángel Arocha","goals":127,"aliases":["Arocha"]},{"name":"Carles Rexach","goals":123,"aliases":["Rexach","Carlos Rexach"]},{"name":"Patrick Kluivert","goals":122,"aliases":["Kluivert"]},{"name":"Robert Lewandowski","goals":120,"aliases":["Lewandowski"]},{"name":"Estanislau Basora","goals":117,"aliases":["Basora","Estanislao Basora"]},{"name":"Hristo Stoichkov","goals":117,"aliases":["Stoichkov","Stoychkov"]},{"name":"Luis Enrique","goals":109,"aliases":["Luis Enrique Martínez"]},{"name":"Evaristo de Macedo","goals":105,"aliases":["Evaristo"]},{"name":"Eulogio Martínez","goals":105,"aliases":["Eulogio"]},{"name":"Neymar Jr.","goals":105,"aliases":["Neymar","Neymar da Silva Santos Júnior"]},{"name":"José Antonio Zaldúa","goals":104,"aliases":["Zaldúa"]},{"name":"Juan Manuel Asensi","goals":103,"aliases":["Asensi","Juan Manuel Asensi Ripoll"]},{"name":"Raphinha","goals":100,"aliases":["Raphael Dias Belloli"]},{"name":"Pedro Rodríguez","goals":99,"aliases":["Pedro","Pedro Rodríguez Ledesma"]},{"name":"Ronaldinho","goals":94,"aliases":["Ronaldinho Gaúcho","Ronaldo de Assis Moreira"]},{"name":"José Mari Bakero","goals":93,"aliases":["Bakero","José María Bakero"]},{"name":"Justo Tejada","goals":91,"aliases":["Tejada"]},{"name":"Julio Salinas","goals":91,"aliases":["Salinas"]},{"name":"Bernd Schuster","goals":89,"aliases":["Schuster"]},{"name":"Ronald Koeman","goals":88,"aliases":["Koeman"]},{"name":"Xavi Hernández","goals":85,"aliases":["Xavi","Xavier Hernández Creus"]},{"name":"Sándor Kocsis","goals":82,"aliases":["Kocsis"]},{"name":"Txiki Begiristain","goals":82,"aliases":["Begiristain","Aitor Begiristain"]},{"name":"Juan Ramón","goals":81,"aliases":[]},{"name":"Ramón Villaverde","goals":81,"aliases":["Villaverde"]},{"name":"Luis Suárez Miramontes","goals":80,"aliases":["Luisito Suárez","Luis Suárez (España)"]},{"name":"Vicenç Martínez Duart","goals":75,"aliases":["Vicenç Martínez"]},{"name":"Quini","goals":73,"aliases":["Enrique Castro González"]},{"name":"Javier Saviola","goals":72,"aliases":["Saviola"]},{"name":"Josep Maria Fusté","goals":71,"aliases":["Fusté","José María Fusté"]},{"name":"Cayetano Ré","goals":68,"aliases":["Ré"]},{"name":"Severiano Goiburu","goals":68,"aliases":["Goiburu"]},{"name":"Guillermo Amor","goals":68,"aliases":["Amor"]},{"name":"Eduardo Manchón","goals":67,"aliases":["Manchón"]},{"name":"Lobo Carrasco","goals":66,"aliases":["Francisco José Carrasco","Carrasco"]},{"name":"Ferran Torres","goals":65,"aliases":["Ferran Torres García"]},{"name":"Emili Sagi-Barba","goals":64,"aliases":["Emilio Sagi-Barba","Sagi-Barba"]},{"name":"Marcial Pina","goals":64,"aliases":["Marcial"]},{"name":"Lamine Yamal","goals":63,"aliases":["Lamine"]},{"name":"Chus Pereda","goals":63,"aliases":["Jesús María Pereda","Pereda"]},{"name":"Alejandro Morera","goals":63,"aliases":["Morera","Alejandro Morera Soto"]},{"name":"Martí Ventolrà","goals":63,"aliases":["Martí Vantolrà","Martín Ventolrá","Ventolrà","Vantolrà"]},{"name":"Vicenç Piera","goals":61,"aliases":["Vicente Piera","Piera"]},{"name":"José Bravo","goals":61,"aliases":["José Bravo Domínguez"]},{"name":"Johan Cruyff","goals":60,"aliases":["Cruyff"]},{"name":"Andrés Iniesta","goals":57,"aliases":["Iniesta"]},{"name":"Josep Sastre","goals":57,"aliases":["José Sastre","Sastre"]},{"name":"Michael Laudrup","goals":54,"aliases":["Laudrup"]},{"name":"Gerard Piqué","goals":53,"aliases":["Piqué"]},{"name":"Gary Lineker","goals":52,"aliases":["Lineker"]},{"name":"Thierry Henry","goals":49,"aliases":["Henry"]},{"name":"David Villa","goals":48,"aliases":["Villa"]},{"name":"Ronaldo Nazário","goals":47,"aliases":["Ronaldo","Ronaldo Luís Nazário de Lima"]},{"name":"Alexis Sánchez","goals":47,"aliases":["Alexis"]},{"name":"Robert Fernández","goals":46,"aliases":["Robert","Robert Fernández Bonillo"]},{"name":"Hans Krankl","goals":45,"aliases":["Krankl"]},{"name":"Luis Figo","goals":45,"aliases":["Luís Figo","Figo"]},{"name":"Johan Neeskens","goals":44,"aliases":["Neeskens"]},{"name":"Manuel Clares","goals":44,"aliases":["Clares"]},{"name":"Tomás Moreno","goals":42,"aliases":[]},{"name":"Allan Simonsen","goals":42,"aliases":["Simonsen"]},{"name":"Cesc Fàbregas","goals":42,"aliases":["Cesc Fábregas","Cesc"]},{"name":"Bojan Krkić","goals":41,"aliases":["Bojan","Bojan Krkic"]},{"name":"Fermín López","goals":41,"aliases":["Fermín"]},{"name":"Ousmane Dembélé","goals":40,"aliases":["Dembélé"]},{"name":"Romário","goals":39,"aliases":["Romario","Romário de Souza Faria"]},{"name":"Diego Armando Maradona","goals":38,"aliases":["Diego Maradona","Maradona"]},{"name":"Josep Seguer","goals":38,"aliases":["José Seguer","Seguer"]},{"name":"Phillip Cocu","goals":37,"aliases":["Cocu"]},{"name":"Ivan Rakitić","goals":36,"aliases":["Ivan Rakitic","Rakitić"]},{"name":"Antoine Griezmann","goals":35,"aliases":["Griezmann"]},{"name":"Giovanni Silva","goals":35,"aliases":["Giovanni","Giovanni Silva de Oliveira"]},{"name":"Peru Zaballa","goals":33,"aliases":["Zaballa","Pedro Tomás Zaballa"]},{"name":"Marcos Alonso Peña","goals":31,"aliases":["Marcos Alonso (padre)","Marcos Alonso Peña"]},{"name":"José Ramón Alexanko","goals":31,"aliases":["Alexanko","Alexanco"]},{"name":"Ramon Pera","goals":30,"aliases":["Ramón Pera"]},{"name":"Ansu Fati","goals":29,"aliases":["Anssumane Fati"]},{"name":"Pedri","goals":29,"aliases":["Pedro González López"]},{"name":"Óscar García","goals":28,"aliases":["Óscar García Junyent"]},{"name":"Joaquim Rifé","goals":28,"aliases":["Joaquín Rifé","Rifé"]},{"name":"Juan Carlos Heredia","goals":27,"aliases":["Heredia"]},{"name":"Jordi Alba","goals":27,"aliases":["Jordi Alba Ramos"]},{"name":"Steve Archibald","goals":26,"aliases":["Archibald"]},{"name":"Philippe Coutinho","goals":26,"aliases":["Coutinho"]},{"name":"Ludovic Giuly","goals":26,"aliases":["Giuly"]},{"name":"Marià Gonzalvo III","goals":26,"aliases":["Gonzalvo III","Mariano Gonzalvo"]},{"name":"Zoltán Czibor","goals":25,"aliases":["Czibor"]},{"name":"Migueli","goals":25,"aliases":["Miguel Bernardo Bianquetti"]},{"name":"Zlatan Ibrahimović","goals":22,"aliases":["Ibrahimovic","Zlatan Ibrahimovic"]},{"name":"Dani Olmo","goals":22,"aliases":["Daniel Olmo"]},{"name":"Seydou Keita","goals":22,"aliases":["Keita"]},{"name":"Dani Alves","goals":22,"aliases":["Daniel Alves"]},{"name":"Sonny Anderson","goals":21,"aliases":["Sonny Anderson da Silva"]},{"name":"Deco","goals":21,"aliases":["Anderson Luís de Souza"]},{"name":"Esteban Vigo","goals":21,"aliases":["Esteban Vigo Benítez"]},{"name":"Francisco Gallego","goals":21,"aliases":["Gallego","Francisco Fernández Rodríguez"]},{"name":"Cristian Tello","goals":20,"aliases":["Tello"]},{"name":"Frenkie de Jong","goals":20,"aliases":["Frenkie"]},{"name":"Ronald Araújo","goals":13,"aliases":["Ronald Araujo"]},{"name":"Pierre-Emerick Aubameyang","goals":13,"aliases":["Aubameyang"]},{"name":"Marcus Rashford","goals":10,"aliases":["Rashford"]},{"name":"Gavi","goals":10,"aliases":["Pablo Martín Páez Gavira"]},{"name":"Jules Koundé","goals":10,"aliases":["Koundé"]},{"name":"Eric García","goals":7,"aliases":["Eric Garcia"]},{"name":"Andreas Christensen","goals":5,"aliases":["Christensen"]},{"name":"Alejandro Balde","goals":3,"aliases":["Balde"]},{"name":"Roony Bardghji","goals":2,"aliases":["Bardghji"]},{"name":"Marc Bernal","goals":2,"aliases":["Bernal"]},{"name":"Pau Cubarsí","goals":2,"aliases":["Cubarsí"]},{"name":"Marc Casadó","goals":1,"aliases":["Casadó"]},{"name":"Gerard Martín","goals":1,"aliases":["Gerard Martin"]},{"name":"Sergi Roberto","goals":19,"aliases":["Sergi Roberto Carnicer"]},{"name":"Javier Mascherano","goals":1,"aliases":["Mascherano"]},{"name":"Jordi Cruyff","goals":13,"aliases":["Johan Jordi Cruyff"]},{"name":"Adriano Correia","goals":17,"aliases":["Adriano"]},{"name":"João Cancelo","goals":8,"aliases":["Joao Cancelo"]},{"name":"Anthony Gordon","goals":6,"aliases":[]},{"name":"Gabriel Jesus","goals":5,"aliases":["Gabriel Jesús"]},{"name":"Karim Adeyemi","goals":5,"aliases":[]},{"name":"Rodri Hernández","goals":1,"aliases":["Rodri","Rodrigo Hernández Cascante"]},{"name":"Xavi Espart","goals":2,"aliases":[]}]''')
OFFICIAL=json.loads(r'''{"César Rodríguez":[232,"https://www.fcbarcelona.com/en/football/first-team/news/763978/luis-suarez-approaching-stoichkov-kluivert-and-reixach-goal-hauls"],"Ladislao Kubala":[194,"https://www.fcbarcelona.com/en/football/first-team/news/763978/luis-suarez-approaching-stoichkov-kluivert-and-reixach-goal-hauls"],"Josep Samitier":[184,"https://www.fcbarcelona.com/en/football/first-team/news/763978/luis-suarez-approaching-stoichkov-kluivert-and-reixach-goal-hauls"],"Josep Escolà":[167,"https://www.fcbarcelona.com/en/football/first-team/news/763978/luis-suarez-approaching-stoichkov-kluivert-and-reixach-goal-hauls"],"Paulino Alcántara":[143,"https://www.fcbarcelona.com/en/football/first-team/news/763978/luis-suarez-approaching-stoichkov-kluivert-and-reixach-goal-hauls"],"Samuel Eto'o":[130,"https://www.fcbarcelona.com/en/football/first-team/news/763978/luis-suarez-approaching-stoichkov-kluivert-and-reixach-goal-hauls"],"Rivaldo":[130,"https://www.fcbarcelona.com/en/football/first-team/news/763978/luis-suarez-approaching-stoichkov-kluivert-and-reixach-goal-hauls"],"Mariano Martín":[128,"https://www.fcbarcelona.com/en/football/first-team/news/763978/luis-suarez-approaching-stoichkov-kluivert-and-reixach-goal-hauls"],"Ángel Arocha":[127,"https://www.fcbarcelona.com/en/football/first-team/news/763978/luis-suarez-approaching-stoichkov-kluivert-and-reixach-goal-hauls"],"Carles Rexach":[123,"https://www.fcbarcelona.com/en/football/first-team/news/763978/luis-suarez-approaching-stoichkov-kluivert-and-reixach-goal-hauls"],"Patrick Kluivert":[122,"https://www.fcbarcelona.com/en/football/first-team/news/763978/luis-suarez-approaching-stoichkov-kluivert-and-reixach-goal-hauls"],"Hristo Stoichkov":[117,"https://www.fcbarcelona.com/en/football/first-team/news/763978/luis-suarez-approaching-stoichkov-kluivert-and-reixach-goal-hauls"],"Estanislau Basora":[117,"https://www.fcbarcelona.com/en/football/first-team/news/763978/luis-suarez-approaching-stoichkov-kluivert-and-reixach-goal-hauls"],"Juan Manuel Asensi":[101,"https://www.fcbarcelona.com/en/news/4619471/raphinha-reaches-100-goals-for-barca"],"Raphinha":[100,"https://www.fcbarcelona.com/en/news/4619471/raphinha-reaches-100-goals-for-barca"],"Evaristo de Macedo":[105,"https://www.fcbarcelona.com/en/news/4619471/raphinha-reaches-100-goals-for-barca"],"Neymar Jr.":[105,"https://www.fcbarcelona.com/en/news/4619471/raphinha-reaches-100-goals-for-barca"],"Lionel Messi":[672,"https://players.fcbarcelona.com/en/player/548-messi-lionel-andres-messi-cuccitini"],"Luis Suárez Díaz":[198,"https://players.fcbarcelona.com/en/player/855-suarez-luis-alberto-suarez-diaz"],"Pedro Rodríguez":[99,"https://players.fcbarcelona.com/en/player/660-pedro-pedro-rodriguez-ledesma"],"Ronaldinho":[95,"https://players.fcbarcelona.com/en/player/763-ronaldinho-ronaldo-assis-moreira"],"Guillermo Amor":[69,"https://players.fcbarcelona.com/en/player/38-amor-guillermo-amor-martinez"],"Peru Zaballa":[40,"https://players.fcbarcelona.com/en/player/953-zaballa-pedro-tomas-peru-zaballa-barquin"],"Johan Cruyff":[60,"https://players.fcbarcelona.com/en/player/213-cruyff-hendrick-johannes-johan-cruyff"],"Jordi Alba":[27,"https://players.fcbarcelona.com/en/player/425-jordi-alba-jordi-alba-ramos"],"Dani Alves":[23,"https://players.fcbarcelona.com/en/player/31-alves-daniel-alves-da-silva"],"Sergi Roberto":[19,"https://players.fcbarcelona.com/en/player/821-sergi-roberto-sergi-roberto-carnicer"],"Javier Mascherano":[1,"https://players.fcbarcelona.com/en/player/532-mascherano-javier-alejandro-mascherano"],"Jordi Cruyff":[13,"https://players.fcbarcelona.com/en/player/426-jordi-cruyff-johan-jordi-cruyff"],"Adriano Correia":[17,"https://players.fcbarcelona.com/en/player/8-adriano-adriano-correia-claro"],"Robert Lewandowski":[120,"https://www.fcbarcelona.com/en/news/4509005/robert-lewandowski-says-goodbye-on-120-goals/amp"],"Lamine Yamal":[64,"https://www.fcbarcelona.com/en/news/4611873/lamine-yamal-takes-his-place-in-history/amp","https://www.fcbarcelona.com/en/football/first-team/news/4617833/fc-barcelona-2-1-atletico-madrid-lead-extended"],"Andrés Iniesta":[57,"https://www.fcbarcelona.com/en/news/4611873/lamine-yamal-takes-his-place-in-history/amp"],"Vicenç Piera":[63,"https://www.fcbarcelona.com/en/news/4611873/lamine-yamal-takes-his-place-in-history/amp"],"Gavi":[11,"https://players.fcbarcelona.com/en/player/2835-gavi-pablo-martin-paez-gaviria","https://en.wikipedia.org/wiki/2026%E2%80%9327_FC_Barcelona_season#Goalscorers"],"Pedri":[29,"https://players.fcbarcelona.com/en/player/2773-pedri-pedro-gonzalez-lopez","https://en.wikipedia.org/wiki/2026%E2%80%9327_FC_Barcelona_season#Goalscorers"],"Dani Olmo":[21,"https://players.fcbarcelona.com/en/player/3135-olmo-dani-olmo","https://en.wikipedia.org/wiki/2026%E2%80%9327_FC_Barcelona_season#Goalscorers"],"João Cancelo":[8,"https://players.fcbarcelona.com/en/player/3054-joao-cancelo-joao-pedro-cavaco-cancelo","https://en.wikipedia.org/wiki/2026%E2%80%9327_FC_Barcelona_season#Goalscorers"],"Pau Cubarsí":[2,"https://players.fcbarcelona.com/en/player/3053-cubarsi-pau-cubarsi","https://en.wikipedia.org/wiki/2026%E2%80%9327_FC_Barcelona_season#Goalscorers"],"Marc Bernal":[5,"https://players.fcbarcelona.com/en/player/3127-marc-bernal-marc-bernal","https://en.wikipedia.org/wiki/2026%E2%80%9327_FC_Barcelona_season#Goalscorers"],"Andreas Christensen":[5,"https://players.fcbarcelona.com/en/player/2924-andreas-christensen-andreas-christensen","https://en.wikipedia.org/wiki/2026%E2%80%9327_FC_Barcelona_season#Goalscorers"],"Alejandro Balde":[3,"https://players.fcbarcelona.com/en/player/2829-balde-alejandro-balde-martinez","https://en.wikipedia.org/wiki/2026%E2%80%9327_FC_Barcelona_season#Goalscorers"],"Anthony Gordon":[6,"https://en.wikipedia.org/wiki/2026%E2%80%9327_FC_Barcelona_season#Goalscorers"],"Gabriel Jesus":[5,"https://en.wikipedia.org/wiki/2026%E2%80%9327_FC_Barcelona_season#Goalscorers"],"Karim Adeyemi":[5,"https://en.wikipedia.org/wiki/2026%E2%80%9327_FC_Barcelona_season#Goalscorers"],"Rodri Hernández":[1,"https://en.wikipedia.org/wiki/2026%E2%80%9327_FC_Barcelona_season#Goalscorers"],"Xavi Espart":[2,"https://en.wikipedia.org/wiki/2026%E2%80%9327_FC_Barcelona_season#Goalscorers"]}''')
REVIEW={"Juan Ramón","Tomás Moreno","Vicenç Martínez Duart","Marcos Alonso Peña","Luis Suárez Miramontes"}
PENDING_SOURCE="https://players.fcbarcelona.com/en/"
SEASON="https://en.wikipedia.org/wiki/2026%E2%80%9327_FC_Barcelona_season#Goalscorers"

def key(s):
    return "".join(c for c in unicodedata.normalize("NFKD",s).casefold() if c.isalnum())

# Separate audit of existing players: official club first-team totals.
AUDIT_20261208 = [
  [
    "liverpool_fc",
    "John Aldridge",
    63,
    "https://www.liverpoolfc.com/past-players/john-aldridge"
  ],
  [
    "liverpool_fc",
    "Graeme Souness",
    55,
    "https://www.liverpoolfc.com/graeme-souness"
  ],
  [
    "liverpool_fc",
    "Jamie Redknapp",
    41,
    "https://www.liverpoolfc.com/info/jamie-redknapp"
  ],
  [
    "manchester_united",
    "Bryan Robson",
    99,
    "https://www.manutd.com/en/news/seven-reasons-bryan-robson-is-a-manchester-united-icon"
  ],
  [
    "manchester_united",
    "Antonio Valencia",
    25,
    "https://www.manutd.com/en/news/who-have-been-man-utd-most-unsung-under-rated-players"
  ],
  [
    "manchester_united",
    "Marouane Fellaini",
    22,
    "https://www.manutd.com/en/news/utd-podcast-how-marouane-fellaini-overcame-most-difficult-season-of-career"
  ],
  [
    "manchester_united",
    "Ander Herrera",
    20,
    "https://www.manutd.com/en/news/top-10-countries-for-scoring-man-utd-goals-in-history"
  ],
  [
    "tottenham_hotspur",
    "Eriksen",
    69,
    "https://www.tottenhamhotspur.com/news/983892/ill-always-be-very-thankful-to-him-eriksen-on-thomas"
  ],
  [
    "tottenham_hotspur",
    "Paul Gascoigne",
    33,
    "https://www.tottenhamhotspur.com/news/1079626/copy-paul-gascoigne"
  ],
  [
    "tottenham_hotspur",
    "Aaron Lennon",
    30,
    "https://www.tottenhamhotspur.com/news/1041107/lennon-joins-everton"
  ],
  [
    "tottenham_hotspur",
    "David Ginola",
    22,
    "https://www.tottenhamhotspur.com/the-club/history/hall-of-fame/david-ginola"
  ],
  [
    "tottenham_hotspur",
    "Danny Rose",
    10,
    "https://www.tottenhamhotspur.com/news/991731/player-update"
  ],
  [
    "arsenal_fc",
    "John Radford",
    149,
    "https://en.wikipedia.org/wiki/List_of_Arsenal_F.C._records_and_statistics"
  ],
  [
    "arsenal_fc",
    "David O'Leary",
    14,
    "https://en.wikipedia.org/wiki/List_of_Arsenal_F.C._records_and_statistics"
  ],
  [
    "arsenal_fc",
    "Emmanuel Adebayor",
    62,
    "https://www.arsenal.com/men/emmanuel-adebayor-apaj47r6sI6Z"
  ],
  [
    "chelsea_fc",
    "Roberto Di Matteo",
    26,
    "https://store.chelseafc.com/en/chelsea-di-matteo-2000-signed-framed-shirt/p-354411293471075064%2Bz-94-3252300358"
  ],
  [
    "chelsea_fc",
    "David Luiz",
    18,
    "https://www.chelseafc.com/en/news/article/the-17-brazilian-players-to-have-represented-chelsea"
  ],
  [
    "manchester_city",
    "James Milner",
    18,
    "https://www.mancity.com/news/first-team/first-team-news/2015/july/milner-joins-liverpool"
  ],
  [
    "manchester_city",
    "Pablo Zabaleta",
    12,
    "https://www.mancity.com/news/mens/pablo-zabaleta-reveals-what-he-misses-most-about-football-63781214"
  ],
  [
    "manchester_city",
    "Samir Nasri",
    27,
    "https://www.mancity.com/news/first-team/first-team-news/2017/august/samir-nasri-leaves-man-city"
  ],
  [
    "manchester_city",
    "Aleksandar Kolarov",
    21,
    "https://www.mancity.com/features/citymag-jan-2024/"
  ],
  [
    "manchester_united",
    "Nemanja Matić",
    4,
    "https://www.mufcinfo.com/manupag/a-z_player_archive/a-z_player_archive_pages/matic_nemanja.html"
  ],
  [
    "tottenham_hotspur",
    "Timo Werner",
    3,
    "https://www.tottenhamhotspur.com/news/983318/player-update"
  ],
  [
    "fc_barcelona",
    "Quini",
    73,
    "https://www.mundodeportivo.com/futbol/fc-barcelona/barca-goles/20250827/1002518804/quini-73-tantos-poker-osasuna.html"
  ],
  [
    "fc_barcelona",
    "João Félix",
    10,
    "https://footbase.org/es/players/joao-felix"
  ],
  [
    "athletic_club",
    "Ander Herrera",
    11,
    "https://www.athletic-club.eus/jugadores/ander-herrera-aguera/"
  ],
  [
    "athletic_club",
    "Fernando Amorebieta",
    4,
    "https://www.athletic-club.eus/jugadores/fernando-amorebieta-mardaras/"
  ],
  ["liverpool_fc","Lucas Leiva",7,"https://www.lfchistory.net/stats/player-goal-per-game-ratio"],
  ["arsenal_fc","Emmanuel Petit",11,"https://thearsenalreview.com/players/"],
  ["arsenal_fc","Liam Brady",59,"https://thearsenalreview.com/players/"],
  ["arsenal_fc","Gilberto Silva",24,"https://thearsenalreview.com/players/"],
  ["arsenal_fc","Jack Wilshere",14,"https://thearsenalreview.com/players/"],
  ["arsenal_fc","Oleksandr Zinchenko",3,"https://thearsenalreview.com/players/"],
  ["chelsea_fc","Raheem Sterling",19,"https://www.chelseafc.com/en/news/article/pre-season-briefing-2025-26-part-two"],
  ["chelsea_fc","Jadon Sancho",5,"https://www.chelseafc.com/en/news/article/chelsea-goals-in-2024-25-who-how-and-when-they-were-scored"],
  ["manchester_city","Micah Richards",10,"https://www.mancity.com/mancitylegends/richards-micah"],
  ["manchester_city","Oscar Bobb",3,"https://live.mancity.com/news/mens/oscar-bobb-man-city-63905299"],
  ["borussia_dortmund","Matthias Sammer",23,"https://datencenter.dfb.de/en/data-center/people/matthias-sammer/player"],
  ["borussia_dortmund","Sebastian Kehl",22,"https://www--worldfootball--net.c.hs-data.com/teams/te258/borussia-dortmund/records-all-time-goals/"],
  ["borussia_dortmund","Roman Bürki",0,"https://datencenter.dfb.de/personen/roman-buerki/spieler"],
  ["borussia_dortmund","Jamie Bynoe-Gittens",17,"https://www--worldfootball--net.c.hs-data.com/teams/te258/borussia-dortmund/records-all-time-goals/"],
  ["ac_milan","Massimo Ambrosini",36,"https://www.acmilan.com/en/club/legends/players/ambrosini"],
  ["ac_milan","Filippo Galli",4,"https://www.acmilan.com/en/club/legends/players/filippo-galli"],
  ["ac_milan","Giacomo Bonaventura",35,"https://www.acmilan.com/en/news/articles/history/2023-12-07/time-machine-bonaventura-in-atalanta-v-ac-milan"],
  ["bayern_munich","Franz Roth",95,"https://www--worldfootball--net.c.hs-data.com/teams/te209/bayern-munich/records-all-time-goals/"],
  ["bayern_munich","Franz Beckenbauer",74,"https://fcbayern.com/de/news/2024/01/der-fc-bayern-trauer-um-franz-beckenbauer"],
  ["bayern_munich","Paul Breitner",110,"https://fcbayern.com/en/club/history/mile-stones/1980-to-1989-upheaval-and-change"],
  ["bayern_munich","Uli Hoeneß",115,"https://iffhs.com/yo/news/news-and-statistics-of-the-week-46-110"],
  ["bayern_munich","Sepp Maier",0,"https://datencenter.dfb.de/en/people/sepp-maier/player"],
  ["bayern_munich","Mario Mandžukić",48,"https://www.acmilan.com/en/news/articles/media/2021-01-19/official-statement-mario-mandzukic"],
  ["juventus","Antonio Conte",44,"https://www.myjuve.it/giocatori-juventus/antonio-conte-23.aspx"],
  ["juventus","Federico Bernardeschi",12,"https://www.juventus.com/en/news/articles/thanks-for-everything-federico"],
  ["juventus","Alessandro Matri",31,"https://justyle1897.com/en/giocatori/alessandro-matri"],
  ["juventus","Andrea Barzagli",2,"https://halloffame.juventus.com/en/hall-of-fame/andrea-barzagli"],
  ["juventus","Angelo Peruzzi",0,"https://en.wikipedia.org/wiki/Angelo_Peruzzi#Career_statistics"],
  ["juventus","Sami Khedira",21,"https://www.juventus.com/en/news/articles/thank-you-sami"],
  ["inter_de_milan","Mario Balotelli",28,"https://www.inter.it/en/inter-tv/0_xukxmm70"],
  ["inter_de_milan","Christian Eriksen",8,"https://www.inter.it/en/archivio_giocatore/G1041"],
  ["inter_de_milan","Arturo Vidal",4,"https://www.inter.it/en/archivio_giocatore/G1045"],
  ["inter_de_milan","Felipe Melo",1,"https://www.inter.it/en/archivio_giocatore/G0970"],
  ["inter_de_milan","Andrea Ranocchia",14,"https://www.inter.it/en/archivio_giocatore/G0871"],
  ["inter_de_milan","Christian Chivu",3,"https://www.inter.it/en/teams/first-team/coach/cristian-chivu"],
  ["inter_de_milan","Joaquín Correa",12,"https://www.inter.it/en/archivio_giocatore/G1102"],
  ["inter_de_milan","Mehdi Taremi",3,"https://www.inter.it/en/archivio_giocatore/G1140"],
  ["inter_de_milan","Kristjan Asllani",4,"https://www.inter.it/en/archivio_giocatore/G1112"],
  ["paris_saintgermain","Blaise Matuidi",33,"https://www.psg.fr/en/archive/en/2024/12/blaise-matuidi-this-is-a-tough-group-fifa-club-world-cup-2025-group-stage-draw-reactions-paris-saint-germain"],
  ["paris_saintgermain","David Ginola",44,"https://histoiredupsg.fr/classement-historique-buteurs-psg/"],
  ["paris_saintgermain","Thiago Motta",12,"https://histoiredupsg.fr/classement-historique-buteurs-psg/"],
  ["paris_saintgermain","Nicolas Anelka",19,"https://histoiredupsg.fr/classement-historique-buteurs-psg/"],
  ["paris_saintgermain","Serge Aurier",5,"https://histoiredupsg.fr/classement-historique-buteurs-psg/"],
  ["as_roma","Bruno Conti",47,"https://www.asroma.com/en/news/64296/bruno-conti-renews-contract-with-roma"],
  ["as_roma","Miralem Pjanić",30,"https://www.asroma.com/en/roma-s-top-30-foreign-players-ever"],
  ["as_roma","Kevin Strootman",13,"https://www.asroma.com/en/roma-s-top-30-foreign-players-ever"],
  ["as_roma","Cengiz Ünder",17,"https://www.asroma.com/en/news/61383/cengiz-completes-loan-move-to-marseille"],
  ["as_roma","Nicolò Zaniolo",24,"https://www.asroma.com/en/news/65860/official-nicolo-zaniolo-sold-to-galatasaray"],
  ["afc_ajax","Rafael van der Vaart",63,"https://www.afc-ajax.info/en/overview/club-of-50-goals"],
  ["afc_ajax","Wesley Sneijder",58,"https://www.afc-ajax.info/en/overview/club-of-50-goals"],
  ["afc_ajax","Christian Eriksen",32,"https://www.afc-ajax.info/en/overview/most-efficient-goalscorers"],
  ["afc_ajax","Donny van de Beek",41,"https://english.ajax.nl/archive/ajax-and-manchester-united-reach-agreement-for-donny-van-de-beek"],
  ["hist_celtic_fc","Henrik Larsson",242,"https://www.celticfc.com/players/legends/stevie-chalmers/"],
  ["hist_celtic_fc","Scott Brown",46,"https://www.celticfc.com/news/2022/may/09/scott-brown-s-truly-incredible-celtic-story/"],
  ["hist_celtic_fc","Leigh Griffiths",123,"https://www.celticfc.com/news/2021/july/Celtic-sign-Leigh-Griffiths-on-one-year-extension/"],
  ["atletico_de_madrid","Diego Ribas",8,"https://www.infoatleti.es/jugador/diego-ribas/estadisticas"],
  ["atletico_de_madrid","José María Movilla",3,"https://www.infoatleti.es/jugador/movilla"],
  ["atletico_de_madrid","José Antonio Reyes",14,"https://www.infoatleti.es/jugador/reyes"],
  ["hist_villarreal_cf","Jaume Costa",6,"https://en.wikipedia.org/wiki/Jaume_Costa#Career_statistics"],
  ["hist_villarreal_cf","Víctor Ruiz",3,"https://en.wikipedia.org/wiki/V%C3%ADctor_Ruiz_(footballer,_born_1989)#Career_statistics"],
  ["chelsea_fc","John Obi Mikel",6,"https://www.sportsmole.co.uk/football/chelsea/news/chelsea-legend-john-obi-mikel-announces-retirement_495534.html"],
  ["newcastle_united","Kevin Keegan",49,"https://yourclub11.com/clubs/newcastle-united/players/"],
  ["newcastle_united","David Ginola",7,"https://yourclub11.com/clubs/newcastle-united/players/"],
  ["newcastle_united","Andy Carroll",34,"https://yourclub11.com/clubs/newcastle-united/players/"],
  ["newcastle_united","Hatem Ben Arfa",14,"https://yourclub11.com/clubs/newcastle-united/players/"],
  ["newcastle_united","Yohan Cabaye",18,"https://yourclub11.com/clubs/newcastle-united/players/"],
  ["newcastle_united","Demba Ba",29,"https://yourclub11.com/clubs/newcastle-united/players/"],
  ["newcastle_united","Cheick Tioté",1,"https://yourclub11.com/clubs/newcastle-united/players/"],
  ["ac_milan","Andrea Costacurta",3,"https://www.acmilan.com/it/club/legends/giocatori/costacurta"],
  ["ac_milan","Massimo Oddo",2,"https://es.wikipedia.org/wiki/Massimo_Oddo"],
  ["ac_milan","Noah Okafor",7,"https://fbref.com/en/players/ca607d59/all_comps/Noah-Okafor-Stats---All-Competitions"],
  ["as_roma","Seydou Keita",4,"https://www.cucs.it/giocatori/seydou-ahmed-keita/"],
  ["as_roma","Mats Hummels",1,"https://fbref.com/en/players/05d548d8/all_comps/"],
  ["as_roma","Leandro Paredes",13,"https://www.besoccer.com/player/l-paredes-81606"],
  ["bayer_leverkusen","Rudi Völler",28,"https://datencenter.dfb.de/en/people/rudi-voller/player"],
  ["bayer_leverkusen","Zé Roberto",18,"https://datencenter.dfb.de/en/people/ze-roberto/player"],
  ["bayer_leverkusen","Bernd Schneider",53,"https://datencenter.dfb.de/en/people/3128/player"],
  ["bayer_leverkusen","Kevin Volland",50,"https://datencenter.dfb.de/en/data-center/people/kevin-volland/player"],
  ["everton_fc","Steven Pienaar",26,"https://www.goodisonnews.com/match/everton-icon-steven-pienaar-reveals-what-he-tells-players-about-the-club"],
  ["sl_benfica","Nemanja Matić",9,"https://www.slbenfica.pt/pt-pt/agora/noticias/2017_2018/10/16/benfica-futebol-matic-manchester-united-champions"],
  ["sl_benfica","Éverton Cebolinha",15,"https://www.record.pt/futebol/futebol-nacional/liga-betclic/benfica/detalhe/benfica-encaixa-mais-15-milhoes-de-euros-com-everton-cebolinha"],
  ["sl_benfica","António Silva",10,"https://www.slbenfica.pt/pt-pt/agora/noticias/2026/08/01/futebol-benfica-antonio-silva-obrigado-transferencia-bournemouth"],
  ["sl_benfica","Florentino Luís",4,"https://www.zerozero.pt/jogador/florentino-luis/166229/equipas"],
  ["sl_benfica","Arthur Cabral",18,"https://www.slbenfica.pt/pt-pt/agora/noticias/2025/06/09/futebol-benfica-arthur-cabral-saida-transferencia-botafogo"],
  ["fc_oporto","Danilo Pereira",19,"https://www.zerozero.pt/estatisticas/danilo-pereira-fc-porto/p74722-t9?ano=0&epoca_id=0&filter_escalao=all&filter_match=in_with&grp=1&id_comp=0&key=player_in_team&page=3"],
  ["fc_oporto","Alex Sandro",3,"https://www.zerozero.pt/jogador/alex-sandro/76601/equipas"],
  ["fc_oporto","Otávio Monteiro",31,"https://www.abola.pt/noticias/o-pormaior-do-ultimo-fc-porto-farense-gigante-espanhol-na-homenagem-ao-baixinho-2024091414295309800"],
  ["fc_oporto","Sérgio Oliveira",39,"https://www.zerozero.pt/jogador/sergio-oliveira/74743/equipas"],
  ["ssc_napoli","Gianfranco Zola",36,"https://calcio.napoli.it/calciatori/gianfranco-zola.html"],
  ["ssc_napoli","Manolo Gabbiadini",25,"https://fbref.com/en/players/8f866fe8/all_comps/Manolo-Gabbiadini-Stats---All-Competitions"],
  ["ssc_napoli","Giovanni Simeone",14,"https://sscnapoli.it/news/ufficiale-simeone-al-torino"],
  ["hist_rb_leipzig","Timo Werner",113,"https://www.transfermarkt.com/rb-leipzig/toptorschuetzen/verein/23826/wettbewerb_id/alle/position/alle/detailposition/alle/plus/1"],
  ["hist_rb_leipzig","Emil Forsberg",71,"https://rbleipzig.com/de/news/transfer-wechsel-emil-forsberg-rb-leipzig-new-york-red-bulls"],
  ["hist_rb_leipzig","Yussuf Poulsen",95,"https://www.transfermarkt.com/rb-leipzig/toptorschuetzen/verein/23826/wettbewerb_id/alle/position/alle/detailposition/alle/plus/1"],
  ["hist_rb_leipzig","Mohamed Simakan",7,"https://datencenter.dfb.de/en/data-center/people/393171/player"],
  ["hist_rb_leipzig","Kevin Kampl",10,"https://rbleipzig.com/en/news/kevin-kampl-rb-leipzig-vs-fc-bayern-munchen-send-off"],
  ["sevilla_fc","Grzegorz Krychowiak",5,"https://www.bdfutbol.com/es/e/egols33.html"],
  ["hist_atalanta_bc","Alejandro Gómez",59,"https://www.transfermarkt.com/atalanta-bergamo/toptorschuetzen/verein/800"],
  ["hist_atalanta_bc","Josip Iličić",60,"https://www.transfermarkt.com/atalanta-bergamo/toptorschuetzen/verein/800"],
  ["hist_atalanta_bc","Luis Muriel",68,"https://www.transfermarkt.com/atalanta-bergamo/toptorschuetzen/verein/800"],
  ["hist_atalanta_bc","Duván Zapata",82,"https://www.transfermarkt.com/atalanta-bergamo/toptorschuetzen/verein/800"],
  ["hist_atalanta_bc","Hans Hateboer",12,"https://globalsportsarchive.com/en/soccer/athlete/hans-hateboer/24650/career"],
  ["hist_atalanta_bc","Robin Gosens",29,"https://es.wikipedia.org/wiki/Robin_Gosens"],
  ["hist_atalanta_bc","Mateo Retegui",28,"https://en.atalanta.it/news/all-hail-retegui-mateo-is-the-lete-pots-2024"],
  ["valencia_cf","Pablo Hernández",25,"https://leaguestats.online/football/players/pablo-hernandez/"],
  ["valencia_cf","Jordi Alba",6,"https://www.transfermarkt.com/fc-valencia/topTorschuetzen/verein/1049/sort/tore_pro_minute/aggregate/"],
  ["valencia_cf","Shkodran Mustafi",6,"https://www.transfermarkt.com/fc-valencia/topTorschuetzen/verein/1049/sort/tore_pro_minute/aggregate/"],
  ["valencia_cf","Nicolás Otamendi",6,"https://fbref.com/en/players/0d267745/all_comps/"],
  ["sevilla_fc","Suso Fernández",10,"https://www.diariodesevilla.es/sevillafc/gracias-suso-video-sevilla-goles-despedida-emotiva_0_2004095033.html"],
  ["hist_rb_leipzig","Péter Gulácsi",0,"https://www.fotmob.com/players/151001/peter-gulacsi"],
  ["real_madrid","Paco Buyo",0,"https://footballleyends.com/en/player/113/paco-buyo/"],
  ["hist_deportivo_de_la_coruna","Bebeto",102,"https://as.com/futbol/2017/10/25/mas_futbol/1508950882_723622.html"],
  ["hist_deportivo_de_la_coruna","Djalminha",50,"https://as.com/futbol/2017/10/25/mas_futbol/1508950882_723622.html"],
  ["hist_deportivo_de_la_coruna","Diego Tristán",110,"https://www.rcdeportivo.es/gl/protagonistas-jugadores-legendarios"],
  ["hist_deportivo_de_la_coruna","Juan Carlos Valerón",33,"https://www--worldfootball--net.c.hs-data.com/teams/te469/deportivo-a-coruna/records-all-time-goals/"],
  ["hist_deportivo_de_la_coruna","Lionel Scaloni",18,"https://www--worldfootball--net.c.hs-data.com/teams/te469/deportivo-a-coruna/records-all-time-goals/"],
  ["hist_deportivo_de_la_coruna","Joan Capdevila",18,"https://www--worldfootball--net.c.hs-data.com/teams/te469/deportivo-a-coruna/records-all-time-goals/"],
  ["hist_deportivo_de_la_coruna","Juan Rodríguez",12,"https://www--worldfootball--net.c.hs-data.com/teams/te469/deportivo-a-coruna/records-all-time-goals/"],
  ["hist_deportivo_de_la_coruna","Florin Andone",19,"https://www--worldfootball--net.c.hs-data.com/teams/te469/deportivo-a-coruna/records-all-time-goals/"],
  ["hist_deportivo_de_la_coruna","Celso Borges",17,"https://www--worldfootball--net.c.hs-data.com/teams/te469/deportivo-a-coruna/records-all-time-goals/"],
  ["hist_deportivo_de_la_coruna","Adrián López",27,"https://www--worldfootball--net.c.hs-data.com/teams/te469/deportivo-a-coruna/records-all-time-goals/"],
  ["hist_deportivo_de_la_coruna","Fede Cartabia",10,"https://www--worldfootball--net.c.hs-data.com/teams/te469/deportivo-a-coruna/records-all-time-goals/"],
  ["hist_malaga_cf","Santi Cazorla",9,"https://www--worldfootball--net.c.hs-data.com/teams/te1262/malaga-cf/records-all-time-goals/"],
  ["hist_malaga_cf","Joaquín Sánchez",10,"https://www--worldfootball--net.c.hs-data.com/teams/te1262/malaga-cf/records-all-time-goals/"],
  ["hist_malaga_cf","Julio Baptista",14,"https://www--worldfootball--net.c.hs-data.com/teams/te1262/malaga-cf/records-all-time-goals/"],
  ["hist_malaga_cf","Ignacio Camacho",19,"https://www.malagacf.com/noticias/camacho-dice-adios-tras-siete-temporadas"],
  ["hist_malaga_cf","Salomón Rondón",27,"https://www--worldfootball--net.c.hs-data.com/teams/te1262/malaga-cf/records-all-time-goals/"],
  ["hist_malaga_cf","Roque Santa Cruz",26,"https://www--worldfootball--net.c.hs-data.com/teams/te1262/malaga-cf/records-all-time-goals/"],
  ["hist_malaga_cf","Eliseu",26,"https://www--worldfootball--net.c.hs-data.com/teams/te1262/malaga-cf/records-all-time-goals/"],
  ["hist_malaga_cf","Sandro Ramírez",16,"https://www--worldfootball--net.c.hs-data.com/teams/te1262/malaga-cf/records-all-time-goals/"],
  ["hist_malaga_cf","Weligton",9,"https://www--worldfootball--net.c.hs-data.com/teams/te1262/malaga-cf/records-all-time-goals/"],
  ["hist_malaga_cf","Juanpi Añor",9,"https://www--worldfootball--net.c.hs-data.com/teams/te1262/malaga-cf/records-all-time-goals/"],
  ["hist_rcd_espanyol","Joselu Mato",17,"https://as.com/resultados/ficha/deportista/joselu/18630/"],
  ["hist_rcd_espanyol","Martin Braithwaite",32,"https://es.wikipedia.org/wiki/Martin_Braithwaite"],
  ["hist_rcd_espanyol","Wu Lei",16,"https://www.lavanguardia.com/deportes/rcde-espanyol/20220811/8460892/wu-lei-deja-espanyol-regresa-china.html"],
  ["hist_celtic_fc","Kenny Dalglish",167,"https://www.celticfc.com/news/18166/"],
  ["hist_celtic_fc","Billy McNeill",34,"https://www.celticfc.com/news/16061/"],
  ["hist_celtic_fc","Georgios Samaras",74,"https://www.celticfc.com/news/11664"],
  ["hist_celtic_fc","Moussa Dembélé",51,"https://www.skysports.com/football/news/11806/11487244/moussa-dembele-leaves-celtic-for-lyon-in-gbp19-7m-deal"],
  ["hist_celtic_fc","Kyogo Furuhashi",85,"https://www.skysports.com/football/news/11787/13294924/kyogo-departs-celtic-in-10m-rennes-switch"],
  ["hist_celtic_fc","Matt O'Riley",27,"https://www.brightonandhovealbion.com/player-detail-statistics-midfielder/219249"],
  ["hist_shakhtar_donetsk","Luiz Adriano",128,"https://shakhtar.com/en/news/2025/april/19_news/19_1000-goals/"],
  ["hist_shakhtar_donetsk","Alex Teixeira",89,"https://shakhtar.com/en/news/2025/april/19_news/19_1000-goals/"],
  ["hist_shakhtar_donetsk","Marlos",71,"https://shakhtar.com/en/news/2025/april/19_news/19_1000-goals/"],
  ["hist_shakhtar_donetsk","Taison",55,"https://shakhtar.com/en/news/2025/april/19_news/19_1000-goals/"],
  ["hist_shakhtar_donetsk","Fernandinho",53,"https://shakhtar.com/en/news/2025/april/19_news/19_1000-goals/"],
  ["hist_shakhtar_donetsk","Douglas Costa",38,"https://shakhtar.com/en/news/2025/april/19_news/19_1000-goals/"],
  ["hist_shakhtar_donetsk","Willian",37,"https://shakhtar.com/en/news/2025/april/19_news/19_1000-goals/"],
  ["hist_shakhtar_donetsk","Darijo Srna",49,"https://shakhtar.com/en/news/2020/june/24_news/24_darijo-srna/"],
  ["hist_shakhtar_donetsk","Ismaily",16,"https://shakhtar.com/en/news/2022/july/31_news/31_ismaily/"],
  ["hist_shakhtar_donetsk","Taras Stepanenko",30,"https://shakhtar.com/en/news/2025/january/30_news/30_stepanenko/"],
  ["hist_galatasaray_sk","Fernando Muslera",2,"https://en.wikipedia.org/wiki/List_of_Galatasaray_S.K._footballers"],
  ["hist_galatasaray_sk","Hakan Şükür",292,"https://en.wikipedia.org/wiki/List_of_Galatasaray_S.K._footballers"],
  ["hist_galatasaray_sk","Wesley Sneijder",46,"https://en.wikipedia.org/wiki/List_of_Galatasaray_S.K._footballers"],
  ["hist_galatasaray_sk","Dries Mertens",25,"https://en.wikipedia.org/wiki/List_of_Galatasaray_S.K._footballers"],
  ["hist_galatasaray_sk","Arda Turan",48,"https://en.wikipedia.org/wiki/List_of_Galatasaray_S.K._footballers"],
  ["hist_galatasaray_sk","Okan Buruk",44,"https://en.wikipedia.org/wiki/List_of_Galatasaray_S.K._footballers"],
  ["hist_galatasaray_sk","Gheorghe Hagi",73,"https://en.wikipedia.org/wiki/List_of_Galatasaray_S.K._footballers"],
  ["hist_galatasaray_sk","Felipe Melo",18,"https://en.wikipedia.org/wiki/List_of_Galatasaray_S.K._footballers"],
  ["hist_galatasaray_sk","Selçuk İnan",59,"https://en.wikipedia.org/wiki/List_of_Galatasaray_S.K._footballers"],
  ["hist_galatasaray_sk","Burak Yılmaz",82,"https://en.wikipedia.org/wiki/List_of_Galatasaray_S.K._footballers"],
  ["hist_galatasaray_sk","Didier Drogba",20,"https://en.wikipedia.org/wiki/List_of_Galatasaray_S.K._footballers_(25%E2%80%9399_appearances)"],
  ["hist_galatasaray_sk","Mario Jardel",34,"https://en.wikipedia.org/wiki/List_of_Galatasaray_S.K._footballers_(25%E2%80%9399_appearances)"],
  ["hist_galatasaray_sk","Hakim Ziyech",8,"https://en.wikipedia.org/wiki/List_of_Galatasaray_S.K._footballers_(25%E2%80%9399_appearances)"],
  ["hist_galatasaray_sk","Wilfried Zaha",10,"https://en.wikipedia.org/wiki/List_of_Galatasaray_S.K._footballers_(25%E2%80%9399_appearances)"],
  ["hist_fenerbahce_sk","Alex de Souza",171,"https://www.transfermarkt.co/fenerbahce-istanbul/toptorschuetzen/verein/36"],
  ["hist_fenerbahce_sk","Enner Valencia",59,"https://www.transfermarkt.co/fenerbahce-istanbul/toptorschuetzen/verein/36"],
  ["hist_fenerbahce_sk","Edin Džeko",46,"https://www.transfermarkt.co/fenerbahce-istanbul/toptorschuetzen/verein/36"],
  ["hist_fenerbahce_sk","Dušan Tadić",29,"https://en.wikipedia.org/wiki/List_of_Fenerbah%C3%A7e_S.K._footballers"],
  ["hist_fenerbahce_sk","Robin van Persie",36,"https://en.wikipedia.org/wiki/List_of_Fenerbah%C3%A7e_S.K._footballers"],
  ["hist_fenerbahce_sk","Ferdi Kadıoğlu",18,"https://en.wikipedia.org/wiki/List_of_Fenerbah%C3%A7e_S.K._footballers"],
  ["hist_fenerbahce_sk","Miroslav Stoch",20,"https://en.wikipedia.org/wiki/List_of_Fenerbah%C3%A7e_S.K._footballers"],
  ["hist_besiktas_jk","Mario Gómez",28,"https://besiktask.info/en-cok-gol-atanlar/"],
  ["hist_besiktas_jk","Ryan Babel",29,"https://besiktask.info/en-cok-gol-atanlar/"],
  ["hist_besiktas_jk","Atiba Hutchinson",27,"https://besiktask.info/en-cok-gol-atanlar/"],
  ["fc_barcelona","Vitor Roque",2,"https://www.mundodeportivo.com/futbol/fc-barcelona/20260207/1002615346/2-unicos-goles-vitor-roque.html"],
  ["atletico_de_madrid","Paulo Futre",60,"https://www.atleticodemadrid.com/noticias/se-cumplen-35-anos-del-debut-de-paulo-futre"],
  ["atletico_de_madrid","João Félix",34,"https://en.atleticodemadrid.com/noticias/agreement-with-chelsea-for-the-sale-of-jo-o-felix"],
  ["hist_as_monaco","Radamel Falcao",83,"https://www.asmonaco.com/fr/news/onnis-cossou-falcao-quels-sont-les-meilleurs-buteurs-de-l-histoire-de-l-as-monaco"],
  ["hist_as_monaco","Wissam Ben Yedder",118,"https://www.asmonaco.com/fr/news/onnis-cossou-falcao-quels-sont-les-meilleurs-buteurs-de-l-histoire-de-l-as-monaco"],
  ["hist_as_monaco","Thierry Henry",28,"https://www.asmonaco.com/fr/news/onnis-cossou-falcao-quels-sont-les-meilleurs-buteurs-de-l-histoire-de-l-as-monaco"],
  ["hist_as_monaco","Fabinho",31,"https://www.asmonaco.com/en/news/happy-birthday-fabinho-2"],
  ["hist_olympique_de_marsella","Didier Drogba",32,"https://www.om.fr/en/1997-2016-the-louis-dreyfus-era"],
  ["hist_olympique_de_marsella","Jean-Pierre Papin",182,"https://www.transfermarkt.fr/olympique-marseille/toptorschuetzen/verein/244"],
  ["hist_olympique_de_marsella","André-Pierre Gignac",77,"https://www.transfermarkt.fr/olympique-marseille/toptorschuetzen/verein/244"],
  ["hist_olympique_de_marsella","Dimitri Payet",78,"https://www.transfermarkt.fr/olympique-marseille/rekordspieler/verein/244/plus/1/sort/eigentore"],
  ["hist_olympique_de_marsella","Mathieu Valbuena",38,"https://www.transfermarkt.fr/olympique-marseille/rekordspieler/verein/244/plus/1/sort/eigentore"],
  ["hist_psv_eindhoven","Memphis Depay",50,"https://www.psv.nl/en/media/article/transfer-memphis-is-completed"],
  ["hist_psv_eindhoven","Ronaldo Nazário",54,"https://www.psv.nl/en/media/article/our-heroes-ronaldo"],
  ["hist_psv_eindhoven","Luuk de Jong",186,"https://www.psv.nl/en/media/article/transfer-all-psv-transfers-in-a-row"],
  ["hist_aston_villa","Christian Benteke",49,"https://en.wikipedia.org/wiki/List_of_Aston_Villa_F.C._players"],
  ["hist_aston_villa","Peter Withe",90,"https://www.avfc.co.uk/news/2026/april/29/prematch-nottingham-forest-connections/"],
  ["hist_aston_villa","Dwight Yorke",98,"https://www.premierleague.com/en/news/4631535/history-of-aston-villas-100-club"],
  ["hist_feyenoord","Robin van Persie",46,"https://feyenoordhistorie.nl/spelers/59-robin-van-persie"],
  ["hist_feyenoord","Giovanni van Bronckhorst",37,"https://feyenoordhistorie.nl/spelers/123-giovanni-van-bronckhorst"],
  ["hist_feyenoord","Pierre van Hooijdonk",72,"https://feyenoordhistorie.nl/spelers/65-pierre-van-hooijdonk"],
  ["hist_feyenoord","Graziano Pellè",55,"https://feyenoordhistorie.nl/spelers/760-graziano-pelle"],
  ["hist_feyenoord","Salomon Kalou",42,"https://feyenoordhistorie.nl/spelers/61-salomon-kalou"],
  ["hist_sporting_cp","Cristiano Ronaldo",5,"https://www.wikisporting.com/index.php?title=Cristiano_Ronaldo"],
  ["hist_sporting_cp","Nani",33,"https://www.wikisporting.com/index.php?title=Estat%C3%ADsticas_dos_Futebolistas_do_Sporting"],
  ["hist_sporting_cp","Luís Figo",23,"https://www.wikisporting.com/index.php?title=Estat%C3%ADsticas_dos_Futebolistas_do_Sporting"],
  ["hist_sporting_cp","William Carvalho",11,"https://www.wikisporting.com/index.php?title=Estat%C3%ADsticas_dos_Futebolistas_do_Sporting"],
  ["hist_sporting_cp","Adrien Silva",39,"https://www.wikisporting.com/index.php?title=Estat%C3%ADsticas_dos_Futebolistas_do_Sporting"],
  ["hist_sporting_cp","Sebastián Coates",37,"https://www.wikisporting.com/index.php?title=Estat%C3%ADsticas_dos_Futebolistas_do_Sporting"],
  ["hist_sporting_cp","Bas Dost",93,"https://www.wikisporting.com/index.php?title=Estat%C3%ADsticas_dos_Futebolistas_do_Sporting"],
  ["hist_sporting_cp","Bryan Ruiz",18,"https://www.wikisporting.com/index.php?title=Estat%C3%ADsticas_dos_Futebolistas_do_Sporting"],
  ["hist_sporting_cp","Rui Patrício",0,"https://www.wikisporting.com/index.php?title=Estat%C3%ADsticas_dos_Futebolistas_do_Sporting"],
  ["ampl_rangers_fc","Ally McCoist",355,"https://therangersarchives.co.uk/glasgow-rangers-player-records-2/"],
  ["ampl_rangers_fc","Paul Gascoigne",39,"https://therangersarchives.co.uk/gascoigne-paul/"],
  ["ampl_rangers_fc","Brian Laudrup",45,"https://therangersarchives.co.uk/laudrup-brian/"],
  ["ampl_rangers_fc","Barry Ferguson",60,"https://therangersarchives.co.uk/ferguson-barry/"],
  ["ampl_rangers_fc","Steven Davis",27,"https://therangersarchives.co.uk/davis-steven/"],
  ["ampl_rangers_fc","Ryan Kent",32,"https://therangersarchives.co.uk/kent-ryan/"],
  ["ampl_rangers_fc","Scott Arfield",42,"https://therangersarchives.co.uk/arfield-scott/"],
  ["ampl_rangers_fc","Alfredo Morelos",124,"https://therangersarchives.co.uk/players/"],
  ["ampl_rangers_fc","Connor Goldson",21,"https://therangersarchives.co.uk/players/"],
  ["hist_acf_fiorentina","Gabriel Batistuta",207,"https://www.calciofiorentina.it/2024/02/01/buon-compleanno-batigol/"],
  ["hist_acf_fiorentina","Roberto Baggio",55,"https://www.transfermarkt.es/ac-florenz/toptorschuetzen/verein/430"],
  ["hist_acf_fiorentina","Adrian Mutu",69,"https://violapedia.com/players/adrian-mutu/"],
  ["hist_acf_fiorentina","Stevan Jovetić",40,"https://violapedia.com/players/stevan-jovetic/"],
  ["hist_acf_fiorentina","Giacomo Bonaventura",22,"https://violapedia.com/players/giacomo-bonaventura/"],
  ["hist_nottingham_forest","John Robertson",95,"https://en.wikipedia.org/wiki/List_of_Nottingham_Forest_F.C._players"],
  ["hist_nottingham_forest","Stuart Pearce",88,"https://en.wikipedia.org/wiki/List_of_Nottingham_Forest_F.C._players"],
  ["hist_nottingham_forest","Garry Birtles",96,"https://en.wikipedia.org/wiki/List_of_Nottingham_Forest_F.C._players"],
  ["hist_psv_eindhoven","Luc Nilis",133,"https://www.psvstats.nl/nl/mostgoals"],
  ["hist_psv_eindhoven","Romário",128,"https://www.psvstats.nl/nl/mostgoals"],
  ["hist_psv_eindhoven","Ronald Koeman",63,"https://www--worldfootball--net.c.hs-data.com/teams/te1502/psv-eindhoven/records-all-time-goals/"],
  ["hist_psv_eindhoven","Georginio Wijnaldum",57,"https://www--worldfootball--net.c.hs-data.com/teams/te1502/psv-eindhoven/records-all-time-goals/"],
  ["hist_psv_eindhoven","Dries Mertens",45,"https://www--worldfootball--net.c.hs-data.com/teams/te1502/psv-eindhoven/records-all-time-goals/"],
  ["hist_psv_eindhoven","Ibrahim Afellay",38,"https://www--worldfootball--net.c.hs-data.com/teams/te1502/psv-eindhoven/records-all-time-goals/"],
  ["hist_psv_eindhoven","Arjen Robben",21,"https://www--worldfootball--net.c.hs-data.com/teams/te1502/psv-eindhoven/records-all-time-goals/"],
  ["hist_psv_eindhoven","Marco van Ginkel",34,"https://www--worldfootball--net.c.hs-data.com/teams/te1502/psv-eindhoven/records-all-time-goals/"],
  ["hist_psv_eindhoven","Hirving Lozano",51,"https://www.tvazteca.com/aztecadeportes/numeros-despide-hirving-chucky-lozano-futbol-europeo/"],
  ["hist_olympiacos_fc","Youssef El-Arabi",94,"https://www.fotmob.com/es/players/161291/youssef-el-arabi"],
  ["hist_olympiacos_fc","Mathieu Valbuena",18,"https://www--worldfootball--net.c.hs-data.com/teams/te1418/olympiacos-fc/records-all-time-goals/"],
  ["hist_olympiacos_fc","Stevan Jovetić",8,"https://www--worldfootball--net.c.hs-data.com/teams/te1418/olympiacos-fc/records-all-time-goals/"],
  ["hist_olympiacos_fc","James Rodríguez",5,"https://www.transfermarkt.es/-iquest-siguiente-paso-en-la-carrera-de-james-rodriguez-de-real-madrid-a-leon-desde-2020/view/news/462247"],
  ["hist_rb_salzburgo","Patson Daka",68,"https://www.transfermarkt.es/red-bull-salzburg/topTorschuetzen/verein/409"],
  ["hist_rb_salzburgo","Sadio Mané",45,"https://www.transfermarkt.es/red-bull-salzburg/topTorschuetzen/verein/409"],
  ["hist_rb_salzburgo","Hwang Hee-chan",45,"https://www.transfermarkt.es/red-bull-salzburg/topTorschuetzen/verein/409"],
  ["hist_rb_salzburgo","Noah Okafor",34,"https://www.acmilan.com/en/news/articles/extra/2023-07-22/official-statement-noah-okafor"],
  ["hist_rb_salzburgo","Brenden Aaronson",13,"https://www.xgstat.com/competitions/premier-league/2025-2026/players/brenden-aaronson/history/career"],
  ["hist_rsc_anderlecht","Matías Suárez",68,"https://www.rsca.be/en/news/matias-suarez"],
  ["hist_rsc_anderlecht","Anders Dreyer",31,"https://www.sandiegofc.com/news/san-diego-fc-signs-winger-anders-dreyer-to-a-designated-player-contract"],
  ["hist_dinamo_zagreb","Bruno Petković",88,"https://gnkdinamo.hr/en/news/gnk-dinamo-i-bruno-petkovic-sporazumno-raskinuli-ugovor"],
  ["hist_dinamo_zagreb","Mario Mandžukić",53,"https://www.acmilan.com/en/news/articles/focus/2021-01-20/mario-mandzukic-in-focus"],
  ["ampl_panathinaikos_fc","Marcus Berg",95,"https://www.pao.gr/matches/o-dikos-mas-markous-mpergk/"],
  ["ampl_panathinaikos_fc","Djibril Cissé",55,"https://en.wikipedia.org/wiki/Djibril_Ciss%C3%A9"],
  ["hist_losc_lille","Eden Hazard",50,"https://www.losc.fr/meilleurs-buteurs-de-lhistoire-du-losc"],
  ["hist_losc_lille","Yohan Cabaye",37,"https://www.losc.fr/meilleurs-buteurs-de-lhistoire-du-losc"],
  ["hist_losc_lille","Jonathan Bamba",29,"https://losc.fr/en/node/11229"],
  ["hist_losc_lille","Burak Yılmaz",25,"https://www.losc.fr/node/9305"],
  ["hist_vfb_stuttgart","Mario Gómez",110,"https://www.vfb.de/de/vfb/aktuell/neues/profis/2020/danke-mario-gomez/"],
  ["hist_vfb_stuttgart","Cacau",109,"https://www.vfb.de/en/vfb/latest/news/club/2020/60--geburtstag-fritz-walter/"],
  ["hist_vfb_stuttgart","Thomas Hitzlsperger",30,"https://www--worldfootball--net.c.hs-data.com/teams/te2076/vfb-stuttgart/records-all-time-goals/"],
  ["hist_vfb_stuttgart","Christian Gentner",50,"https://www.vfb.de/de/vfb/aktuell/neues/profis/2019/danke-christian-gentner/"],
  ["hist_vfb_stuttgart","Sami Khedira",16,"https://www.transfermarkt.com/vfb-stuttgart/topTorschuetzen/verein/79/page/5"],
  ["hist_vfb_stuttgart","Timo Werner",14,"https://www.transfermarkt.com/vfb-stuttgart/topTorschuetzen/verein/79/page/5"],
  ["hist_vfb_stuttgart","Saša Kalajdžić",24,"https://www.vfb.de/en/vfb/latest/news/professionals/2223/wechsel-sasa-kalajdzic/"],
  ["hist_vfb_stuttgart","Enzo Millot",22,"https://www.vfb.de/en/vfb/latest/news/professionals/2526/merci--enzo---abgangb-kopie/"],
  ["ampl_sc_braga","Francisco Trincão",9,"https://footbase.org/es/players/francisco-trincao"],
  ["ampl_sc_braga","Paulinho Fernandes",63,"https://www.transfermarkt.pt/sc-braga/toptorschuetzen/verein/1075"],
  ["ampl_sc_braga","Abel Ruiz",37,"https://en.wikipedia.org/wiki/Abel_Ruiz"],
  ["ampl_sc_braga","Simon Banza",37,"https://www--worldfootball--net.c.hs-data.com/teams/te1773/sc-braga/records-all-time-goals/"],
  ["ampl_club_brugge","Andreas Skov Olsen",49,"https://www.clubbrugge.be/en/news/andreas-skov-olsen-definitief-naar-vfl-wolfsburg"],
  ["ampl_club_brugge","Igor Thiago",29,"https://www.clubbrugge.be/en/news/rsc-anderlecht-club-facts"],
  ["ampl_club_brugge","Maxim De Cuyper",9,"https://www--worldfootball--net.c.hs-data.com/teams/te396/club-brugge-kv/records-all-time-goals/"],
  ["ampl_slavia_praga","Tomáš Souček",40,"https://en.wikipedia.org/wiki/Tom%C3%A1%C5%A1_Sou%C4%8Dek"],
  ["ampl_slavia_praga","Vladimír Coufal",7,"https://en.wikipedia.org/wiki/Vladim%C3%ADr_Coufal"],
  ["ampl_slavia_praga","Peter Olayinka",49,"https://en.wikipedia.org/wiki/Peter_Olayinka"],
  ["hist_rc_lens","Elye Wahi",12,"https://www.ogcnice.com/en/fiche/3649/elye-wahi.html"],
  ["hist_rc_lens","Raphaël Varane",2,"https://en.wikipedia.org/wiki/Rapha%C3%ABl_Varane"],
  ["hist_rc_lens","Cheick Doucouré",8,"https://www.rclensois.fr/presse/cheick-doucoure-annonce-son-depart-du-rc-lens/"],
  ["hist_feyenoord","Tyrell Malacia",4,"https://feyenoordhistorie.nl/spelers/826-tyrell-malacia"],
  ["hist_feyenoord","Oussama Idrissi",7,"https://feyenoordhistorie.nl/spelers/955-oussama-idrissi"],
  ["hist_feyenoord","Mats Wieffer",9,"https://feyenoordhistorie.nl/spelers/937-mats-wieffer"],
  ["hist_feyenoord","Yankuba Minteh",11,"https://feyenoordhistorie.nl/spelers/993-yankuba-minteh"],
  ["hist_as_monaco","Anthony Martial",15,"https://www--worldfootball--net.c.hs-data.com/teams/te136/as-monaco/records-all-time-goals/"],
  ["hist_as_monaco","Breel Embolo",22,"https://www.asmonaco.com/en/news/breel-embolo-joins-stade-rennais"],
  ["hist_as_monaco","Danijel Subašić",1,"https://www.asmonaco.com/en/news/thank-you-suba"],
  ["hist_losc_lille","Mike Maignan",0,"https://www.fotmob.com/players/466439/mike-maignan"],
  ["hist_losc_lille","Mathieu Debuchy",18,"https://www.pari-et-gagne.com/joueurclub/joueurclub-lille.html"],
  ["hist_losc_lille","Idrissa Gueye",6,"https://www.besoccer.com/player/career-path/i-gueye-52664"],
  ["hist_losc_lille","José Fonte",9,"https://losc.fr/actualites/2023-07-18/jose-fonte-capitaine-legendaire"],
  ["hist_losc_lille","Sofyan Boufal",15,"https://en.wikipedia.org/wiki/Sofiane_Boufal"],
  ["hist_losc_lille","André Gomes",4,"https://www.fotmob.com/players/361770/andre-gomes"],
  ["hist_losc_lille","Rémy Cabella",13,"https://www.fotmob.com/players/199834/remy-cabella"],
  ["hist_losc_lille","Bafodé Diakité",13,"https://losc.fr/en/node/15699"],
  ["hist_losc_lille","Lucas Chevalier",0,"https://en.wikipedia.org/wiki/Lucas_Chevalier"],
  ["hist_acf_fiorentina","Mohamed Salah",9,"https://violapedia.com/players/mohamed-salah/"],
  ["hist_acf_fiorentina","Mario Gómez",14,"https://violapedia.com/players/mario-gomez/"],
  ["hist_acf_fiorentina","Giuseppe Rossi",19,"https://violapedia.com/players/giuseppe-rossi/"],
  ["hist_acf_fiorentina","Cristiano Biraghi",15,"https://violapedia.com/players/cristiano-biraghi/"],
  ["hist_acf_fiorentina","Lucas Beltrán",16,"https://violapedia.com/players/lucas-beltran/"],
  ["hist_acf_fiorentina","Arthur Melo",2,"https://violapedia.com/players/arthur-melo/"],
  ["hist_acf_fiorentina","Christian Kouamé",11,"https://violapedia.com/players/christian-kouame/"],
  ["hist_acf_fiorentina","Yacine Adli",5,"https://fbref.com/en/players/26777636/all_comps/Yacine-Adli-Stats---All-Competitions"],
  ["hist_rc_lens","Jonathan Clauss",8,"https://www.rclensois.fr/fiche/jonathan-clauss-287.html"],
  ["hist_rc_lens","Ignatius Ganago",13,"https://www.mlssoccer.com/players/ignatius-ganago/"],
  ["hist_rc_lens","Kevin Danso",4,"https://www.rclensois.fr/fiche/kevin-danso-306.html"],
  ["hist_rc_lens","Przemysław Frankowski",20,"https://www.rclensois.fr/fiche/przemys-aw-frankowski-743.html"],
  ["hist_rc_lens","M'Bala Nzola",7,"https://footbase.org/es/players/m-bala-nzola"],
  ["hist_vfb_stuttgart","Silas Katompa Mvumpa",35,"https://www.vfb.de/en/vfb/latest/news/professionals/2526/silas-verlaesst-vfb---merci-/"],
  ["ampl_sc_braga","Alan Osório",56,"https://www.zerozero.pt/jogador/alan/142"],
  ["ampl_sc_braga","Bruma",28,"https://www.zerozero.pt/jogador/bruma/74312/epocas"],
  ["ampl_sc_braga","Vítor Oliveira",28,"https://www.zerozero.pt/jogador/vitinha/585823/equipas?redirm=1"],
  ["ampl_sc_braga","Al Musrati",15,"https://www.abola.pt/noticias/sc-braga-comunica-venda-em-definitivo-de-al-musrati-2024022720462744412"],
  ["ampl_sc_braga","Matheus Magalhães",0,"https://www.zerozero.pt/jogador/matheus-magalhaes/147075/equipas"],
  ["ampl_club_brugge","Casper Nielsen",14,"https://www--worldfootball--net.c.hs-data.com/teams/te396/club-brugge-kv/records-all-time-goals/"],
  ["ampl_club_brugge","Chemsdine Talbi",7,"https://loyalty.clubbrugge.be/nl/news/chemsdine-talbi-naar-sunderland-afc"],
  ["ampl_slavia_praga","Václav Jurečka",49,"https://www.slavia.cz/eng/article/v-clav-jure-ka-leaves-slavia-with-49-goals-31282"],
  ["ampl_slavia_praga","Antonín Kinský",0,"https://en.wikipedia.org/wiki/Anton%C3%ADn_Kinsk%C3%BD_%28footballer%2C_born_2003%29"],
  ["hist_nottingham_forest","Keylor Navas",0,"https://footbase.org/players/keylor-navas"],
  ["hist_nottingham_forest","Des Walker",1,"https://en.wikipedia.org/wiki/List_of_Nottingham_Forest_F.C._players"],
  ["hist_nottingham_forest","Peter Shilton",0,"https://en.wikipedia.org/wiki/List_of_Nottingham_Forest_F.C._players"],
  ["hist_nottingham_forest","Trevor Francis",37,"https://en.wikipedia.org/wiki/List_of_Nottingham_Forest_F.C._players"],
  ["hist_nottingham_forest","John McGovern",11,"https://en.wikipedia.org/wiki/List_of_Nottingham_Forest_F.C._players"],
  ["hist_nottingham_forest","Kenny Burns",15,"https://en.wikipedia.org/wiki/List_of_Nottingham_Forest_F.C._players"],
  ["hist_nottingham_forest","Stan Collymore",50,"https://www.thecityground.com/scorers.php"],
  ["hist_aston_villa","Gabriel Agbonlahor",86,"https://www.transfermarkt.com/aston-villa/topTorschuetzen/verein/405"],
  ["hist_aston_villa","Gareth Barry",52,"https://en.wikipedia.org/wiki/List_of_Aston_Villa_F.C._players"],
  ["hist_aston_villa","James Milner",22,"https://en.wikipedia.org/wiki/List_of_Aston_Villa_F.C._players"],
  ["hist_aston_villa","Ashley Young",39,"https://en.wikipedia.org/wiki/List_of_Aston_Villa_F.C._players"],
  ["hist_aston_villa","John Carew",47,"https://en.wikipedia.org/wiki/List_of_Aston_Villa_F.C._players"],
  ["hist_aston_villa","Fabian Delph",8,"https://en.wikipedia.org/wiki/List_of_Aston_Villa_F.C._players"],
  ["hist_nottingham_forest","Ian Bowyer",98,"https://thecityground.com/player.php?player_name=Ian+Bowyer"],
  ["hist_deportivo_de_la_coruna","Albert Luque",35,"https://www--worldfootball--net.c.hs-data.com/teams/te469/deportivo-a-coruna/records-all-time-goals/"],
  ["hist_deportivo_de_la_coruna","Filipe Luís",8,"https://www--worldfootball--net.c.hs-data.com/teams/te469/deportivo-a-coruna/records-all-time-goals/"],
  ["hist_deportivo_de_la_coruna","Alberto Lopo",14,"https://www--worldfootball--net.c.hs-data.com/teams/te469/deportivo-a-coruna/records-all-time-goals/"],
  ["hist_deportivo_de_la_coruna","Álex Bergantiños",10,"https://www--worldfootball--net.c.hs-data.com/teams/te469/deportivo-a-coruna/records-all-time-goals/"],
  ["hist_deportivo_de_la_coruna","Emre Çolak",7,"https://www--worldfootball--net.c.hs-data.com/teams/te469/deportivo-a-coruna/records-all-time-goals/"],
  ["hist_deportivo_de_la_coruna","Borja Valle",16,"https://www--worldfootball--net.c.hs-data.com/teams/te469/deportivo-a-coruna/records-all-time-goals/"],
  ["hist_celta_de_vigo","Brais Méndez",22,"https://www--worldfootball--net.c.hs-data.com/teams/te355/celta-de-vigo/records-all-time-goals/"],
  ["hist_celta_de_vigo","Pahiño",56,"https://www--worldfootball--net.c.hs-data.com/teams/te355/celta-de-vigo/records-all-time-goals/"],
  ["hist_celta_de_vigo","Alexander Mostovoi",72,"https://www--worldfootball--net.c.hs-data.com/teams/te355/celta-de-vigo/records-all-time-goals/"],
  ["hist_celta_de_vigo","Valeri Karpin",39,"https://www--worldfootball--net.c.hs-data.com/teams/te355/celta-de-vigo/records-all-time-goals/"],
  ["hist_celta_de_vigo","Gustavo López",31,"https://www--worldfootball--net.c.hs-data.com/teams/te355/celta-de-vigo/records-all-time-goals/"],
  ["hist_celta_de_vigo","Mazinho",10,"https://www--worldfootball--net.c.hs-data.com/teams/te355/celta-de-vigo/records-all-time-goals/"],
  ["hist_celta_de_vigo","Hugo Mallo",12,"https://www--worldfootball--net.c.hs-data.com/teams/te355/celta-de-vigo/records-all-time-goals/"],
  ["hist_celta_de_vigo","Mario Bermejo",15,"https://www--worldfootball--net.c.hs-data.com/teams/te355/celta-de-vigo/records-all-time-goals/"],
  ["hist_celta_de_vigo","Roberto Trashorras",19,"https://www--worldfootball--net.c.hs-data.com/teams/te355/celta-de-vigo/records-all-time-goals/"],
  ["hist_celta_de_vigo","Fabián Orellana",36,"https://www--worldfootball--net.c.hs-data.com/teams/te355/celta-de-vigo/records-all-time-goals/"],
  ["hist_celta_de_vigo","Nolito",52,"https://www--worldfootball--net.c.hs-data.com/teams/te355/celta-de-vigo/records-all-time-goals/"],
  ["hist_olympique_de_marsella","Alexis Sánchez",18,"https://www--worldfootball--net.c.hs-data.com/teams/te1421/olympique-de-marseille/records-all-time-goals/"],
  ["hist_olympique_de_marsella","Chris Waddle",27,"https://www--worldfootball--net.c.hs-data.com/teams/te1421/olympique-de-marseille/records-all-time-goals/"],
  ["hist_olympique_de_marsella","Basile Boli",26,"https://www--worldfootball--net.c.hs-data.com/teams/te1421/olympique-de-marseille/records-all-time-goals/"],
  ["hist_olympique_de_marsella","Franck Ribéry",18,"https://www--worldfootball--net.c.hs-data.com/teams/te1421/olympique-de-marseille/records-all-time-goals/"],
  ["hist_olympique_de_marsella","Samir Nasri",12,"https://www--worldfootball--net.c.hs-data.com/teams/te1421/olympique-de-marseille/records-all-time-goals/"],
  ["hist_olympique_de_marsella","Cengiz Ünder",18,"https://www--worldfootball--net.c.hs-data.com/teams/te1421/olympique-de-marseille/records-all-time-goals/"],
  ["hist_olympiacos_fc","Daniel Podence",30,"https://www--worldfootball--net.c.hs-data.com/teams/te1418/olympiacos-fc/records-all-time-goals/"],
  ["hist_olympiacos_fc","Mady Camara",21,"https://www--worldfootball--net.c.hs-data.com/teams/te1418/olympiacos-fc/records-all-time-goals/"],
  ["hist_olympiacos_fc","Giorgos Masouras",57,"https://www--worldfootball--net.c.hs-data.com/teams/te1418/olympiacos-fc/records-all-time-goals/"]
]

PROVISIONAL_GAME_TOTALS = {tuple(row) for row in [["hist_deportivo_de_la_coruna","Albert Luque"],["hist_deportivo_de_la_coruna","Filipe Luís"],["hist_deportivo_de_la_coruna","Alberto Lopo"],["hist_deportivo_de_la_coruna","Álex Bergantiños"],["hist_deportivo_de_la_coruna","Emre Çolak"],["hist_deportivo_de_la_coruna","Borja Valle"],["hist_celta_de_vigo","Brais Méndez"],["hist_celta_de_vigo","Pahiño"],["hist_celta_de_vigo","Alexander Mostovoi"],["hist_celta_de_vigo","Valeri Karpin"],["hist_celta_de_vigo","Gustavo López"],["hist_celta_de_vigo","Mazinho"],["hist_celta_de_vigo","Hugo Mallo"],["hist_celta_de_vigo","Mario Bermejo"],["hist_celta_de_vigo","Roberto Trashorras"],["hist_celta_de_vigo","Fabián Orellana"],["hist_celta_de_vigo","Nolito"],["hist_sporting_cp","Cristiano Ronaldo"],["hist_sporting_cp","Nani"],["hist_sporting_cp","Luís Figo"],["hist_sporting_cp","William Carvalho"],["hist_sporting_cp","Adrien Silva"],["hist_sporting_cp","Sebastián Coates"],["hist_sporting_cp","Bas Dost"],["hist_sporting_cp","Bryan Ruiz"],["hist_sporting_cp","Rui Patrício"],["hist_psv_eindhoven","Memphis Depay"],["hist_psv_eindhoven","Arjen Robben"],["hist_psv_eindhoven","Ronaldo Nazário"],["hist_psv_eindhoven","Georginio Wijnaldum"],["hist_psv_eindhoven","Ibrahim Afellay"],["hist_psv_eindhoven","Dries Mertens"],["hist_psv_eindhoven","Ronald Koeman"],["hist_psv_eindhoven","Hirving Lozano"],["hist_psv_eindhoven","Marco van Ginkel"],["hist_rsc_anderlecht","Matías Suárez"],["hist_rsc_anderlecht","Anders Dreyer"],["hist_olympique_de_marsella","Didier Drogba"],["hist_olympique_de_marsella","Alexis Sánchez"],["hist_olympique_de_marsella","Jean-Pierre Papin"],["hist_olympique_de_marsella","Chris Waddle"],["hist_olympique_de_marsella","Basile Boli"],["hist_olympique_de_marsella","Franck Ribéry"],["hist_olympique_de_marsella","Samir Nasri"],["hist_olympique_de_marsella","André-Pierre Gignac"],["hist_olympique_de_marsella","Mathieu Valbuena"],["hist_olympique_de_marsella","Dimitri Payet"],["hist_olympique_de_marsella","Cengiz Ünder"],["hist_vfb_stuttgart","Thomas Hitzlsperger"],["hist_olympiacos_fc","James Rodríguez"],["hist_olympiacos_fc","Youssef El-Arabi"],["hist_olympiacos_fc","Mathieu Valbuena"],["hist_olympiacos_fc","Daniel Podence"],["hist_olympiacos_fc","Stevan Jovetić"],["hist_olympiacos_fc","Mady Camara"],["hist_olympiacos_fc","Giorgos Masouras"],["hist_rb_salzburgo","Sadio Mané"],["hist_rb_salzburgo","Hwang Hee-chan"],["hist_rb_salzburgo","Patson Daka"],["hist_rb_salzburgo","Noah Okafor"],["hist_rb_salzburgo","Brenden Aaronson"],["hist_dinamo_zagreb","Bruno Petković"],["hist_dinamo_zagreb","Mario Mandžukić"],["ampl_rangers_fc","Ally McCoist"],["ampl_rangers_fc","Paul Gascoigne"],["ampl_rangers_fc","Brian Laudrup"],["ampl_rangers_fc","Barry Ferguson"],["ampl_rangers_fc","Steven Davis"],["ampl_rangers_fc","Alfredo Morelos"],["ampl_rangers_fc","Ryan Kent"],["ampl_rangers_fc","Connor Goldson"],["ampl_rangers_fc","Scott Arfield"],["ampl_sc_braga","Abel Ruiz"],["ampl_panathinaikos_fc","Djibril Cissé"],["ampl_panathinaikos_fc","Marcus Berg"],["ampl_slavia_praga","Peter Olayinka"]]}

def apply_cross_club_audit(clubs):
    for club_id, name, goals, url in AUDIT_20261208:
        club = next(c for c in clubs if c["id"] == club_id)
        matches = [p for p in club["players"] if key(p["name"]) == key(name)]
        if not matches:
            matches = [p for p in club["players"] if key(name) in {key(alias) for alias in (p.get("searchAliases") or [])}]
        if len(matches) != 1:
            print("AVISO auditoría: identidad no inequívoca; se conserva catálogo local:", club_id, name, len(matches))
            continue
        p = matches[0]
        p["clubGoals"] = goals
        p["clubGoalVerification"] = {
            "status": "source_checked",
            "scope": "official_first_team_all_competitions",
            "checkedAt": "2026-12-08",
            "timeBasis": "as_of_date" if name == "Kristjan Asllani" else "completed_club_spell",
            "sourceUrl": url,
            "sourceTitle": "Registro de competiciones · " + club["name"],
            "note": "Cifra elegida por el usuario: 98 según The City Ground; otros registros indican 96." if name == "Ian Bowyer" else "Total oficial del primer equipo; etapa finalizada. Quini: 73 en competición, no los 101 de la cifra global con amistosos." if name == "Quini" else ("Total oficial del primer equipo a 2026-12-08; cedido a Al-Jazira." if name == "Kristjan Asllani" else "Total oficial del primer equipo; etapa finalizada."),
        }
        p["catalogStatus"] = "Goles oficiales del club contrastados con fuente"
        p.pop("editorialGoalCandidate", None)
        if (club_id, name) in PROVISIONAL_GAME_TOTALS:
            p["clubGoalVerification"].update({"status": "provisional_source", "scope": "reported_club_total", "timeBasis": "source_snapshot", "note": "Cifra publicada o recuperada de la auditoría anterior; autorizada para jugar, revisión definitiva pendiente."})
            p["catalogStatus"] = "Goles del club publicados; cifra provisional para el juego"
    # Cifras de club coincidentes en dos fuentes consultadas, 2026-12-08.
    for club_id, name, goals, url, url2, *notes in [["hist_besiktas_jk","Vincent Aboubakar",60,"https://www--worldfootball--net.c.hs-data.com/teams/te221/besiktas/records-all-time-goals/","https://gundembesiktas.com/en-golculer"],["hist_besiktas_jk","Anderson Talisca",36,"https://www--worldfootball--net.c.hs-data.com/teams/te221/besiktas/records-all-time-goals/","https://footsam.com/spelare/12724"],["hist_besiktas_jk","Michy Batshuayi",14,"https://www--worldfootball--net.c.hs-data.com/teams/te221/besiktas/records-all-time-goals/","https://footbase.org/players/michy-batshuayi"],["hist_besiktas_jk","Wout Weghorst",9,"https://www--worldfootball--net.c.hs-data.com/teams/te221/besiktas/records-all-time-goals/","https://www.besoccer.com/player/w-weghorst-139516"],["hist_besiktas_jk","Gedson Fernandes",18,"https://www--worldfootball--net.c.hs-data.com/teams/te221/besiktas/records-all-time-goals/","https://arsivbesiktas.com/futbolcu/gedson-fernandes"],["hist_besiktas_jk","Rachid Ghezzal",17,"https://www--worldfootball--net.c.hs-data.com/teams/te221/besiktas/records-all-time-goals/","https://www.haberturk.com/rachid-ghezzal-besiktas-a-veda-etti-3691805-spor"],["hist_besiktas_jk","João Mário",10,"https://www--worldfootball--net.c.hs-data.com/teams/te221/besiktas/records-all-time-goals/","https://gundembesiktas.com/arsiv/oyuncu/joao-mario"],["hist_besiktas_jk","Salih Uçan",10,"https://www--worldfootball--net.c.hs-data.com/teams/te221/besiktas/records-all-time-goals/","https://gundembesiktas.com/arsiv/oyuncu/salih-ucan"],["hist_besiktas_jk","Ernest Muçi",11,"https://www--worldfootball--net.c.hs-data.com/teams/te221/besiktas/records-all-time-goals/","https://www.besoccer.com/player/e-muci-627166"],["hist_ca_osasuna","Roberto Torres",60,"https://www.noticiasdenavarra.com/osasuna/2023/01/01/roberto-torres-despide-osasuna-arropado-6326199.amp.html","https://www.transfermarkt.com/ca-osasuna/topTorschuetzen/verein/331"],["hist_ca_osasuna","Javad Nekounam",31,"https://www.laligaennumeros.es/2021/07/numeros-osasuna-primera.html?m=0","https://offsidescores.com/es/futbol/equipo/ca-osasuna/f848264c-ee59-4bb7-97af-fceafce789b8/detalle"],["hist_rcd_espanyol","Marañón",142,"https://www.laliga.com/noticias/jugadores-historicos-rcd-espanyol","https://mexpedia.org/index.php/Anexo%3AEstad%C3%ADsticas_del_Real_Club_Deportivo_Espanyol","Algunas fuentes históricas indican 144; se adopta 142 según LALIGA y tabla histórica."],["hist_rcd_espanyol","Dani Jarque",10,"https://es.besoccer.com/jugador/daniel-jarque-gonzalez","https://www.bdfutbol.com/es/p/j489.html?equip=14"],["hist_rcd_espanyol","Sergi Darder",25,"https://www.ceroacero.es/jugador/sergi-darder/142855/equipos","https://www.bdfutbol.com/es/j/j15228.html?p=stats"],["hist_rcd_espanyol","Diego López",0,"https://www.ceroacero.es/jugador/diego-lopez/1823","https://www.bdfutbol.com/es/j/j576.html?p=stats"],["ampl_levante_ud","Roger Martí",75,"https://www.levanteud.com/noticias/levante-ud-y-elche-cf-acuerdan-el-traspaso-de-roger-marti","https://www--worldfootball--net.c.hs-data.com/teams/te1207/levante-ud/records-all-time-goals/"],["ampl_levante_ud","Enis Bardhi",24,"https://www.fichajes.com/jugador/enis-bardhi/estadistica","https://sportpul.com/en/football/player/e-bardhi/"],["hist_deportivo_de_la_coruna","Fran González",62,"https://www.bdfutbol.com/es/p/j858.html?cat=COP&pp=1","https://elsitiodemiscromos.com/francisco-javier-gonzalez-perez-fran"],["hist_deportivo_de_la_coruna","Manuel Pablo",3,"https://www.bdfutbol.com/es/p/j1865.html?cat=COP","https://es.besoccer.com/jugador/manuel-pablo-23572"],["hist_malaga_cf","Duda",38,"https://es.besoccer.com/jugador/duda-28112","https://www.estadiodeportivo.com/noticias-futbol/malaga/2022/03/03/maneja-talento-futuro-malaga-guarda/383856.html"],["hist_rcd_espanyol","Sergio García",50,"https://www.rcdespanyol.com/es/noticia/sergio-garcia-no-seguira/9448","https://es.besoccer.com/jugador/trayectoria/s-garcia-27009"],["hist_rcd_espanyol","Óscar Melendo",6,"https://www.rcdespanyol.com/es/noticia/oscar-melendo-finaliza-su-etapa-en-el-rcd-espanyol/14258","https://www.zerozero.pe/jugador/oscar-melendo/525180/equipos"],["hist_rcd_espanyol","Joan Verdú",24,"https://www.mundodeportivo.com/20130830/rcd-espanyol/verdu-volvera-a-cornella-donde-lo-jugo-casi-todo_54380838274.html","https://www.bdfutbol.com/es/j/j1276.html?p=stats"],["hist_rcd_espanyol","Víctor Sánchez",11,"https://www.rcdespanyol.com/es/noticia/acuerdo-con-victor-sanchez/11434","https://es.besoccer.com/jugador/victor-sanchez-30356"],["hist_rcd_espanyol","Javi Márquez",3,"https://es.besoccer.com/jugador/j-marquez-32851","https://www.scorestv.com/es/jugador/javi-marquez-5561/fichajes"],["hist_rcd_espanyol","Pablo Zabaleta",3,"https://en.wikipedia.org/wiki/Pablo_Zabaleta","https://es.besoccer.com/jugador/trayectoria/p-zabaleta-7502"],["sevilla_fc","Carlos Marchena",1,"https://www.bdfutbol.com/es/p/j363.html?pc=1","https://es.besoccer.com/jugador/c-marchena-23378"],["sevilla_fc","Fernando Navarro",0,"https://es.besoccer.com/jugador/f-navarro-23482","https://www.zerozero.com.mx/jugador/fernando-navarro/752"],["hist_deportivo_de_la_coruna","Álvaro Arbeloa",0,"https://www.bdfutbol.com/es/p/j123.html?cat=1a&pinc=1","https://www.ceroacero.com.co/jugador/alvaro-arbeloa/10587/equipos"],["ampl_levante_ud","Arouna Koné",17,"https://www--worldfootball--net.c.hs-data.com/teams/te1207/levante-ud/records-all-time-goals/","https://museo.levanteud.com/2021/07/22/kone-el-mayor-goleador-levantinista-en-una-campana-en-primera-division/"],["ampl_levante_ud","Vicente Iborra",16,"https://www--worldfootball--net.c.hs-data.com/teams/te1207/levante-ud/records-all-time-goals/","https://www.infobae.com/espana/agencias/2025/03/12/iborra-ya-es-el-tercer-jugador-con-mas-partidos-en-la-historia-del-levante/"],["ampl_levante_ud","José Campaña",19,"https://www--worldfootball--net.c.hs-data.com/teams/te1207/levante-ud/records-all-time-goals/","https://www.levanteud.com/noticias/el-levante-ud-y-jose-campana-separan-sus-caminos"],["ampl_levante_ud","Gonzalo Melero",17,"https://www--worldfootball--net.c.hs-data.com/teams/te1207/levante-ud/records-all-time-goals/","https://www.levanteud.com/noticias/el-levante-ud-y-la-ud-almeria-acuerdan-el-traspaso-de-gonzalo-melero-1"],["ampl_levante_ud","Dani Gómez",16,"https://www--worldfootball--net.c.hs-data.com/teams/te1207/levante-ud/records-all-time-goals/","https://es.besoccer.com/jugador/dani-gomez-312225"],["ampl_levante_ud","Mohamed Bouldini",16,"https://www--worldfootball--net.c.hs-data.com/teams/te1207/levante-ud/records-all-time-goals/","https://www.levanteud.com/noticias/el-levante-ud-acuerda-con-el-rc-deportivo-el-traspaso-de-m-bouldini"],["ampl_levante_ud","Sergio Postigo",6,"https://www--worldfootball--net.c.hs-data.com/teams/te1207/levante-ud/records-all-time-goals/","https://www.levanteud.com/noticias/postigo-renueva-su-compromiso-con-el-levante-ud"],["ampl_levante_ud","Carlos Álvarez",14,"https://www--worldfootball--net.c.hs-data.com/teams/te1207/levante-ud/records-all-time-goals/","https://es.wikipedia.org/wiki/Carlos_%C3%81lvarez_Rivera","Total publicado en ambos registros consultados; jugador en activo, cifra sujeta a cambios."],["hist_getafe_cf","Jorge Molina",52,"https://mundial.club/club/getafe","https://es.wikipedia.org/wiki/Getafe_Club_de_F%C3%BAtbol"],["hist_getafe_cf","Ángel Rodríguez",46,"https://mundial.club/club/getafe","https://mexpedia.org/index.php/Anexo%3AFutbolistas_del_Getafe_Club_de_F%C3%BAtbol"],["hist_getafe_cf","Jaime Mata",46,"https://mundial.club/club/getafe","https://es.wikipedia.org/wiki/Getafe_Club_de_F%C3%BAtbol"],["hist_getafe_cf","Roberto Soldado",33,"https://www.laligaennumeros.es/2019/07/numeros-getafe-primera.html","https://mexpedia.org/index.php/Anexo%3AFutbolistas_del_Getafe_Club_de_F%C3%BAtbol"],["hist_getafe_cf","Pedro León",26,"https://www.laliga.com/noticias/jugadores-historicos-getafe-cf","https://mexpedia.org/index.php/Anexo%3AFutbolistas_del_Getafe_Club_de_F%C3%BAtbol"],["hist_getafe_cf","Pablo Sarabia",15,"https://elpais.com/deportes/2016/06/09/actualidad/1465489071_481230.html","https://as.com/futbol/2019/11/25/champions/1574717786_193945.html","Dos medios publican 15 goles; otros registros indican 12 o 14. Se mantiene provisional."],["hist_deportivo_alaves","Joselu Mato",36,"https://www.relevo.com/futbol/liga-primera/trayectoria-joselu-equipos-jugado-goles-20231130143610-nt.html","https://www.mundodeportivo.com/futbol/20230616/1002024473/cifras-avalan-fichaje-joselu-real-madrid.html"],["hist_deportivo_alaves","Manu García",19,"https://manugarcia19.com/la-despedida/","https://www.mundodeportivo.com/futbol/alaves/20210526/493941846079/alaves-manu-garcia-marcha.html"],["hist_deportivo_alaves","Theo Hernández",2,"https://fbref.com/en/players/d4c9725f/all_comps/Theo-Hernandez-Stats---All-Competitions","https://www.fichajes.com/jugador/theo-hernandez/estadistica"],["hist_deportivo_alaves","Samu Omorodion",8,"https://fbref.com/en/players/dc44b03c/all_comps/Samu-Omorodion-Stats---All-Competitions","https://es.besoccer.com/jugador/trayectoria/omorodion-950544"],["hist_deportivo_alaves","Jonathan Calleri",9,"https://fbref.com/en/players/6922f806/all_comps/Jonathan-Calleri-Stats---All-Competitions","https://www.fichajes.com/jugador/jonathan-calleri/estadistica"],["hist_deportivo_alaves","Edgar Méndez",15,"https://fbref.com/en/players/aed746df/all_comps/Edgar-Mendez-Stats---All-Competitions","https://www.besoccer.com/player/career-path/edgar-82134"],["hist_deportivo_alaves","Fernando Pacheco",0,"https://www.fotmob.com/es/players/241059/fernando-pacheco","https://www.rotascore.com/es/player/fernando-pacheco/x7lm7phojy3m2wd"],["ampl_levante_ud","Aitor Fernández",0,"https://www.fotmob.com/es/players/213471/aitor-fernandez","https://footystats.org/players/spain/aitor-fernandez"],["hist_rcd_espanyol","Joan García",0,"https://www.fotmob.com/players/1167220/joan-garcia","https://footystats.org/players/spain/joan-garcia"],["hist_olympique_de_marsella","Steve Mandanda",0,"https://www.fotmob.com/es-419/players/31293/steve-mandanda","https://footystats.org/players/france/steve-mandanda"],["hist_psv_eindhoven","Walter Benítez",0,"https://www.fotmob.com/es/players/448897/walter-benitez","https://theanalyst.com/players/6184/walter-benitez/career"],["hist_feyenoord","Dirk Kuyt",119,"https://www.transfermarkt.com/feyenoord-rotterdam/topTorschuetzen/verein/234","https://records.soccer/club/nl/feyenoord"],["real_sociedad","Asier Illarramendi",11,"https://en.wikipedia.org/wiki/Asier_Illarramendi","https://www.statbunker.com/players/getPlayerStats?player_id=37442"],["hist_celtic_fc","Artur Boruc",0,"https://www.thecelticwiki.com/players/all-time-a-to-z-of-celtic-players/b/boruc-artur/","https://en.wikipedia.org/wiki/Artur_Boruc","No se cuentan los penaltis de tandas."],["hist_celtic_fc","Joe Hart",0,"https://www.fotmob.com/es/players/31432/joe-hart","https://442ball.com/en/player/j-hart"],["hist_celtic_fc","Kasper Schmeichel",0,"https://www.besoccer.com/player/career-path/k-schmeichel-50","https://theanalyst.com/players/9807/kasper-schmeichel/career"],["hist_aston_villa","Emiliano Martínez",0,"https://www.fotmob.com/en-GB/players/268375/emiliano-martinez","https://www.transfermarkt.es/emiliano-martinez/alletore/spieler/111873"],["ampl_rangers_fc","Jack Butland",0,"https://www.fotmob.com/players/288880/jack-butland","https://theanalyst.com/players/9536/jack-butland/career"],["ampl_club_brugge","Simon Mignolet",0,"https://theanalyst.com/players/8102/simon-mignolet/career","https://www.simonmignolet.com/career"],["hist_rc_lens","Brice Samba",0,"https://www.fotmob.com/es/players/279714/brice-samba","https://app.francefootball.fr/fiche/joueur/brice-samba/10000000000000000000011883"],["hist_rc_lens","Jean-Louis Leca",0,"https://en.wikipedia.org/wiki/Jean-Louis_Leca","https://www.fotmob.com/players/11316/jean-louis-leca"],["hist_dinamo_zagreb","Dominik Livaković",0,"https://www.fotmob.com/players/383971/dominik-livakovic","https://theanalyst.com/players/6868/dominik-livakovic/career"],["athletic_club","Julen Agirrezabala",0,"https://www.fotmob.com/players/1280020/julen-agirrezabala","https://en.wikipedia.org/wiki/Julen_Agirrezabala"],["hist_shakhtar_donetsk","Anatoliy Trubin",0,"https://www.fotmob.com/es/players/1022350/anatolii-trubin","https://theanalyst.com/players/9023/anatoliy-trubin/career"],["hist_fc_copenhague","Kamil Grabara",0,"https://www.fck.dk/en/spiller/kamil-grabara","https://www.fotmob.com/players/760722/kamil-grabara"],["hist_vfb_stuttgart","Alexander Nübel",0,"https://www.fotmob.com/es/players/554534/alexander-nubel","https://theanalyst.com/players/522/alexander-nubel/career"],["hist_rsc_anderlecht","Silvio Proto",0,"https://en.wikipedia.org/wiki/Silvio_Proto","https://www.anderlecht-online.be/en/playershistory/264","El gol de su carrera fue con Germinal Beerschot, no con Anderlecht."],["hist_celtic_fc","Jimmy Johnstone",129,"https://www.scottishfootballmuseum.org.uk/exhibitions/hall-of-fame/jimmy-johnstone/","https://en.wikipedia.org/wiki/Jimmy_Johnstone"],["hist_celtic_fc","Shunsuke Nakamura",34,"https://thecelticstar.com/twenty-years-ago-today-celtic-sign-the-king-of-japan/","https://www.hellorayo.co.uk/clyde/sport/football-news/shunsuke-nakamura-announces-retirement-at-end-of-2022"],["real_sociedad","Xabi Alonso",10,"https://www.bdfutbol.com/es/p/j2642.html?equip=2","https://es.besoccer.com/jugador/trayectoria/x-alonso-483"],["real_sociedad","David Zurutuza",22,"https://www.bdfutbol.com/es/j/j6322.html?p=stats","https://www.mundodeportivo.com/futbol/real-sociedad/20220419/1001789645/zuru-zuru-pelirrojo-recibira-insignia-oro-brillantes-barca.html"],["real_sociedad","Iñigo Martínez",18,"https://es.besoccer.com/jugador/I-Martinez-67815","https://www.fotmob.com/es/players/282676/inigo-martinez"],["hist_deportivo_de_la_coruna","Donato Gama",54,"https://www.bdfutbol.com/es/j/j616.html?p=stats","https://www.mundodeportivo.com/futbol/20190827/464282447635/donato-vuelve-al-depor-para-ser-su-representante-institucional.html"],["hist_deportivo_de_la_coruna","Fabricio Coloccini",5,"https://www.bdfutbol.com/es/p/j730.html?equip=7","https://es.besoccer.com/jugador/trayectoria/f-coloccini-7202"],["hist_rayo_vallecano","Stole Dimitrievski",0,"https://www.bdfutbol.com/es/e/egols5.html","https://footbase.org/players/stole-dimitrievski"],["hist_deportivo_de_la_coruna","Germán Lux",0,"https://www.bdfutbol.com/es/j/j4037.html?p=stats","https://en.wikipedia.org/wiki/Germ%C3%A1n_Lux"],["hist_deportivo_de_la_coruna","José Francisco Molina",0,"https://www.bdfutbol.com/es/p/j1431.html?equip=13&pgep=pe","https://offsidescores.com/es/jugador/jose-francisco-molina/ee41f600-4e3d-432e-a945-fa233aad8ca6/detalle"],["ampl_elche_cf","Nino Martínez",135,"https://www.elchecf.es/noticias/gracias-leyenda-eterna","https://www.europapress.es/deportes/futbol-00162/noticia-nino-anuncia-retirada-40-anos-carrera-exitos-20210607201713.html"],["hist_rayo_vallecano","Radamel Falcao",12,"https://fbref.com/en/players/66116290/all_comps/Radamel-Falcao-Stats---All-Competitions","https://es.wikipedia.org/wiki/Radamel_Falcao"],["hist_rayo_vallecano","Alberto Bueno",28,"https://fbref.com/en/players/9b878773/all_comps/Alberto-Bueno-Stats---All-Competitions","https://statbunker.com/players/getPlayerStats?player_id=30119"],["hist_nottingham_forest","Pierre van Hooijdonk",41,"https://www.thecityground.com/player.php?player_name=Pierre+Van+Hooijdonk","https://www.fourfourtwo.com/features/pierre-van-hooijdonk-one-one-i-shouldve-waited-going-strike-forest-dave-bassett-was-a-snake"],["ampl_rangers_fc","Antonio Čolak",18,"https://www.rangers.co.uk/article/antonio-colak-leaves-rangers-for-parma/7HHcZ9Ff4SNMADc9jYB8T5","https://therangersarchives.co.uk/colak-antonio/"],["hist_as_monaco","James Rodríguez",10,"https://www.ceroacero.com.co/jugador/james-rodriguez/86924?epoca_id=143","https://en.wikipedia.org/wiki/James_Rodr%C3%ADguez"],["hist_sporting_cp","Dário Essugo",0,"https://es.wikipedia.org/wiki/D%C3%A1rio_Essugo","https://footbase.org/players/dario-essugo"],["hist_olympique_de_marsella","Loïc Rémy",42,"https://www.footballclubdemarseille.fr/joueurs-om/remy-loic?tab=competitions","https://www.omstatsclub.com/acteur.php?acteur=5611"],["hist_rb_salzburgo","Naby Keïta",20,"https://www.fotmob.com/es/players/508889/naby-keita","https://en.wikipedia.org/wiki/Naby_Ke%C3%AFta"],["hist_olympiacos_fc","Marcelo Vieira",3,"https://ge.globo.com/futebol/futebol-internacional/noticia/2023/02/24/marcelo-no-olympiacos-10-jogos-e-tres-gols-em-seis-meses.ghtml","https://us.marca.com/soccer/2023/02/18/63f0ba75e2704e8f3a8b45d2.html"],["hist_malaga_cf","Ruud van Nistelrooy",5,"https://www.elespanol.com/malaga/deporte/malaga-c-f/20240313/van-nistelrooy-no-olvida-malaga-cf-paso-club-blanquiazul/839666244_0.html","https://es.wikipedia.org/wiki/Ruud_van_Nistelrooy"]]:
        club = next(c for c in clubs if c["id"] == club_id)
        matches = [p for p in club["players"] if key(p["name"]) == key(name)]
        if not matches:
            matches = [p for p in club["players"] if key(name) in {key(alias) for alias in (p.get("searchAliases") or [])}]
        if len(matches) != 1:
            print("AVISO auditoría: identidad no inequívoca; se conserva catálogo local:", club_id, name, len(matches))
            continue
        p = matches[0]
        if p.get("clubGoals") is not None:
            continue
        p["clubGoals"] = goals
        p["clubGoalVerification"] = {"status": "provisional_source", "scope": "reported_club_total", "checkedAt": "2026-12-08", "timeBasis": "source_snapshot", "sourceUrl": url, "additionalSourceUrls": [url2], "sourceTitle": "Dos registros de goles de club", "note": notes[0] if notes else "Coincidencia de cifra en dos sitios consultados; total de club publicado para el juego."}
        p["catalogStatus"] = "Goles de club publicados en dos fuentes; cifra provisional para el juego"
        p.pop("editorialGoalCandidate", None)
    # Cifras contrastadas el 2026-12-09; solo fichas pendientes.
    for club_id, name, goals, url, url2 in [["hist_dinamo_zagreb","Josip Šutalo",7,"https://www.transfermarkt.com/gnk-dinamo-zagreb/toptorschuetzen/verein/419/wettbewerb_id/alle/position/Abwehr/detailposition/alle","https://en.wikipedia.org/wiki/Josip_%C5%A0utalo"],["hist_dinamo_zagreb","Dejan Lovren",4,"https://sportnet.hr/nogomet/klubovi/dinamo/?igracID=563&sID=19","https://en.wikipedia.org/wiki/Dejan_Lovren"],["hist_dinamo_zagreb","Stefan Ristovski",7,"https://gnkdinamo.hr/hr/vijesti/dragi-rile-hvala-ti-na-cetiri-i-pol-nezaboravne-godine","https://www.fotmob.com/players/268261/stefan-ristovski"]]:
        club = next(c for c in clubs if c["id"] == club_id)
        matches = [p for p in club["players"] if key(p["name"]) == key(name)]
        if len(matches) != 1 or matches[0].get("clubGoals") is not None:
            continue
        p = matches[0]
        p["clubGoals"] = goals
        p["clubGoalVerification"] = {"status": "provisional_source", "scope": "official_first_team_all_competitions", "checkedAt": "2026-12-09", "timeBasis": "completed_club_spell", "sourceUrl": url, "additionalSourceUrls": [url2], "sourceTitle": "Dos registros de goles de club", "note": "Coincidencia de goles del primer equipo en dos fuentes consultadas."}
        p["catalogStatus"] = "Goles de club publicados en dos fuentes; cifra provisional para el juego"
        p.pop("editorialGoalCandidate", None)
    print(f"OK auditoría multiclub: {len(AUDIT_20261208)} fichas actualizadas")

def patch(root):
    path=root/"app/src/main/assets/index.html"
    html=path.read_text(encoding="utf-8")
    marker="const CLUBS_DB="
    start=html.index(marker)+len(marker)
    clubs,consumed=json.JSONDecoder().raw_decode(html[start:])
    end=start+consumed
    assert html[end:].startswith(";")
    before=sum(len(c["players"]) for c in clubs)
    candidates=[c for c in clubs if key(c["id"]) in {"barcelona","fcbarcelona","barca","fcb"} or key(c.get("name","")) in {"barcelona","fcbarcelona","futbolclubbarcelona","barca"}]
    assert len(candidates)==1, "Barcelona club identifier not unique"
    players=candidates[0]["players"]
    initial=len(players)
    existing={}
    for p in players:
        for n in [p["name"],*(p.get("searchAliases") or [])]:
            existing.setdefault(key(n),[]).append(p)
    assert len({key(r["name"]) for r in ROWS})==len(ROWS)
    added=matched=confirmed=new_confirmed=0
    processed=set()
    review=[]
    for rank,row in enumerate(ROWS,1):
        name=row["name"]
        aliases=row["aliases"]
        matches={id(p):p for n in [name,*aliases] for p in existing.get(key(n),[])}
        p=next(iter(matches.values()),None) if len(matches)==1 else None
        # Avoid merging two different Luis Suárez or Marcos Alonso; no ambiguous aliases.
        if name=="Luis Suárez Díaz" and p is not None and ("miramontes" in key(p["name"]) or p.get("clubGoals")==80):
            p=None
            matches={0:None,1:None}
        if name=="Marcos Alonso Peña" and p is not None and "peña" not in p["name"].lower() and "padre" not in p["name"].lower():
            p=None
            matches={0:None,1:None}
        if len(matches)>1 or (name in REVIEW and p is None) or (p is not None and id(p) in processed):
            review.append({"name":name,"reportedGoals":row["goals"],"status":"pending_identity_or_alias"})
            continue
        accepted=name in OFFICIAL
        candidate={"reportedGoals":row["goals"],"status":"pending","scope":"unconfirmed_reported_total","note":"Cifra de la recopilación inicial, pendiente de verificar; no se usa como total de juego."}
        if accepted:
            total,source,*extra=OFFICIAL[name]
            candidate.update({"verifiedGoals":total,"officialSourceUrl":source,"status":"verified"})
            verification={"status":"verified","scope":"official_total","sourceUrl":source,"sourceTitle":"FC Barcelona" if "fcbarcelona.com" in source else "2026-27 season statistics","checkedAt":"2026-12-07","note":"Primer equipo, partidos oficiales; corte 5 de diciembre de 2026 para jugadores en activo."}
            if extra:
                verification["additionalSourceUrls"]=extra
            if source==SEASON:
                verification["note"]="Total de la temporada 2026/27, primera temporada del jugador con el club, según registro de goleadores."
        else:
            total=None
            verification={"status":"pending","scope":"official_total","sourceUrl":PENDING_SOURCE,"note":candidate["note"]}
        # Do not publish a second identity under a generic alias; preserve pre-existing records.
        if p is None:
            p={"id":f"barcelona-hist-{rank:03d}","name":name,"pos":"—","era":"Histórico · fechas pendientes","clubGoals":total,"careerGoals":None,"clubGoalVerification":verification,"careerGoalVerification":{"status":"not_assessed"},"searchAliases":aliases,"catalogStatus":"Total oficial publicado" if accepted else "Goles oficiales pendientes"}
            players.append(p)
            added+=1
            new_confirmed+=int(accepted)
        else:
            matched+=1
            p["searchAliases"]=list(dict.fromkeys([*(p.get("searchAliases") or []),name,*aliases]))
            if accepted:
                p["clubGoals"]=total
                p["clubGoalVerification"]=verification
                p["catalogStatus"]="Total oficial publicado"
        confirmed+=int(accepted)
        p["editorialGoalCandidate"]=candidate
        processed.add(id(p))
        for alias in [name,*aliases]:
            bucket=existing.setdefault(key(alias),[])
            if not any(x is p for x in bucket):
                bucket.append(p)
    total=sum(len(c["players"]) for c in clubs)
    assert total==before+added and len(players)==initial+added
    assert added+matched+len(review)==len(ROWS)
    assert len({p["id"] for p in players})==len(players)
    apply_cross_club_audit(clubs)
    new=html[:start]+json.dumps(clubs,ensure_ascii=False,separators=(",",":")).replace("</","<\\/")+html[end:]
    new,n=re.subn(r"const CATALOG_LENGTH="+str(before)+r";",f"const CATALOG_LENGTH={total};",new)
    assert n==1
    assert sum(len(c["players"]) for c in json.JSONDecoder().raw_decode(new[new.index(marker)+len(marker):])[0])==total
    path.write_text(new,encoding="utf-8")
    (root/"docs"/"BARCELONA_PENDIENTES_IDENTIDAD.json").write_text(json.dumps(review,ensure_ascii=False,indent=2),encoding="utf-8")
    print(f"OK Barcelona: {added} altas, {matched} existentes, {len(review)} en revisión, {confirmed} totales verificados ({new_confirmed} nuevas), {added-new_confirmed} altas pendientes, {len(players)} fichas Barcelona, {total} fichas globales")

if __name__=="__main__":
    patch(Path(sys.argv[1]))
