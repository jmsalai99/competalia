# Cinco preguntas para incorporarse a la imprenta

1. **¿Cómo arranco el programa?** Con Python 3.10 o posterior: python app.py 100.
2. **¿Cómo indico un plazo normal?** Añade --plazo normal. Para 100 copias se observan 50 EUR.
3. **¿Qué pasa si omito el plazo?** El ejemplo lo trata como urgente. Para 100 copias, se observan 70 EUR.
4. **¿Dónde se añade el recargo?** En presupuesto.py, dentro de calcular. Suma 2000 céntimos si plazo es urgente.
5. **¿Usa el lote la misma regla?** lote.py llama a la misma función calcular; python lote.py muestra 50 y 70 EUR.

Pendiente de negocio: antes de cambiar el valor por defecto, confirmar si se quiere conservar el recargo cuando el plazo se omite.
