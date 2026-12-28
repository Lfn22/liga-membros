#!/usr/bin/env python3
"""Atualiza as fotos do carrossel. Le a pasta membros/ do repositorio, publica as
imagens leves em /var/www/liga.acadiprev.com.br/membros/ e gera a lista.json.
Nao altera a pagina, o servidor nem as candidaturas."""
import hashlib, json, os, re, shutil, subprocess, sys, tempfile, unicodedata

AQUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORIGEM = os.path.join(AQUI, "membros")
SITE = os.environ.get("SITE", "/var/www/liga.acadiprev.com.br")
DESTINO = os.path.join(SITE, "membros")
TIPOS = (".jpg", ".jpeg", ".png", ".webp")
LIMITE = 250 * 1024


def leve(origem, base):
    """Devolve (arquivo, extensao). Tenta reduzir para webp; sem ferramenta, usa o original."""
    ext = os.path.splitext(origem)[1].lower()
    saida = base + ".webp"
    if os.path.getsize(origem) <= LIMITE:
        return origem, ext
    try:
        from PIL import Image
        with Image.open(origem) as im:
            im = im.convert("RGB")
            im.thumbnail((864, 1080))
            im.save(saida, quality=84)
        return saida, ".webp"
    except Exception:
        pass
    if shutil.which("cwebp"):
        r = subprocess.run(["cwebp", "-quiet", "-q", "84", "-resize", "864", "0", origem, "-o", saida])
        if r.returncode == 0:
            return saida, ".webp"
    print("  AVISO: imagem pesada, publicada sem reduzir:", os.path.basename(origem))
    return origem, ext


def main():
    if not os.path.isdir(SITE):
        sys.exit("PAROU: nao achei a pasta do site " + SITE)
    nomes = sorted((f for f in os.listdir(ORIGEM) if f.lower().endswith(TIPOS)),
                   key=lambda f: [int(p) if p.isdigit() else p for p in re.split(r"(\d+)", unicodedata.normalize("NFC", f).lower())])
    if not nomes:
        sys.exit("PAROU: nenhuma foto na pasta membros/; nada foi alterado")
    os.makedirs(DESTINO, exist_ok=True)
    os.chmod(DESTINO, 0o755)
    lista = []
    with tempfile.TemporaryDirectory() as tmp:
        for i, f in enumerate(nomes):
            nome = re.sub(r"^\d+[\s._-]*", "", os.path.splitext(unicodedata.normalize("NFC", f))[0]).replace("_", " ").strip()
            arq, ext = leve(os.path.join(ORIGEM, f), os.path.join(tmp, str(i)))
            with open(arq, "rb") as h:
                marca = hashlib.sha1(h.read()).hexdigest()[:8]
            slug = re.sub(r"[^a-z0-9]+", "-", unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower()).strip("-") or "membro"
            final = "%s-%s%s" % (slug, marca, ext)
            alvo = os.path.join(DESTINO, final)
            if not os.path.exists(alvo):
                shutil.copyfile(arq, alvo + ".tmp")
                os.chmod(alvo + ".tmp", 0o644)
                os.replace(alvo + ".tmp", alvo)
            lista.append({"nome": nome, "foto": final})
            print("  ok", nome, "(%d KB)" % (os.path.getsize(alvo) // 1024))
    novo = os.path.join(DESTINO, "lista.json.tmp")
    with open(novo, "w", encoding="utf-8") as h:
        json.dump(lista, h, ensure_ascii=False, indent=1)
    os.chmod(novo, 0o644)
    os.replace(novo, os.path.join(DESTINO, "lista.json"))
    print("CARROSSEL ATUALIZADO:", len(lista), "membros")


main()
