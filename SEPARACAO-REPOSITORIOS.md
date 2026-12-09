# Separação de repositórios OAXO

## Repositório existente — aplicativo

- Não renomear nem apagar arquivos.
- Não substituir `firestore.rules` sem mesclar cuidadosamente as regras.
- Manter o domínio `app.oaxo.com.br` apontado para a hospedagem atual.
- Manter autenticação, coleções, regras, PWA e sincronização existentes.

## Novo repositório — `oaxo-portal`

- Contém somente o portal editorial.
- Publicação independente via GitHub Pages.
- Domínio raiz `oaxo.com.br`.
- A coleção editorial proposta é `oaxo_articles`, separada dos caminhos usados pelo app.

## Firebase

O projeto `equilibrio-app-71155` pode ser compartilhado sem compartilhar coleções. O portal não deve ler nem gravar em `users/{uid}/appData/main` ou `users/{uid}/settings/modules`, caminhos usados pelo app legado. O fragmento de regras fornecido é apenas uma proposta de adição e precisa ser revisado contra as regras atuais antes de aplicar.

## Limite operacional

Este pacote não executa ações na conta GitHub, Firebase ou DNS. É necessário criar o repositório remoto e seguir o roteiro de publicação do README.
