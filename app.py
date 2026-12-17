import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Perfume Ingredient Analyzer",
    page_icon="🌼"
)

lift = pd.read_csv(
    "lift_matrix.csv",
    index_col=0,
    keep_default_na=False
)

cooccurrence = pd.read_csv(
    "cooccurrence_matrix.csv",
    index_col=0,
    keep_default_na=False
)

# Make sure row and column labels are always plain strings
for df_ in (lift, cooccurrence):
    df_.index = df_.index.astype(str)
    df_.columns = df_.columns.astype(str)

support = pd.read_csv(
    "ingredient_support.csv",
    index_col=0
).iloc[:, 0]

st.title("🌼 The Perfect Perfume")

st.write("Analyze the association between two perfume ingredients.")

ingredients = lift.columns.tolist()

ingredient1 = st.selectbox("First Ingredient", ingredients)
ingredient2 = st.selectbox(
    "Second Ingredient",
    ingredients,
    index=1 if len(ingredients) > 1 else 0
)

if st.button("Analyze Ingredients"):

    if ingredient1 == ingredient2:
        st.warning("Choose two different ingredients.")

    elif (
        ingredient1 not in lift.index
        or ingredient2 not in lift.columns
        or ingredient1 not in cooccurrence.index
        or ingredient2 not in cooccurrence.columns
    ):
        st.error("One of these ingredients was not found in the data.")

    else:
        lift_value = lift.loc[ingredient1, ingredient2]
        count = cooccurrence.loc[ingredient1, ingredient2]

        st.metric("Lift Score", round(lift_value, 3))
        st.metric("Co-occurrence", int(count))

        if count == 0:
            st.info(
                "These two ingredients never appear together "
                "in any perfume in the dataset."
            )

        elif lift_value > 1:
            st.success("Positive Association")

        elif lift_value < 1:
            st.warning("Negative Association")

        else:
            st.info("No association beyond independence")

        st.caption(
            "Association does not necessarily mean actual perfume compatibility."
        )

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #F5EBDD;
    color: #3B2118;
}

/* Content width */
.block-container {
    max-width: 900px;
    padding-top: 3rem;
    padding-bottom: 3rem;
}

/* Titles */
h1, h2, h3 {
    color: #3B2118 !important;
    font-family: Georgia, serif !important;
}

/* Text */
p, label {
    color: #5B4032;
}

/* Select boxes */
div[data-baseweb="select"] > div {
    background-color: #FFFDF8;
    border: 1px solid #D9B894;
    border-radius: 12px;
}

/* Buttons */
.stButton > button {
    background-color: #70452F;
    color: #FFFDF8;
    border: 1px solid #70452F;
    border-radius: 12px;
    padding: 0.65rem 1.5rem;
    font-weight: 600;
    transition: 0.3s;
}

.stButton > button:hover {
    background-color: #3B2118;
    color: #9999 !important;
    border: 1px solid #3B2118;
}

/* Metric values */
[data-testid="stMetricValue"] {
    color: #70452F;
    font-family: Georgia, serif;
}

/* Metric cards */
[data-testid="stMetric"] {
    background-color: #FFFDF8;
    padding: 18px;
    border-radius: 15px;
    border: 1px solid #E5D2BC;
}

/* Dividers */
hr {
    border-color: #D9B894;
}

</style>"""
, unsafe_allow_html=True)
st.markdown("""
<h1 style="
    text-align:center;
    color:#3B2118;
    font-family:Georgia,serif;
    font-size:48px;
">
    🌼 The Perfect Perfume
</h1>

<p style="
    text-align:center;
    color:#8A6045;
    font-size:18px;
">
    Discover the perfect blend of fragrance ingredients
</p>
""", unsafe_allow_html=True)
