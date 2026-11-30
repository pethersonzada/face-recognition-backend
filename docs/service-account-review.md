# Revisão de privilégios da API comercial

Em um banco de desenvolvimento descartável, revise separadamente a conta que aplica schema.sql e a conta que executa a aplicação. Confirme que a credencial de runtime não precisa de privilégios administrativos e que consegue executar apenas as operações necessárias ao contrato vigente. Verifique a origem HTTPS configurada para o frontend e a ausência de credenciais nos logs e no Git. Registre permissões efetivas e resultados sem copiar senhas ou URLs de conexão.

Este é um roteiro de revisão, não uma auditoria concluída.

[Configuração](../README.md)
