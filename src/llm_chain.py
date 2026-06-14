import os
from dotenv import load_dotenv
from langchain_community.utilities import SQLDatabase
from langchain.chains import create_sql_query_chain
from src.self_healer import SelfHealer
from src.db_manager import DatabaseManager

load_dotenv()

class SQLQueryChain:
    def __init__(self, provider: str = "anthropic", model: str | None = None):
        if provider == "anthropic":
            from langchain_anthropic import ChatAnthropic
            self.llm = ChatAnthropic(
                model=model or "claude-haiku-4-5",
                temperature=0,
                api_key=os.getenv("ANTHROPIC_API_KEY")
            )
        elif provider == "gemini":
            from langchain_google_genai import ChatGoogleGenerativeAI
            self.llm = ChatGoogleGenerativeAI(
                model=model or "gemini-2.0-flash",
                temperature=0,
                google_api_key=os.getenv("GOOGLE_API_KEY")
            )
        elif provider == "openai":
            from langchain_openai import ChatOpenAI
            self.llm = ChatOpenAI(
                model=model or "gpt-4o-mini",
                temperature=0,
                api_key=os.getenv("OPENAI_API_KEY")
            )
        else:
            raise ValueError(f"Provider '{provider}' no soportado. Usa 'anthropic', 'gemini' o 'openai'.")
        self.db = SQLDatabase.from_uri("sqlite:///database/ecommerce.db")
        self.chain = create_sql_query_chain(self.llm, self.db)
        self.healer = SelfHealer(self.llm)
        self.db_manager = DatabaseManager()

    def generar_explicacion(self, sql: str, pregunta: str) -> str:
        """Generates a technical explanation of the produced SQL query."""
        prompt = f"""
        The user asked: "{pregunta}"
        
        The following SQL was generated:
        {sql}
        
        Explain in 2-3 sentences what this query does, which tables it uses,
        and why it answers the user's question. Be technical but clear.
        """
        response = self.llm.invoke(prompt)
        return response.content

    def ejecutar(self, pregunta: str) -> dict:
        """Runs the full pipeline: generate SQL -> execute -> explain."""
        autocorregido = False

        try:
            # 1. Generate SQL
            sql = self.chain.invoke({"question": pregunta})
            sql = sql.strip()

            # 2. Execute the query
            datos, error = self.db_manager.ejecutar_query(sql)

            # 3. Self-healing if there is an error
            if error:
                sql_corregido = self.healer.corregir(sql, str(error))
                if sql_corregido:
                    datos, error = self.db_manager.ejecutar_query(sql_corregido)
                    if not error:
                        sql = sql_corregido
                        autocorregido = True

            # 4. Generate explanation
            explicacion = self.generar_explicacion(sql, pregunta)

        except Exception as e:
            err_str = str(e)
            if "429" in err_str or "ResourceExhausted" in err_str or "quota" in err_str.lower():
                msg = (
                    "⚠️ Model quota exhausted (error 429). "
                    "The free tier has a limited number of requests per day. "
                    "Options: wait a few minutes, enable billing on your cloud account, "
                    "or switch to another model/provider in the sidebar."
                )
            else:
                msg = f"Unexpected model error: {err_str}"
            return {
                "sql": "",
                "datos": None,
                "error": msg,
                "explicacion": "",
                "autocorregido": False,
            }

        return {
            "sql": sql,
            "datos": datos,
            "error": error,
            "explicacion": explicacion,
            "autocorregido": autocorregido
        }