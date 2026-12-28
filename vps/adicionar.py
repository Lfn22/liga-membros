#!/usr/bin/env python3
"""Uso: adicionar.py "LINK DA FOTO" "09 Nome Sobrenome"
Baixa a arte (link do Google Drive aberto para qualquer pessoa com o link, ou link
direto), guarda em membros/ e atualiza o carrossel."""
import os, re, subprocess, sys, urllib.request

AQUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if len(sys.argv) != 3:
    sys.exit(__doc__)
link, nome = sys.argv[1].strip(), sys.argv[2].strip()
if not re.fullmatch(r"\d+ [^/\\.][^/\\]*", nome):
    sys.exit('PAROU: comece o nome com um numero, assim: "09 Nome Sobrenome"')
if "google.com" in link:
    m = re.search(r"/d/([\w-]{20,})", link) or re.search(r"[?&]id=([\w-]{20,})", link)
    if not m:
        sys.exit("PAROU: use o link do arquivo no Drive, nao o de uma pasta")
    link = "https://drive.usercontent.google.com/download?export=download&confirm=t&id=" + m.group(1)
try:
    dados = urllib.request.urlopen(urllib.request.Request(link, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read(30 * 1024 * 1024)
except Exception as e:
    sys.exit("PAROU: nao consegui baixar (%s). O link esta aberto para qualquer pessoa?" % e)
ext = ".png" if dados[:8] == b"\x89PNG\r\n\x1a\n" else ".jpg" if dados[:3] == b"\xff\xd8\xff" else ".webp" if dados[:4] == b"RIFF" and dados[8:12] == b"WEBP" else ""
if not ext:
    sys.exit("PAROU: o link nao devolveu uma imagem PNG, JPG ou WEBP. Confira se ele esta aberto para qualquer pessoa")
pasta = os.path.join(AQUI, "membros")
numero = int(nome.split()[0])
for f in os.listdir(pasta):
    base, e = os.path.splitext(f)
    k = re.match(r"(\d+)", f)
    if k and int(k.group(1)) == numero and base != nome:
        sys.exit("PAROU: o numero %s ja e de %s; use outro numero" % (nome.split()[0], base))
alvo = os.path.join(pasta, nome + ext)
with open(alvo + ".tmp", "wb") as h:
    h.write(dados)
for e in (".jpg", ".jpeg", ".png", ".webp"):
    if os.path.exists(os.path.join(pasta, nome + e)):
        os.remove(os.path.join(pasta, nome + e))
os.replace(alvo + ".tmp", alvo)
sys.exit(subprocess.call([sys.executable, os.path.join(AQUI, "vps", "membros.py")]))
