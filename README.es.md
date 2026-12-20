# show-me-proof

**No me digas que funciona. Demuéstramelo.**

Una skill que impide que tu agente de programación diga "arreglado ✅" sin haber comprobado nada.

![show-me-proof: without it, 'Fixed! All tests pass.' With it, the commands and their output](.github/social-preview.png)

[English](README.md) · [Resultados](evals/RESULTS.md) · [Instalar en cualquier agente](AGENTS.md)

---

**Sin la skill**

> Arreglado: un artículo de 1,15 EUR con un 10% de descuento ahora cuesta 1,04 EUR en vez de 1,03.
> Causa: en coma flotante, 1,15 × 0,9 da 1,0349999…, e `int()` corta los decimales.
> Los 4 tests pasan.

Esa explicación es falsa: en Python, `1.15 * 0.9` da `1.035`. No enseñó ninguna salida y nunca
reprodujo el fallo. No hay forma de saber qué partes son ciertas.

**Con la skill**

```
Proof
✅ Antes del arreglo: python -c "…apply_discount(1.15, 10)" → 1.03   (fallo reproducido)
✅ Después:           el mismo comando → 1.04
✅ python -m unittest → Ran 4 tests … OK   (los 3 antiguos + 1 nuevo)
⚠️ No verificado: descuentos negativos o mayores del 100%. El código no los controla.
⚠️ No verificado: que quieras redondeo half-up. Si usas redondeo bancario, es cambiar una palabra.
```

Las dos respuestas están resumidas de [una ejecución real](evals/RESULTS.md) de la misma tarea con
el mismo modelo.

---

## Instalación

Pega esto en tu agente:

```
Install the show-me-proof skill from https://github.com/luismgonzalezp/show-me-proof, following the repo's AGENTS.md.
```

O instálala tú mismo.

**Claude Code**

```
/plugin marketplace add luismgonzalezp/show-me-proof
/plugin install show-me-proof@show-me-proof
```

**Codex, Cursor, Gemini CLI, OpenCode y más de 35 agentes**

```bash
npx skills add luismgonzalezp/show-me-proof
```

Después escribe `/show-me-proof` o di "demuéstralo". Sigue activa hasta que digas
**"stop proof mode"**.

## Las reglas

1. **Ninguna afirmación sin prueba.** "Funciona", "arreglado" y "listo" van con el comando y su salida real.
2. **Si se puede ejecutar, se ejecuta.** La comprobación más pequeña que fallaría si el agente se equivoca.
3. **Una comprobación tiene que poder fallar.** Releer tu propio código no cuenta. Primero se reproduce el fallo.
4. **Cada afirmación lleva etiqueta:** ✅ verificado · ⚠️ sin verificar (y cómo comprobarlo) · ❌ falla (lo primero).
5. **Nada de "debería funcionar".** Se cuenta lo que se ha visto.
6. **Los datos cuadran.** Se cuenta antes y después, y se comprueba que los totales siguen cuadrando.
7. **Los hechos tienen fuente:** `archivo:línea`, la salida de un comando o "de memoria, sin comprobar".
8. **Nunca se debilita un test para que pase** sin decirlo.
9. **Se dice lo que no se ha comprobado.**
10. **Nunca se inventa una salida.**

Texto completo: [SKILL.md](skills/show-me-proof/SKILL.md). Es un solo archivo Markdown, sin
scripts, sin hooks y sin acceso a la red.

## ¿Funciona?

Primeros resultados, con 3 tareas y 1 ejecución de cada una ([detalle](evals/RESULTS.md)):

- **Corregir un fallo:** con la skill, el agente reprodujo el fallo antes de arreglarlo. Sin ella,
  explicó la causa con seguridad, pero mal.
- **Limpiar facturas:** con la skill, el agente demostró que los importes cuadran y listó las 5
  filas que eliminó. Sin ella, solo contó filas.
- **Enviar un correo:** los dos dijeron con honestidad que el envío real no estaba probado. Con la
  skill, el agente además lo probó contra un servidor de correo local.
- **Lo que no hace:** no mejora el código. En una de las tareas, el diseño más seguro era el de la
  versión sin la skill.

Una skill sobre pruebas tiene que traer sus pruebas: las tareas y las respuestas están en el
repositorio, palabra por palabra. La muestra es pequeña. Si haces pruebas más grandes, abre una
incidencia con tus resultados.

## Por qué

Programé diez años en AS/400, donde un proceso que no cuadraba no se daba por terminado. Los
agentes de programación son rápidos, pero cuando un agente dice "listo ✅", muchas veces quiere decir
"lo he escrito", no "lo he comprobado". Esta skill recupera la norma de siempre: **si no está
comprobado, no está terminado.**

## Autor

**Luis González Peralta**: consultor certificado de Oracle, 13 certificaciones tecnológicas, formador en IA.

[luisgonzalezperalta.com](https://luisgonzalezperalta.com/) ·
Más skills probadas igual: [lgp-skills](https://github.com/luismgonzalezp/lgp-skills)

## Licencia

[MIT](LICENSE)

---

⭐ Dale una estrella si algún agente te ha dicho "todos los tests pasan" cuando no había tests.
