class SelfHealer:
    def __init__(self, llm, max_intentos=3):
        self.llm = llm
        self.max_intentos = max_intentos
    
    def corregir(self, sql_fallido: str, error: str) -> str | None:
        """Attempts to fix a SQL query that failed."""
        for intento in range(self.max_intentos):
            prompt = f"""
            The following SQL failed with this error:
            
            ERROR: {error}
            
            FAILED SQL:
            {sql_fallido}
            
            Fix the SQL. Respond ONLY with the corrected SQL, no explanation,
            no markdown code blocks.
            """
            
            try:
                response = self.llm.invoke(prompt)
                sql_corregido = response.content.strip()
                
                # Strip possible backticks
                if sql_corregido.startswith("```"):
                    lineas = sql_corregido.split("\n")
                    sql_corregido = "\n".join(lineas[1:-1])
                
                return sql_corregido
                
            except Exception:
                continue
        
        return None