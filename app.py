import streamlit as st
from src.llm_chain import SQLQueryChain
from src.db_manager import DatabaseManager

st.set_page_config(
    page_title="SQL Query Genie 🧞",
    page_icon="🧞",
    layout="wide"
)

st.title("🧞 SQL Query Genie")
st.markdown("Write a question in natural language and get the corresponding SQL query.")

# Available models per provider
MODELOS = {
    "anthropic": [
        "claude-haiku-4-5",
        "claude-3-5-haiku-20241022",
        "claude-sonnet-4-5",
        "claude-3-7-sonnet-20250219",
    ],
    "gemini": [
        "gemini-2.5-flash",
        "gemini-2.0-flash",
        "gemini-2.0-flash-lite",
        "gemini-2.5-pro",
    ],
    "openai": [
        "gpt-4o-mini",
        "gpt-4o",
        "gpt-4-turbo",
        "o4-mini",
    ],
}

# Model selector in the sidebar
with st.sidebar:
    st.subheader("⚙️ Model Configuration")
    provider = st.radio(
        "AI Provider:",
        options=["anthropic", "gemini", "openai"],
        format_func=lambda x: {"anthropic": "🤖 Claude (Anthropic)", "gemini": "✨ Gemini (Google)", "openai": "🟢 GPT (OpenAI)"}[x],
        index=0,
    )
    model = st.selectbox(
        "Model:",
        options=MODELOS[provider],
        format_func=lambda x: f"{x}  ✅ free tier" if x == "gemini-2.5-flash" else x,
    )
    if provider == "gemini" and model != "gemini-2.5-flash":
        st.warning("⚠️ This model may exhaust free-tier quota. **gemini-2.5-flash** is recommended.")
    elif provider == "gemini":
        st.success("✅ gemini-2.5-flash has free-tier quota available.")
    st.caption("Switch the model and the app reconfigures automatically.")

# Initialize components
@st.cache_resource
def cargar_chain(provider_name: str, model_name: str):
    return SQLQueryChain(provider=provider_name, model=model_name)

chain = cargar_chain(provider, model)
db = DatabaseManager()

st.subheader("🗂 Data Model")
st.caption("Use this diagram to understand available entities, fields, and relationships.")

st.graphviz_chart(
    """
digraph ER {
    graph [rankdir=TB, splines=true, nodesep=0.6, ranksep=0.8, fontname="Helvetica"];
    node [shape=record, style="rounded", fontname="Helvetica", fontsize=10];
    edge [fontname="Helvetica", fontsize=9];

    customers [label="{customers|id (PK)\\lname\\lemail\\lcountry\\lage\\lcreated_at\\l}"];
    orders [label="{orders|id (PK)\\lcustomer_id (FK)\\lstatus\\ltotal_amount\\lorder_date\\l}"];
    products [label="{products|id (PK)\\lname\\lcategory\\lprice\\lstock\\l}"];
    order_items [label="{order_items|id (PK)\\lorder_id (FK)\\lproduct_id (FK)\\lquantity\\lunit_price\\l}"];

    customers -> orders [label="1:N"];
    orders -> order_items [label="1:N"];
    products -> order_items [label="1:N"];
}
    """
)

# User input
pregunta = st.text_input(
    "💬 Your question:",
    placeholder="Example: Show the 5 customers who spent the most last month"
)

if st.button("🔍 Generate Query", type="primary") and pregunta:
    with st.spinner("Generating SQL..."):
        resultado = chain.ejecutar(pregunta)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📝 Generated SQL")
        st.code(resultado["sql"], language="sql")
        
        st.subheader("💡 Technical Explanation")
        st.info(resultado["explicacion"])
    
    with col2:
        st.subheader("📊 Results")
        if resultado["datos"] is not None:
            st.dataframe(resultado["datos"], use_container_width=True)
            st.caption(f"✅ {len(resultado['datos'])} rows returned")
        else:
            st.error(f"❌ Error: {resultado['error']}")