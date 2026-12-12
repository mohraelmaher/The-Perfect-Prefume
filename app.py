import numpy as np
import streamlit as st

st.set_page_config(page_title="The Perfect Perfume", page_icon="🌼")

st.markdown(
    """
<style>
.stApp { background-color: #F5EBDD; color: #3B2118; }
.block-container { max-width: 900px; padding-top: 3rem; padding-bottom: 3rem; }
h1, h2, h3 { color: #3B2118 !important; font-family: Georgia, serif !important; }
p, label { color: #5B4032; }
div[data-baseweb="select"] > div {
    background-color: #FFFDF8; border: 1px solid #D9B894; border-radius: 12px;
}
.stButton > button {
    background-color: #70452F; color: #FFFDF8; border: 1px solid #70452F;
    border-radius: 12px; padding: 0.65rem 1.5rem; font-weight: 600; transition: 0.3s;
}
.stButton > button:hover {
    background-color: #3B2118; color: #FFFDF8 !important; border: 1px solid #3B2118;
}
[data-testid="stMetricValue"] { color: #70452F; font-family: Georgia, serif; }
[data-testid="stMetric"] {
    background-color: #FFFDF8; padding: 18px; border-radius: 15px; border: 1px solid #E5D2BC;
}
hr { border-color: #D9B894; }
</style>

<h1 style="text-align:center; font-size:48px;">🌼 The Perfect Perfume</h1>
<p style="text-align:center; color:#8A6045; font-size:18px;">
    Discover the perfect blend of fragrance ingredients
</p>
""",
    unsafe_allow_html=True,
)


@st.cache_data
def load_data():
    d = np.load("perfume_data.npz", allow_pickle=False)
    return d["notes"].astype(str), d["lift"], d["cooc"], d["support"]


notes, lift, cooc, support = load_data()
idx = {n: i for i, n in enumerate(notes)}

st.write("Analyze the association between two perfume ingredients.")

ingredient1 = st.selectbox("First Ingredient", notes)
ingredient2 = st.selectbox("Second Ingredient", notes, index=1 if len(notes) > 1 else 0)

if st.button("Analyze Ingredients"):
    if ingredient1 == ingredient2:
        st.warning("Choose two different ingredients.")
    else:
        i, j = idx[ingredient1], idx[ingredient2]
        lift_value = float(lift[i, j])
        count = int(cooc[i, j])

        c1, c2 = st.columns(2)
        c1.metric("Lift Score", round(lift_value, 3))
        c2.metric("Co-occurrence", count)

        if lift_value > 1:
            st.success("Positive Association")
        elif lift_value < 1:
            st.warning("Negative Association")
        else:
            st.info("No association beyond independence")

        if count < 5:
            st.caption(
                f"⚠️ These two appear together in only {count} perfume(s), "
                "so the lift score may be unreliable."
            )
        st.caption("Association does not necessarily mean actual perfume compatibility.")
