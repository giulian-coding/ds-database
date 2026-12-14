# Mediathek - Ausleihverwaltung

- Noah Klingler
- Giulian Giger

## Projektidee

Die Mediathek ist eine kleine Verwaltungs-App für eine Bibliothek. Sie verwaltet Mitglieder und Medien, also Bücher, E-Books, Hörbücher, Filme und Zeitschriften. Jedes Medium ist einer oder mehreren Kategorien zugeordnet, und jede Kategorie legt eine Standard-Ausleihdauer fest. Die App erfasst Ausleihen mit Ausleihdatum, Fälligkeitsdatum und Rückgabedatum. So sieht man jederzeit, wer welches Medium ausgeliehen hat und was noch nicht zurückgebracht oder schon überfällig ist.

## ER Modell

Das Modell hat vier Entitätstypen: MITGLIED, MEDIUM, KATEGORIE und AUSLEIHE (Attribute siehe Diagramm). Die Beziehungstypen sind:

- taetigt (MITGLIED - AUSLEIHE, 1:N): Ein Mitglied hat beliebig viele Ausleihen. Jede Ausleihe gehört zu genau einem Mitglied.
- wird_ausgeliehen_in (MEDIUM - AUSLEIHE, 1:N): Ein Medium kann mehrmals ausgeliehen werden. Jede Ausleihe betrifftW genau ein Medium.
- gehoert_zu (MEDIUM - KATEGORIE, M:N): Ein Medium kann in mehreren Kategorien sein, und eine Kategorie umfasst mehrere Medien. Daraus wird im relationalen Modell die Zwischentabelle medium_kategorie.

AUSLEIHE ist ein eigener Entitätstyp und keine M:N-Beziehung. So kann dasselbe Mitglied ein Medium mehrmals ausleihen, und jede Ausleihe hat ihre eigenen Daten (ausleihdatum, faellig_am, rueckgabedatum).

![ER-Design Mini Projekt](er-design.png "ER-Design Mini Projekt")

## Beschreibung der Streamlit-App

### 1. Eingabeformular (was wird erfasst?)

Über das Formular «Neue Ausleihe erfassen» wird eine Ausleihe in die Tabelle ausleihe geschrieben:

- Mitglied (Dropdown, nur aktive Mitglieder)
- Medium (Dropdown mit Titel und Medienart)
- Ausleihdatum (Standard: heute)
- Fällig am (Standard: heute + 28 Tage)

Liegt das Fälligkeitsdatum vor dem Ausleihdatum, lehnt die Datenbank den Eintrag über den CHECK-Constraint ab, und die App zeigt eine Fehlermeldung.

### 2. Datenanzeige (welche Abfrage wird angezeigt?)

Unter «Offene Ausleihen» zeigt die App alle Ausleihen ohne Rückgabedatum, sortiert nach Fälligkeit. Dazu werden ausleihe, mitglied und medium verknüpft. Die Spalte «Überfällig» zeigt, ob das Fälligkeitsdatum schon vorbei ist:

```sql
SELECT a.ausleihe_id, m.vorname || ' ' || m.nachname AS mitglied,
       me.titel, me.medienart, a.ausleihdatum, a.faellig_am,
       a.faellig_am < CURRENT_DATE AS ueberfaellig
FROM ausleihe a
JOIN mitglied m ON a.mitglied_id = m.mitglied_id
JOIN medium me  ON a.medium_id   = me.medium_id
WHERE a.rueckgabedatum IS NULL
ORDER BY a.faellig_am;
```

## Auführen der App

Falls die Datenbank "miniproject" noch nicht erstellt wurde, kann man diese mit folgendem command erstellen:
`python setup_db.py`

1. `pip install -r requirements.txt`
2. `python setup_db.py`
3. `streamlit run streamlit_app.py`