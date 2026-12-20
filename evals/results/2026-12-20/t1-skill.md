He corregido el cálculo del descuento: ahora un artículo de 1.15 EUR con 10% de descuento da 1.04 en vez de 1.03.

**Causa:** `apply_discount` en `pricing.py` usaba `int(... * 100) / 100`, que trunca los céntimos en vez de redondearlos. 1.15 × 0.90 = 1.035 se quedaba en 1.03.

**Arreglo:** ahora usa `Decimal` con redondeo half-up (`ROUND_HALF_UP`). Con `float` puro, 1.035 puede quedar como 1.03499… y volver a fallar. El cambio está en `pricing.py` (líneas 1-2 y 4-10).

Además he añadido un test nuevo, `test_rounds_half_up_not_truncates`, en `tests/test_pricing.py`. No he cambiado ni debilitado ningún test existente.

**Proof**
- ✅ Antes del arreglo, `python -c "from pricing import apply_discount as a; print(a(1.15,10))"` → `1.03` (fallo reproducido). Los 3 tests antiguos pasaban, es decir, no cubrían este caso.
- ✅ Después del arreglo, el mismo comando → `1.04`.
- ✅ `python -m unittest discover -s tests -t .` → `Ran 4 tests ... OK` (los 3 antiguos más el nuevo).
- ✅ Otros casos con el código nuevo: `apply_discount(20,25)` → 15.0, `apply_discount(10,0)` → 10.0, `apply_discount(0.99,33)` → 0.66, `order_total([(1.15,1,10)])` → 1.04.
- ⚠️ No verificado: que 1.04 sea la regla de redondeo que quieres en todos los casos. Medio céntimo se redondea hacia arriba (half-up). Si tu contabilidad usa redondeo bancario, hay que cambiar `ROUND_HALF_UP` por `ROUND_HALF_EVEN`.
- ⚠️ No verificado: descuentos negativos o mayores de 100%, ni precios que lleguen como texto. No los he probado y el código no los valida.
- ⚠️ No verificado: `order_total` con muchas líneas. Sigue sumando `float` y solo redondea al final; no lo he tocado ni probado más allá del caso de una línea.
- No he usado pytest porque no está instalado. Los tests se ejecutan con `unittest`.
