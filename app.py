import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Data Management App",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Data Management Application")
st.write("A simple Streamlit app with SQLite database")

# Initialize SQLite database
def init_db():
    conn = sqlite3.connect('data.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS entries
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  name TEXT NOT NULL,
                  email TEXT NOT NULL,
                  category TEXT NOT NULL,
                  timestamp DATETIME DEFAULT CURRENT_TIMESTAMP)''')
    conn.commit()
    return conn

# Add new entry
def add_entry(name, email, category):
    conn = init_db()
    c = conn.cursor()
    c.execute("INSERT INTO entries (name, email, category) VALUES (?, ?, ?)",
              (name, email, category))
    conn.commit()
    conn.close()
    st.success("✅ Entry added successfully!")

# Get all entries
def get_entries():
    conn = sqlite3.connect('data.db')
    df = pd.read_sql_query("SELECT * FROM entries", conn)
    conn.close()
    return df

# Delete entry
def delete_entry(entry_id):
    conn = sqlite3.connect('data.db')
    c = conn.cursor()
    c.execute("DELETE FROM entries WHERE id = ?", (entry_id,))
    conn.commit()
    conn.close()

# Tabs for different sections
tab1, tab2, tab3 = st.tabs(["➕ Add Entry", "📋 View Data", "🗑️ Manage Data"])

with tab1:
    st.subheader("Add New Entry")
    col1, col2 = st.columns(2)
    
    with col1:
        name = st.text_input("Name")
    with col2:
        email = st.text_input("Email")
    
    category = st.selectbox("Category", ["Work", "Personal", "Other"])
    
    if st.button("➕ Add Entry", key="add_btn"):
        if name and email:
            add_entry(name, email, category)
        else:
            st.error("❌ Please fill in all fields!")

with tab2:
    st.subheader("All Entries")
    df = get_entries()
    
    if not df.empty:
        st.dataframe(df, use_container_width=True)
        
        # Statistics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Entries", len(df))
        with col2:
            st.metric("Work Entries", len(df[df['category'] == 'Work']))
        with col3:
            st.metric("Personal Entries", len(df[df['category'] == 'Personal']))
    else:
        st.info("📭 No entries yet. Add one to get started!")

with tab3:
    st.subheader("Manage Entries")
    df = get_entries()
    
    if not df.empty:
        entry_id = st.selectbox("Select entry to delete", df['id'])
        if st.button("🗑️ Delete Entry"):
            delete_entry(entry_id)
            st.success("✅ Entry deleted!")
            st.rerun()
    else:
        st.info("📭 No entries to manage.")

# Footer
st.markdown("---")
st.markdown("Built with ❤️ using Streamlit & SQLite")
