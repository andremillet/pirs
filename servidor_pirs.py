import asyncio
import websockets
import json

# ---- Definição do Estado Inicial da UI ----
# Este dicionário descreve a aparência inicial da aplicação.
elementos_ui = {
    "janela_principal": {"type": "window", "title": "App PIRS"},
    "botao_ola": {"type": "button", "parent": "janela_principal", "text": "Clique Aqui"}
}


# ---- Manipulador de Conexões ----
# Esta função é executada para cada cliente que se conecta ao servidor.
async def handler(websocket):
    """
    Lida com a conexão de um cliente, envia a UI inicial e processa eventos.
    Mantém um estado de contador de cliques específico para esta conexão.
    """
    print(f"Cliente conectado! ({websocket.remote_address})")
    
    # Adiciona um estado de contador para esta conexão específica
    contador_de_cliques = 0

    # 1. Envia a UI inicial para o novo cliente
    for element_id, props in elementos_ui.items():
        command = {"action": "CREATE", "id": element_id, "properties": props}
        await websocket.send(json.dumps(command))

    # 2. Aguarda por eventos do cliente em um loop
    try:
        async for message in websocket:
            event = json.loads(message)
            print(f"Evento recebido: {event}")

            # 3. Lógica de negócio baseada no evento recebido (Contador)
            if event.get("action") == "EVENT" and event.get("type") == "click" and event.get("id") == "botao_ola":
                # Incrementa o contador e prepara o novo texto
                contador_de_cliques += 1
                novo_texto = f"Cliques: {contador_de_cliques}"
                novas_props = {"text": novo_texto}
                
                # Envia o comando de atualização para o cliente
                update_command = {"action": "UPDATE", "id": "botao_ola", "properties": novas_props}
                await websocket.send(json.dumps(update_command))

    except websockets.exceptions.ConnectionClosed:
        print(f"Cliente desconectado. ({websocket.remote_address})")
    except Exception as e:
        print(f"Ocorreu um erro: {e}")


# ---- Função Principal e Inicialização do Servidor ----
async def main():
    """
    Inicia o servidor WebSocket e o mantém rodando indefinidamente.
    """
    async with websockets.serve(handler, "localhost", 8765):
        print("Servidor PIRS iniciado em ws://localhost:8765")
        await asyncio.Future()


if __name__ == "__main__":
    # Bloco principal que executa a aplicação asyncio
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        # Permite desligar o servidor de forma limpa com Ctrl+C
        print("\nServidor desligado.")
