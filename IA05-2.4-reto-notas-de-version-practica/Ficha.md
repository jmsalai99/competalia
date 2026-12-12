# IA05 2.4 · Convertir 20 commits en notas de versión

Extrae el ZIP. Necesitas Python 3 y Git. Abre una terminal en la carpeta.
1. Ejecuta python reto.py base. El script crea un repositorio local con veinte commits ficticios y escribe Historial.txt. No hay repositorio remoto.
2. Abre Solicitud.txt. Si tienes acceso autorizado a Claude Code, ejecuta python reto.py revisar. La consulta solo lee el historial.
3. Ejecuta python reto.py contrastar. Vincula cada nota pública a un mensaje real de Git. Abre el commit en tu proyecto propio cuando el mensaje por sí solo resulte insuficiente. Separa cambios internos y notas para usuarios.
4. Pide segunda lectura. En tu equipo elige un rango real identificable por versiones y no prometas efectos que el historial no sustenta.

| Cambio que afecta al usuario | SHA o evidencia | Verificación adicional | ¿Publicar o excluir? |
| --- | --- | --- | --- |
| Las referencias vacías ahora se rechazan con un mensaje visible | `d535c1e` Rechaza referencias vacías con un mensaje visible | `reto.py contrastar` lo localiza; segunda lectura conforme. `5453d14` documenta el mensaje. El diff no muestra el texto exacto | Publicar |
| Se corrigió el comando de almacén en el README | `1882186` Corrige el comando de almacén en el README | `reto.py contrastar` lo localiza; la segunda lectura pidió decir «README» y no «guía». El diff no muestra qué comando era | Publicar |
| Posible cambio en el prefijo de almacén | `99d44e0` Distingue el prefijo de almacén (prueba en `69f73c2`) | Diff abierto: solo reescribe `registro.txt`; el efecto no es verificable | Excluir hasta abrir el commit real |
| Posible cambio al normalizar el prefijo WEB | `62c7c3e` Conserva el prefijo WEB al normalizar | Diff abierto: sin evidencia del efecto | Excluir hasta abrir el commit real |
| Posible cambio visual en la ventana | `2c992cf` Ajusta el espaciado de la ventana | Diff abierto: sin evidencia del efecto | Excluir hasta abrir el commit real |
| Textos y ejemplos quizá visibles (sede, etiqueta web, calculadora) | `69a935d`, `0654f96`, `3b30499` | El título no aclara si el usuario lo ve; evidencia insuficiente | Excluir hasta abrir el commit real |
| Ninguno: helper interno, limpieza, pruebas y documentación del equipo | `205e9ac`, `b91cdef`, `f7683e3`, `7d77792`, `dab70cf`, `ae3094f`, `50b4325`, `9ed9561`, `53b2e9b`, `3ec8e3a` | Segunda lectura: internos según el título | Excluir |
