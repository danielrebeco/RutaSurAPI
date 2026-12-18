# Registro del apoyo recibido

El proyecto RutaSur fue desarrollado como parte de la Evaluación Sumativa 4, usando como base la guía, la rúbrica y el proyecto visto en clase.

La IA sirvió como apoyo específico y básico en tareas como:

- Revisar dudas sobre la estructura de Django REST Framework.
- Sugerir ejemplos simples de configuración de variables de entorno.
- Ayudar a ordenar ideas para la documentación.
- Revisar textos y explicar algunos errores encontrados durante el desarrollo.
- Apoyar en la preparación y revisión de las pruebas de la API.

La implementación principal, las decisiones técnicas, la configuración del entorno, los datos, las pruebas y el desarrollo del proyecto fueron realizados y revisados por el estudiante.

## Base del proyecto

- Guía de la Evaluación Sumativa 4 (caso RutaSur Fleet & Service).
- Rúbrica de evaluación.
- Proyecto visto en clase (`apiProject`, API de `Empleado`) como base de la estructura y del estilo del código.

## Diferencias con el código de clase

- **DELETE:** en `EmpleadoDetMix`, `delete` se llamaba a sí mismo (`self.delete`) y producía un ciclo infinito. Se usa `self.destroy`.
- **PUT:** las vistas `Empleado_detail` y `EmpleadoDetail` respondían 201. Al actualizar, ahora se responde 200.
- **Credenciales:** la clave secreta y la contraseña de MySQL se almacenan en el archivo `.env`.
- **PATCH:** agregado según lo solicitado por la guía.

## Verificación

La colección de Postman se ejecutó contra MySQL 8: 56 peticiones, todas con el código HTTP esperado.
