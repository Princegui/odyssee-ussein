import streamlit as st
import pandas as pd
import altair as alt

# Données
data = {
    "Year": [1961, 1962, 1963, 1964, 1965, 1966],
    "China": [58.3407, 60.6909, 63.9427, 68.4626, 74.7479, 80.4459],
    "United States of America": [89.8166, 90.2750, 93.7004, 94.3237, 97.7041, 97.2772]
}

df = pd.DataFrame(data)
# Titre
st.title("Gross Agricultural Production ")
# Sélection des pays
countries = st.multiselect(
    "Choose countries",
    ["China", "United States of America"]
)
# Affichage du tableau
st.write("### Data Table")
st.dataframe(df[["Year"] + countries], use_container_width=True)

# Graphique avec remplissage transparent
# Préparer les données
chart_data = df.melt(
    id_vars="Year",
    value_vars=countries,
    var_name="Country",
    value_name="Production"
)

chart = (
    alt.Chart(chart_data)
    .mark_area(opacity=0.35)
    .encode(
        x="Year:O",
        y="Production:Q",
        color="Country:N"
    )
    .properties(height=400)
)

st.altair_chart(chart, use_container_width=True)