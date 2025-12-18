# -*- coding: utf-8 -*-
"""
Created on Thu Dec 18 16:27:20 2025
[Description of the module or script]

@author: Mahdi Saadat
"""

# app.py
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.title("Plot y = x^n")

# --- User input ---
n = st.selectbox("Choose n:", [1, 2, 3])

# --- Prepare data ---
x = np.linspace(0, 10, 100)
y = x ** n

# --- Plot ---
fig, ax = plt.subplots()
ax.plot(x, y, marker='o', linestyle='-', color='blue')
ax.set_xlabel("x")
ax.set_ylabel(f"y = x^{n}")
ax.grid(True)
st.pyplot(fig)
