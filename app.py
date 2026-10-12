import subprocess
import streamlit as st
import pandas as pd

st.title("Slitherlink Visualizer")

# Initialize session state for the grid so it persists
if "grid" not in st.session_state:
    st.session_state["grid"] = None

if st.button("Generate New Grid"):
    result = subprocess.run(
        ["python3", "slitherlinkGeneration2.py"],
        capture_output=True,
        text=True
    )
    
    grid_lines = [
        line.strip().split() 
        for line in result.stdout.strip().splitlines() 
        if line.strip().split() and all(x in ["0", "1"] for x in line.strip().split())
    ]
    
    if grid_lines:
        st.session_state["grid"] = grid_lines[-10:]

# Display the grid if it exists
if st.session_state["grid"]:
    df = pd.DataFrame(st.session_state["grid"])
    
    # Color cells: '1' becomes blue, '0' becomes white
    def color_cells(val):
        color = 'dodgerblue' if val == '1' else 'white'
        return f'background-color: {color}; color: {color}'
    
    styled_df = df.style.map(color_cells)
    st.dataframe(styled_df, use_container_width=True)