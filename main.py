import streamlit as st
import os
from sqlalchemy import text

st.set_page_config(page_title="DS Database", page_icon="🗄️", layout="wide")

# --- DB-Verbindung ---------------------------------------------------------
# DATABASE_URL kommt aus devcontainer.json; für SQLAlchemy den psycopg-Treiber setzen
DB_URL = os.environ.get(
    "DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/app"
).replace("postgresql://", "postgresql+psycopg://", 1)

conn = st.connection("postgres", type="sql", url=DB_URL)


def init_db() -> None:
    with conn.session as s:
        s.execute(text("""
            CREATE TABLE IF NOT EXISTS items (
                id         SERIAL PRIMARY KEY,
                name       TEXT NOT NULL,
                value      NUMERIC,
                created_at TIMESTAMPTZ DEFAULT now()
            )
        """))
        s.commit()


init_db()

st.title("🗄️ DS Database")

with st.sidebar:
    st.header("Neuer Eintrag")
    with st.form("add_item", clear_on_submit=True):
        name = st.text_input("Name")
        value = st.number_input("Wert", step=1.0)
        submitted = st.form_submit_button("Speichern")

    if submitted:
        if not name.strip():
            st.error("Name darf nicht leer sein.")
        else:
            with conn.session as s:
                s.execute(
                    text("INSERT INTO items (name, value) VALUES (:name, :value)"),
                    {"name": name.strip(), "value": value},
                )
                s.commit()
            st.success(f"'{name}' gespeichert.")

st.subheader("Einträge")
df = conn.query("SELECT * FROM items ORDER BY created_at DESC", ttl=0)

col1, col2 = st.columns(2)
col1.metric("Anzahl", len(df))
col2.metric("Summe", f"{df['value'].sum():,.2f}" if not df.empty else "–")

st.dataframe(df, use_container_width=True, hide_index=True)