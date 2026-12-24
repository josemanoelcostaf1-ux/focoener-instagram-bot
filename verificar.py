"""Confere a conexão com o Instagram, só com leitura. Não publica nada e não imprime o token."""
import os
import sys

import requests

G, T, U = "https://graph.instagram.com/v21.0", os.environ["IG_ACCESS_TOKEN"].strip(), os.environ["IG_USER_ID"].strip()
ok = True


def ler(caminho, **p):
    global ok
    r = requests.get(f"{G}/{caminho}", params={**p, "access_token": T}, timeout=60)
    if not r.ok:
        ok = False
        print(f"ERRO {r.status_code}:", r.text.replace(T, "***").replace(U, "***")[:400])
        return {}
    return r.json()


eu = ler("me", fields="user_id,username,account_type")
print("Conta:", eu.get("username"), "| tipo:", eu.get("account_type"), "| ID confere:", str(eu.get("user_id")) == U)
ok = ok and eu.get("username") == "focoener" and str(eu.get("user_id")) == U
lim = ler(f"{U}/content_publishing_limit", fields="quota_usage,config")
print("Permissão de publicar:", bool(lim.get("data")), "| uso nas últimas 24 h:", (lim.get("data") or [{}])[0].get("quota_usage"))
ok = ok and bool(lim.get("data"))
print("Tem espaço sobrando no token gravado:", os.environ["IG_ACCESS_TOKEN"] != T)
r = requests.get(f"https://api.github.com/repos/{os.environ['GITHUB_REPOSITORY']}/actions/secrets/public-key",
                 headers={"Authorization": f"Bearer {os.environ.get('GH_PAT', '').strip()}"}, timeout=60)
print("Token do GitHub para renovar o acesso:", "ok" if r.ok else f"ERRO {r.status_code}", "| vence em:",
      r.headers.get("github-authentication-token-expiration"))
ok = ok and r.ok
sys.exit(0 if ok else 1)
