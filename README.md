####### Patch français pour AIR #######

####### Rotome Traductions ####### 

####### V1.1 - Build 23/12/2026 #######

LES FICHIERS CI-DESSUS SONT DES FICHIERS DE DÉVELOPPEMENT POUR LES CURIEUX. LE PATCH SE TÉLÉCHARGE [ICI](https://github.com/Pokroro/AIR_French/releases/download/v1.1/Rotome.AIR_FR_v1.1.zip).

##### Changelog v1.1 #####

Corrections :
- Certains espaces insécables étaient mal gérés
- Une dizaine d'espaces autour de signes de ponctuation étaient absents ou en trop
- 7 NdT contenaient encore des bakemoji
- Une paire de fautes de frappe ont été éliminées
- Gameexe.ini affichait encore 'Patch FR 0.2'
- Les lignes <1119> et <1118> de SEEN0250 étaient inversées dans le script (le "problème" disparaissait à la compilation de toute façon)
- La ligne <0787> de SEEN0295 contenait une guillemet en trop

Texte :
- 2 nouvelles NdT
- Quelques reformulations mineures

Autres :
- Je mets à la disposition de quiconque est intéressé les fichiers de développement de ce patch, ainsi qu'un tutoriel portant sur leur utilisation, à l'adresse https://github.com/Pokroro/AIR_French

##### Présentation #####

Ce patch propose une traduction complète et à la main de AIR de VisualArt's/Key (2000) en français. Plus précisément, ce patch est destiné à 'AIR Standard Edition' (PC, 2005, 18+).

L'intégralité des textes du jeu, de même que l'intégralité des images contenant du texte en japonais, sont traduits.

<p float="left">
  <img src="https://github.com/user-attachments/assets/c54c2c7e-dfff-471a-a1d1-63ab2f280192" width="360" />
  <img src="https://github.com/user-attachments/assets/88710cce-65c5-424b-85d6-eb1eb5492d45" width="360" />
</p>

##### Installation #####

Il suffit de glisser-déposer l'ensemble des fichiers présents dans l'archive à la racine du dossier d'installation du jeu (là où se trouvent Gameexe.ini, RealLive.exe et Seen.txt), et d'accepter quand on vous demande d'écraser certains fichiers.

/!\ /!\ /!\\
Si vous souhaitez pouvoir remettre votre jeu en japonais, faites une copie des fichiers concernés avant de les écraser.

Je conseille les polices de caractères Segoe UI pour un look compact, ou bien Courier pour un look rétro.

##### Notes #####

- Les notes du traducteur s'affichent en cliquant sur le texte apparaissant dans une couleur différente du reste (ne fonctionne pas dans le log ; seul le texte "actuel" est cliquable).
- Si vous voyez de l'anglais dans le jeu, c'est que le texte était déjà en anglais dans le jeu original !
- Le menu "NAME" permettant de changer son nom est cassé. Vous êtes donc contraint de jouer en tant que 'Kunisaki Yukito'
- Une poignée de chaînes de caractères apparaissant dans les menus contextuels sont encore en japonais. En effet, ceux-ci sont a priori impossible à remplacer à moins d'aller bidouiller jusqu'au moteur du jeu. Il est possible que ces quelques caractères japonais restants vous apparaissent sous la forme de mojibake ("SAY`è" à la place de "環境設定" ("préférences"), par exemple). Vous remarquerez de même que dans ces menus, ainsi que dans les notes du traducteur, le texte n'est pas accentué pour des raisons similaires.

Ce dernier point ne devrait poser aucun problème de gameplay, mais il est possible de le mitiger en lançant le jeu avec un outil comme AppLocale/Locale Emulator ou en changeant les paramètres régionaux de votre ordinateur, voire simplement en changeant la police de caractères en jeu. Cela permet aussi de corriger des petits problèmes d'espaces entre les caractères, en particulier les points de suspension.

/!\ /!\ /!\
- Notez qu'il arrive qu'une sauvegarde effectuée avec un jeu lancé avec des paramètres régionaux japonais soit illisible par le même jeu lancé avec des paramètres régionaux différents, et inversement. Par précaution, essayez de toujours lancer le jeu avec les mêmes paramètres régionaux. Ce problème ne peut pas entraîner la perte de données de sauvegardes, il ne fait que perturber leur lecture.
- Comme tous (?) les patchs, celui-ci introduit le fameux bug qui fait que le jeu plante si vous chargez une sauvegarde faite sur un choix depuis l'écran titre directement après avoir lancé le jeu. Pour le contourner, le plus simple est de lancer une nouvelle partie puis d'immédiatement charger votre sauvegarde depuis le menu accessible par un clic droit.

##### Contenu du patch #####

- `1.2.9.5.map` : Complément à RLDev qui permet le bon fonctionnement de rlBabel.dll
- `Gameexe.ini` : Liste de variables qui contient entre autres la traduction des chaînes de caractères présentes dans les menus contextuels
- `rlBabel.dll` : Complément à RLDev qui permet au jeu de supporter certains caractères non ASCII (é, è, ç...)
- `README.txt` : Ce que vous êtes en train de lire
- `Seen.TXT` : Le script du jeu : détermine quels textes, choix, animations, images... apparaissent à l'écran, et quand ils apparaissent
- `g00/` : Les images contenant du texte, avec ce dernier traduit en français

##### Remerciements #####

Un énorme merci et une immense admiration à tous ceux qui ont contribué à cet outil merveilleux qu'est RLDev, et de même pour rlBabel sans lequel une traduction française n'aurait sans doute jamais pu voir le jour.

En outre, ce patch n'aurait probablement pas été possible sans les informations disponibles à l'adresse https://forum.kazamatsuri.org/t/rldev-for-dummies/ qui m'ont aidé à prendre RLDev en main, et essentiellement convaincu de me lancer dans cette entreprise. Merci en particulier à tous ceux qui ont osé posé des questions dans ce fil et à ceux qui y ont répondu.

Enfin, merci à vous d'avoir téléchargé ce patch. En espérant que vous passerez un bon moment à (re)jouer à AIR en français !

##### Informations en vrac #####

- Le petit poème en anglais présent sur l'écran titre peut être traduit de la manière suivante (notez que le poème original est écrit dans un anglais soit bancal, soit très, très littéraire, au choix...) :

"Les jours qui sont enveloppés dans la scène estivale et pour passer avec douceur
Une rencontre avec les filles répétée dans la lumière du soleil
L'été continue vers où de même
Elle attend dans l'air"

- Il est généralement conseillé de suivre les routes dans l'ordre Misuzu -> Kano -> Minagi, bien que ce ne soit pas indispensable

##### Contacts #####

Discord : pokroro_
Courriel : pokroro@gmail.com

N'hésitez pas à me contacter si vous avez des suggestions, des critiques, des questions techniques, si vous avez trouvé des erreurs, ou simplement pour discuter :-)
Tous les retours sont les bienvenus.
