import streamlit as st
import google.generativeai as genai
import mysql.connector

genai.configure(api_key="Your api key")
model=genai.GenerativeModel("gemini-2.5-flash")

def get_gemini_response(question,prompt):
    response=model.generate_content([prompt,question])
    return response.text

def read_sql_query(sql):

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="password",
        database="student"
    )

    cur = conn.cursor()

    cur.execute(sql)

    rows = cur.fetchall()

    conn.commit()
    conn.close()

    return rows




prompts= """
     You are an expert in converting English questions to SQL query!

The SQL database has the table STUDENT1 and has the following columns:
NAME, AGE, ROLLID, MARKS

Example 1:
How many entries of records are present?
SQL:
SELECT COUNT(*) FROM STUDENT1;

Example 2:
Tell me all the students having age > 18?
SQL:
SELECT * FROM STUDENT1 WHERE AGE > 18;

The SQL query should not contain ``` or the word sql.
"""





st.set_page_config("Text to SQL quries")
st.header("SQL Query gemini generator")

text=st.text_input("Enter a question",key="text")
submit=st.button("Submit")
db="student.db"


if submit:

    with st.spinner("Processing..."):

        # Generate SQL query
        sql_query = get_gemini_response(text, prompts)

        st.subheader("Generated SQL Query:")
        st.code(sql_query)

        # Execute SQL query
        data = read_sql_query(sql_query)

        st.subheader("Query Result:")

        for row in data:
            st.write(row)