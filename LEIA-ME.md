# Carrossel de membros da liga.acadiprev.com.br

Fica na VPS srv1209340, em /root/liga-membros.

## Acrescentar um membro
1. Suba a arte (4:5, 1080x1350) no Google Drive e deixe o link aberto para qualquer pessoa.
2. No webconsole:

       python3 /root/liga-membros/vps/adicionar.py "LINK" "09 Nome Sobrenome"

O número define a ordem. Repetir o mesmo número e nome troca a foto.

## Tirar um membro

    mkdir -p /root/liga-membros/retirados && mv "/root/liga-membros/membros/03 Nome Sobrenome".* /root/liga-membros/retirados/ && python3 /root/liga-membros/vps/membros.py

## Arquivos
- vps/adicionar.py: baixa uma foto nova e atualiza o carrossel.
- vps/membros.py: publica as fotos e gera a lista. Não altera a página.
- vps/pagina.py: usado uma vez, para pôr as seções na página (preparar, publicar, desfazer).
