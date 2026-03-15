import streamlit as st
import pandas as pd

from module import query_engine, sql_utils, download_utils

st.set_page_config(page_title="Agentic SQL Assistant", page_icon="", layout="centered")
st.title(" Enterprise SQL Agent")
st.markdown("Ask questions in plain English, and I will securely query the database.")

# 2. State Management (The Agent's Memory)
# Streamlit reruns the whole script on every interaction. 
# We use session_state to prevent the chat history from wiping out.
if "messages" not in st.session_state:
    st.session_state.messages = []

# 3. Render the Sidebar (Download Tool)
download_utils.download_button(st.session_state.messages)

# 4. Render the Chat History
for role, content in st.session_state.messages:
    if role == "user":
        with st.chat_message("user"):
            st.markdown(content)
    elif role == "assistant":
        with st.chat_message("assistant"):
            st.code(content, language="sql")
    elif role == "error":
        with st.chat_message("assistant"):
            st.error(content)
    elif role == "result":
        with st.chat_message("assistant"):
            result, columns = content
            if not result:
                st.info("Query executed successfully, but returned no data.")
            else:
                df = pd.DataFrame(result, columns=columns)
                st.dataframe(df, use_container_width=True)

# 5. The Main Event Loop (Orchestration)
if prompt := st.chat_input("Ask a question about your data..."):
    
    # A. Save and display user prompt
    st.session_state.messages.append(("user", prompt))
    with st.chat_message("user"):
        st.markdown(prompt)

    # B. The Agentic Pipeline
    with st.chat_message("assistant"):
        
        # Step 1: Think (Generate SQL)
        with st.spinner("Analyzing schema and generating query..."):
            schema = sql_utils.get_current_schema()
            sql_query = query_engine.get_sql_query(prompt, schema)
            
            st.code(sql_query, language="sql")
            st.session_state.messages.append(("assistant", sql_query))
            
        # Step 2: Act (Execute SQL)
        with st.spinner("Executing query securely..."):
            result, columns = sql_utils.execute_sql_query(sql_query)
            
            # Step 3: Observe & Report
            if isinstance(result, str) and result.startswith("Database Error"):
                # Handle our custom Layer 1 security errors or syntax failures
                st.error(result)
                st.session_state.messages.append(("error", result))
            else:
                if result:
                    df = pd.DataFrame(result, columns=columns)
                    st.dataframe(df, use_container_width=True)
                else:
                    st.info("No data found for this query.")
                
                st.session_state.messages.append(("result", (result, columns)))