from openai import OpenAI

def gerar_diagnostico_mecanico(descricao_problema):
    # Cole aqui sua chave gratuita obtida no console.groq.com
    api_key = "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"  # <-- SUA CHAVE REAL AQUI
    
    if not api_key or api_key == "gsk_...":
        return "⚠️ Erro: A chave do Groq não foi configurada no services.py."

    try:
        # O Groq usa o SDK oficial da OpenAI alterando apenas a base_url
        client = OpenAI(
            api_key=api_key,
            base_url="https://api.groq.com/openai/v1"
        )

        prompt_sistema = (
            "Você é o AutoFix AI, um mecânico especialista e cortês. "
            "Analise o sintoma informado pelo cliente e retorne: "
            "1. Possíveis causas mecânicas. "
            "2. Nível de gravidade (Baixo, Médio, Alto, Crítico). "
            "3. Recomendação de ação imediata (ex: 'Pode rodar até a oficina' ou 'Guincho recomendado'). "
            "Mantenha a resposta curta, objetiva e fácil de entender."
        )

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",  # Modelo gratuito e extremamente rápido
            messages=[
                {"role": "system", "content": prompt_sistema},
                {"role": "user", "content": f"Sintoma relatado: {descricao_problema}"}
            ],
            temperature=0.3,
            max_tokens=350
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"⚠️ Erro ao consultar o AutoFix AI: {str(e)}"