
import streamlit as st
import matplotlib.pyplot as plt

def display_chart(fig):
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)
