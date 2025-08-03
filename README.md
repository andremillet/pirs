# PIRS - Protocolo de Interface Remota Simples

Este projeto demonstra uma arquitetura de UI (Interface de Usuário) dirigida pelo servidor, onde a lógica da aplicação e o estado da UI residem no backend. O frontend atua como um "renderizador burro", recebendo comandos do servidor para construir e atualizar a interface.

## Como Funciona

A aplicação é dividida em duas partes principais:

1.  **Servidor (`servidor_pirs.py`):** Um servidor Python que utiliza WebSockets para se comunicar com o cliente. Ele define a estrutura inicial da UI e gerencia as interações do usuário. Por exemplo, ele mantém um contador de cliques e envia atualizações para o cliente.
2.  **Cliente (`cliente.html`):** Uma página HTML com JavaScript que se conecta ao servidor WebSocket. Ele interpreta os comandos JSON recebidos do servidor (como `CREATE` e `UPDATE`) para manipular o DOM e renderizar a interface. Eventos do usuário (como cliques em botões) são enviados de volta ao servidor.

## Protocolo de Comunicação

A comunicação entre o servidor e o cliente é baseada em mensagens JSON.

### Comandos do Servidor para o Cliente:

*   **`CREATE`**: Cria um novo elemento na UI.
    ```json
    {"action": "CREATE", "id": "janela_principal", "properties": {"type": "window", "title": "App PIRS"}}
    {"action": "CREATE", "id": "botao_ola", "properties": {"type": "button", "parent": "janela_principal", "text": "Clique Aqui"}}
    ```
*   **`UPDATE`**: Atualiza as propriedades de um elemento existente.
    ```json
    {"action": "UPDATE", "id": "botao_ola", "properties": {"text": "Cliques: 1"}}
    ```

### Comandos do Cliente para o Servidor:

*   **`EVENT`**: Notifica o servidor sobre uma interação do usuário.
    ```json
    {"action": "EVENT", "id": "botao_ola", "type": "click"}
    ```

## Como Executar

Para rodar este projeto localmente, siga os passos abaixo:

### Pré-requisitos

*   Python 3.11+
*   Um navegador web moderno

### Instalação

1.  Certifique-se de ter o `poetry` ou `uv` instalado para gerenciar as dependências Python.
2.  Instale as dependências do projeto:
    ```bash
    poetry install
    # ou
    uv pip install -r requirements.txt # se você gerar um requirements.txt a partir do pyproject.toml
    ```
    (O `pyproject.toml` já lista `websockets` como dependência principal.)

### Execução

1.  Inicie o servidor Python:
    ```bash
    python servidor_pirs.py
    ```
    Você verá a mensagem: `Servidor PIRS iniciado em ws://localhost:8765`

2.  Abra o arquivo `cliente.html` em seu navegador web.

A interface será carregada e você poderá interagir com o botão, observando o contador de cliques ser atualizado pelo servidor.
