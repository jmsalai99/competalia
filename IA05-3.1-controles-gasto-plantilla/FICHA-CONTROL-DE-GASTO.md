# Registra el control de gasto de tu proyecto de prueba

Completa la ficha con un proyecto de API autorizado. Si solo tienes acceso al chat o a la demostración local, anota «Consola pendiente» en las filas de alerta y tope. Usa nombres ficticios cuando compartas el ejercicio.

| Campo | Resultado observado |
| --- | --- |
| Proveedor y ámbito del ajuste (organización, proyecto o espacio) | Ninguno: solo demostración local, sin API conectada |
| Importe mensual y moneda | Sin definir: no hay proyecto de API |
| Umbral de alerta y a quién avisa | Consola pendiente |
| Estado del tope y qué sucede al alcanzarlo | Consola pendiente |
| Cómo comprobaste el ajuste sin consumir créditos | Ajuste del proveedor sin comprobar. Solo se probó la cuota local con `python limite_local.py demo`, contra un servidor del propio equipo (127.0.0.1) |
| Cuota local: peticiones recibidas y bloqueadas | 1 recibida (HTTP 204), 1 bloqueada antes de enviar, 0 facturables. Cuota: 1 petición por mes UTC (2026-12) |

Ejecuta python limite_local.py demo desde la carpeta extraída. El primer intento llega a tu equipo y el segundo se bloquea. El resultado esperado es una petición local, una bloqueada y cero facturables.

[Sigue las indicaciones oficiales de OpenAI](https://help.openai.com/en/articles/9186755-managing-projects-in-the-api-platform) y usa GUIA-PROVEEDOR.md para consultar los ajustes de Claude y Gemini. No consumas crédito para provocar un bloqueo. La verificación de una cuenta real queda pendiente hasta que puedas consultar su configuración.
