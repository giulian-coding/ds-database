import datetime

import streamlit as st
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError

OFFENE_AUSLEIHEN = """
    SELECT a.ausleihe_id                      AS "Nr.",
           m.vorname || ' ' || m.nachname     AS "Mitglied",
           me.titel                           AS "Medium",
           me.medienart                       AS "Art",
           a.ausleihdatum                     AS "Ausgeliehen am",
           a.faellig_am                       AS "Fällig am",
           a.faellig_am < CURRENT_DATE        AS "Überfällig"
    FROM ausleihe a
    JOIN mitglied m ON a.mitglied_id = m.mitglied_id
    JOIN medium me  ON a.medium_id   = me.medium_id
    WHERE a.rueckgabedatum IS NULL
    ORDER BY a.faellig_am;
"""


def main():
    st.title('Mediathek – Ausleihverwaltung')

    conn = st.connection("postgresql", type="sql")

    if "success_message" in st.session_state:
        st.success(st.session_state.pop("success_message"))

    st.header('Offene Ausleihen')
    df = conn.query(OFFENE_AUSLEIHEN, ttl=0)
    st.dataframe(df, hide_index=True)

    st.header('Neue Ausleihe erfassen')

    mitglieder = conn.query(
        "SELECT mitglied_id, vorname, nachname FROM mitglied WHERE aktiv ORDER BY nachname, vorname;",
        ttl=0,
    )
    medien = conn.query(
        "SELECT medium_id, titel, medienart FROM medium ORDER BY titel;",
        ttl=0,
    )

    mitglied_labels = {r.mitglied_id: f"{r.vorname} {r.nachname}" for r in mitglieder.itertuples()}
    medium_labels = {r.medium_id: f"{r.titel} ({r.medienart})" for r in medien.itertuples()}

    with st.form("add_ausleihe_form"):
        mitglied_id = st.selectbox("Mitglied", list(mitglied_labels), format_func=mitglied_labels.get)
        medium_id = st.selectbox("Medium", list(medium_labels), format_func=medium_labels.get)
        ausleihdatum = st.date_input("Ausleihdatum", value=datetime.date.today())
        faellig_am = st.date_input("Fällig am", value=datetime.date.today() + datetime.timedelta(days=28))

        submitted = st.form_submit_button("Ausleihe speichern")

        if submitted:
            if mitglied_id is not None and medium_id is not None:
                try:
                    with conn.session as s:
                        s.execute(
                            text("""
                                INSERT INTO ausleihe (mitglied_id, medium_id, ausleihdatum, faellig_am)
                                VALUES (:p1, :p2, :p3, :p4)
                            """),
                            {"p1": int(mitglied_id), "p2": int(medium_id),
                             "p3": ausleihdatum, "p4": faellig_am}
                        )
                        s.commit()
                except IntegrityError:
                    st.error("Das Fälligkeitsdatum darf nicht vor dem Ausleihdatum liegen.")
                except Exception as e:
                    st.error(f"Fehler beim Speichern: {e}")
                else:
                    st.session_state["success_message"] = (
                        f"Ausleihe gespeichert: {medium_labels[medium_id]} an {mitglied_labels[mitglied_id]}"
                    )
                    st.rerun()
            else:
                st.error("Bitte Mitglied und Medium auswählen")


if __name__ == "__main__":
    main()