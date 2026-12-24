# focoener-instagram-bot

Publica no Instagram da Foco Ener os itens de `queue.json` na data marcada, pelo GitHub Actions. Mesmo código do robô da Focomob, em repositório separado.

**Situação em 24/12/2026:** repositório criado e conta @focoener conectada. Nada publica sem `"approved": true`. Para conferir a conexão sem publicar: workflow "Verificar conexão com o Instagram".

## Regra de aprovação
Um item só sai com `"approved": true`. Esse campo só muda depois do OK do José naquele vídeo, com capa e legenda.

## O que só o José pode fazer
1. Deixar o @focoener como conta profissional (Configurações > Tipo de conta).
2. No aplicativo da Meta (developers.facebook.com), adicionar o @focoener como testador do Instagram. Depois aceitar o convite no Instagram, em Apps e sites.
3. No aplicativo da Meta, gerar o token da conta e anotar o ID.
4. Na pasta do repositório, gravar os segredos (o terminal pede o valor, que não aparece no chat):
   - `gh secret set IG_USER_ID`
   - `gh secret set IG_ACCESS_TOKEN`
   - `gh secret set GH_PAT` (token do GitHub só deste repositório, com permissão Secrets: Read and write, para renovar o acesso sozinho)

O repositório precisa ser público, porque o Instagram baixa os vídeos por link. Não guardar nele nada interno da empresa.

## Testar sem publicar
`DRY_RUN=1 python poster.py`
