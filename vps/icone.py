import base64, hashlib, os, shutil, sys, zlib
SITE = os.environ.get("SITE", "/var/www/liga.acadiprev.com.br")
T = os.environ.get("TRABALHO", "/root/liga-icone")
P = [os.path.join(SITE, f) for f in ("index.html", "alianca-club-v6.html")]
ARQ = [
    ("favicon.ico", "ee86c381684ba3ea", """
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
"""),
    ("icone-alianca.svg", "368f609990ec7dcb", """
eNpdlsluHDkQRH+F6LnYAIuqXLgZlg8DY27zEUJbG1BeIDUsY75+XrLhOcxB3c0imUtkRJQ+vv58TL++Ht9eb09Pl8uPDzc3b29v
5c3K95fHG933/YYTp/Tz+f7tz++/bk972tPk+fo4ffr4cn++pLfnL5en29N6lJ7unx+fLr9XL9yRGb8eno/j9vSHfK5/fR6nm08f
H38/enh4OKXLy92314fvL19vT+vncXe5f+ezJjUf79Pr+e64fydlb+/J+uPu8pS+3J7+VtdZRrJdvFg9b6Qq1rKYFtW0+d7KLlnr
XkZNWxtS+sg6a6mx5FLreU4+0yY7u255U61lGg+kad66j+Jsszkkb9VIIMmql9Eyl3YpIqBhZcy1tuKpSS/KaS0+0uwz25ilWhIK
LTpys1amHtW5PJNbLXqmldJqlslVS32nNsmVtJMQPiki92ZlyuF7LftMpnTj58rJnQw0RZ0UXYt4boTuLEebxUb24VGKNs46XYyI
6oClnaK7ld5S6wu7zQhvfmgTKkjAAYbzDKIVOCh1F8L2MgMpL6JJd/ZY9VZck9RWonXKssn1aoAdKffigO4D8AeBgKgO1jGLXKnS
09Y1QGYSfMUAyDKyUEjXWMagsvhehEBG1ulZQagxLZ9KWgOoyGqEoFyRPWDfGlNrztLXLAPOCS1KZaFzFFmjZHNeA+0a7cA29hv8
iIJd4/mxyaBYpViBndw8bypCFiK0zprkw7gZLQIzBxtkmex7a6tlCfaQf+ugOShPGyEHvUwrSgCoAGi0WnUPbjJ269mgOvAytAAM
ZvdknXZr7garJDV6nhk8SCLUBtVlKF/JwGFoVl8s7KKBq4vFnqyJtHVUZ1IoHFzbYv69Ht6dL5qieGtntwi0mUVdkK04dIJc0iPQ
2hOV6/jqokUs55oXTQdpIkTgXDt4EwrCjnpsNSSVovOp/4Q//Cdy6x0goyW61fNm0AKhGOlaUm9gBv0lZOPeQ0QGz1tLtQaqUJBn
qTLXIKLXK6YcCVpSFZD7pBOJYmZMBAx66YysVwmyMdmJzDkuET8pkQ2oF08NoDygHlxJlXbVs9Uwk8SnoWKQrYkm4JHsi+o4Ac/g
NvlCpuzBT/RkIzWawCQ2atpBJKyDynQpYrkOQIc/6VXMQuvB6sA7ugVBroVSW9yb4QNbOCA3YSiYbQOJ6nKr0kKjMDsEfBULYUew
mTo5Si3d85JpUBfqSGwqrkhBhmKXVkgN06v2gGIz9zA2kvdFAQQRCh5wKKQljGLOEEJ41wghRN8koT9AoYMQ8cCmVLPD633pHwuB
4B3o9nEgaojkQBw0/h9jKK+NVKHabGcJj+4Z8se0DD6j/RikJA+iTIS3uB62FmWrQBw9E981hB+ThABtRKfFWwqTDbvX8LBDlL54
GmWdIZtDx0AUfdhSFvjirwK+nVUNg04zXhCYtGmKoWclliaLhpU+qVTCyzwDbcXrPfip0LJSNRaLExpUwm94lzA9rnf5rUiYU0nI
FPqVcdpJ2NZUl8vpIpiHOwgLWmlhe4MeLF5joMNArlSGF+vVErqT1TRcOPiyuLyF5arz6g3QIgNUi+fY53q5MIoZrxFUIn5dd8dG
e4CjV9C2MBlC4zyLnHgaYIWXxtuktfVK6Mw83iaYsnKmX53A60IRU7ervK7ZowNaFOgrV3LcPPLHPzOf/gX2ENQm
"""),
    ("apple-touch-icon.png", "8944ae17ee4c3b40", """
eNqVlIk/EwoAx/fcuUVtT0ZJRdnQErWMyZyzlKkXak3tebkjSZmxWeRalxgdig7n4k25ouhwt5pljjk2tLQ9zW3T9upP6PP5/b7f
/+B71Q/joaNprAkAAHS8PN2O/DTz1zWUf1LTcOknAaf80FiUQqFYkcolSz++SdamxLJRoZQrWGWPr3QPLb3hLDZ9mK/tmCtvlxQ3
z+YxxTSGKL18JumhMIY+jcsRHE3nB6Tz/akTGPK4e9KYc8LovlgeLGoYGj5sFTq09fQgGMdVflLrCwCo+nq5IbEXh8RFX28X2WpT
wUvEGvqzK82KoOc3z3SFULa5WjrlkaZ7UqNF4avebSK5nq47S8X3tzdc3GQjFvapnQhCw0XTwSxwCt3uibPh+Vk7VkafCnj3+PiX
VExxj+jIfdVC2MozWZwLUBvW5u8CBBrt6T4E4IEcpwVnXirdtRNpHNpMq3BKmziPR7dlxV3J4So2E7pJN2nKGnNTkEMCS+01W8xq
3TAEk0/rzE19T6Mo5YrK6ntsGQlzplanX0uHHVwSVsnw7ysIKONqPO2V67GP3tb28/IMC8A6nloh6IyEjQxNMeyGLJOh844x1hfs
Im26MvGMZZCwi4paKyWZNXZTVlUaBvUStK/8N/H4Y+RY2sYW6Wu5T1KeOgUa+eZr2OfoqQx5JnjqA2FyO2D/20SlkpF7UWeP9icF
NvUNIMeUmHkGmx4wpMzPUDm3YoPQ20oHzicQm14s2mtNPo0tQxQ0pNEgifb0rNhszN48cf4tWuALHdY+bDKNGuEE3JLjZ5dzQnO+
MUJ9Ovqb9OUWGbX/0e1HBlA35hDF4mAEcJpTHwjSGgZstih5jySVsZI+1PUfLzhOnrpTOUs8COdksar2XQ64ljXQIkRVZqrOoLfc
kEu8E/ppYyYlxe2LRP+3c2myWrdAoEPvIfymwjbOemaB+w6OKMZn1/VP2Hd/VkWDbqvWGYAfB5XMVoVVH1sorTJh2nrQMRiAJTNl
Az6wMz9b0Xrxsv0OORFhnJwKN3hva9Wlmuh8k93Ldql4U7qRQIlP1GlW8u/Li0Qs4npJelFm1ZezQyoeVHh0hC4c5M7j2DRgePAt
XcOAv4pm3lkjTuJn3KMpB9x2U+Ti0RxB/cCosy7kWcXOddxyiV6i4SUm85VrgAONCDwHZDQ8r0432qzeeirVrFT/wg9u9oQ4WWPB
NhKx5sU312rCKCdjywZ4/aa3Prk0IWoR4rAT6ftDZEWij7i7ZzkP7oHVnerV9FYd7RIGkSSjhWsA0PcdnLrdV+MLKcUen0vIiAwc
1BUi4oOESpGpsouej/g0B1Qeq+QGDN2/uOujBE5oWw/+dCPunHSc1Leh4lJAhz5n+mWxIRr4nGYB411ilXfkso55vo7fnvM10Yh4
hKu1j28ZQ4f4Gfv/ERpuZWPBf9KMdKXhvlZzmdDgA8rblKmdKvfE6cVI5LKgatL68dWkKpA/vYgtuV840rYT5qlGKIuHlBbmw+nG
Z+Hk1r65gSpJCCRa2uYXS3fKDyLX7IWlEFQatmtbuw7AvNQE7HqDTGnJgwKPGpR5SBwHe9h/+cYd4IEsIoE6dDgwuayv1KYoVoz7
F9yy1cQY1FV7x2JNqhu9gPUUjlK34hwfo26nzGfo8yxnXkXiSZw9PkfTBn3eR9gH3CS2v5g05gZvavT87Bg7DPNXUewmxzvbg4dB
I7LgZWy5adw1X3Mv+n7Ws+pvOXE8IDWqBjJFVC217KWOJ26ka0OJ4mMa4jD9cyoHwO1L84KEluV/HqLwSVsiggT8ArZDa+XZ9SgT
SZxokarS3pOwcqUMvYYn6tgYBHVl5qnnykIYjLflX35c+7ZpnZkD/u7SDDY/zmXs5KMnTYf7hSGkkXsSY2yRddYbdCF7lLfTMABw
3jx5TivU1zRbqQz890OZR1QnZ2ziaSW8ccjj9xv3476rQqkPd3GKlYS+/qviXiiMW7XrKfL/KB7ykA==
"""),
]
TAGS = ['<link rel="icon" href="/favicon.ico" sizes="32x32">',
        '<link rel="icon" href="/icone-alianca.svg" type="image/svg+xml">',
        '<link rel="apple-touch-icon" href="/apple-touch-icon.png">']
def ler(p):
    return open(p, "rb").read()
def gravar(p, d):
    tmp = os.path.join(SITE, "." + os.path.basename(p) + ".tmp")
    if os.path.exists(p):
        shutil.copy2(p, tmp)
    with open(tmp, "wb") as h:
        h.write(d)
    os.chmod(tmp, 0o644)
    os.replace(tmp, p)
acao = sys.argv[1] if len(sys.argv) == 2 else ""
A, N = os.path.join(T, "antes.html"), os.path.join(T, "novo.html")
if acao == "preparar":
    pronto = [(n, zlib.decompress(base64.b64decode(b)), h) for n, h, b in ARQ]
    for n, d, h in pronto:
        if hashlib.sha256(d).hexdigest()[:16] != h:
            sys.exit("PAROU: o texto colado veio incompleto (%s); cole de novo" % n)
        if os.path.exists(os.path.join(SITE, n)) and ler(os.path.join(SITE, n)) != d:
            sys.exit("PAROU: ja existe outro %s no site; nada foi alterado" % n)
    a = ler(P[0])
    if a != ler(P[1]):
        sys.exit("PAROU: as duas paginas estao diferentes; nada foi alterado")
    if b'rel="icon"' in a or a.count(b"</head>") != 1:
        sys.exit("PAROU: a pagina ja tem icone ou nao e a esperada; nada foi alterado")
    fim = b"\r\n" if b"\r\n" in a else b"\n"
    novo = a.replace(b"</head>", b"".join(t.encode() + fim for t in TAGS) + b"</head>")
    os.makedirs(T, exist_ok=True)
    os.chmod(T, 0o700)
    open(A, "wb").write(a)
    open(N, "wb").write(novo)
    for n, d, h in pronto:
        gravar(os.path.join(SITE, n), d)
    print("PRONTO: 3 icones no lugar. A pagina ainda nao mudou.")
elif acao in ("publicar", "desfazer"):
    de, para = (A, N) if acao == "publicar" else (N, A)
    if not os.path.exists(de) or any(ler(p) != ler(de) for p in P):
        sys.exit("PAROU: a pagina no ar nao e a esperada; nada foi alterado")
    for p in P:
        gravar(p, ler(para))
    print("PUBLICADO" if acao == "publicar" else "VOLTOU")
else:
    sys.exit("Uso: icone.py preparar | publicar | desfazer")
