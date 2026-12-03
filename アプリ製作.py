import streamlit as st
import pandas as pd
import sqlite3
import json
from datetime import date, timedelta
from openai import OpenAI
import plotly.express as px
st.title("食べたもの記録")
st.write("これから作品を作っていきます。")
