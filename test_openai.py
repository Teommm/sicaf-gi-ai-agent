from app.ai.services.openai_client import openai_provider

try:

    client = openai_provider.client

    print(client)

    print("\nCliente OpenAI inicializado correctamente.")

except Exception as e:

    print(e)