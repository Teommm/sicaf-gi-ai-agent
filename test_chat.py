from app.ai.services.chat_service import ChatService

try:

    respuesta = ChatService.chat(
        "Hola, ¿quién eres?"
    )

    print()

    print(respuesta)

except Exception as e:

    print()

    print(e)