#!/bin/sh
# Baixa os microdados do Novo Caged listados em lista-ftp.txt (mês, tamanho, arquivo).
cd "$(dirname "$0")" || exit 1
B='ftp://ftp.mtps.gov.br/pdet/microdados/NOVO%20CAGED'
grep -E '^[0-9]{6} [0-9]+ CAGED(MOV|FOR|EXC)[0-9]{6}\.7z$' lista-ftp.txt | while read -r mes tam arq; do
  [ "$(stat -c %s "dados/$arq" 2>/dev/null)" = "$tam" ] && continue
  curl -s --retry 5 --retry-delay 10 --connect-timeout 30 --speed-limit 1000 --speed-time 120 \
    -o "dados/$arq" "$B/${mes%??}/$mes/$arq" </dev/null
  [ "$(stat -c %s "dados/$arq" 2>/dev/null)" = "$tam" ] && echo "ok $arq" || echo "FALHOU $arq"
done
echo FIM
