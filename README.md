# Face Recognition | Backend

API FastAPI para solicitações comerciais, separada da aplicação desktop. Não recebe fotos, descritores biométricos ou registros de presença. Tabelas de organizações e terminais reservadas para integração futura.

## Execução

Python 3.12, `pip install -r requirements.txt`, configure as variáveis de ambiente conforme .env.example e execute `uvicorn app:app --reload`.

No Neon, aplique schema.sql com a conta administrativa. No Render use uma credencial de serviço com privilégios mínimos. Nunca versione DATABASE_URL. Configure FRONTEND_ORIGINS com a origem HTTPS exata do site.

GET /health verifica conectividade com o banco. POST /v1/demo-requests valida formulário, consentimento e intervalo por e-mail. A coleta de contatos permanece desativada por padrão (DEMO_REQUESTS_ENABLED=false) até o responsável definir canal de direitos e retenção, e revisar proteção contra abuso.

## Projetos relacionados

- [Frontend](https://github.com/pethersonzada/face-recognition-frontend)
- [Desktop](https://github.com/pethersonzada/face-recognition-desktop)

Testes: `python -m unittest discover -s tests -v`.
