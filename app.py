from dotenv import load_dotenv
load_dotenv(override=True)

import streamlit as st
# ... le reste de tes importsimport streamlit as st
import rag

st.set_page_config(page_title="Telecom AI Advisor", page_icon="📡", layout="wide")
st.title("📡 Telecom AI Advisor")

@st.cache_resource(show_spinner="Indexation des catalogues…")
def get_db():
    return rag.base()

with st.sidebar:
    ops = st.multiselect("Opérateurs", list(rag.FILES), default=list(rag.FILES))
    budget = st.slider("Budget mensuel max (DH)", 40, 1500, 1500, 10)
    cible = st.radio("Profil", ["tous", "particulier", "entreprise"])
    besoin = st.text_area("Critères (optionnel)", placeholder="ex. 20 Go, sans engagement")

chat, comparer = st.tabs(["Assistant", "Comparer les offres"])

with comparer:
    df = rag.filtrer(ops, budget, cible)
    types = st.multiselect("Type de service", sorted(df.type.unique()))
    if types:
        df = df[df.type.isin(types)]
    st.dataframe(df.sort_values("prix_dh"), hide_index=True, use_container_width=True)
    for col, op in zip(st.columns(max(len(ops), 1)), ops):
        d = df[df.operateur == op]
        col.metric(op, f"dès {d.prix_dh.min()} DH" if len(d) else "aucune offre", f"{len(d)} offres", delta_color="off")

with chat:
    exemples = [
        "Quelles sont les offres mobiles proposées par les trois opérateurs ?",
        "Quelles sont les offres data pour entreprises proposées par les trois opérateurs ?",
        "Quelle offre recommandez-vous pour une entreprise ayant besoin d'une connexion Internet professionnelle ?",
    ]
    choix = st.selectbox("Scénarios de test", [""] + exemples)
    saisie = st.chat_input("Décrivez votre besoin")
    lancer = st.button("Lancer le scénario", disabled=not choix)
    question = saisie or (choix if lancer else None)
    st.session_state.setdefault("historique", [])
    if question and ops:
        complet = f"{question}\nCritères : {besoin}" if besoin else question
        try:
            with st.spinner("Recherche dans les catalogues…"):
                reponse, sources = rag.repondre(get_db(), complet, ops, budget, cible)
            st.session_state.historique.append((question, reponse, sources))
        except Exception as e:
            st.error(f"Erreur : {e}")
    for q, r, sources in st.session_state.historique:
        st.chat_message("user").write(q)
        with st.chat_message("assistant"):
            st.markdown(r)
            with st.expander("Sources consultées"):
                for d in sources:
                    m = d.metadata
                    st.caption(f"{m['operateur']} · {m['type']} · {m['source']} p. {m['page']}")
                    st.text(d.page_content[:300])
