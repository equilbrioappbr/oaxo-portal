# OAXO Portal — repositório independente

Este projeto é o portal público OAXO. Ele deve ficar em um repositório GitHub separado do repositório que mantém o aplicativo legado.

## Separação dos projetos

- **Este repositório (`oaxo-portal`)**: portal editorial em `oaxo.com.br`.
- **Repositório atual do aplicativo**: manter sem alterações e continuar publicando o app em `app.oaxo.com.br`.
- **Firebase `equilibrio-app-71155`**: autenticação e sincronização do app continuam preservadas. O portal usa apenas a coleção própria `oaxo_articles` para o CMS, caso essa integração seja ativada.

Nenhum arquivo do app legado foi copiado para este repositório e nenhum dado ou regra Firebase foi alterado durante a preparação deste pacote.

## Publicação no GitHub Pages

1. No GitHub, crie um repositório **novo** chamado `oaxo-portal` (público para GitHub Pages gratuito).
2. Extraia o conteúdo deste ZIP e envie todos os arquivos e pastas para a raiz do repositório.
3. Em **Settings → Pages**, escolha **Deploy from a branch**, branch `main`, pasta `/ (root)`, e salve.
4. O arquivo `CNAME` está preparado para `oaxo.com.br`. Configure o DNS do domínio raiz conforme as instruções atuais do GitHub Pages e valide em Settings → Pages.
5. Não altere o apontamento DNS de `app.oaxo.com.br`. Ele deve continuar direcionando ao aplicativo legado.
6. Ative HTTPS em Settings → Pages quando o GitHub confirmar a configuração do domínio.

**Importante:** este pacote não cria o repositório remoto nem altera DNS automaticamente. A publicação só acontece depois das etapas acima.

## Configuração do Firebase do portal (opcional até ativar o CMS)

1. Copie `config/firebase-config.example.js` para `config/firebase-config.js`.
2. Preencha `apiKey` e `appId` com os valores do projeto Firebase existente `equilibrio-app-71155` e informe o UID do administrador em `OAXO_ADMIN_UIDS`.
3. O arquivo `config/firebase-config.js` está ignorado pelo Git para evitar publicar configurações locais e identificadores administrativos por engano. A configuração Web do Firebase não é uma senha; a segurança depende das regras.
4. Faça backup das regras atuais do Firestore antes de qualquer alteração.
5. Se optar por ativar o CMS, mescle o fragmento `config/firestore.rules.fragment` às regras atuais. **Não substitua o arquivo inteiro de regras**, pois isso pode interromper a sincronização do app legado.
6. Teste login, leitura pública, criação/edição restrita ao UID administrador e sincronização do app antigo antes de produção.

Sem a configuração Firebase, o portal usa o conteúdo demonstrativo local em `content/articles.json`. O painel `/admin/` permanece desativado até receber configuração válida.

## Desenvolvimento local

```bash
python build.py
python -m http.server 8080
```

Acesse `http://localhost:8080`.

## Estrutura

- `index.html`: página inicial.
- `artigo.html`: visualização de artigos publicados.
- `admin/`: painel editorial com login Google e CRUD no Firestore.
- `content/articles.json`: conteúdo de demonstração/fallback.
- `config/`: exemplo de configuração Firebase e fragmento aditivo de regras.
- `docs/`: roteiro de CMS, operação e monetização.

## Estado do projeto

Preparado para publicação, mas ainda não conectado à conta GitHub nem publicado. CMS, newsletter, AdSense, analytics, checkout e automação editorial exigem configuração e testes adicionais. Notícias assistidas por IA devem entrar como rascunhos com fontes e aprovação humana antes da publicação.
