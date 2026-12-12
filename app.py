import streamlit as st
import pandas as pd
from pathlib import Path
p=Path(__file__).parent/'data'
a=pd.read_csv(p/'annual.csv')
e=pd.read_csv(p/'event_results.csv')
st.set_page_config(page_title='Epic Giveaway Analytics',layout='wide')
st.title('Epic Games Store | Giveaway analytics')
st.caption('Public annual reports and selected Steam monthly activity; not causal estimates.')
y=st.slider('Annual period',2020,2025,(2020,2025))
b=a[a.year.between(*y)]
c=st.columns(3)
c[0].metric('Latest PC users (M)',b.iloc[-1].pc_users_m)
c[1].metric('Latest consumer spend ($M)',b.iloc[-1].spending_usd_m)
c[2].metric('Latest free offers',b.iloc[-1].free_games)
st.line_chart(b.set_index('year')[['spending_usd_m','third_party_usd_m']])
st.line_chart(b.set_index('year')[['pc_users_m','december_mau_m']])
st.subheader('Selected 2022 giveaways | Steam proxy')
selected=st.multiselect('Games',e.game.tolist(),default=e.game.tolist())
f=e[e.game.isin(selected)]
st.bar_chart(f.set_index('game')[['event_lift_pct','after_lift_pct']])
st.dataframe(f)
st.caption('Event month includes non-promotion days; no Epic transaction or retention data.')
