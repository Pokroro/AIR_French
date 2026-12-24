# TUTORIEL : COMPILER LE PATCH DEPUIS LES SOURCES

Ce tutoriel s'adresse aux curieux désireux d'étudier le processus de compilation, que ce soit pour créer un fork du patch ou simplement étudier RLDev.
Pour simplement installer le patch, il suffit [de le télécharger](https://github.com/Pokroro/AIR_French/releases/download/v1.1/Rotome.AIR_FR_v1.1.zip).

## Prérequis

- **Outils de développement**

| Outil | Rôle dans la compilation | Version utilisée |
|---|---|---|
| `kprl` (RLDev)* | Décompile le script original (`Seen.txt`)<br/>Fusionne les fichiers de script compilés en un unique `Seen.txt` | 1.45 |
| `rlc` (RLDev)* | Compile les fichiers de script individuels :<br/> (.org, .utf) -> .TXT | 1.45 |
| `vaconv` (RLDev)* | Compile les images :<br/> .png -> .g00 | 1.40 |
| `make` | Lance le processus de compilation | 3.82.90 |
| Python 3** | Exécute `finalize.py`, le programme qui lit le script traduit et le met sous la forme attendue par `rlc` | 3.14.5 |
| pandas** | Lit `patch_script.csv`, qui contient la traduction en elle-même | 3.0.5 |

\* [RLDEV](https://github.com/eglaysher/rldev) est un toolkit de développement permettant notamment la dé-compilation et compilation de jeux tournant sur le moteur RealLive, comme AIR. L'installer peut être ardu ; voir [ce thread](https://forum.kazamatsuri.org/t/rldev-for-dummies/917) pour de l'aide. Je conseille la création/téléchargement d'une instance Cygwin sur mesure.

\** D'autres versions de Python/pandas peuvent convenir. Sont seulement repportées celles utilisées à la compilation de la 1.1 de ce patch.

En théorie, ces outils peuvent tous être utilisés depuis votre ligne de commande préférée, mais comme indiqué juste au-dessus, je n'ai personnellement jamais réussi à faire tourner RLDev en dehors d'un terminal Cygwin sur mesure.

**`PATH`** doit donner accès à tous les outils ci-dessus. Selon l'installation, `kprl` et `rlc` peuvent se trouver dans un autre dossier que `make` et `vaconv` (par exemple `Cygwin\usr\local\bin` et `Cygwin\bin`) : il faut alors ajouter les deux.

**`RLDEV`** doit pointer vers le dossier d'installation de RLDev, celui qui contient `lib/`.


- **AIR Standard Edition** (PC, 2005)

Le patch été développé et testé à partir de la version japonaise non patchée.

_A priori_, utiliser une version déjà modifiée du jeu ne devrait pas gêner la compilation, du moins tant que la structure globale des fichiers est la même.
Par contre, le résultat sera potentiellement un hybride entre ce patch et les modification antérieures (`make` sauvegarde les fichiers du jeu dans `_old/` et s'en sert comme base, donc le patch serait construit sur des fichiers déjà modifiés).

## Utilisation

Créer un dossier à la racine des fichiers du jeu (par exemple `AIR/patch_files`) et y placer les fichiers de patch.

Par exemple, si le chemin vers `RealLive.exe` est `Games/AIR/RealLive.exe`, alors le chemin menant à `makefile` doit être `Games/AIR/patch_files/makefile`, où `patch_files` peut être remplacé par un nom quelconque.

Ensuite, depuis le dossier `patch_files` (ou équivalent) :

- `make` : compile le patch et l'installe directement dans le dossier du jeu après avoir fait un backup des fichiers originaux dans `_old/`
- `make clean` : supprime les fichiers intermédiaires créés lors du build
- `make revert` : restaure les fichiers originaux (== désinstalle le patch), puis supprime `_old/`.

Le processus complet ne devrait pas prendre plus de 5 minutes sur une machine récente.