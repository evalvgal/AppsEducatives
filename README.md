# 🧮 Apps Educatives de Matemàtiques i Llengua

Col·lecció d'aplicacions educatives interactives desenvolupades amb **Python** i **Pygame** orientades a nens i alumnes d'infantil, primària, secundària i batxillerat per aprendre el concepte de les centenes, desenes i unitats, la resolució visual de sumes, restes i multiplicacions amb portades, la pràctica de divisions pas a pas amb prova, la suma, la resta, la multiplicació i la divisió de fraccions (amb reducció al màxim per M.C.D.), la descomposició factorial en nombres primers, el càlcul del mínim comú múltiple (m.c.m.) i màxim comú divisor (M.C.D.), la resolució d'equacions de 1r i 2n grau, els sistemes d'equacions lineals amb 2 incògnites, les operacions amb polinomis (sumes, restes, multiplicacions i divisions amb caixa i prova pas a pas o regla de Ruffini), l'anàlisi sintàctica de frases en català amb arbre sintàctic descendent, el càlcul de derivades i integrals indefinides pas a pas (nivells fàcil, intermig i difícil), les regles d'accentuació en català, els accents diacrítics, els diftongs i hiats, la lectoescriptura i el dibuix animat interactiu.

## 📂 Estructura del Projecte

El projecte està organitzat per etapes educatives sota una arquitectura Model-Vista-Controlador (MVC) neta i modular, amb fitxers dedicats (`versio_*.py`) per centralitzar la versió i l'autoria de cada aplicació:

```text
AppsEducatives/
├── Batxillerat/
│   └── Matematiques/
│       ├── Derivades/
│       │   ├── derivades.py
│       │   ├── diccionariDerivades.py
│       │   ├── grafics_derivades.py
│       │   └── versio_derivades.py
│       └── Integrals/
│           ├── diccionariIntegrals.py
│           ├── grafics_integrals.py
│           ├── integrals.py
│           └── versio_integrals.py
├── ESO/
│   ├── Llengua/
│   │   └── AnalisisSintactic/
│   │       ├── analisisSintactic.py
│   │       ├── diccionariAnalisisSintactic.py
│   │       ├── grafics_analisisSintactic.py
│   │       └── versio_analisisSintactic.py
│   └── Matematiques/
│       ├── Equacions/
│       │   ├── diccionariEquacions.py
│       │   ├── equacions.py
│       │   ├── grafics_equacions.py
│       │   └── versio_equacions.py
│       ├── Polinomis/
│       │   ├── diccionariPolinomis.py
│       │   ├── grafics_polinomis.py
│       │   ├── polinomis.py
│       │   └── versio_polinomis.py
│       └── Sistemes/
│           ├── diccionariSistemes.py
│           ├── grafics_sistemes.py
│           ├── sistemes.py
│           └── versio_sistemes.py
├── Infantil/
│   ├── Dibuix/
│   │   ├── dibuix.py
│   │   ├── grafics_dibuix.py
│   │   └── versio_dibuix.py
│   └── Lectoescriptura/
│       ├── grafics_nombreslletres.py
│       ├── nombreslletres.py
│       └── versio_lectoescriptura.py
├── Primaria/
│   ├── Llengua/
│   │   ├── Accentuacio/
│   │   │   ├── Diacritica/
│   │   │   │   ├── diacritics.py
│   │   │   │   ├── diccionari_diacritics.py
│   │   │   │   ├── grafics_diacritics.py
│   │   │   │   └── versio_diacritics.py
│   │   │   └── Paraules/
│   │   │       ├── accentuacio.py
│   │   │       ├── diccionari.py
│   │   │       ├── grafics_accentuacio.py
│   │   │       └── versio_paraules.py
│   │   ├── DiftongsHiats/
│   │   │   ├── diccionaridiftongshiat.py
│   │   │   ├── diftongshiat.py
│   │   │   ├── grafics_diftongshiat.py
│   │   │   └── versio_diftongshiat.py
│   │   └── DUC/
│   │       ├── DUC.py
│   │       ├── grafics_DUC.py
│   │       └── versio_DUC.py
│   └── Matematiques/
│       ├── ConcepteUDC/
│       │   ├── concepteUDC.py
│       │   ├── concepteUDC2.py
│       │   ├── grafics_concepteUDC.py
│       │   ├── grafics_concepteUDC2.py
│       │   └── versio_concepteUDC2.py
│       ├── Descomposicio/
│       │   ├── descomposicio.py
│       │   ├── diccionariDescomposicio.py
│       │   ├── grafics_descomposicio.py
│       │   └── versio_descomposicio.py
│       ├── mcmMcd/
│       │   ├── diccionarimcmMcd.py
│       │   ├── grafics_mcmMcd.py
│       │   ├── mcmMcd.py
│       │   └── versio_mcmMcd.py
│       └── Operacions/
│           ├── Fraccions/
│           │   ├── Divisions/
│           │   │   ├── diccionariDivisioFraccio.py
│           │   │   ├── divisioFraccio.py
│           │   │   ├── grafics_divisioFraccio.py
│           │   │   └── versio_divisioFraccio.py
│           │   ├── Multiplicacions/
│           │   │   ├── diccionariMultiplicaFraccio.py
│           │   │   ├── grafics_multiplicaFraccio.py
│           │   │   ├── multiplicaFraccio.py
│           │   │   └── versio_multiplicaFraccio.py
│           │   ├── Restes/
│           │   │   ├── diccionariRestaFraccio.py
│           │   │   ├── grafics_restaFraccio.py
│           │   │   ├── restaFraccio.py
│           │   │   └── versio_restaFraccio.py
│           │   └── Sumes/
│           │       ├── diccionariSumaFraccio.py
│           │       ├── grafics_sumaFraccio.py
│           │       ├── sumaFraccio.py
│           │       └── versio_sumaFraccio.py
│           └── Nombres/
│               ├── Divisions/
│               │   ├── diccionaridivisio.py
│               │   ├── divisio.py
│               │   ├── grafics_divisio.py
│               │   └── versio_divisio.py
│               ├── Multiplicacions/
│               │   ├── diccionarimultiplicacio.py
│               │   ├── grafics_multiplicacio.py
│               │   ├── multiplicacio.py
│               │   └── versio_multiplicacio.py
│               ├── Restes/
│               │   ├── grafics_restes.py
│               │   ├── resta_portades.py
│               │   └── versio_resta.py
│               └── Sumes/
│                   ├── grafics_sumes.py
│                   ├── sumes_portades.py
│                   └── versio_sumes.py
└── README.md
```

### 🧸 Educació Infantil

* **Infantil/Dibuix/**: Aplicació interactiva de dibuix lliure i animació procedimental intel·ligent. Classifica automàticament els traços dels infants (onades del mar, personatges caminant amb rebot i pas sincronitzat de braços i cames, mans que saluden amb els dits, o objectes saltant) i els dóna vida amb partícules. Està composta per `dibuix.py`, `grafics_dibuix.py` i `versio_dibuix.py`.

* **Infantil/Lectoescriptura/**: Aplicació interactiva per a pissarra digital orientada a infantil per aprendre a escriure lletres (majúscules i minúscules) i nombres (0 al 9) amb animació de traços guiats i resseguit tàctil. Està composta per `grafics_nombreslletres.py`, `nombreslletres.py` i `versio_lectoescriptura.py`.

### 🎒 Educació Primària

#### Llengua Catalana

* **Primaria/Llengua/Accentuacio/Paraules/**: Aplicació interactiva de teoria i pràctica pas a pas de les normes d'accentuació en català (Agudes, Planes i Esdrúixoles). Està composta per `accentuacio.py`, `grafics_accentuacio.py`, `diccionari.py` i `versio_paraules.py`.

* **Primaria/Llengua/Accentuacio/Diacritica/**: Aplicació interactiva per a pissarra digital de l'estudi dels accents diacrítics en català, amb paginació numèrica inferior, targetes duals (amb accent / sense accent) i ressaltat intel·ligent d'exemples. Està composta per `diacritics.py`, `grafics_diacritics.py`, `diccionari_diacritics.py` i `versio_diacritics.py`.

* **Primaria/Llengua/DiftongsHiats/**: Aplicació interactiva per a l'aprenentatge i pràctica dels diftongs (creixents i decreixents) i els hiats, així com exercicis interactius de classificació i separació sil·làbica. Està composta per `diftongshiat.py`, `grafics_diftongshiat.py`, `diccionaridiftongshiat.py` i `versio_diftongshiat.py`.

* **Primaria/Llengua/DUC/**: Aplicació del DUC (Regla mnemotècnica i descomposició de nombres en català), composta per `DUC.py`, `grafics_DUC.py` i `versio_DUC.py`.

#### Matemàtiques (Primària)

* **Primaria/Matematiques/ConcepteUDC/**: Visualització de blocs base 10 per entendre centenes, desenes i unitats. Inclou `concepteUDC.py`, `concepteUDC2.py`, `grafics_concepteUDC.py`, `grafics_concepteUDC2.py` i `versio_concepteUDC2.py`.

* **Primaria/Matematiques/Descomposicio/**: Aplicació interactiva sota el patró MVC per aprendre els nombres primers del 1 al 1000 i practicar la descomposició factorial pas a pas amb el mètode clàssic de la ratlla vertical. Està composta per `descomposicio.py`, `grafics_descomposicio.py`, `diccionariDescomposicio.py` i `versio_descomposicio.py`.

* **Primaria/Matematiques/mcmMcd/**: Aplicació interactiva sota el patró MVC per aprendre i practicar el càlcul del mínim comú múltiple (m.c.m.) i el màxim comú divisor (M.C.D.) pas a pas mitjançant la descomposició en factors primers amb ratlla vertical. Està composta per `mcmMcd.py`, `grafics_mcmMcd.py`, `diccionarimcmMcd.py` i `versio_mcmMcd.py`.

* **Primaria/Matematiques/Operacions/Fraccions/Divisions/**: Aplicació interactiva sota el patró MVC per aprendre pas a pas la divisió de dues fraccions amb numeradors i denominadors aleatoris de l'1 al 30, calculant el numerador del resultat (numerador de la primera × denominador de la segona) i el denominador del resultat (denominador de la primera × numerador de la segona), i reduint la fracció resultant al màxim mitjançant la descomposició en ratlla vertical i el càlcul de l'M.C.D. Està composta per `divisioFraccio.py`, `grafics_divisioFraccio.py`, `diccionariDivisioFraccio.py` i `versio_divisioFraccio.py`.

* **Primaria/Matematiques/Operacions/Fraccions/Multiplicacions/**: Aplicació interactiva sota el patró MVC per aprendre pas a pas la multiplicació de dues fraccions amb numeradors i denominadors aleatoris de l'1 al 30, multiplicant numeradors i denominadors i reduint la fracció resultant al màxim mitjançant la descomposició en ratlla vertical i el càlcul de l'M.C.D. Està composta per `multiplicaFraccio.py`, `grafics_multiplicaFraccio.py`, `diccionariMultiplicaFraccio.py` i `versio_multiplicaFraccio.py`.

* **Primaria/Matematiques/Operacions/Fraccions/Restes/**: Aplicació interactiva sota el patró MVC per aprendre pas a pas la resta de dues fraccions (garantint sempre que la segona fracció és menor que la primera) amb el mateix denominador (valors de l'1 al 999) i amb denominadors diferents (valors de l'1 al 50, amb descomposició en ratlla vertical per calcular l'm.c.m. i obtenir fraccions equivalents), així com la reducció al màxim de la fracció resultant mitjançant el càlcul del Màxim Comú Divisor (M.C.D.) i la divisió del numerador i denominador. Està composta per `restaFraccio.py`, `grafics_restaFraccio.py`, `diccionariRestaFraccio.py` i `versio_restaFraccio.py`.

* **Primaria/Matematiques/Operacions/Fraccions/Sumes/**: Aplicació interactiva sota el patró MVC per aprendre pas a pas la suma de dues fraccions amb el mateix denominador (valors de l'1 al 999) i amb denominadors diferents (valors de l'1 al 50, amb descomposició en ratlla vertical per calcular l'm.c.m. i obtenir fraccions equivalents), així com la reducció al màxim de la fracció resultant mitjançant el càlcul del Màxim Comú Divisor (M.C.D.) i la divisió del numerador i denominador. Està composta per `sumaFraccio.py`, `grafics_sumaFraccio.py`, `diccionariSumaFraccio.py` i `versio_sumaFraccio.py`.

* **Primaria/Matematiques/Operacions/Nombres/Divisions/**: Aplicació interactiva sota el patró MVC per practicar divisions amb divisors d'1, 2 i 3 xifres (amb residu i sense residu) pas a pas amb el mètode de la caixa, explicacions detallades i prova de la divisió. Està composta per `divisio.py`, `grafics_divisio.py`, `diccionaridivisio.py` i `versio_divisio.py`.

* **Primaria/Matematiques/Operacions/Nombres/Multiplicacions/**: Aplicació interactiva sota el patró MVC per practicar multiplicacions amb portades d'1, 2 i 3 xifres pas a pas amb visualització gràfica de les portades i explicacions detallades. Està composta per `multiplicacio.py`, `grafics_multiplicacio.py`, `diccionarimultiplicacio.py` i `versio_multiplicacio.py`.

* **Primaria/Matematiques/Operacions/Nombres/Restes/**: Aplicació interactiva de la resta amb portades (mètode de compensació), composta per `resta_portades.py`, `grafics_restes.py` i `versio_resta.py`.

* **Primaria/Matematiques/Operacions/Nombres/Sumes/**: Aplicació interactiva de la suma amb portades i animacions, composta per `sumes_portades.py`, `grafics_sumes.py` i `versio_sumes.py`.

### 🎓 Educació Secundària (ESO)

#### Llengua Catalana (ESO)

* **ESO/Llengua/AnalisisSintactic/**: Aplicació interactiva sota el patró MVC per aprendre i practicar pas a pas l'anàlisi sintàctica de frases en català mitjançant el mètode de l'**arbre sintàctic descendent** (categories morfològiques, determinants, enllaços, complements del nom, complement directe, complements circumstancials de lloc, temps, mode, companyia, instrument i quantitat, subjecte, predicat i node oració $O$). Està dividida en **Nivell fàcil** i **Nivell difícil**, i composta per `analisisSintactic.py`, `grafics_analisisSintactic.py`, `diccionariAnalisisSintactic.py` i `versio_analisisSintactic.py`.

#### Matemàtiques (ESO)

* **ESO/Matematiques/Equacions/**: Aplicació interactiva sota el patró MVC per aprendre i practicar pas a pas la resolució d'equacions de 1r grau (nivells bàsic i avançat) i d'equacions de 2n grau (amb recordatori visual de la fórmula general, fraccions verticals i subíndexs $x_1$ i $x_2$), amb generació aleatòria d'exercicis. Està composta per `equacions.py`, `grafics_equacions.py`, `diccionariEquacions.py` i `versio_equacions.py`.

* **ESO/Matematiques/Polinomis/**: Aplicació interactiva sota el patró MVC dividida en 4 parts (**Sumes**, **Restes**, **Multiplicacions** i **Divisions**) amb col·locació vertical alineada per grau i notació en superíndex ($x^2, x^3, x^4$). A les divisions inclou tant el mètode tradicional amb caixa (amb prova pas a pas: multiplicació del divisor pel quocient i suma del residu) com la regla de Ruffini. Està composta per `polinomis.py`, `grafics_polinomis.py`, `diccionariPolinomis.py` i `versio_polinomis.py`.

* **ESO/Matematiques/Sistemes/**: Aplicació interactiva de pantalla única sota el patró MVC per aprendre i practicar la resolució de sistemes d'equacions lineals amb 2 incògnites ($x$ i $y$) mitjançant els tres mètodes principals: **substitució**, **igualació** i **reducció**. Mostra tots els passos intermedis i les solucions finals amb fraccions verticals reals i explicacions detallades. Està composta per `sistemes.py`, `grafics_sistemes.py`, `diccionariSistemes.py` i `versio_sistemes.py`.

### 🎯 Batxillerat

#### Matemàtiques (Batxillerat)

* **Batxillerat/Matematiques/Derivades/**: Aplicació interactiva sota el patró MVC per aprendre i practicar pas a pas la derivació de funcions en tres nivells (**Nivell fàcil**, **Nivell intermig** i **Nivell difícil**), amb generació aleatòria d'exercicis, superíndexs elevats renderitzats gràficament i fraccions verticals reals. Està composta per `derivades.py`, `grafics_derivades.py`, `diccionariDerivades.py` i `versio_derivades.py`.

* **Batxillerat/Matematiques/Integrals/**: Aplicació interactiva sota el patró MVC per aprendre i practicar pas a pas el càlcul d'integrals indefinides en tres nivells (**Nivell fàcil**, **Nivell intermig** i **Nivell difícil**), amb generació aleatòria d'exercicis, superíndexs elevats renderitzats gràficament, fraccions verticals reals i constant d'integració $+ C$. Està composta per `integrals.py`, `grafics_integrals.py`, `diccionariIntegrals.py` i `versio_integrals.py`.

## ⌨️ Dreceres de Teclat

Totes les aplicacions estan dissenyades per utilitzar-se còmodament tant amb ratolí o pissarra digital tàctil com des del teclat.

### 🔹 Dreceres Generals (Comunes a la col·lecció)

| Tecla | Acció |
| :--- | :--- |
| **`ESC`** | Tanca l'aplicació immediatament (o torna al menú principal en determinades pantalles secundàries). |
| **`F11`** | Alterna entre el mode **pantalla completa** i el mode **finestra redimensionable**. |
| **`Espai`** o **`Intro`** (`Enter`) | Avança al **pas següent** de la resolució o valida l'acció actual. |
| **`N`** | Genera un **nou exercici** aleatori. |

### 🔹 Dreceres Específiques per Aplicació

* **Derivades Pas a Pas (`Batxillerat/Matematiques/Derivades/`)**:
  * **`1`**: Accedeix des del menú principal al **Nivell fàcil**.
  * **`2`**: Accedeix des del menú principal al **Nivell intermig**.
  * **`3`**: Accedeix des del menú principal al **Nivell difícil**.
  * **`Espai`** / **`Intro`**: Avança al pas següent de la derivació (quan s'acaben els passos, el botó passa a *Completat*).
  * **`N`**: Genera una **nova funció** aleatòria del nivell seleccionat.
  * **`Backspace`** / **`Retrocés`**: Torna al menú principal des d'un exercici.
  * **`ESC`**: Tanca l'aplicació immediatament.

* **Integrals Pas a Pas (`Batxillerat/Matematiques/Integrals/`)**:
  * **`1`**: Accedeix des del menú principal al **Nivell fàcil**.
  * **`2`**: Accedeix des del menú principal al **Nivell intermig**.
  * **`3`**: Accedeix des del menú principal al **Nivell difícil**.
  * **`Espai`** / **`Intro`**: Avança al pas següent de la integració (quan s'acaben els passos, el botó passa a *Completat*).
  * **`N`**: Genera una **nova integral** aleatòria del nivell seleccionat.
  * **`Backspace`** / **`Retrocés`**: Torna al menú principal des d'un exercici.
  * **`ESC`**: Tanca l'aplicació immediatament.

* **Anàlisi Sintàctica · Arbre Sintàctic (`ESO/Llengua/AnalisisSintactic/`)**:
  * **`1`**: Accedeix des del menú principal al **Nivell fàcil**.
  * **`2`**: Accedeix des del menú principal al **Nivell difícil** (amb complements circumstancials).
  * **`Espai`** / **`Intro`**: Avança al pas següent de construcció de l'arbre sintàctic (quan s'acaben els passos, el botó passa a *Completat*).
  * **`N`**: Genera una **nova frase** aleatòria amb sentit.
  * **`Backspace`** / **`Retrocés`**: Torna al menú principal des d'un exercici.
  * **`ESC`**: Tanca l'aplicació immediatament.

* **Operacions amb Polinomis (`ESO/Matematiques/Polinomis/`)**:
  * **`1`**: Accedeix des del menú principal a **Sumes de polinomis**.
  * **`2`**: Accedeix des del menú principal a **Restes de polinomis**.
  * **`3`**: Accedeix des del menú principal a **Multiplicacions de polinomis**.
  * **`4`**: Accedeix des del menú principal a **Divisions de polinomis** (caixa i Ruffini).
  * **`Espai`** / **`Intro`**: Avança al pas següent (quan s'acaben els passos, el botó passa a *Completat*).
  * **`N`**: Genera un nou exercici aleatori de l'operació seleccionada.
  * **`Backspace`** / **`Retrocés`**: Torna al menú principal des d'un exercici.
  * **`ESC`**: Tanca l'aplicació immediatament.

* **Sistemes d'Equacions amb 2 Incògnites (`ESO/Matematiques/Sistemes/`)**:
  * **`1`**: Selecciona el **Mètode de substitució**.
  * **`2`**: Selecciona el **Mètode d'igualació**.
  * **`3`**: Selecciona el **Mètode de reducció**.
  * **`Espai`** / **`Intro`**: Avança al pas següent (quan s'acaben els passos, el botó passa a *Completat*).
  * **`N`**: Genera un nou sistema d'equacions aleatori (nivell bàsic o avançat).
  * **`ESC`**: Surt de l'aplicació.

* **Equacions de 1r i 2n Grau (`ESO/Matematiques/Equacions/`)**:
  * **`1`** / **`2`**: Accedeix des del menú principal a *Equacions de 1r grau* o *Equacions de 2n grau*.
  * **`Espai`** / **`Intro`**: Mostra el pas següent de l'equació.
  * **`N`**: Genera una nova equació aleatòria.
  * **`Backspace`** / **`Retrocés`**: Torna al menú principal des d'un exercici.
  * **`ESC`**: Torna al menú principal o tanca l'aplicació.

* **Operacions amb Nombres i Fraccions, Descomposició i m.c.m. / M.C.D. (`Primaria/Matematiques/`)**:
  * **`Espai`** / **`Intro`**: Avança un pas en l'operació (portades, baixada de xifres, prova de la divisió, descomposició en ratlla vertical o reducció per M.C.D.).
  * **`N`**: Genera una nova operació o nombre aleatori.
  * **`Fletxes Esquerra / Dreta`** (`←` / `→`): Navega entre passos anteriors o següents (en les aplicacions amb historial navegable).
  * **`ESC`**: Torna al menú o tanca el programa.

* **Llengua Catalana — Accentuació, Diacrítics, Diftongs i Hiats, DUC (`Primaria/Llengua/`)**:
  * **`Fletxes Esquerra / Dreta`** (`←` / `→`): Canvia de targeta, regla o pàgina (per exemple, a la paginació numèrica d'accents diacrítics).
  * **`Espai`** / **`Intro`**: Comprova la resposta o passa a la paraula següent.
  * **`ESC`**: Torna al menú principal o surt de l'aplicació.

* **Educació Infantil — Dibuix Animat i Lectoescriptura (`Infantil/`)**:
  * **`C`** / **`Supr`** (`Delete`): Esborra el llenç actual per tornar a dibuixar o resseguir des de zero.
  * **`Espai`**: Activa l'animació del traç o passa a la lletra/nombre següent.
  * **`Fletxes Esquerra / Dreta`** (`←` / `→`): Canvia entre lletres (majúscules/minúscules) i nombres (0–9) a *Lectoescriptura*.
  * **`ESC`**: Tanca l'aplicació.

## ⚙️ Requisits del Sistema i Instal·lació

Abans de començar, necessites tenir instal·lat **Python** al teu ordinador.

### 1. Instal·lació de Python

#### 🪟 Windows Installation

1. Ves a la web oficial de [Python](https://www.python.org/downloads/) i descarrega l'última versió recomanada.

2. Durant la instal·lació, **marca obligatòriament la casella** *"Add Python to PATH"* abans de clicar a *Install Now*.

#### 🍎 macOS Installation

1. macOS sol venir amb una versió de Python o bé es pot instal·lar des del web oficial o mitjançant [Homebrew](https://brew.sh/):

   ```bash
   brew install python
   ```

### 2. Instal·lació de la llibreria Pygame

Un cop tinguis Python instal·lat, obre la teva terminal (Terminal a macOS o Command Prompt / PowerShell a Windows) i instal·la Pygame executant:

#### 🪟 Windows

```cmd
pip install pygame
```

#### 🍎 macOS

```bash
pip3 install pygame
```

## ▶️ Com executar les aplicacions

Per executar qualsevol de les aplicacions, situa't amb la terminal dins de la carpeta corresponent i llança l'arxiu principal:

### 🔹 Dibuix Animat Màgic (Infantil)

```bash
cd Infantil/Dibuix
python3 grafics_dibuix.py
```

### 🔹 Lectoescriptura (Infantil)

```bash
cd Infantil/Lectoescriptura
python3 nombreslletres.py
```

### 🔹 Diftongs i Hiats

```bash
cd Primaria/Llengua/DiftongsHiats
python3 diftongshiat.py
```

### 🔹 Accents Diacrítics en Català

```bash
cd Primaria/Llengua/Accentuacio/Diacritica
python3 diacritics.py
```

### 🔹 Accentuació en Català

```bash
cd Primaria/Llengua/Accentuacio/Paraules
python3 accentuacio.py
```

### 🔹 DUC de Llengua

```bash
cd Primaria/Llengua/DUC
python3 grafics_DUC.py
```

### 🔹 Descomposició en Factors Primers

```bash
cd Primaria/Matematiques/Descomposicio
python3 descomposicio.py
```

### 🔹 Mínim Comú Múltiple i Màxim Comú Divisor (m.c.m. i M.C.D.)

```bash
cd Primaria/Matematiques/mcmMcd
python3 mcmMcd.py
```

### 🔹 Divisions de Fraccions i Reducció amb M.C.D

```bash
cd Primaria/Matematiques/Operacions/Fraccions/Divisions
python3 divisioFraccio.py
```

### 🔹 Multiplicacions de Fraccions i Reducció amb M.C.D

```bash
cd Primaria/Matematiques/Operacions/Fraccions/Multiplicacions
python3 multiplicaFraccio.py
```

### 🔹 Resta de Fraccions i Reducció amb M.C.D

```bash
cd Primaria/Matematiques/Operacions/Fraccions/Restes
python3 restaFraccio.py
```

### 🔹 Suma de Fraccions i Reducció amb M.C.D

```bash
cd Primaria/Matematiques/Operacions/Fraccions/Sumes
python3 sumaFraccio.py
```

### 🔹 Divisions Pas a Pas

```bash
cd Primaria/Matematiques/Operacions/Nombres/Divisions
python3 divisio.py
```

### 🔹 Multiplicacions amb Portades

```bash
cd Primaria/Matematiques/Operacions/Nombres/Multiplicacions
python3 multiplicacio.py
```

### 🔹 Suma amb Portades

```bash
cd Primaria/Matematiques/Operacions/Nombres/Sumes
python3 sumes_portades.py
```

### 🔹 Resta amb Portades

```bash
cd Primaria/Matematiques/Operacions/Nombres/Restes
python3 resta_portades.py
```

### 🔹 Concepte UDC

```bash
cd Primaria/Matematiques/ConcepteUDC
python3 grafics_concepteUDC2.py
```

### 🔹 Anàlisi Sintàctica · Arbre Sintàctic (ESO)

```bash
cd ESO/Llengua/AnalisisSintactic
python3 analisisSintactic.py
```

### 🔹 Equacions de 1r i 2n Grau (ESO)

```bash
cd ESO/Matematiques/Equacions
python3 equacions.py
```

### 🔹 Operacions amb Polinomis (ESO)

```bash
cd ESO/Matematiques/Polinomis
python3 polinomis.py
```

### 🔹 Sistemes d'Equacions amb 2 Incògnites (ESO)

```bash
cd ESO/Matematiques/Sistemes
python3 sistemes.py
```

### 🔹 Derivades Pas a Pas (Batxillerat)

```bash
cd Batxillerat/Matematiques/Derivades
python3 derivades.py
```

### 🔹 Integrals Pas a Pas (Batxillerat)

```bash
cd Batxillerat/Matematiques/Integrals
python3 integrals.py
```

*(Nota: A Windows, utilitza `python` en comptes de `python3`).*

## 📦 Generació d'Executables (.exe / .app)

Si vols convertir qualsevol d'aquests programes en un fitxer executable independent (perquè s'obri fent doble clic en qualsevol ordinador sense necessitat de tenir Python ni Pygame instal·lats), utilitzarem la llibreria **PyInstaller**.

### 1. Instal·lació PyInstaller

Instal·la PyInstaller al teu sistema:

* **Windows:**

  ```cmd
  pip install pyinstaller
  ```

* **macOS:**

  ```bash
  pip3 install pyinstaller
  ```

### 2. Crear l'executable

Situa't a la carpeta de l'aplicació que vulguis empaquetar (per exemple, a `Infantil/Dibuix`) i executa la comanda següent:

```bash
pyinstaller --noconsole --onefile grafics_dibuix.py
```

> **Nota:** L'opció `--noconsole` s'utilitza perquè s'obri directament la interfície gràfica de Pygame sense mostrar la finestra negra de fons de la terminal, i `--onefile` crea un sol fitxer executable.

### 3. On trobar l'executable generat?

Un cop finalitzi el procés de compilació, veuràs que s'ha creat una nova carpeta anomenada **`dist`** dins del directori on et trobis:

* **En Windows:** Trobaràs un arxiu `grafics_dibuix.exe`.

* **En macOS:** Trobaràs una aplicació autònoma `grafics_dibuix.app` (o executable d'Unix).

> **Nota:** Si vols crear executables per altres aplicacions del projecte, simplement substitueix `grafics_dibuix.py` pel nom del fitxer corresponent en les comandes anteriors.
