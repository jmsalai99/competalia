# Presupuesto y controles de uso de la API

En esta práctica la cuota local cuenta llamadas. Los importes de consola se refieren a consumo facturable. Anota por separado la alerta, el tope con bloqueo si está disponible y la cuota de solicitudes o tokens. Las cuentas de chat y los proyectos de API pueden tener facturación y accesos distintos.

## Si tienes un proyecto de prueba autorizado

| Proveedor | Dónde mirar | Qué debes verificar |
| --- | --- | --- |
| OpenAI API | Configuración de la organización → proyecto → Limits. | Alcance del límite mensual y si está activada la opción Enforce a hard limit. La alerta por sí sola deja pasar las peticiones. El bloqueo puede tardar en aplicarse. |
| Claude API | Claude Console → Spend limits → Workspace limits. | Espacio seleccionado y Monthly spend limit. Revisa las excepciones del espacio predeterminado y si tu modalidad de facturación permite ese control. |
| Gemini API | Google AI Studio → Spend → Monthly spend cap, cuando esté disponible. | Proyecto de prueba y tope mensual aplicable. La opción de proyecto es experimental y el retraso en el registro de consumos puede permitir exceso. Un presupuesto de Google Cloud de solo alertas no corta llamadas. |

Abre los ajustes con una cuenta autorizada. Identifica el proyecto o espacio, la moneda, el periodo y quién tiene permiso para modificarlo. Si el responsable ya aprobó un importe y te autorizó el cambio, guarda ese importe y vuelve a abrir la pantalla para verificarlo. Basta con documentar la configuración. Evita consumir crédito con la intención de alcanzar el límite. Deja fuera las claves, datos de facturación y capturas que los muestren.

## Si el acceso todavía está pendiente

Ejecuta python limite_local.py demo. Confirma la llamada al servidor local y que el segundo intento se detiene antes del envío. Anota cero llamadas facturables en la demostración y deja la comprobación de la consola como pendiente.

## Registro de práctica

| Proyecto o espacio de prueba | Alcance | Importe y moneda autorizados | Alerta o tope con bloqueo | Evidencia y responsable |
| --- | --- | --- | --- | --- |
| | | | | |

Cuando compares modelos con una API autorizada, conserva la misma muestra y regla de aceptación. Registra el consumo que devuelve cada llamada y multiplícalo por las tarifas de entrada y salida vigentes. Añade caché y herramientas si se facturan. Las respuestas archivadas del ZIP permiten comparar aciertos. Para comparar costes de API hacen falta mediciones de consumo de esa API.

## Documentación de los proveedores

- [OpenAI · Límites de gasto](https://developers.openai.com/api/docs/guides/spend-limits)
- [Anthropic · Límites por espacio de trabajo](https://platform.claude.com/docs/en/manage-claude/workspaces#workspace-limits)
- [Google · Topes de gasto de Gemini API](https://aistudio.google.com/docs/billing#spend-caps)
- [Google Cloud · Presupuestos y alertas](https://docs.cloud.google.com/billing/docs/how-to/budgets)
