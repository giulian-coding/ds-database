-- Thema: Bibliothek / Medienverleih

DROP TABLE IF EXISTS medium_kategorie CASCADE;
DROP TABLE IF EXISTS ausleihe CASCADE;
DROP TABLE IF EXISTS kategorie CASCADE;
DROP TABLE IF EXISTS medium CASCADE;
DROP TABLE IF EXISTS mitglied CASCADE;

CREATE TABLE mitglied (
    mitglied_id     SERIAL PRIMARY KEY,
    vorname         VARCHAR(80) NOT NULL CHECK (length(trim(vorname)) > 0),
    nachname        VARCHAR(80) NOT NULL CHECK (length(trim(nachname)) > 0),
    aktiv           BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE medium (
    medium_id           SERIAL PRIMARY KEY,
    titel               VARCHAR(200) NOT NULL CHECK (length(trim(titel)) > 0),
    medienart           VARCHAR(30) NOT NULL CHECK (
                            medienart IN ('Buch', 'E-Book', 'Hörbuch', 'Film', 'Zeitschrift')
                        ),
    erscheinungsjahr    SMALLINT NOT NULL CHECK (erscheinungsjahr BETWEEN 1800 AND 2030),
    gesamtbestand       SMALLINT NOT NULL DEFAULT 1 CHECK (gesamtbestand >= 0)
);

CREATE TABLE kategorie (
    kategorie_id        SERIAL PRIMARY KEY,
    bezeichnung         VARCHAR(100) NOT NULL UNIQUE CHECK (length(trim(bezeichnung)) > 0),
    ausleihdauer_tage   SMALLINT NOT NULL DEFAULT 28 CHECK (ausleihdauer_tage > 0)
);

CREATE TABLE ausleihe (
    ausleihe_id     SERIAL PRIMARY KEY,
    mitglied_id     INT NOT NULL REFERENCES mitglied(mitglied_id) ON DELETE RESTRICT ON UPDATE CASCADE,
    medium_id       INT NOT NULL REFERENCES medium(medium_id) ON DELETE RESTRICT ON UPDATE CASCADE,
    ausleihdatum    DATE NOT NULL DEFAULT CURRENT_DATE,
    faellig_am      DATE NOT NULL,
    rueckgabedatum  DATE NULL,
    CONSTRAINT faellig_nach_ausleihe CHECK (faellig_am >= ausleihdatum),
    CONSTRAINT rueckgabe_nach_ausleihe CHECK (rueckgabedatum IS NULL OR rueckgabedatum >= ausleihdatum)
);

CREATE TABLE medium_kategorie (
    medium_id       INT NOT NULL REFERENCES medium(medium_id) ON DELETE CASCADE ON UPDATE CASCADE,
    kategorie_id    INT NOT NULL REFERENCES kategorie(kategorie_id) ON DELETE RESTRICT ON UPDATE CASCADE,
    PRIMARY KEY (medium_id, kategorie_id)
);

CREATE INDEX idx_ausleihe_mitglied ON ausleihe(mitglied_id);
CREATE INDEX idx_ausleihe_medium ON ausleihe(medium_id);
CREATE INDEX idx_ausleihe_rueckgabe ON ausleihe(rueckgabedatum);
CREATE INDEX idx_medium_kategorie_kategorie ON medium_kategorie(kategorie_id);
