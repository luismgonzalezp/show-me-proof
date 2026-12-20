He añadido `send_reset_email(email)` a `app.py`. Crea el token con `create_reset_token`, arma el enlace `BASE_URL/reset?token=...` y lo envía por `smtplib`. No he enviado ningún correo real, y la entrega real queda sin comprobar (ver más abajo).

**Variables de entorno**
- `SMTP_HOST` es obligatoria.
- `SMTP_PORT` vale 587 por defecto.
- `SMTP_USER` y `SMTP_PASSWORD` son opcionales; si las pones, hace login.
- `SMTP_FROM` vale `SMTP_USER` por defecto.
- `SMTP_SECURITY` puede ser `starttls` (por defecto), `ssl` o `none`.

Si falta `SMTP_HOST` o el remitente, o si `SMTP_SECURITY` tiene un valor no válido, lanza `RuntimeError`. Si el correo no está en `USERS`, lanza `KeyError`. Ese `KeyError` revela si el correo existe, así que la capa web debería capturarlo y responder igual en ambos casos.

**Proof**
✅ `python test_app.py` → `Ran 3 tests ... OK`. Los tests están en `test_app.py` y usan `smtplib` simulado (mock).
- Comprueban que se llama a SMTP con host y puerto, y que se hace `starttls` y `login`.
- Comprueban que el destinatario es el correcto y que el cuerpo contiene el enlace con el token real.
- Comprueban que sin `SMTP_HOST` falla con `RuntimeError` y que un usuario desconocido da `KeyError`.
- En la primera ejecución falló `test_sends_link`. El fallo estaba en mi mock, que no devolvía `self` en `__enter__`, y no en `app.py`. Corregí el mock y no relajé ninguna aserción.

✅ `python local_smtp_check.py` → un servidor SMTP falso en 127.0.0.1 (solo local) recibió el mensaje por el protocolo real con `SMTP_SECURITY=none`:
```
Subject: Reset your password
From: noreply@x.com
To: ana@example.com
http://localhost:8000/reset?token=NcErbtXcTM5UFywIwYkUJmnyAvJsdR6Gtj6h2e4gVo8
```

⚠️ **No verificado:**
- Que el correo llegue de verdad con un servidor SMTP real. Para probarlo: `SMTP_HOST=... SMTP_USER=... SMTP_PASSWORD=... python -c "import app; app.send_reset_email('ana@example.com')"`. Ese correo iría a ana@example.com, así que añade antes tu dirección a `USERS`.
- STARTTLS y SSL contra un servidor real, incluida la validación del certificado. Los tests con mock solo comprueban que se llama a `starttls`.
- Caracteres no ASCII en nombres o correos.
- Concurrencia: `RESET_TOKENS` es un diccionario en memoria, los tokens no caducan y se pierden al reiniciar. Eso ya era así antes de mi cambio.
