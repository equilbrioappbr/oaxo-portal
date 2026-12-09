# OAXO — arquitetura e sequência de implementação

## Decisões
- Marca principal: OAXO.
- Portal integrado com categorias editoriais independentes.
- Rafael Boregas como fundador e autor/contribuidor.
- Publicação manual e assistida, sempre com aprovação humana antes de publicar.
- Aplicativo legado preservado para `app.oaxo.com.br`.

## Fase 1 — Portal público (entregue nesta versão)
- Homepage responsiva, menu, categorias, busca local, cards e página de artigo.
- Base editorial JSON com status `draft`/`published`.
- SEO básico, metadados e Schema.org de organização.

## Fase 2 — CMS e painel
Recomendação: Decap CMS ou painel próprio autenticado via Firebase Authentication + Firestore. Para o MVP de baixo custo, avaliar Decap CMS com Git Gateway/OAuth. Não colocar credenciais administrativas nem chaves privadas no JavaScript público.

Modelo editorial recomendado:
- articles/{slug}: title, slug, excerpt, body, cover, category, tags[], author, status, createdAt, updatedAt, publishedAt, seoTitle, seoDescription, canonicalUrl, sources[].
- categories/{slug}: name, description, seoTitle, seoDescription.
- authors/{id}: name, bio, avatar, socialLinks.

Fluxo: pauta → pesquisa com fontes → rascunho assistido → revisão factual/editorial humana → agendamento → publicação → distribuição.

## Fase 3 — Receita
- AdSense: aplicar somente após o site ter conteúdo original suficiente, páginas institucionais, navegação e política de privacidade/cookies adequadas; aprovação não é garantida.
- Produtos: páginas de produto, checkout de provedor externo, confirmação de pagamento por webhook e entrega segura de arquivos.
- Afiliados: links identificados e aviso de transparência.
- Patrocínios: mídia kit, inventário de posições e identificação de conteúdo patrocinado.
- Newsletter: provedor de e-mail e consentimento LGPD.

## Fase 4 — SEO e distribuição
- Sitemap XML gerado a partir do CMS, robots.txt, canonical, Open Graph e dados estruturados Article/NewsArticle quando aplicável.
- Search Console, Analytics com consentimento conforme aplicável, Core Web Vitals.
- Integração de links oficiais do YouTube, TikTok e Discord.

## Domínios e legado
- `oaxo.com.br` e `www.oaxo.com.br`: novo portal.
- `app.oaxo.com.br`: aplicativo legado v64, publicado em projeto/branch independente.
- Preservar Firebase, autenticação e dados existentes do aplicativo. Não reutilizar o banco do app para artigos públicos sem desenho de segurança e regras específicas.


## Firebase unificado (decisão v3)
Usar o projeto existente `equilibrio-app-71155` para portal e app. O portal grava em `oaxo_articles` e, futuramente, `oaxo_newsletter`/coleções de loja. Não renomear nem apagar coleções do app. Mesclar regras de forma aditiva e testar ambos os sistemas antes de produção.
