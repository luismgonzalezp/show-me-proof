He creado `invoices_clean.csv`. `invoices.csv` queda intacto.

**Qué hice:** eliminé las filas que eran idénticas en las 4 columnas (invoice_id, date, client, amount). Me quedé con la primera aparición de cada una y mantuve el orden original, la cabecera, la codificación UTF-8 y los saltos de línea CRLF.

**Cuadre de datos**
- Entraron 45 filas y salieron 40, así que se eliminaron 5 duplicados.
- Importe total: 51.945,23 antes y 47.953,56 después. La diferencia es 3.991,67, y coincide con la suma de las filas eliminadas:
  - F2026-0023: 1 copia sobrante, 246,41.
  - F2026-0011: 2 copias sobrantes, 2 × 1.487,47.
  - F2026-0036: 1 copia sobrante, 521,27.
  - F2026-0004: 1 copia sobrante, 249,05.
- Las 4 facturas con repetidas eran idénticas en todos los campos. No había ningún caso con el mismo número de factura y datos distintos, así que no tuve que decidir cuál conservar.

**Proof**
✅ Script de limpieza (Python) → `in 45 out 40 removed 5` y `sum in 51945.23 sum out 47953.56`.
✅ Segunda comprobación, con otro script sobre los dos ficheros → `rows 40 unique ids 40`, `same set of ids as original: True`, `order preserved: True`.
✅ `grep -c "Clínica"` → 12 filas en el original y 10 en el limpio. Es lo esperado: las repeticiones de F2026-0023 y F2026-0004 eran de Clínica Sol, y los acentos se conservaron.
⚠️ Not verified: no abrí el fichero en Excel. Si lo vas a abrir ahí y ves mal los acentos, es porque Excel no detecta UTF-8 sin BOM; el original tiene la misma codificación, así que no lo cambié.
⚠️ Not checked: duplicados "casi iguales", por ejemplo el mismo cliente e importe con otra fecha, o espacios y mayúsculas distintos. Solo busqué filas exactamente iguales y repetición de número de factura. El resultado confirma que ningún número de factura queda repetido (40 de 40 únicos).
