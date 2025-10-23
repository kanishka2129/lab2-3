# This creates the page for displaying data visualizations.
# It should read data from both 'data.csv' and 'data.json' to create graphs.

import streamlit as st
import pandas as pd
import json # The 'json' module is needed to work with JSON files.
import os   # The 'os' module helps with file system operations.

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Visualizations",
    page_icon="📈",
)

# PAGE TITLE AND INFORMATION
st.title("Data Visualizations 📈")
st.write("This page displays graphs based on the collected data.")


# DATA LOADING
# A crucial step is to load the data from the files.
# It's important to add error handling to prevent the app from crashing if a file is empty or missing.


# TO DO:
# 1. Load the data from 'data.csv' into a pandas DataFrame.
#    - Use a 'try-except' block or 'os.path.exists' to handle cases where the file doesn't exist.
# 2. Load the data from 'data.json' into a Python dictionary.
#    - Use a 'try-except' block here as well.



if os.path.exists("data.csv"):
    df = pd.read_csv("data.csv")
    st.success(" CSV file loaded has successfully!")
    st.dataframe(df)  
else:
    st.error("CSV file not found!")
st.divider()
st.header("Load Data")

try:
    json_path = os.path.join(os.path.dirname(__file__), "data.json")
    with open(json_path, "r") as f:
        json_data = json.load(f)
    st.success(" JSON file has loaded successfully!")
    st.json(json_data)  
except FileNotFoundError:
    st.error("JSON file not found!")

# GRAPH CREATION
# The lab requires you to create 3 graphs: one static and two dynamic.
# You must use both the CSV and JSON data sources at least once.

st.divider()
st.header("Graphs")

# GRAPH 1: STATIC GRAPH
# TO DO:
# - Create a static graph (e.g., bar chart, line chart) using st.bar_chart() or st.line_chart().
# - Use data from either the CSV or JSON file.
# - Write a description explaining what the graph shows.
st.subheader("Time Spent")
st.write("This is a static bar chart showing time you spent coding each day of the week.")

if 'df' in locals():  
    st.bar_chart(df.set_index(df.columns[0]))  
else:
    st.warning("Upload CSV data to see this graph.")




# GRAPH 2: DYNAMIC GRAPH
 # CHANGE THIS TO THE TITLE OF YOUR GRAPH
# TODO:
# - Create a dynamic graph that changes based on user input.
# - Use at least one interactive widget (e.g., st.slider, st.selectbox, st.multiselect).
# - Use Streamlit's Session State (st.session_state) to manage the interaction.
# - Add a '#NEW' comment next to at least 3 new Streamlit functions you use in this lab.
# - Write a description explaining the graph and how to interact with it.)

st.divider()
st.subheader("")
st.subheader("Index vs value")
st.write("Shows index vs value graph for the csv file it's not that usefull but it looks cool!")

if 'df' in locals() and not df.empty:
     #NEW: Slider 
    colIndex = st.slider(
        "Choose a column number to view:", 
        min_value=0, 
        max_value=len(df.columns) - 1, 
        value=0
    )    
    selected_col = df.columns[colIndex]
    st.session_state["selected_col"] = selected_col
    st.write(f"Showing data for: **{selected_col}**")
    st.line_chart(df[selected_col])
else:
    st.warning("No CSV data found. Please upload or check your file.")



# GRAPH 3: DYNAMIC GRAPH
st.subheader("Time spent specific subject")
st.write("This graph displays data from the JSON file showing time spent on a specific subject interactively between a var graph and scatter plot!")

if "data_points" in json_data:
    json_df = pd.DataFrame(json_data["data_points"])

    #NEW Let user pick which chart type to view
    chart_type = st.selectbox("Choose a chart type:", ["Bar Chart", "Scatter Plot"])

    #NEW Let user pick which column for the x-axis
    xCol = st.selectbox("Select X-axis:", json_df.columns)

    #NEW Let user pick which column for the y-axis
    yCol = st.selectbox("Select Y-axis:", json_df.columns)

    st.write(f"Showing a **{chart_type}** of `{yCol}` vs `{xCol}`")

    if chart_type == "Bar Chart":
        st.bar_chart(data=json_df, x=xCol, y=yCol)
    else:
        st.scatter_chart(data=json_df, x=xCol, y=yCol)

    #NEW Explanation of what the graph shows
    st.info(
        "Use the dropdowns to change which columns are compared and switch between bar and scatter plots, and also what you want for your X and Y axis"
    )
else:
    st.error("No 'data_points' found in the JSON file.")
