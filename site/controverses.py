# Les 20 lois controversées : textes, et numéros des scrutins (détail des votes dans votes_controverses.txt).
# scrutins = [(législature:numéro, lecture, objet)], le vote qui a réuni le plus de députés en premier.
VP='https://www.vie-publique.fr/loi/'
PS='https://www.publicsenat.fr/'
LCP='https://lcp.fr/actualites/'
def q(qui,quoi,url): return dict(qui=qui,quoi=quoi,url=url)
def cc(resultat,detail,url,decision=None): return dict(resultat=resultat,detail=detail,url=url,decision=decision)
PHILIPPE="Édouard Philippe, Premier ministre"
BORNE="Élisabeth Borne, Première ministre"
GOUV="Projet de loi du gouvernement"
R1,CMP,DEF='1re lecture','CMP','lecture définitive'
C={}

u=VP+'298544-loi-fin-de-vie-droit-laide-mourir-18-aout-2026'
C['aide_a_mourir']=dict(court="Aide à mourir",theme="Fin de vie",promulgation='2026-08-18',
 titre="loi n° 2026-794 du 18 août 2026 relative au droit à l'aide à mourir",
 gouvernement="Sébastien Lecornu, Premier ministre ; Stéphanie Rist (Santé)",origine="Proposition de loi d'Olivier Falorni (Les Démocrates)",
 pourquoi="Elle autorise pour la première fois en France l'administration d'une substance mortelle à un malade qui le demande. Pour les uns c'est une dernière liberté, pour les autres une rupture avec le soin.",
 resume="Un adulte atteint d'une maladie grave et incurable peut demander une aide à mourir. Il s'administre lui-même la substance, sauf s'il en est physiquement incapable.",
 mesures=["Cinq conditions : être majeur, français ou résident, atteint d'une affection grave et incurable qui engage le pronostic vital, en phase avancée ou terminale, avec une souffrance que rien ne soulage, et décider librement","Un médecin répond dans les 15 jours, puis le malade a deux jours de réflexion","Clause de conscience pour les soignants","Prise en charge à 100 % par l'Assurance maladie"],
 sujets=["fin de vie","soins palliatifs","rôle du médecin","protection des personnes vulnérables"],
 critiques=[q("SFAP (soins palliatifs), Ségolène Perruchio","Elle reproche à la loi de confondre le soin et la mort provoquée, et rappelle qu'environ la moitié des malades concernés meurent sans avoir eu accès aux soins palliatifs.","https://www.sfap.org/app/uploads/2026/08/CP-SFAP-CC-1408.pdf"),
  q("Bruno Retailleau, président des Républicains","Il y voit une défaite de la fraternité.","https://fr.aleteia.org/2026/07/01/fin-de-vie-apres-le-vote-a-lassemblee-nationale-les-reactions-se-multiplient/"),
  q("Église catholique et Alliance Vita","L'archevêque de Paris Laurent Ulrich et l'association demandent de développer d'abord les soins palliatifs.","https://fr.aleteia.org/2026/07/01/fin-de-vie-apres-le-vote-a-lassemblee-nationale-les-reactions-se-multiplient/")],
 defenseurs=[q("Olivier Falorni, auteur du texte","Il estime que des malades déjà condamnés n'ont pas à subir en plus une agonie.",LCP+"aide-a-mourir-pour-l-artisan-de-la-loi-olivier-falorni-l-aboutissement-d-un-jour-sans"),
  q("Emmanuel Macron et le gouvernement","Le président souhaitait cette réforme, et le gouvernement a donné le dernier mot à l'Assemblée pour qu'elle aboutisse.",LCP+"aide-a-mourir-l-assemblee-a-definitivement-adopte-la-loi-instaurant-ce-nouveau-droit")],
 cc=cc("conforme avec réserves","Aucune censure, trois réserves : elles portent sur les majeurs protégés, la clause de conscience des pharmaciens et le droit de certains établissements privés de refuser.",u,"n° 2026-910 DC du 14 août 2026"),
 aujourdhui="Promulguée. Les décrets et les premières demandes sont annoncés pour janvier 2027.",
 senat="rejetée trois fois en 2026, l'Assemblée a eu le dernier mot",
 remarque="Presque tous les groupes sont divisés. Douze députés RN ont voté pour, seize députés MoDem et dix-huit Horizons contre.",
 scrutins=[('17:8280',DEF),('17:2107',R1)])

u=VP+'293913-entreprises-loi-sve-du-26-mai-2026-simplification-de-la-vie-economique'
C['simplification']=dict(court="Simplification et fin des ZFE",theme="Économie et environnement",promulgation='2026-05-26',
 titre="loi n° 2026-403 du 26 mai 2026 de simplification de la vie économique",
 gouvernement="Texte présenté par Bruno Le Maire en avril 2024, adopté sous Sébastien Lecornu",origine=GOUV,
 pourquoi="Un texte technique pour les entreprises est devenu le véhicule de la suppression des zones à faibles émissions, votée contre l'avis du gouvernement. Le Conseil constitutionnel l'a retirée.",
 resume="La loi allège des démarches pour les entreprises et supprime des commissions consultatives. Les députés y avaient ajouté la fin des ZFE et un assouplissement des règles sur l'artificialisation des sols.",
 mesures=["CENSURÉ : suppression des zones à faibles émissions (ZFE)","CENSURÉ : assouplissement de l'objectif « zéro artificialisation nette »","Grands centres de données reconnus comme projets d'intérêt national majeur","Loyers commerciaux payables au mois","Suppression de commissions consultatives"],
 sujets=["voiture en ville","qualité de l'air","artificialisation des sols","règles des entreprises"],
 critiques=[q("Députés socialistes, écologistes et une partie du camp gouvernemental","Ils ont saisi le Conseil constitutionnel, notamment contre la fin des ZFE.",LCP+"zfe-le-conseil-constitutionnel-censure-la-suppression-des-zones-a-faibles-emissions"),
  q("Gouvernement","Il s'opposait lui-même à la suppression des ZFE, ajoutée par les députés.",LCP+"la-suppression-des-zfe-confirmee-lors-de-l-ultime-vote-sur-la-loi-de-simplification-a-l")],
 defenseurs=[q("Pierre Meurin (RN) et la droite","Ils accusent les ZFE d'exclure des grandes villes les automobilistes les plus pauvres.",LCP+"zfe-le-rn-ne-parvient-pas-a-faire-voter-leur-suppression-lors-de-sa-niche-parlementaire"),
  q("Catherine Di Folco, sénatrice LR","Rapporteure du texte, elle estime que le Sénat puis l'Assemblée l'ont renforcé.",PS+"actualites/politique/le-parlement-adopte-definitivement-la-loi-sur-la-simplification-de-la-vie-economique-et-enterine-la-suppression-des-zfe")],
 cc=cc("censure partielle","25 articles censurés parce qu'ils étaient sans lien avec le texte de départ, dont la fin des ZFE. Le Conseil n'a donc pas jugé les ZFE elles-mêmes.",u,"n° 2026-903 DC du 21 mai 2026"),
 aujourdhui="En vigueur sans ces deux mesures : les ZFE existent toujours. Une proposition du RN pour les supprimer n'est pas arrivée au vote le 8 octobre 2026.",
 senat="224 pour, 100 contre le 15 avril 2026",
 remarque="Le parti présidentiel a voté contre en juin 2025, à cause des ZFE, puis s'est coupé en trois au vote final : 25 pour, 30 contre, 19 abstentions.",
 scrutins=[('17:2458',R1),('17:6184',CMP)])

u=VP+'300445-loi-de-financement-de-la-securite-sociale-2026-retraites-lfss'
C['secu2026']=dict(court="Budget de la Sécu 2026",theme="Retraites et santé",promulgation='2025-12-30',
 titre="loi n° 2025-1403 du 30 décembre 2025 de financement de la sécurité sociale pour 2026",
 gouvernement="Sébastien Lecornu, Premier ministre ; Jean-Pierre Farandou (Travail), Stéphanie Rist (Santé) et Amélie de Montchalin (Comptes publics)",origine=GOUV,
 pourquoi="Elle suspend la réforme des retraites en échange du soutien socialiste. L'accord a fracturé la gauche comme la droite, et le texte est passé à 13 voix près.",
 resume="C'est le premier budget de la Sécu adopté sans article 49.3 depuis 2022. Il gèle la hausse de l'âge de départ et augmente une partie des prélèvements sur le capital.",
 mesures=["Hausse de l'âge de départ suspendue jusqu'en janvier 2028 : les générations 1964 à 1968 partent un trimestre plus tôt que prévu","CSG portée de 9,2 à 10,6 % sur une partie des revenus du capital","Dépenses d'assurance maladie en hausse de 3,1 %","Durée des arrêts de travail plafonnée","Nouveau congé de naissance à partir de juillet 2026"],
 sujets=["retraites","impôts sur le capital","dépenses de santé","compromis avec le PS"],
 critiques=[q("Mathilde Panot (LFI)","Elle accuse les socialistes d'avoir rejoint les soutiens du gouvernement.",LCP+"nous-avons-fait-oeuvre-utile-les-deputes-ont-adopte-le-budget-de-la-securite-sociale"),
  q("RN et UDR","Tous leurs votants ont voté contre.",LCP+"adoption-definitive-du-budget-de-la-secu-qui-a-vote-quoi-a-l-assemblee-424736")],
 defenseurs=[q("Boris Vallaud (PS)","Il estime que son groupe a fait œuvre utile en obtenant la suspension de la réforme.",LCP+"nous-avons-fait-oeuvre-utile-les-deputes-ont-adopte-le-budget-de-la-securite-sociale"),
  q("Sébastien Lecornu, Premier ministre","Il défend un compromis trouvé au Parlement, sans passage en force.",LCP+"nous-avons-fait-oeuvre-utile-les-deputes-ont-adopte-le-budget-de-la-securite-sociale")],
 cc=cc("censure partielle","Dix articles censurés en tout ou partie. La suspension de la réforme des retraites reste.",u,"n° 2025-899 DC du 30 décembre 2025"),
 aujourdhui="En vigueur. La hausse de l'âge de départ doit reprendre en 2028, sauf nouvelle loi.",
 senat="rejeté le 12 décembre 2025",
 remarque="Les Républicains se sont dispersés (18 pour, 3 contre, 28 abstentions), Horizons s'est surtout abstenu, tout comme les écologistes.",
 scrutins=[('17:4696','nouvelle lecture'),('17:4758',DEF)])

u=VP+'297070-loi-duplomp-agriculture-pesticides-bassines-11-aout-2025'
C['duplomb']=dict(court="Loi Duplomb",theme="Agriculture",promulgation='2025-08-11',
 titre="loi n° 2025-794 du 11 août 2025 visant à lever les contraintes à l'exercice du métier d'agriculteur",
 gouvernement="François Bayrou, Premier ministre ; Annie Genevard (Agriculture)",origine="Proposition de loi des sénateurs Laurent Duplomb (LR) et Franck Menonville (centriste)",
 pourquoi="Elle rouvrait la porte à l'acétamipride, un pesticide interdit en France mais autorisé ailleurs en Europe. La pétition contre la loi a dépassé deux millions de signatures, un record.",
 resume="La loi allège des contraintes pesant sur les agriculteurs : élevages, stockage d'eau, contrôles environnementaux. Le retour encadré de l'acétamipride a été censuré.",
 mesures=["CENSURÉ : dérogation pour utiliser l'acétamipride et des substances proches","Agrandissement des bâtiments d'élevage facilité","Stockage d'eau présumé d'intérêt général majeur dans certains cas","Contrôles de l'Office français de la biodiversité placés davantage sous l'autorité du préfet","Les vendeurs de pesticides peuvent de nouveau conseiller les agriculteurs"],
 sujets=["pesticides","santé","revenu agricole","eau"],
 critiques=[q("Ordre des médecins","Il s'inquiète du retour possible de l'acétamipride et estime que le doute n'est pas raisonnable face à des risques graves.","https://www.conseil-national.medecin.fr/publications/communiques-presse/sante-environnementale"),
  q("Pétition lancée par une étudiante","Plus de deux millions de signataires ont demandé l'abrogation. Un débat sans vote a eu lieu à l'Assemblée le 11 février 2026.",LCP+"loi-duplomb-la-petition-depasse-les-deux-millions-de-signatures-391460")],
 defenseurs=[q("FNSEA et Jeunes Agriculteurs","Ils y voient une réponse à la détresse agricole et à une concurrence étrangère qu'ils jugent déloyale.","https://www.jeunes-agriculteurs.fr/wp-content/uploads/2025/07/cp-ppl-contraintes-vote-an-08.07.25-vf.pdf"),
  q("Laurent Duplomb, auteur du texte","Il dénonce une distorsion de concurrence avec les pays européens où la substance est autorisée.",PS+"actualites/parlementaire/neonicotinoides-une-nouvelle-loi-duplomb-deposee-au-senat")],
 cc=cc("censure partielle","La dérogation sur l'acétamipride est censurée : elle n'était limitée ni à certaines cultures, ni dans le temps, ni à certains usages. Deux réserves sur le stockage de l'eau.",u,"n° 2025-891 DC du 7 août 2025"),
 aujourdhui="En vigueur sans l'acétamipride. Une autre loi, celle du 18 août 2026 sur l'urgence agricole, a rouvert des dérogations limitées à trois ans, notamment pour la noisette.",
 remarque="En première lecture, l'Assemblée n'a pas débattu du fond : une motion de rejet a été votée en mai 2025 par des partisans du texte, pour contourner les amendements. Le parti présidentiel a compté 14 votes contre et 10 abstentions au vote final.",
 scrutins=[('17:2957',CMP)])

u=VP+'297235-droit-du-sol-mayotte-loi-du-12-mai-2025-acces-la-nationalite-francaise'
C['mayotte']=dict(court="Droit du sol à Mayotte",theme="Nationalité",promulgation='2025-05-12',
 titre="loi n° 2025-412 du 12 mai 2025 visant à renforcer les conditions d'accès à la nationalité française à Mayotte",
 gouvernement="François Bayrou, Premier ministre ; Gérald Darmanin (Justice)",origine="Proposition de loi de Philippe Gosselin (Les Républicains), soutenue par le gouvernement",
 pourquoi="Un enfant né à Mayotte n'accède plus à la nationalité française aux mêmes conditions que dans le reste du pays. Mesure de bon sens pour ses partisans, rupture d'égalité pour la gauche.",
 resume="Pour qu'un enfant né à Mayotte de parents étrangers puisse devenir français, ses deux parents doivent désormais y avoir vécu en situation régulière pendant au moins un an avant la naissance.",
 mesures=["Les deux parents sont concernés, contre un seul auparavant, sauf famille monoparentale","Un an de séjour régulier et ininterrompu, contre trois mois","Passeport biométrique exigé pour prouver l'identité des parents"],
 sujets=["nationalité","égalité entre territoires","immigration","outre-mer"],
 critiques=[q("Sénateurs socialistes, écologistes et communistes","Ils dénoncent une rupture du principe d'égalité et ont annoncé une saisine du Conseil constitutionnel.",PS+"actualites/politique/restriction-du-droit-du-sol-a-mayotte-vers-une-censure-du-conseil-constitutionnel-0"),
  q("Estelle Youssouffa, députée de Mayotte (LIOT)","Critique inverse : elle demande la suppression pure et simple du droit du sol dans l'archipel.",LCP+"mayotte-l-assemblee-durcit-la-restriction-du-droit-du-sol-au-terme-de-debats-houleux")],
 defenseurs=[q("Philippe Gosselin, auteur du texte","Il considère l'accès à la nationalité comme un facteur d'attraction pour l'immigration.",LCP+"mayotte-l-assemblee-durcit-la-restriction-du-droit-du-sol-au-terme-de-debats-houleux"),
  q("Gérald Darmanin, ministre de la Justice","Il défend une mesure de bon sens et souhaite aller plus loin.",PS+"actualites/politique/restriction-du-droit-du-sol-a-mayotte-vers-une-censure-du-conseil-constitutionnel-0")],
 cc=cc("conforme avec réserve","Validée au nom de la situation particulière de Mayotte. Réserve : le passeport ne peut pas être exigé de ressortissants d'un pays qui n'en délivre pas.",u,"n° 2025-881 DC du 7 mai 2025"),
 aujourdhui="En vigueur. Elle durcit une première restriction votée en 2018 dans la loi asile et immigration.",
 remarque="En février 2025, des députés de gauche ont voté par erreur un amendement qui portait la durée à trois ans. La version finale est revenue à un an.",
 scrutins=[('17:1308',CMP),('17:738',R1)])

u=VP+'289715-loi-plein-emploi-france-travail-rsa-handicap-du-18-decembre-2023'
C['plein_emploi']=dict(court="RSA et 15 heures d'activité",theme="Social",promulgation='2023-12-18',
 titre="loi n° 2023-1196 du 18 décembre 2023 pour le plein emploi",
 gouvernement=BORNE+" ; Olivier Dussopt (Travail)",origine=GOUV,
 pourquoi="Les allocataires du RSA doivent désormais signer un contrat qui prévoit au moins 15 heures d'activité par semaine, avec des sanctions. Accompagnement pour les uns, travail contraint pour les autres.",
 resume="Pôle emploi devient France Travail et tous les allocataires du RSA y sont inscrits d'office, avec un contrat d'engagement.",
 mesures=["Inscription automatique des allocataires du RSA à France Travail","Contrat d'engagement avec au moins 15 heures d'activité par semaine, sauf exceptions","Sanctions graduées, jusqu'à la suspension de l'allocation","CENSURÉ : partage très large des données personnelles entre organismes"],
 sujets=["pauvreté","droit à un revenu minimum","chômage","sanctions"],
 critiques=[q("Défenseure des droits","Elle craint une stigmatisation des allocataires et des suspensions injustifiées.","https://eno.ombudsman.europa.eu/home/news/archives-2023/maincontent/enonews-681.html"),
  q("CNCDH","Elle y voit une atteinte aux droits humains et demande l'abrogation de cette conditionnalité.","https://www.cncdh.fr/sites/default/files/2024-12/D%20-%202024%20-%207%20-%20D%C3%A9claration%20Loi%20Plein%20Emploi%20RSA%20Conditionn%C3%A9_0.pdf"),
  q("Associations de lutte contre la pauvreté","ATD Quart Monde et le Secours catholique jugent la mesure disproportionnée.",PS+"actualites/emploi/rsa-sous-conditions-une-mesure-disproportionnee-selon-les-associations-de-lutte-contre-la-pauvrete")],
 defenseurs=[q("Olivier Dussopt, ministre du Travail","Il défend un meilleur accompagnement et rappelle que 42 % des allocataires sont encore au RSA sept ans après leur entrée.",PS+"actualites/emploi/rsa-conditionne-a-15-heures-dactivites-un-bon-texte-selon-olivier-dussopt")],
 cc=cc("censure partielle","Le partage de données est censuré. Réserves : les 15 heures doivent être adaptées à la situation de chacun et les sanctions proportionnées.",u,"n° 2023-858 DC du 14 décembre 2023"),
 aujourdhui="Appliquée partout depuis le 1er janvier 2025. Le Conseil national des politiques de lutte contre la pauvreté l'a critiquée en mars 2025.",
 remarque="Le RN a voté contre avec toute la gauche. Les Républicains ont fait passer le texte avec la majorité.",
 scrutins=[('16:2717',R1),('16:2965',CMP)])

u=VP+'286979-acceleration-du-nucleaire-loi-du-22-juin-2023-epr2'
C['nucleaire']=dict(court="Relance du nucléaire",theme="Énergie",promulgation='2023-06-22',
 titre="loi n° 2023-491 du 22 juin 2023 relative à l'accélération des procédures liées à la construction de nouvelles installations nucléaires",
 gouvernement=BORNE+" ; Agnès Pannier-Runacher (Énergie)",origine=GOUV,
 pourquoi="Elle tourne la page de la réduction du nucléaire décidée en 2015 et simplifie la construction de nouveaux réacteurs, et le Parlement a commencé à l'examiner avant la fin du débat public.",
 resume="La loi raccourcit les procédures pour construire des réacteurs près des centrales existantes et supprime les plafonds fixés à la production nucléaire.",
 mesures=["Fin de l'objectif de 50 % de nucléaire dans l'électricité en 2035","Fin du plafond de puissance de 63,2 gigawatts","Pas de permis de construire pour les réacteurs EPR2 près des sites existants","Travaux préparatoires possibles plus tôt","Loi Littoral écartée pour ces chantiers"],
 sujets=["énergie","climat","sûreté nucléaire","débat public"],
 critiques=[q("Sortir du nucléaire et Greenpeace","Elles dénoncent un vote avant la fin du débat public et des délais de construction trop longs pour l'urgence climatique.","https://reporterre.net/Democratie-surete-Pourquoi-la-loi-sur-le-nucleaire-pose-probleme"),
  q("LFI et écologistes","Aurélie Trouvé (LFI) critique le choix de construire quatorze réacteurs et des peines alourdies contre les intrusions dans les centrales.","https://reporterre.net/Democratie-surete-Pourquoi-la-loi-sur-le-nucleaire-pose-probleme")],
 defenseurs=[q("Agnès Pannier-Runacher, ministre de la Transition énergétique","Elle présente la relance du nucléaire comme un choix écologique, pour sortir des énergies fossiles.","https://www.vie-publique.fr/discours/289534-agnes-pannier-runacher-16052023-centrales-nucleaires")],
 cc=cc("censure partielle","Dix articles censurés en tout ou partie, surtout des ajouts sans lien avec le texte, dont l'alourdissement des peines pour intrusion.",u,"n° 2023-851 DC du 21 juin 2023"),
 aujourdhui="En vigueur. Un nouveau projet de loi sur le secteur nucléaire a été adopté par le Sénat en première lecture le 14 décembre 2026.",
 senat="315 pour, 13 contre au vote final",
 remarque="La gauche s'est divisée : les communistes et leurs alliés ont voté en majorité pour, LFI et les écologistes contre. Les socialistes sont passés du vote contre à l'abstention.",
 scrutins=[('16:1243',R1),('16:1533',CMP)])

u=VP+'286195-reforme-de-lassurance-chomage-et-de-la-vae-loi-du-21-decembre-2022'
C['chomage']=dict(court="Assurance chômage 2022",theme="Travail",promulgation='2022-12-21',
 titre="loi n° 2022-1598 du 21 décembre 2022 portant mesures d'urgence relatives au fonctionnement du marché du travail en vue du plein emploi",
 gouvernement=BORNE+" ; Olivier Dussopt (Travail)",origine=GOUV,
 pourquoi="Elle permet au gouvernement de fixer lui-même les règles du chômage, sans les syndicats, et de réduire la durée d'indemnisation quand l'emploi va mieux.",
 resume="La loi prolonge la main du gouvernement sur les règles d'indemnisation. Un décret a ensuite réduit d'un quart la durée des droits à partir de février 2023.",
 mesures=["Règles fixées par décret jusqu'à la fin 2023","Durée d'indemnisation réduite de 25 % quand le chômage passe sous 9 % (par décret)","Abandon de poste présumé être une démission, donc sans allocation","Pas d'allocation après deux refus de CDI en un an"],
 sujets=["chômage","rôle des syndicats","abandon de poste"],
 critiques=[q("Gauche","Pierre Dharréville (PCF) juge la règle sur l'abandon de poste antisociale, Alexis Corbière (LFI) dénonce une brutalité envers les chômeurs.",LCP+"assurance-chomage-l-abandon-de-poste-assimile-a-une-demission-139914"),
  q("Rassemblement national","Pierrick Berteloot trouve la réforme injuste et stigmatisante pour les demandeurs d'emploi.",LCP+"assurance-chomage-l-abandon-de-poste-assimile-a-une-demission-139914")],
 defenseurs=[q("Olivier Dussopt, ministre du Travail","Il veut des règles plus strictes quand l'emploi va bien et plus protectrices quand il va mal.",LCP+"assurance-chomage-le-parlement-s-apprete-a-adopter-definitivement-la-reforme-149345"),
  q("Majorité et Les Républicains","Pour eux, un salarié qui abandonne son poste ne doit pas être mieux traité qu'un démissionnaire.",LCP+"assurance-chomage-l-abandon-de-poste-assimile-a-une-demission-139914")],
 cc=cc("conforme","Aucune disposition censurée.",u,"n° 2022-844 DC du 15 décembre 2022"),
 aujourdhui="La présomption de démission reste en vigueur. Les règles d'indemnisation viennent depuis 2025 d'un accord entre syndicats et patronat, et une loi du 11 juin 2026 a raccourci les droits après une rupture conventionnelle.",
 remarque="LFI, socialistes, écologistes, communistes et RN ont tous voté contre. Le texte est passé grâce aux Républicains.",
 scrutins=[('16:236',R1),('16:567',CMP)])

u=VP+'278460-loi-22-aout-2021-climat-et-resilience-convention-citoyenne-climat'
C['climat']=dict(court="Loi climat et résilience",theme="Environnement",promulgation='2021-08-22',
 titre="loi n° 2021-1104 du 22 août 2021 portant lutte contre le dérèglement climatique et renforcement de la résilience face à ses effets",
 gouvernement="Jean Castex, Premier ministre ; Barbara Pompili (Transition écologique)",origine=GOUV+", inspiré de la Convention citoyenne pour le climat",
 pourquoi="Trop timide pour les écologistes et une partie de la Convention citoyenne, punitive pour la droite : elle a mécontenté les deux côtés.",
 resume="La loi reprend une partie des propositions des 150 citoyens tirés au sort. Elle touche au logement, aux transports, à la publicité et à l'aménagement.",
 mesures=["Zones à faibles émissions dans les agglomérations de plus de 150 000 habitants","Interdiction progressive de louer les logements les plus énergivores : G en 2025, F en 2028, E en 2034","Zéro artificialisation nette des sols en 2050","Fin des vols intérieurs quand un train fait le trajet en moins de 2 h 30","Interdiction de la publicité pour les énergies fossiles","Délit d'écocide"],
 sujets=["climat","logement","voiture","Convention citoyenne"],
 critiques=[q("Conseils consultés par le gouvernement (CNTE, CESE)","Ils jugent la baisse des émissions insuffisante pour tenir l'objectif de 2030.","https://www.vie-publique.fr/eclairage/281953-loi-climat-et-resilience-des-avancees-et-des-limites"),
  q("Droite sénatoriale et gauche","La droite parle d'écologie punitive, la gauche d'un texte en dessous des objectifs.","https://publicsenat.fr/article/parlementaire/loi-climat-ecologie-punitive-ou-un-texte-en-dessous-des-objectifs-les")],
 defenseurs=[q("Barbara Pompili, ministre de la Transition écologique","Elle veut faire entrer l'écologie dans la vie quotidienne des Français.",LCP+"le-parlement-a-definitivement-adopte-la-loi-climat-74136")],
 cc=cc("censure partielle","Des articles ajoutés sans lien avec le texte ont été censurés. Les grandes mesures restent.",u,"n° 2021-825 DC du 13 août 2021"),
 aujourdhui="En partie remise en cause. Les ZFE restent en place après la censure de leur suppression en mai 2026. L'interdiction de louer les logements les plus énergivores est en cours d'assouplissement : le projet de loi logement, voté par l'Assemblée le 16 décembre 2026, n'est pas encore adopté définitivement.",
 remarque="Les Républicains se sont abstenus en bloc aux deux votes. La gauche a voté contre, en jugeant le texte insuffisant.",
 scrutins=[('15:3738',R1),('15:3891',CMP)])

u=VP+'268659-loi-2-aout-2021-bioethique-pma'
C['pma']=dict(court="PMA pour toutes",theme="Bioéthique",promulgation='2021-08-02',
 titre="loi n° 2021-1017 du 2 août 2021 relative à la bioéthique",
 gouvernement="Texte présenté sous Édouard Philippe, adopté sous Jean Castex",origine=GOUV,
 pourquoi="Elle ouvre la procréation médicalement assistée aux couples de femmes et aux femmes seules. Le débat sur la famille et la place du père a mobilisé la rue et divisé presque tous les groupes.",
 resume="La PMA n'est plus réservée aux couples hétérosexuels infertiles. La loi révise aussi les règles sur les dons, les origines et la recherche.",
 mesures=["PMA ouverte aux couples de femmes et aux femmes seules, remboursée","Accès des enfants nés d'un don à l'identité du donneur, à leur majorité","Conservation de ses ovocytes ou de son sperme sans raison médicale","Filiation des deux mères par reconnaissance devant notaire","Recherche sur l'embryon assouplie"],
 sujets=["famille","filiation","accès aux origines","recherche sur l'embryon"],
 critiques=[q("Les Républicains et des manifestants","Ils refusent que la loi crée des enfants privés de père. Des opposants ont manifesté devant l'Assemblée le jour du vote.",LCP+"bioethique-la-pma-pour-toutes-les-femmes-definitivement-adoptee-71165"),
  q("Bastien Lachaud (LFI)","Critique inverse : la loi ne va pas assez loin à ses yeux, une victoire au goût amer.",LCP+"bioethique-la-pma-pour-toutes-les-femmes-definitivement-adoptee-71165")],
 defenseurs=[q("Aurore Bergé (LREM), Adrien Taquet et Elsa Faucillon (PCF)","Ils saluent l'ouverture d'un droit à toutes les femmes. Elsa Faucillon regrette toutefois le manque de moyens.",LCP+"bioethique-la-pma-pour-toutes-les-femmes-definitivement-adoptee-71165")],
 cc=cc("conforme","Aucune disposition censurée.",u,"n° 2021-821 DC du 29 juillet 2021"),
 aujourdhui="En vigueur. L'accès à l'identité du donneur est ouvert depuis septembre 2022.",
 senat="a rejeté le texte en nouvelle lecture le 24 juin 2021, l'Assemblée a eu le dernier mot",
 remarque="Le clivage a traversé les groupes : 12 députés LR ont voté pour en 2019, 8 députés LREM contre.",
 scrutins=[('15:2146',R1),('15:3855',DEF)])

u=VP+'275347-loi-de-programmation-de-la-recherche-2021-2030-lppr'
C['recherche']=dict(court="Programmation de la recherche",theme="Université",promulgation='2020-12-24',
 titre="loi n° 2020-1674 du 24 décembre 2020 de programmation de la recherche pour les années 2021 à 2030",
 gouvernement="Jean Castex, Premier ministre ; Frédérique Vidal (Enseignement supérieur et Recherche)",origine=GOUV,
 pourquoi="Elle promettait 25 milliards d'euros sur dix ans, mais une grande partie des universitaires y a vu plus de précarité, et un délit visant les blocages d'universités ajouté en cours de route.",
 resume="La loi programme une hausse du budget de la recherche publique et crée de nouveaux contrats pour les chercheurs.",
 mesures=["25 milliards d'euros supplémentaires sur dix ans","Nouveaux postes de « professeur junior » menant à une titularisation","Contrats liés à la durée d'un projet","Recrutement possible sans passer par le Conseil national des universités, à titre d'essai","CENSURÉ : délit d'intrusion dans une université pour en troubler le bon ordre"],
 sujets=["budget de la recherche","précarité des chercheurs","mobilisations étudiantes"],
 critiques=[q("Snesup et universitaires","Ils dénoncent la multiplication des contrats précaires et le contournement du Conseil national des universités.","https://www.letudiant.fr/educpros/actualite/la-lpr-face-a-la-defiance-quasi-generale-du-monde-universitaire.html"),
  q("Unef","Le syndicat étudiant estimait que le délit d'intrusion revenait à interdire les mobilisations.","https://www.letudiant.fr/educpros/actualite/la-lpr-face-a-la-defiance-quasi-generale-du-monde-universitaire.html")],
 defenseurs=[q("Frédérique Vidal, ministre","Elle met en avant 25 milliards d'euros pour la recherche et la confiance faite aux universités pour recruter leurs équipes.",PS+"actualites/politique/loi-recherche-le-senat-adopte-un-texte-conteste-185723")],
 cc=cc("censure partielle","Le délit d'intrusion est censuré, comme ajout sans lien avec le texte. Une réserve encadre la titularisation des professeurs juniors.",u,"n° 2020-810 DC du 21 décembre 2020"),
 aujourdhui="En vigueur, sans le délit d'intrusion.",
 remarque="Les Républicains ont voté contre, comme toute la gauche : le texte n'a été adopté qu'avec les voix de la majorité et de quelques centristes.",
 scrutins=[('15:3188',CMP),('15:2881',R1)])

u=VP+'276032-loi-14-decembre-2020-derogation-utilisation-neonicotinoides-betteraves'
C['neonicotinoides']=dict(court="Retour des néonicotinoïdes",theme="Agriculture",promulgation='2020-12-14',
 titre="loi n° 2020-1578 du 14 décembre 2020 relative aux conditions de mise sur le marché de certains produits phytopharmaceutiques en cas de danger sanitaire pour les betteraves sucrières",
 gouvernement="Jean Castex, Premier ministre ; Julien Denormandie (Agriculture) et Barbara Pompili (Transition écologique)",origine=GOUV,
 pourquoi="Elle réautorisait pour la betterave des insecticides interdits en 2018 parce qu'ils sont dangereux pour les abeilles. Elle a provoqué l'une des plus fortes rébellions du groupe LREM.",
 resume="Face à la jaunisse de la betterave, la loi permettait de déroger à l'interdiction des néonicotinoïdes jusqu'en juillet 2023, pour les seules semences de betterave.",
 mesures=["Dérogations possibles jusqu'au 1er juillet 2023, pour la betterave sucrière uniquement","Limites sur les cultures plantées ensuite au même endroit, pour protéger les pollinisateurs","Conseil de surveillance avec parlementaires, scientifiques et associations"],
 sujets=["pesticides","abeilles","filière sucrière"],
 critiques=[q("Delphine Batho, députée écologiste","Elle parle de mensonge sur l'absence d'alternatives et d'écocide.",PS+"actualites/politique/neonicotinoides-un-projet-de-loi-base-sur-un-mensonge-denoncent-les-opposants"),
  q("Joël Labbé, sénateur écologiste","Il y voit un véritable recul, fondé sur de faux arguments.",PS+"actualites/politique/neonicotinoides-un-projet-de-loi-base-sur-un-mensonge-denoncent-les-opposants")],
 defenseurs=[q("Julien Denormandie, ministre de l'Agriculture","Il voulait sauver une filière de 46 000 emplois et rappelait que la betterave est récoltée avant de fleurir.",LCP+"l-assemblee-vote-un-retour-temporaire-des-neonicotinoides-pour-la-betterave-sucriere")],
 cc=cc("conforme","Validée, notamment parce que la dérogation était limitée dans le temps et à une seule culture.",u,"n° 2020-809 DC du 10 décembre 2020"),
 aujourdhui="Terminée. La justice européenne a jugé ces dérogations illégales en janvier 2023 et le Conseil d'État a annulé celles de 2021 et 2022. D'autres dérogations limitées ont été créées par la loi du 18 août 2026.",
 remarque="Au groupe LREM, 32 députés ont voté contre et 36 se sont abstenus. Une partie des Républicains (21) a aussi voté contre.",
 scrutins=[('15:2940',R1),('15:3076',CMP)])

u=VP+'269264-loi-ecole-de-la-confiance-du-26-juillet-2019-loi-blanquer'
C['ecole']=dict(court="Loi Blanquer",theme="Éducation",promulgation='2019-07-26',
 titre="loi du 26 juillet 2019 pour une école de la confiance",
 gouvernement=PHILIPPE+" ; Jean-Michel Blanquer (Éducation nationale)",origine=GOUV,
 pourquoi="Son premier article rappelait aux enseignants un devoir d'exemplarité, lu par ses opposants comme un appel à se taire. La droite y a vu une loi d'affichage.",
 resume="La loi rend l'école obligatoire dès 3 ans et modifie l'organisation et l'évaluation du système scolaire.",
 mesures=["Instruction obligatoire à 3 ans, contre 6 auparavant","Rappel du devoir d'exemplarité des personnels (article 1er)","Drapeaux et paroles de l'hymne dans les classes","Les communes doivent financer les maternelles privées sous contrat","Nouveau Conseil d'évaluation de l'école"],
 sujets=["école","parole des enseignants","école privée"],
 critiques=[q("Groupes de gauche","Ils ont tenté de supprimer le premier article, accusé de vouloir museler les professeurs.",PS+"actualites/politique/autoritarisme-ou-confiance-le-projet-blanquer-pour-l-ecole-en-debat-a-l-assemblee"),
  q("Patrick Hetzel (LR)","Il dénonce une reprise en main par le ministère et un texte sans grande portée.",PS+"actualites/politique/autoritarisme-ou-confiance-le-projet-blanquer-pour-l-ecole-en-debat-a-l-assemblee")],
 defenseurs=[q("Jean-Michel Blanquer, ministre","Il met en avant l'élévation du niveau et la justice sociale.",PS+"actualites/politique/autoritarisme-ou-confiance-le-projet-blanquer-pour-l-ecole-en-debat-a-l-assemblee")],
 cc=cc("censure partielle","Censure limitée à quelques dispositions, notamment sur les médecins et infirmiers scolaires.",u,"n° 2019-787 DC du 25 juillet 2019"),
 aujourdhui="En vigueur. La fusion d'écoles et de collèges, très contestée au printemps 2019, avait été retirée du texte par le Sénat.",
 remarque="La gauche, la droite et le RN ont voté contre : le texte est passé avec les voix de LREM, du MoDem et d'une partie du groupe UDI-Agir.",
 scrutins=[('15:1709',R1),('15:2015',CMP)])

u=VP+'269300-loi-22-mai-2019-pacte-croissance-et-transformation-des-entreprises'
C['pacte']=dict(court="Loi Pacte (privatisation d'ADP)",theme="Économie",promulgation='2019-05-22',
 titre="loi du 22 mai 2019 relative à la croissance et la transformation des entreprises",
 gouvernement=PHILIPPE+" ; Bruno Le Maire (Économie)",origine=GOUV,
 pourquoi="Elle autorisait l'État à vendre Aéroports de Paris. Des élus de gauche et de droite se sont alliés pour lancer la première procédure de référendum d'initiative partagée.",
 resume="Vaste texte sur les entreprises, dont l'article le plus disputé permettait la privatisation d'Aéroports de Paris et de la Française des jeux.",
 mesures=["Privatisation possible d'Aéroports de Paris (ADP) et de la Française des jeux","Part de l'État réduite dans Engie","Seuils sociaux simplifiés pour les petites entreprises","Les entreprises peuvent se donner une « raison d'être »","Charges allégées sur l'intéressement dans les petites entreprises"],
 sujets=["privatisations","référendum","règles des entreprises"],
 critiques=[q("248 parlementaires de gauche et LR","Ils ont demandé un référendum sur ADP. Le sénateur socialiste Patrick Kanner parlait de vendre la poule aux œufs d'or.",PS+"actualites/politique/privatisation-d-adp-des-parlementaires-d-opposition-enclenchent-un-referendum-d"),
  q("Boris Vallaud (PS)","Il comparait cette vente à l'erreur commise avec les autoroutes.",PS+"actualites/politique/privatisation-d-adp-des-parlementaires-d-opposition-enclenchent-un-referendum-d")],
 defenseurs=[q("Gouvernement","Il veut faire grandir les entreprises pour créer des emplois, et redéfinir leur place dans la société.",u),
  q("Députés MoDem","Ils voient dans la demande de référendum une opération politique, menée par des élus qui ont eux-mêmes beaucoup privatisé.",PS+"actualites/politique/privatisation-d-adp-des-parlementaires-d-opposition-enclenchent-un-referendum-d")],
 cc=cc("censure partielle","24 articles censurés, surtout des ajouts sans lien avec le texte. La privatisation d'ADP a été validée.",u,"n° 2019-781 DC du 16 mai 2019"),
 aujourdhui="Le référendum a réuni 1 093 030 soutiens, loin des 4,7 millions exigés. La vente d'ADP, suspendue en 2020, n'a jamais eu lieu : l'État en détenait encore 50,6 % fin 2025. La Française des jeux, elle, a été privatisée en 2019.",
 senat="a rejeté le texte en nouvelle lecture le 9 avril 2019",
 remarque="Les Républicains se sont surtout abstenus en première lecture, puis ont voté contre au vote définitif.",
 scrutins=[('15:1209',R1),('15:1839',DEF)])

u=VP+'20790-loi-30-octobre-2018-egalim-equilibre-relations-commerciales-agriculture'
C['egalim']=dict(court="Loi EGalim",theme="Agriculture",promulgation='2018-10-30',
 titre="loi n° 2018-938 du 30 octobre 2018 pour l'équilibre des relations commerciales dans le secteur agricole et alimentaire et une alimentation saine, durable et accessible à tous",
 gouvernement=PHILIPPE+" ; Stéphane Travert (Agriculture)",origine=GOUV,
 pourquoi="La sortie du glyphosate, promise par Emmanuel Macron, n'a pas été inscrite dans la loi. Et les agriculteurs attendaient une hausse de revenu qui n'est pas vraiment venue.",
 resume="La loi veut mieux partager la valeur entre agriculteurs, industriels et grandes surfaces, et améliorer les repas dans les cantines.",
 mesures=["Les supermarchés doivent revendre les produits alimentaires au moins 10 % plus cher que leur prix d'achat","Promotions plafonnées","50 % de produits de qualité, dont 20 % de bio, dans les cantines en 2022","Un menu végétarien par semaine à l'école, à titre d'essai","Vente et conseil sur les pesticides séparés"],
 sujets=["glyphosate","revenu des agriculteurs","bien-être animal","alimentation"],
 critiques=[q("Foodwatch et Joël Labbé, sénateur écologiste","Ils y voient une victoire des lobbies, surtout après le rejet d'un amendement sur le glyphosate en mai 2018.",PS+"article/politique/glyphosate-la-victoire-des-lobbies-86396"),
  q("Confédération paysanne et Coordination rurale","Elles constatent en 2019 que le revenu des agriculteurs n'a pas augmenté.",PS+"article/parlementaire/au-senat-bilan-plus-que-mitige-pour-la-loi-egalim-141763")],
 defenseurs=[q("FNSEA","Elle s'opposait à une interdiction du glyphosate dans la loi tant qu'il n'existait pas d'autre solution.",PS+"article/politique/glyphosate-la-victoire-des-lobbies-86396")],
 cc=cc("censure partielle","Une vingtaine d'articles censurés comme ajouts sans lien avec le texte, dont l'interdiction d'appeler « steak » un produit végétal.",u,"n° 2018-771 DC du 25 octobre 2018"),
 aujourdhui="Complétée par deux autres lois en 2021 et 2023. Le glyphosate est autorisé en Europe jusqu'en 2033.",
 senat="a rejeté le texte en nouvelle lecture le 25 septembre 2018",
 remarque="Les Républicains se sont abstenus en mai 2018, puis ont voté contre au vote définitif.",
 scrutins=[('15:729',R1),('15:1181',DEF)])

u=VP+'20794-loi-schiappa-3-aout-2018-lutte-contre-atteintes-sexuelles-et-sexistes'
C['schiappa']=dict(court="Loi Schiappa",theme="Violences sexuelles",promulgation='2018-08-03',
 titre="loi du 3 août 2018 renforçant la lutte contre les violences sexuelles et sexistes",
 gouvernement=PHILIPPE+" ; Marlène Schiappa (Égalité) et Nicole Belloubet (Justice)",origine=GOUV,
 pourquoi="Personne ne contestait le but. La controverse porte sur ce qui manque : aucun âge en dessous duquel un enfant est toujours considéré comme non consentant.",
 resume="Votée après #MeToo, la loi allonge les délais pour porter plainte et crée de nouvelles infractions.",
 mesures=["Crimes sexuels sur mineurs : 30 ans pour porter plainte après la majorité, contre 20","Contrainte plus facile à établir pour les moins de 15 ans, par l'abus de leur vulnérabilité","Contravention pour outrage sexiste dans l'espace public","Cyberharcèlement en groupe puni"],
 sujets=["protection des enfants","consentement","harcèlement de rue"],
 critiques=[q("55 associations et professionnels, dont Caroline De Haas et Muriel Salmona","Ils se disent déçus, faute d'un âge minimum de consentement inscrit dans la loi.",PS+"article/politique/loi-schiappa-associations-et-professionnels-de-la-protection-de-l-enfance-ne")],
 defenseurs=[q("Marlène Schiappa, secrétaire d'État","Elle invoque le risque d'une censure constitutionnelle pour un âge fixe, et défend l'allongement des délais au nom de l'amnésie traumatique.",PS+"actualites/politique/apres-metoo-l-assemblee-debat-des-violences-sexistes-et-sexuelles-85807")],
 cc=cc("pas de décision trouvée","La fiche officielle de Vie-publique ne mentionne pas de saisine avant la promulgation.",u),
 aujourdhui="Un rapport de 2020 a jugé la protection des mineurs très insuffisante. La loi du 21 avril 2021 a ensuite fixé un seuil d'âge, et celle du 6 novembre 2025 a inscrit le consentement dans la définition du viol.",
 remarque="La gauche a voté contre en mai 2018, puis s'est abstenue. Au vote final, aucun député n'a voté contre.",
 scrutins=[('15:619',R1),('15:1118',CMP)])

u=VP+'20793-pour-un-nouveau-pacte-ferroviaire-loi-dhabilitation-ordonnances-de-re'
C['sncf']=dict(court="Réforme de la SNCF",theme="Transports",promulgation='2018-06-27',
 titre="loi du 27 juin 2018 pour un nouveau pacte ferroviaire",
 gouvernement=PHILIPPE+" ; Élisabeth Borne (Transports)",origine=GOUV,
 pourquoi="Elle met fin aux embauches sous le statut de cheminot et ouvre les trains à la concurrence. Elle a déclenché la plus longue grève du rail depuis trente ans.",
 resume="La SNCF devient une société anonyme détenue par l'État, et d'autres compagnies peuvent faire rouler des trains de voyageurs.",
 mesures=["Fin des embauches au statut de cheminot","SNCF transformée en société anonyme, au capital que l'État ne peut pas vendre","Ouverture à la concurrence des TGV puis des trains régionaux","Règles de transfert du personnel vers un nouvel exploitant"],
 sujets=["service public","statut des cheminots","concurrence"],
 critiques=[q("CGT et intersyndicale","Elles dénoncent un passage en force et ont mené une grève de deux jours sur cinq à partir d'avril 2018.",PS+"actualites/politique/sncf-l-assemblee-vote-tres-largement-la-reforme-4e-sequence-de-greve-84970"),
  q("PCF et PS","Le PCF parle d'agression de classe, le PS craint une privatisation et s'inquiète pour les petites lignes.",PS+"actualites/politique/sncf-l-assemblee-vote-tres-largement-la-reforme-4e-sequence-de-greve-84970")],
 defenseurs=[q("Élisabeth Borne, ministre des Transports","Elle salue une étape décisive et rejette l'idée d'un passage en force.",PS+"actualites/politique/sncf-l-assemblee-vote-tres-largement-la-reforme-4e-sequence-de-greve-84970"),
  q("Droite et UDI-Agir","Ils y voient une chance pour la SNCF, même si certains la jugent insuffisante.",PS+"actualites/politique/sncf-l-assemblee-vote-tres-largement-la-reforme-4e-sequence-de-greve-84970")],
 cc=cc("pas de décision trouvée","La fiche officielle de Vie-publique ne mentionne pas de saisine avant la promulgation.",u),
 aujourdhui="En vigueur. Un rapport du Sénat de mai 2026 constate 20 à 30 % de coûts en moins sur les TER, mais un bilan incertain et un risque de réseau morcelé.",
 senat="245 pour, 82 contre au vote final",
 remarque="Toute la gauche et les députés du Front national ont voté contre. Aux Républicains, 74 ont voté pour et 24 se sont abstenus.",
 scrutins=[('15:477',R1),('15:942',CMP)])

u=VP+'20781-loi-29-mars-2018-ratification-ordonnances-travail-macron'
C['ordonnances']=dict(court="Ordonnances travail",theme="Travail",promulgation='2018-03-29',
 titre="loi n° 2018-217 du 29 mars 2018 ratifiant les ordonnances pour le renforcement du dialogue social",
 gouvernement=PHILIPPE+" ; Muriel Pénicaud (Travail)",origine=GOUV+", qui valide cinq ordonnances de septembre 2017",
 pourquoi="Elle plafonne ce qu'un salarié peut obtenir aux prud'hommes après un licenciement injustifié. C'est la première grande bataille sociale du quinquennat.",
 resume="Le gouvernement a réécrit une partie du code du travail par ordonnances. Cette loi leur donne une valeur définitive.",
 mesures=["Barème des indemnités prud'homales, plafonné à 20 mois de salaire","Un seul comité social et économique remplace trois instances, dont le comité d'hygiène et de sécurité","Accord d'entreprise prioritaire sur l'accord de branche dans davantage de domaines","Un an pour contester un licenciement"],
 sujets=["licenciement","prud'hommes","représentants du personnel"],
 critiques=[q("CGT et Force ouvrière","Elles ont défilé en novembre 2017 contre des ordonnances qu'elles accusent de détruire des droits sociaux.",PS+"actualites/politique/ordonnances-nouveau-round-au-menu-de-l-assemblee-mardi-avec-la-ratification-79873"),
  q("CFDT","Elle se dit déçue par les ordonnances, sans appeler à manifester.",PS+"actualites/politique/loi-travail-pas-d-unite-dans-la-contestation-77006")],
 defenseurs=[q("Muriel Pénicaud, ministre du Travail","Elle promet plus de liberté aux entreprises et plus de protection aux salariés.",PS+"actualites/politique/ordonnances-nouveau-round-au-menu-de-l-assemblee-mardi-avec-la-ratification-79873")],
 cc=cc("censure partielle","Le barème prud'homal est validé. Quelques articles annexes sont censurés.","https://www.conseil-constitutionnel.fr/decision/2018/2018761DC.htm","n° 2018-761 DC du 21 mars 2018"),
 aujourdhui="En vigueur. Des conseils de prud'hommes avaient écarté le barème, mais la Cour de cassation l'a validé le 11 mai 2022 : les juges ne peuvent plus s'en affranchir.",
 remarque="Les Républicains et les Constructifs ont voté pour, avec la majorité. La gauche et le Front national ont voté contre.",
 scrutins=[('15:314',R1),('15:386',CMP)])

u=VP+'20786-loi-8-mars-2018-ore-orientation-et-reussite-des-etudiants-parcoursup'
C['parcoursup']=dict(court="Parcoursup",theme="Éducation",promulgation='2018-03-08',
 titre="loi n° 2018-166 du 8 mars 2018 relative à l'orientation et à la réussite des étudiants",
 gouvernement=PHILIPPE+" ; Frédérique Vidal (Enseignement supérieur)",origine=GOUV,
 pourquoi="Les universités peuvent désormais classer les candidats. Fin du tirage au sort pour les uns, sélection qui ne dit pas son nom pour les autres.",
 resume="La plateforme Parcoursup remplace APB. Les lycéens y font des vœux et chaque formation examine leur dossier.",
 mesures=["Dix vœux non classés, examinés par les formations","Compétences attendues affichées pour chaque licence","Un candidat peut être admis à condition de suivre une remise à niveau","Fin du tirage au sort dans les filières saturées","Nouvelle contribution annuelle de vie étudiante, et fin de la sécurité sociale étudiante"],
 sujets=["accès à l'université","sélection","algorithmes publics"],
 critiques=[q("Gauche et syndicats","Ils y voient une sélection à l'entrée de l'université, qui ne s'assume pas.",PS+"actualites/politique/acces-a-l-universite-feu-vert-du-parlement-la-gauche-et-des-syndicats-critiques"),
  q("Unef, FCPE, Snesup et Syndicat des avocats de France","Ils ont saisi le Défenseur des droits pour obtenir les critères de tri des universités, dits algorithmes locaux.","https://www.vie-publique.fr/en-bref/38600-parcoursup-debats-sur-la-publication-des-algorithmes-locaux")],
 defenseurs=[q("Gouvernement et majorité","Ils défendent un progrès : la fin du tirage au sort et moins d'échecs en première année.",PS+"actualites/politique/acces-a-l-universite-feu-vert-du-parlement-la-gauche-et-des-syndicats-critiques")],
 cc=cc("conforme","Aucune disposition censurée.",u,"n° 2018-763 DC du 8 mars 2018"),
 aujourdhui="Parcoursup est toujours utilisé. À l'été 2018, un candidat sur sept était encore sans proposition ou en attente au 22 juillet.",
 senat="250 pour, 93 contre au vote final",
 remarque="Les Républicains ont voté contre en décembre 2017 (69 contre, 24 abstentions), puis se sont abstenus. Les députés du Front national se sont abstenus.",
 scrutins=[('15:351',R1),('15:402',CMP)])

u=VP+'20779-budget-projet-de-loi-de-finances-pour-2018'
C['isf']=dict(court="Budget 2018 et fin de l'ISF",theme="Impôts",promulgation='2017-12-30',
 titre="loi de finances du 30 décembre 2017 pour 2018",
 gouvernement=PHILIPPE+" ; Bruno Le Maire (Économie) et Gérald Darmanin (Comptes publics)",origine=GOUV,
 pourquoi="Elle remplace l'impôt sur la fortune par un impôt limité à l'immobilier et baisse les taxes sur le capital. De là vient l'étiquette de « président des riches ».",
 resume="Premier budget du quinquennat. Il baisse les impôts sur le capital et la taxe d'habitation, et réduit les aides au logement.",
 mesures=["ISF remplacé par un impôt sur la seule fortune immobilière (IFI)","Taux unique de 30 % sur les revenus du capital, dit flat tax","Taxe d'habitation réduite d'un tiers pour 80 % des foyers","Impôt sur les sociétés abaissé par étapes à 25 % en 2022","1,7 milliard d'euros d'économies sur les aides au logement"],
 sujets=["impôts","inégalités","aides au logement"],
 critiques=[q("Fabien Roussel (PCF)","Il juge qu'aucun gouvernement n'avait autant favorisé les plus riches.",PS+"actualites/politique/l-assemblee-approuve-largement-le-projet-de-budget-2018-en-premiere-lecture-80013"),
  q("Les Républicains","Ils ont voté contre, en dénonçant surtout la hausse de la CSG pour les retraités.",PS+"actualites/politique/l-assemblee-approuve-largement-le-projet-de-budget-2018-en-premiere-lecture-80013")],
 defenseurs=[q("Bruno Le Maire, ministre de l'Économie","Il tient l'ISF pour un totem inefficace et compliqué, et veut attirer l'investissement.",PS+"actualites/politique/apres-des-semaines-de-polemique-l-assemblee-vote-la-reforme-de-l-isf-78878")],
 cc=cc("censure partielle","L'essentiel du budget est validé, dont la réforme de l'ISF. Un article est censuré.",u,"n° 2017-758 DC du 28 décembre 2017"),
 aujourdhui="L'IFI est toujours en place. Le comité chargé de l'évaluer chiffrait le manque à gagner à 4,5 milliards d'euros pour 2022. Le budget de la Sécu 2026 a relevé une partie des taxes sur le capital.",
 remarque="Vote sur l'ensemble du budget en première lecture. La réforme de l'ISF elle-même avait été votée à part, le 20 octobre 2017, par 77 voix contre 19.",
 scrutins=[('15:272',R1)])
