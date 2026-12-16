## Pruebas de aceptación - Sprint 1

**Responsable:** Linderman Guerrero - Product Owner

### Objetivo

Verificar que el incremento desarrollado durante el Sprint 1
cumpla con los criterios de aceptación establecidos para las
historias HU01, HU02, HU03 y HU04.

### Datos de prueba

| Campo | Valor |
|---|---|
| Nombre | Cliente Prueba |
| Cédula | 123456789 |
| Celular | 3001234567 |
| Placa | ABC12D |
| Marca | Yamaha |
| Modelo | FZ 150 |
| Kilometraje | 15000 |
| Motivo de ingreso | Cambio de aceite |

Los datos utilizados son ficticios y tienen fines de prueba.

### HU01 - Registrar clientes

| ID | Caso de prueba | Resultado esperado | Estado |
|---|---|---|---|
| CP01 | Registrar un cliente con todos los datos | Registro exitoso y mensaje de confirmación | Aprobada |
| CP02 | Registrar un cliente sin nombre | Mensaje de error y registro rechazado | Aprobada |
| CP03 | Registrar un cliente sin cédula | Mensaje de error y registro rechazado | Aprobada |
| CP04 | Registrar un cliente sin celular | Mensaje de error y registro rechazado | Aprobada |
| CP05 | Cerrar y abrir el programa después del registro | Cliente almacenado correctamente en JSON | Aprobada |
| CP06 | Registrar un cliente sin conexión a internet | Funcionamiento correcto | Aprobada |

### HU02 - Registrar motocicletas

| ID | Caso de prueba | Resultado esperado | Estado |
|---|---|---|---|
| CP07 | Registrar una motocicleta con placa ABC12D y cliente existente | Registro exitoso y asociación correcta | Aprobada |
| CP08 | Registrar una motocicleta con placa ABC123 | Registro rechazado por formato incorrecto | Aprobada |
| CP09 | Registrar nuevamente la placa ABC12D | Registro rechazado por duplicidad | Aprobada |
| CP10 | Registrar abc12d después de registrar ABC12D | Registro rechazado por duplicidad | Aprobada |
| CP11 | Registrar una motocicleta con cliente inexistente | Registro rechazado con mensaje claro | Aprobada |
| CP12 | Registrar una placa válida en minúsculas, xyz34a | Almacenamiento como XYZ34A | Aprobada |
| CP13 | Cerrar y abrir el programa después del registro | Motocicleta y asociación conservadas en JSON | Aprobada |
| CP14 | Registrar una motocicleta sin internet | Funcionamiento correcto | Aprobada |

### HU03 - Crear órdenes de servicio

| ID | Caso de prueba | Resultado esperado | Estado |
|---|---|---|---|
| CP15 | Crear una orden para ABC12D con motivo de ingreso | Orden creada y asociada correctamente | Aprobada |
| CP16 | Crear una orden para una motocicleta inexistente | Registro rechazado con mensaje claro | Aprobada |
| CP17 | Crear una orden sin motivo de ingreso | Registro rechazado | Aprobada |
| CP18 | Consultar el estado inicial de la orden | Estado Recibida | Aprobada |
| CP19 | Verificar el identificador y fecha de ingreso | Identificador único y fecha actual | Fallida |
| CP20 | Crear una segunda orden | Identificador consecutivo y diferente | Aprobada |
| CP21 | Cerrar y abrir el programa | Órdenes conservadas en JSON | Aprobada |
| CP22 | Crear una orden sin internet | Funcionamiento correcto | Aprobada |

### HU04 - Consultar estado por placa

| ID | Caso de prueba | Resultado esperado | Estado |
|---|---|---|---|
| CP23 | Consultar la placa ABC12D | Mostrar el estado correspondiente | Aprobada |
| CP24 | Consultar una placa inexistente ZZZ99Z | Informar que la placa no existe | Fallida |
| CP25 | Consultar una placa inválida ABC123 | Informar que el formato es incorrecto | Aprobada |
| CP26 | Consultar una motocicleta registrada sin órdenes | Informar que no tiene órdenes registradas | Aprobada |
| CP27 | Consultar una motocicleta con varias órdenes | Mostrar la orden con el identificador más alto | Aprobada |
| CP28 | Consultar una orden después de reiniciar el programa | Mostrar la información conservada en JSON | Aprobada |
| CP29 | Consultar una orden sin internet | Funcionamiento correcto | Aprobada |

### Resumen de pruebas

| Indicador | Cantidad |
|---|---|
| Pruebas planificadas | 29 |
| Pruebas ejecutadas | 29 |
| Pruebas aprobadas | 27 |
| Pruebas fallidas | 2|
| Pruebas pendientes | 0 |

### Criterios de evaluación

- Pendiente: la prueba todavía no ha sido ejecutada.
- Aprobada: el resultado obtenido coincide con el esperado.
- Fallida: el resultado obtenido no cumple con lo esperado.

### Resultado de aceptación de historias

| Historia | Estado de aceptación |
|---|---|
| HU01 - Registrar clientes | Aceptada |
| HU02 - Registrar motocicletas | Aceptada |
| HU03 - Crear órdenes de servicio | Pendiente de corrección |
| HU04 - Consultar estado por placa | Pendiente de corrección |

### Observaciones de la primera validación

**Fecha:** 15 de diciembre de 2026

- CP19: El sistema solicita ingresar manualmente la fecha
  de ingreso en lugar de generarla automáticamente.
- CP24: El sistema informa que no existen órdenes para una
  motocicleta cuya placa no está registrada.

Se requiere corregir ambas incidencias y realizar una
segunda validación antes de aceptar HU03 y HU04.

### Segunda validación del incremento

**Fecha:** 15 de diciembre de 2026  
**Responsable:** Linderman Guerrero - Product Owner

Después de integrar las correcciones realizadas por el equipo
de desarrollo, se ejecutaron nuevamente los 29 casos de prueba
para verificar la solución de las incidencias y comprobar que
las demás funcionalidades continuaran funcionando correctamente.

### Verificación de incidencias

| ID | Historia | Resultado obtenido | Estado |
|---|---|---|---|
| CP19 | HU03 | La fecha de ingreso se genera automáticamente. | Resuelta |
| CP24 | HU04 | El sistema informa que la motocicleta no está registrada. | Resuelta |

### Evidencias de las correcciones

#### CP19 - Generación automática de la fecha de ingreso

![CP19](evidencias/cp19funcional.png)

#### CP24 - Consulta de placa inexistente

![CP24](evidencias/cp24funcional.png)

### Resultados por historia de usuario

| Historia | Ejecutadas | Aprobadas | Fallidas |
|---|---|---|---|
| HU01 | 6 | 6 | 0 |
| HU02 | 8 | 8 | 0 |
| HU03 | 8 | 8 | 0 |
| HU04 | 7 | 7 | 0 |
| Total | 29 | 29 | 0 |

### Comparación de resultados

| Indicador | Primera validación | Segunda validación |
|---|---|---|
| Pruebas ejecutadas | 29 | 29 |
| Pruebas aprobadas | 27 | 29 |
| Pruebas fallidas | 2 | 0 |
| Pruebas pendientes | 0 | 0 |
| Porcentaje de aprobación | 93,10 % | 100 % |

### Aceptación final de historias de usuario

| Historia | Estado de aceptación |
|---|---|
| HU01 - Registrar clientes | Aceptada |
| HU02 - Registrar motocicletas | Aceptada |
| HU03 - Crear órdenes de servicio | Aceptada |
| HU04 - Consultar estado por placa | Aceptada |

### Conclusión del Product Owner

La segunda validación se realizó de forma automatizada
sobre el commit `9ee58aa`, simulando la ausencia de
conexión a internet para los casos correspondientes.

Tras comprobar la resolución de las incidencias y obtener
29 resultados satisfactorios, se aceptan las cuatro
historias de usuario comprometidas en el Sprint 1.

El incremento queda preparado para su presentación
en la Sprint Review.