# =========================================
# IMPORTATION DES BIBLIOTHEQUES
# =========================================

import os
os.environ["OMP_NUM_THREADS"] = "1"

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans

# =========================================
# CONFIGURATION PAGE
# =========================================

st.set_page_config(
    page_title="Système Intelligent",
    page_icon="🎓",
    layout="wide"
)

# =========================================
# STYLE CSS
# =========================================

st.markdown("""
<style>

body {
    background-color: #f5f7fa;
}

.main-title {
    text-align: center;
    font-size: 50px;
    color: #1E3A8A;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    font-size: 20px;
    color: gray;
}

.card {
    background-color: white;
    padding: 25px;
    border-radius: 15px;
    box-shadow: 2px 2px 15px rgba(0,0,0,0.1);
    margin-bottom: 20px;
}

.stButton>button {
    background-color: #2563EB;
    color: white;
    border-radius: 10px;
    height: 3em;
    width: 100%;
    font-size: 18px;
}

</style>
""", unsafe_allow_html=True)

# =========================================
# TITRE
# =========================================

st.markdown(
    '<p class="main-title">🎓 Système Intelligent de Recommandation</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Recommandation personnalisée des ressources pédagogiques</p>',
    unsafe_allow_html=True
)

# =========================================
# DATASET
# =========================================

data = pd.DataFrame({

    "visuel": [8, 2, 7, 1, 6, 9, 3, 5],

    "auditif": [2, 9, 3, 8, 4, 1, 7, 6],

    "lecture": [3, 7, 4, 6, 5, 2, 8, 4],

    "pratique": [7, 3, 6, 2, 8, 9, 4, 5]
})

# =========================================
# MACHINE LEARNING
# =========================================

kmeans = KMeans(
    n_clusters=3,
    random_state=0
)

data["cluster"] = kmeans.fit_predict(data)

# =========================================
# FONCTION STYLE
# =========================================

def get_style(row):

    styles = {

        "Visuel": row["visuel"],

        "Auditif": row["auditif"],

        "Lecture": row["lecture"],

        "Pratique": row["pratique"]
    }

    return max(styles, key=styles.get)

# =========================================
# RECOMMANDATION
# =========================================

def recommander(style, cluster):

    contenu = {

        "Visuel": [
            "🎥 Vidéos explicatives",
            "📊 Schémas IA",
            "🖼 Infographies"
        ],

        "Auditif": [
            "🎧 Podcasts",
            "🔊 Explications audio",
            "🎤 Conférences"
        ],

        "Lecture": [
            "📘 PDF Python",
            "📄 Articles scientifiques",
            "📚 Documentation"
        ],

        "Pratique": [
            "💻 Exercices",
            "🧪 TP Machine Learning",
            "⚙️ Mini projets"
        ]
    }

    collaboratif = {

        0: [
            "🔥 Cours Python populaire",
            "📘 Algorithmes avancés"
        ],

        1: [
            "🎧 Podcast Data Science",
            "🧪 Projet IA"
        ],

        2: [
            "📊 Deep Learning",
            "💻 Exercices avancés"
        ]
    }

    return contenu[style] + collaboratif[cluster]

# =========================================
# SIDEBAR
# =========================================

st.sidebar.header("📊 Questionnaire VARK")

visuel = st.sidebar.slider("👁 Visuel", 0, 10, 5)

auditif = st.sidebar.slider("🎧 Auditif", 0, 10, 5)

lecture = st.sidebar.slider("📘 Lecture", 0, 10, 5)

pratique = st.sidebar.slider("💻 Pratique", 0, 10, 5)

# =========================================
# BOUTON
# =========================================

if st.sidebar.button("🚀 Générer recommandations"):

    user = pd.DataFrame({

        "visuel": [visuel],

        "auditif": [auditif],

        "lecture": [lecture],

        "pratique": [pratique]
    })

    # style dominant
    style = get_style(user.iloc[0])

    # cluster
    cluster = kmeans.predict(user)[0]

    # recommandations
    recommandations = recommander(style, cluster)

    # =====================================
    # RESULTATS
    # =====================================

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("🎨 Style dominant", style)

    with col2:
        st.metric("👥 Cluster", cluster)

    with col3:
        moyenne = (visuel + auditif + lecture + pratique) / 4
        st.metric("📈 Score moyen", round(moyenne, 2))

    # =====================================
    # RECOMMANDATIONS
    # =====================================

    st.subheader("📚 Ressources recommandées")

    for r in recommandations:
        st.success(r)

    # =====================================
    # FEEDBACK
    # =====================================

    st.subheader("⭐ Évaluation")

    note = st.slider("Donnez une note au système", 1, 5)

    if st.button("Envoyer feedback"):

        feedback = pd.DataFrame({

            "visuel": [visuel],

            "auditif": [auditif],

            "lecture": [lecture],

            "pratique": [pratique],

            "style": [style],

            "cluster": [cluster],

            "note": [note]
        })

        feedback.to_csv(
            "feedback.csv",
            mode="a",
            header=False,
            index=False
        )

        st.success("✅ Feedback enregistré avec succès")

# =========================================
# VISUALISATION
# =========================================

st.subheader("📊 Visualisation des clusters")

fig, ax = plt.subplots(figsize=(8,5))

scatter = ax.scatter(

    data["visuel"],

    data["auditif"],

    c=data["cluster"],

    s=250
)

ax.set_xlabel("Visuel")

ax.set_ylabel("Auditif")

ax.set_title("Répartition des étudiants")

st.pyplot(fig)

# =========================================
# STATISTIQUES
# =========================================

st.subheader("📈 Statistiques du dataset")

st.dataframe(data)

st.bar_chart(data[["visuel", "auditif", "lecture", "pratique"]])