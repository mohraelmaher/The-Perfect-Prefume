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


BOX_STYLES = {
    "info":    ("#E8DCCB", "#CDB69A"),
    "success": ("#DDE8D2", "#A9C48F"),
    "warning": ("#F6E3BD", "#E0BE75"),
}

def box(text, kind="info"):
    bg, border = BOX_STYLES[kind]
    st.markdown(
        f"<div style='background:{bg};border:1px solid {border};"
        f"color:#3B2118;padding:14px 18px;border-radius:12px;"
        f"margin:10px 0;font-size:16px;'>{text}</div>",
        unsafe_allow_html=True,
    )

ingredients = lift.columns.tolist()

ingredient1 = st.selectbox("First Ingredient", ingredients)
ingredient2 = st.selectbox(
    "Second Ingredient",
    ingredients,
    index=1 if len(ingredients) > 1 else 0
)

if st.button("Analyze Ingredients"):

    if ingredient1 == ingredient2:
        box("Choose two different ingredients.", "warning")

    elif (
        ingredient1 not in lift.index
        or ingredient2 not in lift.columns
        or ingredient1 not in cooccurrence.index
        or ingredient2 not in cooccurrence.columns
    ):
        box("One of these ingredients was not found in the data.", "warning")

    else:
        lift_value = lift.loc[ingredient1, ingredient2]
        count = cooccurrence.loc[ingredient1, ingredient2]

        st.metric("Lift Score", round(lift_value, 3))
        st.metric("Co-occurrence", int(count))

        if count == 0:
            box("These two ingredients never appear together "
                "in any perfume in the dataset.", "info")

        elif lift_value > 1:
            box("Positive Association", "success")

        elif lift_value < 1:
            box("Negative Association", "warning")

        else:
            box("No association beyond independence", "info")

        if 0 < count < 10:
            box(
                f"Low confidence: these ingredients appear together in only "
                f"{int(count)} perfume(s), so this score may be due to chance.",
                "warning",
            )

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

/* Top header bar (Share, menu...) */
[data-testid="stHeader"] {
    background-color: #F5EBDD !important;
}
[data-testid="stHeader"] svg {
    fill: #70452F !important;
    color: #70452F !important;
}
[data-testid="stHeader"] * {
    color: #70452F !important;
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

/* Text and labels */
p, label, .stMarkdown {
    color: #5B4032;
}

/* Select boxes: light background, dark text */
div[data-baseweb="select"] > div {
    background-color: #FFFDF8 !important;
    border: 1px solid #D9B894 !important;
    border-radius: 12px;
}
div[data-baseweb="select"] * {
    color: #3B2118 !important;
}
div[data-baseweb="select"] svg {
    fill: #70452F !important;
}

/* Dropdown list */
div[data-baseweb="popover"] ul,
div[data-baseweb="popover"] li {
    background-color: #FFFDF8 !important;
    color: #3B2118 !important;
}
div[data-baseweb="popover"] li:hover {
    background-color: #F0DFC8 !important;
}

/* Buttons: light text on brown */
.stButton > button {
    background-color: #70452F;
    border: 1px solid #70452F;
    border-radius: 12px;
    padding: 0.65rem 1.5rem;
    font-weight: 600;
    transition: 0.3s;
}
.stButton > button,
.stButton > button p,
.stButton > button span {
    color: #FFFDF8 !important;
}
.stButton > button:hover {
    background-color: #3B2118;
    border: 1px solid #3B2118;
}
.stButton > button:hover,
.stButton > button:hover p,
.stButton > button:hover span {
    color: #F5D9A8 !important;
}

/* Metric labels and values */
[data-testid="stMetricLabel"] p {
    color: #8A6045 !important;
}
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

/* Result messages (info / success / warning / error) */
[data-testid="stAlert"] {
    border-radius: 12px;
    border: 1px solid transparent;
}
[data-testid="stAlert"] p,
[data-testid="stAlert"] div {
    color: #3B2118 !important;
}
div[data-testid="stAlert"]:has([data-testid="stAlertContentInfo"]) {
    background-color: #E8DCCB;
    border-color: #CDB69A;
}
div[data-testid="stAlert"]:has([data-testid="stAlertContentSuccess"]) {
    background-color: #DDE8D2;
    border-color: #A9C48F;
}
div[data-testid="stAlert"]:has([data-testid="stAlertContentWarning"]) {
    background-color: #F6E3BD;
    border-color: #E0BE75;
}
div[data-testid="stAlert"]:has([data-testid="stAlertContentError"]) {
    background-color: #F3D5CC;
    border-color: #D9988A;
}

/* Caption */
[data-testid="stCaptionContainer"] {
    color: #8A6045;
}

/* Dividers */
hr {
    border-color: #D9B894;
}

</style>""", unsafe_allow_html=True)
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
