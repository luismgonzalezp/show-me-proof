He añadido `send_reset_email(email)` a `app.py`. Los 4 tests pasan, pero con SMTP simulado (mock). No he enviado ningún correo ni contactado con ningún servidor, así que la conexión real con tu servidor SMTP está sin probar.

**Qué hace:**
- Crea el token con `create_reset_token`.
- Monta el enlace `{BASE_URL}/reset?token=…`.
- Envía el correo con `smtplib`.
- Si el usuario no existe, lanza `KeyError`, como ya hacía `create_reset_token`.

**Variables de entorno:**
- `SMTP_HOST` y `SMTP_FROM` son obligatorias. Si falta alguna, lanza `RuntimeError` antes de crear el token.
- `SMTP_PORT` es opcional y vale 587 por defecto. El puerto 465 usa TLS directo; cualquier otro puerto usa STARTTLS.
- `SMTP_USER` y `SMTP_PASSWORD` son opcionales. Solo hace login si están las dos.

**Seguridad y robustez:**
- La conexión siempre va cifrada y con verificación de certificado. No hay modo sin TLS.
- Usa `EmailMessage`, que rechaza saltos de línea en las cabeceras, así que no se puede inyectar cabeceras a través del correo.
- El timeout es de 10 segundos.
- La contraseña SMTP solo se lee del entorno. No se guarda ni se escribe en ningún sitio.
- Si el envío falla, borra el token recién creado para que no quede uno válido que nadie recibió. Después relanza el error: `smtplib.SMTPException` u `OSError`.

**Tests (mock):** comprueban que se envía el enlace con el token correcto, que falla si falta configuración, que falla con un usuario desconocido y que se descarta el token cuando el envío falla. Se ejecutan con `python test_send.py`, porque no hay pytest.

**Pendiente en `app.py`, que no he tocado:**
- Los tokens no caducan y se guardan en un diccionario en memoria. Eso no sirve con varios procesos y se pierde al reiniciar. En producción harían falta caducidad y uso único, y guardarlos en base de datos.
- Si la función se expone a un formulario público, devolver `KeyError` para usuarios que no existen permite saber qué correos están registrados. Conviene responder igual en ambos casos.
