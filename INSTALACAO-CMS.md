# OAXO — ativação no Firebase existente

## Decisão de arquitetura
O portal e o aplicativo antigo usarão o MESMO projeto Firebase: `equilibrio-app-71155`. Não é necessário criar outro projeto. Os módulos serão separados por coleções e regras.

- Aplicativo antigo: manter todas as coleções e regras já existentes, sem renomear ou apagar.
- Portal: coleção nova `oaxo_articles`.
- Newsletter: coleção nova `oaxo_newsletter` (ativar apenas após publicar política de privacidade e definir fornecedor/rotina de tratamento).
- Loja: coleções próprias serão criadas numa etapa posterior, após definir checkout e fluxo de pedidos. Nunca armazenar dados de cartão.

## Etapas obrigatórias antes da publicação
1. No Firebase Console, abra `equilibrio-app-71155`.
2. Faça backup/exportação das regras atuais do Firestore e registre os provedores de Authentication ativos.
3. Em Authentication > Sign-in method, habilite Google se ainda não estiver habilitado. Não desative provedores usados pelo aplicativo antigo.
4. Em Configurações do projeto > Geral > Seus apps, use a configuração do app Web existente ou registre um novo app Web chamado `OAXO Portal` dentro do MESMO projeto. Registrar um app Web não cria outro projeto nem apaga dados.
5. Copie `config/firebase-config.example.js` para `config/firebase-config.js`. Complete `apiKey` e `appId` com os valores exatos do app Web; o `projectId` já está definido como `equilibrio-app-71155`. Informe seu UID em `OAXO_ADMIN_UIDS`. Não publique esse arquivo com UID de outra pessoa.
6. No Firestore Rules, mescle `config/firestore.rules.fragment` às regras existentes. Troque `SEU_UID_ADMIN` pelo seu UID. Não substitua as regras completas do app pelo fragmento. Se houver funções/caminhos com o mesmo nome, revise a mesclagem antes de publicar.
7. Em Authentication > Settings > Authorized domains, confirme `oaxo.com.br`, `www.oaxo.com.br` e o domínio de hospedagem usado. Mantenha os domínios já necessários ao app legado.
8. Teste primeiro em ambiente de homologação: login admin, criar rascunho, publicar, abrir artigo em janela anônima e confirmar que usuário comum não consegue criar/editar/excluir. Teste também login e sincronização do app antigo.
9. Só depois publique as regras e o portal em produção.

## Separação dos domínios
- `oaxo.com.br` e `www.oaxo.com.br`: portal editorial.
- `app.oaxo.com.br`: aplicativo legado v64 enquanto ele continuar em uso.
Os dois podem usar o mesmo Firebase. A separação dos sites é feita pela hospedagem/DNS; a separação dos dados é feita por coleções e regras.

## Segurança e preservação
- Não apague coleções, usuários, documentos ou regras existentes para “limpar” o projeto.
- Não altere a estrutura do banco do app até mapear as dependências do código v64.
- Não coloque service-account JSON, chave privada, token de pagamento ou segredo de API no frontend.
- A configuração Web do Firebase não é senha; a autorização real depende das regras.
- Ative MFA na conta administradora. Restrinja o painel por UID, nunca apenas por e-mail.
- Faça backup antes de qualquer alteração em regras ou dados.

## Limitações que continuam pendentes
O painel usa Firebase Auth/Firestore, mas precisa da configuração Web e UID reais. Upload de imagem, newsletter operacional, analytics, AdSense, checkout e automação de IA exigem serviços e configurações adicionais. Não publique dados pessoais nem aceite pagamentos antes de definir fornecedor, segurança, políticas e testes. A publicação automatizada de notícias deve gerar rascunhos com fontes e exigir aprovação humana.
