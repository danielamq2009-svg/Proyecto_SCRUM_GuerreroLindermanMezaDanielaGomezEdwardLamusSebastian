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
| CP01 | Registrar un cliente con todos los datos | Registro exitoso y mensaje de confirmación | Pendiente |
| CP02 | Registrar un cliente sin nombre | Mensaje de error y registro rechazado | Pendiente |
| CP03 | Registrar un cliente sin cédula | Mensaje de error y registro rechazado | Pendiente |
| CP04 | Registrar un cliente sin celular | Mensaje de error y registro rechazado | Pendiente |
| CP05 | Cerrar y abrir el programa después del registro | Cliente almacenado correctamente en JSON | Pendiente |
| CP06 | Registrar un cliente sin conexión a internet | Funcionamiento correcto | Pendiente |

### HU02 - Registrar motocicletas

| ID | Caso de prueba | Resultado esperado | Estado |
|---|---|---|---|
| CP07 | Registrar una motocicleta con placa ABC12D y cliente existente | Registro exitoso y asociación correcta | Pendiente |
| CP08 | Registrar una motocicleta con placa ABC123 | Registro rechazado por formato incorrecto | Pendiente |
| CP09 | Registrar nuevamente la placa ABC12D | Registro rechazado por duplicidad | Pendiente |
| CP10 | Registrar abc12d después de registrar ABC12D | Registro rechazado por duplicidad | Pendiente |
| CP11 | Registrar una motocicleta con cliente inexistente | Registro rechazado con mensaje claro | Pendiente |
| CP12 | Registrar una placa válida en minúsculas, xyz34a | Almacenamiento como XYZ34A | Pendiente |
| CP13 | Cerrar y abrir el programa después del registro | Motocicleta y asociación conservadas en JSON | Pendiente |
| CP14 | Registrar una motocicleta sin internet | Funcionamiento correcto | Pendiente |

### HU03 - Crear órdenes de servicio

| ID | Caso de prueba | Resultado esperado | Estado |
|---|---|---|---|
| CP15 | Crear una orden para ABC12D con motivo de ingreso | Orden creada y asociada correctamente | Pendiente |
| CP16 | Crear una orden para una motocicleta inexistente | Registro rechazado con mensaje claro | Pendiente |
| CP17 | Crear una orden sin motivo de ingreso | Registro rechazado | Pendiente |
| CP18 | Consultar el estado inicial de la orden | Estado Recibida | Pendiente |
| CP19 | Verificar el identificador y fecha de ingreso | Identificador único y fecha actual | Pendiente |
| CP20 | Crear una segunda orden | Identificador consecutivo y diferente | Pendiente |
| CP21 | Cerrar y abrir el programa | Órdenes conservadas en JSON | Pendiente |
| CP22 | Crear una orden sin internet | Funcionamiento correcto | Pendiente |

### HU04 - Consultar estado por placa

| ID | Caso de prueba | Resultado esperado | Estado |
|---|---|---|---|
| CP23 | Consultar la placa ABC12D | Mostrar el estado correspondiente | Pendiente |
| CP24 | Consultar una placa inexistente ZZZ99Z | Informar que la placa no existe | Pendiente |
| CP25 | Consultar una placa inválida ABC123 | Informar que el formato es incorrecto | Pendiente |
| CP26 | Consultar una motocicleta registrada sin órdenes | Informar que no tiene órdenes registradas | Pendiente |
| CP27 | Consultar una motocicleta con varias órdenes | Mostrar la orden con el identificador más alto | Pendiente |
| CP28 | Consultar una orden después de reiniciar el programa | Mostrar la información conservada en JSON | Pendiente |
| CP29 | Consultar una orden sin internet | Funcionamiento correcto | Pendiente |

### Resumen de pruebas

| Indicador | Cantidad |
|---|---|
| Pruebas planificadas | 29 |
| Pruebas ejecutadas | 0 |
| Pruebas aprobadas | 0 |
| Pruebas rechazadas | 0 |
| Pruebas pendientes | 29 |

### Criterios de evaluación

- Pendiente: la prueba todavía no ha sido ejecutada.
- Aprobada: el resultado obtenido coincide con el esperado.
- Rechazada: el resultado obtenido no cumple con lo esperado.

### Resultado de aceptación de historias

| Historia | Estado de aceptación |
|---|---|
| HU01 - Registrar clientes | Pendiente |
| HU02 - Registrar motocicletas | Pendiente |
| HU03 - Crear órdenes de servicio | Pendiente |
| HU04 - Consultar estado por placa | Pendiente |