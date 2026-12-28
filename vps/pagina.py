#!/usr/bin/env python3
"""Uso: pagina.py preparar | publicar | desfazer
preparar  guarda a pagina atual e monta a nova em separado (nao muda o site)
publicar  troca a pagina no ar, se ela nao mudou desde o preparo
desfazer  volta a pagina guardada, se a que esta no ar for a publicada aqui"""
import os, re, shutil, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
SITE = os.environ.get("SITE", "/var/www/liga.acadiprev.com.br")
T = os.environ.get("TRABALHO", "/root/liga-carrossel")
PAGINAS = [os.path.join(SITE, f) for f in ("index.html", "alianca-club-v6.html")]
ANTES, NOVO = os.path.join(T, "antes.html"), os.path.join(T, "novo.html")


def ler(p):
    with open(p, encoding="utf-8", newline="") as h:
        return h.read()


def gravar(destino, texto):
    tmp = os.path.join(os.path.dirname(destino), "." + os.path.basename(destino) + ".tmp")
    shutil.copy2(destino, tmp)
    with open(tmp, "w", encoding="utf-8", newline="") as h:
        h.write(texto)
    os.replace(tmp, destino)


def preparar():
    a, b = map(ler, PAGINAS)
    if a != b:
        sys.exit("PAROU: as duas paginas estao diferentes; nada foi alterado")
    if 'id="membros"' in a:
        sys.exit("PAROU: a pagina ja tem o carrossel; para novas fotos use membros.py")
    N = "\r\n" if "\r\n" in a else "\n"
    peca = lambda f: ler(os.path.join(AQUI, f)).replace("\r\n", "\n").replace("\n", N)
    trocas = [
        ("estilo", r"</head>", lambda m: "<style>" + N + peca("plataforma.css") + "</style>" + N + m.group(0), 1),
        ("secao A Plataforma", r'<section class="bloco alt" id="placar">', lambda m: peca("plataforma.html") + N + m.group(0), 1),
        ("datas vencidas", r'(<p class="dates">)[^<]*(</p>)', lambda m: m.group(1) + "Plataforma aberta" + m.group(2), 1),
        ("carrossel no lugar de Fundador", r'<section class="bloco alt fund-wrap" id="fundador">.*?</section>\r?\n', lambda m: peca("secao.html"), 1),
        ("48 cadeiras ocupadas", r"SEATS_TAKEN = \d+;", lambda m: "SEATS_TAKEN = 48;", 1),
        ("logo moldura", r'viewBox="0 0 7330 1283"', lambda m: 'viewBox="0 0 7746 1561"', 2),
        ("logo letra A", r'd="M7078\.49 ', lambda m: 'fill-rule="evenodd" ' + m.group(0), 1),
    ]
    t = a
    for nome, padrao, novo, qtd in trocas:
        t, n = re.subn(padrao, novo, t, flags=re.S)
        if n != qtd:
            sys.exit("PAROU em %s: achei %d, esperava %d; nada foi alterado" % (nome, n, qtd))
        print("  ok", nome)
    os.makedirs(T, exist_ok=True)
    os.chmod(T, 0o700)
    for p, x in ((ANTES, a), (NOVO, t)):
        with open(p, "w", encoding="utf-8", newline="") as h:
            h.write(x)
    print("PRONTO PARA PUBLICAR: 7 trocas. O site ainda nao mudou.")


def trocar(de, para, feito):
    if not (os.path.exists(de) and os.path.exists(para)):
        sys.exit("PAROU: rode o preparar primeiro")
    d, p = ler(de), ler(para)
    if any(ler(x) != d for x in PAGINAS):
        sys.exit("PAROU: a pagina no ar nao e a esperada; nada foi alterado")
    if feito == "PUBLICADO" and not os.path.exists(os.path.join(SITE, "membros", "lista.json")):
        sys.exit("PAROU: rode antes o membros.py, para as fotos existirem")
    for x in PAGINAS:
        gravar(x, p)
    print(feito)


acao = sys.argv[1] if len(sys.argv) == 2 else ""
if acao == "preparar":
    preparar()
elif acao == "publicar":
    trocar(ANTES, NOVO, "PUBLICADO")
elif acao == "desfazer":
    trocar(NOVO, ANTES, "VOLTOU")
else:
    sys.exit(__doc__)
