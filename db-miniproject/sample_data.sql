
INSERT INTO mitglied (vorname, nachname, aktiv) VALUES
    ('Anna', 'Meier', TRUE),
    ('Lukas', 'Keller', TRUE),
    ('Sofia', 'Rossi', TRUE),
    ('Noah', 'Weber', TRUE),
    ('Elena', 'Fischer', TRUE),
    ('Tim', 'Huber', TRUE),
    ('Mia', 'Baumann', TRUE),
    ('Leon', 'Schneider', FALSE),
    ('Clara', 'Frei', TRUE),
    ('Jan', 'Moser', TRUE);

INSERT INTO medium (titel, medienart, erscheinungsjahr, gesamtbestand) VALUES
    ('Der Schatten des Windes', 'Buch', 2001, 4),
    ('Datenbanken verstehen', 'E-Book', 2023, 10),
    ('Die stille Patientin', 'Hörbuch', 2019, 3),
    ('Interstellar', 'Film', 2014, 5),
    ('National Geographic Spezial', 'Zeitschrift', 2024, 6),
    ('Kleine Geschichte der Philosophie', 'Buch', 2015, 3),
    ('Momo', 'Hörbuch', 2008, 4),
    ('Dune: Teil Eins', 'Film', 2021, 4),
    ('c''t Magazin für Computertechnik', 'Zeitschrift', 2025, 5),
    ('Clean Code (Digitale Ausgabe)', 'E-Book', 2020, 8);

INSERT INTO kategorie (bezeichnung, ausleihdauer_tage) VALUES
    ('Belletristik & Unterhaltung', 28),
    ('Sachwissen & Wissenschaft', 28),
    ('Kinder & Jugend', 21),
    ('Krimi & Spannung', 21),
    ('Technologie & Informatik', 28),
    ('Geschichte & Gesellschaft', 28),
    ('Science-Fiction & Fantasy', 28),
    ('Kunst & Kultur', 21),
    ('Psychologie & Lebenshilfe', 28),
    ('Natur & Umwelt', 21);

INSERT INTO medium_kategorie (medium_id, kategorie_id) VALUES
    (1, 1),  -- Der Schatten des Windes -> Belletristik & Unterhaltung
    (1, 4),  -- Der Schatten des Windes -> Krimi & Spannung
    (2, 2),  -- Datenbanken verstehen -> Sachwissen & Wissenschaft
    (2, 5),  -- Datenbanken verstehen -> Technologie & Informatik
    (3, 4),  -- Die stille Patientin -> Krimi & Spannung
    (4, 1),  -- Interstellar -> Belletristik & Unterhaltung
    (4, 7),  -- Interstellar -> Science-Fiction & Fantasy
    (5, 2),  -- National Geographic Spezial -> Sachwissen & Wissenschaft
    (5, 10), -- National Geographic Spezial -> Natur & Umwelt
    (6, 2),  -- Kleine Geschichte der Philosophie -> Sachwissen & Wissenschaft
    (7, 3),  -- Momo -> Kinder & Jugend
    (8, 7);  -- Dune: Teil Eins -> Science-Fiction & Fantasy

INSERT INTO ausleihe (mitglied_id, medium_id, ausleihdatum, faellig_am, rueckgabedatum) VALUES
    (1, 1, '2026-10-01', '2026-10-29', '2026-10-24'),
    (2, 2, '2026-10-10', '2026-11-07', '2026-11-02'),
    (3, 4, '2026-10-15', '2026-11-12', NULL),         -- überfällig (Stand Dez. 2026)
    (4, 3, '2026-10-20', '2026-11-10', NULL),         -- überfällig
    (5, 7, '2026-11-15', '2026-12-06', NULL),         -- laufend
    (6, 8, '2026-11-18', '2026-12-16', NULL),         -- laufend
    (7, 5, '2026-11-01', '2026-11-22', '2026-11-19'),
    (9, 6, '2026-11-20', '2026-12-18', NULL),         -- laufend
    (10, 9, '2026-11-25', '2026-12-23', NULL);        -- laufend
