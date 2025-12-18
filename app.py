# -*- coding: utf-8 -*-
"""
Created on Thu Dec 18 16:27:20 2025
[Description of the module or script]

@author: Mahdi Saadat
"""

import streamlit as st

# Simple password protection
PASSWORD = "mysecret123"  # change this to whatever you want

# Ask user for password
user_input = st.text_input("Enter the password to access this app:", type="password")

if user_input != PASSWORD:
    st.warning("❌ Incorrect password. You cannot access this app.")
    st.stop()  # Stop execution if password is wrong

# --- Your app code below ---
st.title("Welcome to y = x^n App")

import numpy as np
import matplotlib.pyplot as plt

n = st.selectbox("Select n:", [1, 2, 3])
x = np.linspace(0, 10, 100)
y = x**n

fig, ax = plt.subplots()
ax.plot(x, y)
st.pyplot(fig)
