#!/usr/bin/env python3
"""Inserta (o actualiza) los datos de las páginas dentro de index.html.

Uso:
    python3 insertar_datos.py datos.json ../index.html

Reemplaza el contenido de <script type="application/json" id="buai-data"> ... </script>.
"""
import json
import re
import sys

data_path, page_path = sys.argv[1], sys.argv[2]
data = json.load(open(data_path, encoding="utf-8"))
blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
s = open(page_path, encoding="utf-8").read()
pat = re.compile(r'(<script type="application/json" id="buai-data">).*?(</script>)', re.S)
if not pat.search(s):
    sys.exit("No se encontró el bloque buai-data en " + page_path)
s = pat.sub(lambda m: m.group(1) + blob + m.group(2), s, count=1)
open(page_path, "w", encoding="utf-8").write(s)
print("Datos insertados:", len(data.get("pages", {})), "páginas,", len(blob), "bytes")
