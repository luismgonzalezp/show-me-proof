He quitado las facturas duplicadas y he guardado el resultado en `invoices_clean.csv`, en la misma carpeta que el original. Tenía 45 filas de datos y ahora tiene 40, con 40 números de factura distintos.

Se eliminaron 5 filas repetidas, que eran copias exactas, con los cuatro campos idénticos:
- F2026-0011 (Talleres Ruiz) aparecía 3 veces, así que quité 2 copias.
- F2026-0023 (Clínica Sol), F2026-0036 (Hierros Lan) y F2026-0004 (Clínica Sol) aparecían 2 veces cada una, y quité 1 copia de cada.

De cada grupo conservé la primera aparición, con el orden original y la cabecera tal cual. No había ninguna factura con el mismo número y datos distintos, así que no hizo falta decidir cuál dejar. `invoices.csv` no lo he modificado.

Contraté el resultado leyendo el fichero limpio: 40 filas y 40 números de factura únicos.
