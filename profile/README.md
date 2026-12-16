<p align="center">
  <a href="https://www.acrius.fr"><img src="assets/banniere.svg" alt="ACRIUS : architecture SI et numérique responsable, depuis Nice" width="100%"></a>
</p>

<p align="center">
  <a href="https://www.acrius.fr"><img alt="Site" src="https://img.shields.io/badge/site-acrius.fr-3b3fa5?style=flat-square"></a>
  <a href="https://www.linkedin.com/company/acriusconsulting/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-ACRIUS-0f1b2d?style=flat-square"></a>
  <a href="mailto:contact@acrius.fr"><img alt="Contact" src="https://img.shields.io/badge/contact-contact%40acrius.fr-0d7a63?style=flat-square"></a>
  <img alt="Label NR" src="https://img.shields.io/badge/consultant-Label%20NR-9a7bd0?style=flat-square">
</p>

**ACRIUS conseille les DSI et les directions générales sur deux sujets : l'architecture de leur système d'information et son empreinte environnementale.** Le cabinet est installé à Nice depuis 2020. Il intervient à Toulon, Marseille, Monaco, en Suisse romande, au Pays basque et partout en France.

Sur ce compte GitHub, nous publions les outils que nous construisons pour nos missions. Vous pouvez les utiliser, les étudier et les améliorer.

## Nos métiers

<table>
<tr>
<td width="50%" valign="top">

### Architecture SI

Décider de votre cible et tracer le chemin pour l'atteindre.

- Audit de l'existant et de la dette technique
- Architecture cible et scénarios chiffrés
- Schéma directeur, RFI et RFP
- ERP, Big Data, SCADA et open source

[L'offre architecture](https://www.acrius.fr/conseil-architecture-it/)

</td>
<td width="50%" valign="top">

### Numérique responsable

Mesurer, réduire et faire reconnaître l'empreinte de votre SI.

- Cadrage des objectifs, sensibilisation et formation
- Empreinte carbone de tout le SI, du mainframe au CI/CD
- Audit et schéma directeur numérique responsable
- Accompagnement vers le Label Numérique Responsable

[L'offre numérique responsable](https://www.acrius.fr/numerique-responsable/)

</td>
</tr>
</table>

## À la une

Deux projets que Guillaume Gallon, fondateur d'ACRIUS, a créés pour l'Institut du Numérique Responsable. Nous les utilisons dans nos missions.

<table>
<tr>
<td width="50%" valign="top">

### [GPC-ONR](https://github.com/Institut-du-Numerique-Responsable/GPC-ONR)

**Grille de Priorisation des Cibles des Objectifs du Numérique Responsable.**

Parmi les 32 cibles des Objectifs du Numérique Responsable, par lesquelles commencer ? La grille croise, cible par cible, l'importance de l'enjeu pour votre organisation et votre performance actuelle, et en déduit un ordre d'intervention. Elle sert à décider en équipe : elle ne donne ni score de conformité ni label.

Classeur Excel, données en JSON et CSV.

[Documentation](https://institut-du-numerique-responsable.github.io/GPC-ONR/) · [Télécharger la grille](https://github.com/Institut-du-Numerique-Responsable/GPC-ONR/releases/latest/download/INR_GPC_ONR_Template.xlsx)

Licences : EUPL-1.2 (scripts), CC BY 4.0 (contenus)

</td>
<td width="50%" valign="top">

### [BP-AIR](https://github.com/Institut-du-Numerique-Responsable/BP-AIR)

**Bonnes pratiques pour des Architectures Informatiques Responsables.**

Les fiches du groupe de travail Architecture responsable de l'INR, que Guillaume Gallon pilote : 18 fiches de bonnes pratiques, de l'écoconception des services à la souveraineté, en passant par l'IA sobre, les infrastructures et les achats responsables. Les contributeurs écrivent en Markdown dans le dépôt, et un robot publie les fiches sous forme de site.

[Lire les fiches](https://institut-du-numerique-responsable.github.io/BP-AIR/)

Licence : CC BY-SA 4.0

</td>
</tr>
</table>

## Projets open source

### Écoconception du code avec l'IA

| Projet | Ce qu'il fait | Licence |
|---|---|---|
| [**green-sql**](https://github.com/gridboy/green-sql) | Audite les requêtes SQL, le PL/SQL, les index et les schémas avec 128 règles sourcées. Classe les problèmes par gain réel (CPU, I/O, stockage) et les corrige sans changer le résultat. Pour Claude, Codex et Mistral Vibe. | CeCILL v2.1 |
| [green-claude](https://github.com/Institut-du-Numerique-Responsable/green-claude) · [green-codex](https://github.com/Institut-du-Numerique-Responsable/green-codex) · [green-vibe](https://github.com/Institut-du-Numerique-Responsable/green-vibe) | Apprennent l'écoconception à Claude Code, Codex et Mistral Vibe : règles RGESN et GR491, sobriété des tokens, audit du code écrit. Écrits pour l'Institut du Numérique Responsable. | Apache-2.0 (code), CC BY 4.0 (règles et documentation) |
| [green-skill](https://github.com/Institut-du-Numerique-Responsable/green-skill) | Le socle commun de ces règles, pour brancher un nouvel assistant. | CC BY-SA 4.0 |

### Maintenance industrielle

| Projet | Ce qu'il fait | Licence |
|---|---|---|
| [**ModernCMMS**](https://github.com/gridboy/ModernCMMS) | GMAO auto-hébergée, dérivée d'[Atlas CMMS](https://github.com/grashjs/cmms). Les techniciens saisissent modifications et photos sur leurs bons de travail sans réseau, et l'application les envoie au retour de la connexion. | AGPL-3.0 |

### Protection des données personnelles

| Projet | Ce qu'il fait | Licence |
|---|---|---|
| [**libroubli**](https://github.com/gridboy/libroubli) | Rédige vos demandes d'effacement RGPD et CCPA pour près de 500 courtiers en données et les ouvre dans votre propre messagerie. Suit ensuite les délais légaux et prépare les relances. [Site de présentation](https://gridboy.github.io/libroubli/) | EUPL v. 1.2 |

### Pilotage d'une démarche numérique responsable

| Projet | Ce qu'il fait | Licence |
|---|---|---|
| [simulateur-reparer-remplacer](https://github.com/gridboy/simulateur-reparer-remplacer) | Calcule le gain carbone et financier de réparer plutôt que remplacer un écran, un poste ou un smartphone. | EUPL v. 1.2 |
| [MOOC-Numerique-Responsable](https://github.com/gridboy/MOOC-Numerique-Responsable) | Recense les MOOC et les supports de cours sur le numérique responsable. | CC0 |

### Poste de travail

| Projet | Ce qu'il fait | Licence |
|---|---|---|
| [purge-app](https://github.com/gridboy/purge-app) | Application Mac native et gratuite qui vide les caches et les fichiers inutiles. Elle place les fichiers dans la Corbeille : vous pouvez les récupérer. | MIT |

## Engagements

Guillaume Gallon, fondateur d'ACRIUS, a siégé au conseil d'administration et au conseil scientifique de l'[Institut du Numérique Responsable](https://github.com/Institut-du-Numerique-Responsable) et y pilote le groupe Architecture responsable. Il a coécrit l'AFNOR SPEC 2201.

ACRIUS a signé les chartes Numérique Responsable et IA Responsable de l'INR, la Déclaration de Montréal pour une IA responsable, la charte Planet Tech'Care et la charte RFAR. [Le détail et les sources](https://www.acrius.fr/engagements/)

## Travailler avec nous

Décrivez votre contexte en quelques lignes à [contact@acrius.fr](mailto:contact@acrius.fr). Nous vous proposons un premier échange, sans engagement, pour qualifier le besoin.

Pour un projet open source, ouvrez une issue sur le dépôt concerné.
