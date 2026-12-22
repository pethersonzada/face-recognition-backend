![Face Recognition](assets/brand.svg)

# Face Recognition | Backend

API FastAPI para solicitações comerciais, separada da aplicação desktop. Não recebe fotos, descritores biométricos ou registros de presença. Tabelas de organizações e terminais reservadas para integração futura.

## Execução

Python 3.12, `pip install -r requirements.txt`, configure as variáveis de ambiente conforme .env.example e execute `uvicorn app:app --reload`.

No Neon, aplique schema.sql com a conta administrativa. No Render use uma credencial de serviço com privilégios mínimos. Nunca versione DATABASE_URL. Configure FRONTEND_ORIGINS com a origem HTTPS exata do site.

GET /health verifica conectividade com o banco. POST /v1/demo-requests valida formulário, consentimento e intervalo por e-mail. A coleta exige consentimento explícito, versão do aviso e autorização separada para transferência internacional. O formulário serve também como canal de direitos. O operador deve revisar contatos no Neon, responder solicitações e excluir dados quando não forem necessários, com revisão em até 90 dias. A adequação jurídica, identificação formal do controlador e rotinas de retenção devem ser confirmadas pelo responsável. Não há painel administrativo público. O limite global é 100 solicitações por hora; o limite por e-mail é 3. A coleta fica desativada por padrão em instalações novas.

## Projetos relacionados

- [Frontend](https://github.com/pethersonzada/face-recognition-frontend)
- [Desktop e frontend unificados](https://github.com/pethersonzada/face-recognition-frontend)

Testes: `python -m unittest discover -s tests -v`.

Identidade visual compartilhada: `assets/brand.svg` (GET /brand.svg). O endpoint `/health` verifica a conexão real com PostgreSQL sem expor detalhes do banco.

## Diagnóstico de disponibilidade

Com o servidor local iniciado, execute `curl -i http://127.0.0.1:8000/health`. O resultado depende também da conexão PostgreSQL. Investigue falhas de configuração e conectividade no ambiente autorizado, sem publicar credenciais ou criar solicitações comerciais reais como teste de disponibilidade.

### Identidade visual

As logos oficiais estão disponíveis em `/brand/light.png` e `/brand/dark.png`. A rota legada `/brand.svg` permanece por compatibilidade.
