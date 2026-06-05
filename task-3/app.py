import streamlit as st
import sqlite3

# -----------------------
# DATABASE CONNECTION
# -----------------------
conn = sqlite3.connect("coffee.db", check_same_thread=False)
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS coffees(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE,
    votes INTEGER DEFAULT 0
)
""")

conn.commit()

# -----------------------
# INITIAL DATA
# -----------------------
coffee_list = [
    "Ethiopian Yirgacheffe",
    "Sumatra Mandheling",
    "Cold Brew Nitro",
    "Vanilla Latte",
    "Mexican Chiapas"
]

for coffee in coffee_list:
    cursor.execute(
        "INSERT OR IGNORE INTO coffees(name,votes) VALUES(?,0)",
        (coffee,)
    )

conn.commit()

# -----------------------
# PAGE CONFIG
# -----------------------
st.set_page_config(
    page_title="Coffee Rating App",
    page_icon="☕",
    layout="centered"
)

st.title("☕ Coffee Rating Application")

st.write("Vote for your favorite coffee!")

# -----------------------
# DISPLAY COFFEES
# -----------------------
cursor.execute(
    "SELECT id,name,votes FROM coffees ORDER BY votes DESC"
)

coffees = cursor.fetchall()

for coffee in coffees:

    coffee_id = coffee[0]
    coffee_name = coffee[1]
    votes = coffee[2]

    col1, col2 = st.columns([4,1])

    with col1:
        st.subheader(coffee_name)
        st.write(f"Votes: {votes}")

    with col2:
        if st.button("👍 Vote", key=coffee_id):

            cursor.execute(
                """
                UPDATE coffees
                SET votes = votes + 1
                WHERE id = ?
                """,
                (coffee_id,)
            )

            conn.commit()

            st.rerun()