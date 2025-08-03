# Histórico de Desenvolvimento e Testes

Este arquivo documenta a evolução do desenvolvimento e os resultados dos testes locais realizados no projeto. O objetivo é manter um registro para auditoria e reprodutibilidade.

## Formato das Entradas

Para cada nova alteração ou bateria de testes, adicione uma nova entrada com a data correspondente.

---

## Data: 2025-08-03

### Alterações
- Criação inicial do arquivo `DESENVOLVIMENTO.md` para documentação.

### Resultados dos Testes
- (Ainda não há testes registrados)

---

## Data: 2025-08-03 (Continuação)

### Alterações
- Criação do repositório 'pirs' no GitHub, definido como público.
- Análise do objetivo do projeto PIRS com base nos arquivos do diretório e no `README.md`.
- Discussão sobre a plausibilidade de uma página GitHub Pages consumir um servidor local via WebSocket, com a conclusão de que é viável para testes locais, mas não para público geral sem um servidor backend publicamente acessível.
- Implementação de ajustes no `servidor_pirs.py` para habilitar CORS, permitindo requisições WebSocket do domínio `https://andremillet.github.io/pirs`. Alteração do host de 'localhost' para '0.0.0.0' para aceitar conexões externas.
- Discussão sobre a necessidade de uma ferramenta de tunelamento como `ngrok` para expor o servidor local publicamente e a impossibilidade de recriar tal funcionalidade com uma "função pura".

### Resultados dos Testes
- Repositório 'pirs' criado com sucesso no GitHub.
- Push inicial de todos os arquivos do projeto para o repositório remoto.
- `servidor_pirs.py` atualizado com as configurações de CORS para o domínio específico do GitHub Pages.
