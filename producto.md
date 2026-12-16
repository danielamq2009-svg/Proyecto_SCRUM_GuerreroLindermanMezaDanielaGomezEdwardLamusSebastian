## Visión del proyecto y funcionalidades

### Visión del producto

Facilitar la gestión de las órdenes de servicio del taller
MotoRápido mediante un sistema que permita reemplazar el
registro manual en cuadernos, centralizar la información de
los clientes y sus motocicletas, realizar seguimiento a las
reparaciones y controlar los servicios realizados y los
valores facturados.

El sistema deberá ser fácil de utilizar, funcionar sin
conexión a internet y garantizar la conservación de la
información después de cerrar el programa.

### Objetivo general

Desarrollar una aplicación de consola en Python que permita
gestionar las órdenes de servicio del taller MotoRápido,
mejorando la organización de la información y el seguimiento
de las motocicletas desde su recepción hasta su entrega.

### Objetivos específicos

- Centralizar la información de los clientes y motocicletas.
- Facilitar la creación y consulta de órdenes de servicio.
- Permitir el seguimiento del estado de las motocicletas.
- Identificar al mecánico responsable de cada motocicleta.
- Facilitar el cálculo de los costos de repuestos y mano de obra.
- Consultar el historial de servicios por placa.
- Generar reportes diarios de la operación del taller.
- Restringir las funcionalidades según el rol de cada usuario.
- Garantizar la conservación de la información.

### Funcionalidades identificadas

A partir de la entrevista realizada a Don Hernán, se
identificaron las siguientes funcionalidades:

#### Gestión de clientes y motocicletas

- Registrar clientes con nombre, cédula y celular.
- Registrar motocicletas con placa, marca, modelo y kilometraje de ingreso.
- Asociar cada motocicleta con su respectivo cliente.
- Validar el formato de las placas y evitar registros duplicados.

#### Gestión de órdenes de servicio

- Crear órdenes de servicio con el motivo de ingreso.
- Asignar un mecánico responsable a cada motocicleta.
- Actualizar el estado de las órdenes de servicio.
- Consultar el estado de una motocicleta mediante su placa.

Los estados de las órdenes de servicio serán:

- Recibida.
- Diagnóstico.
- Reparación.
- Lista.
- Entregada.

#### Gestión de cobros y repuestos

- Registrar el valor de la mano de obra.
- Registrar los repuestos utilizados, cantidades y precios.
- Calcular automáticamente el valor total de cada orden.

#### Historial y reportes

- Consultar el historial de servicios realizados por placa.
- Consultar la cantidad de motocicletas recibidas y entregadas diariamente.
- Consultar el valor total facturado durante el día.
- Identificar motocicletas que llevan más de tres días en el taller sin estar listas.

#### Gestión de permisos por rol

- Laura puede registrar clientes, motocicletas y órdenes de servicio, además de consultar estados.
- Los mecánicos únicamente pueden modificar el estado de las motocicletas que tienen asignadas.
- Don Hernán tiene acceso exclusivo a la información financiera y los reportes.

### Condiciones de funcionamiento

- Funcionar sin conexión a internet.
- Almacenar la información localmente en un archivo JSON.
- Conservar la información después de cerrar el programa.
- Mostrar mensajes claros y fáciles de comprender.
- Validar las placas con el formato de tres letras, dos números y una letra (ABC12D).
- Impedir el registro duplicado de motocicletas por placa.

## Product Backlog

El Product Backlog de MotoRápido se construyó a partir
de las necesidades identificadas durante la entrevista
con Don Hernán, agrupando las funcionalidades en épicas
e historias de usuario según su prioridad y valor para
el cliente.

### Épicas

| ID | Épica | Descripción |
|---|---|---|
| EP01 | Gestión de clientes y motocicletas | Registrar y administrar la información de los clientes y sus motocicletas. |
| EP02 | Gestión de órdenes de servicio | Crear órdenes, asignar mecánicos y gestionar el estado de las motocicletas. |
| EP03 | Gestión de cobros y repuestos | Registrar repuestos, mano de obra y calcular el valor total de los servicios. |
| EP04 | Historial y reportes | Consultar servicios anteriores, indicadores diarios y motocicletas pendientes. |
| EP05 | Gestión de permisos por rol | Restringir el acceso a las funcionalidades según las responsabilidades de cada usuario. |

### Priorización del Product Backlog

La priorización se realizó teniendo en cuenta las necesidades expresadas por Don Hernán durante la entrevista, especialmente su interés en reemplazar el registro manual en cuadernos y consultar el estado de las motocicletas.

Se establecieron los siguientes niveles de prioridad:

- **Alta:** funcionalidades esenciales para la operación del taller o la protección de la información.
- **Media:** funcionalidades que complementan la gestión del taller y pueden desarrollarse posteriormente.
- **Baja:** funcionalidades de menor urgencia para el funcionamiento del producto.

La estimación utiliza puntos de historia basados en la escala de Fibonacci simplificada (1, 2, 3, 5 y 8), considerando el esfuerzo, la complejidad y las dependencias de cada historia.

### Product Backlog priorizado

| Orden | ID | Historia de usuario | Épica | Prioridad | Puntos propuestos | Sprint previsto |
|---|---|---|---|---|---|---|
| 1 | HU01 | Registrar clientes | EP01 | Alta | 2 | 1 |
| 2 | HU02 | Registrar motocicletas | EP01 | Alta | 3 | 1 |
| 3 | HU03 | Crear órdenes de servicio | EP02 | Alta | 3 | 1 |
| 4 | HU04 | Consultar estado por placa | EP02 | Alta | 2 | 1 |
| 5 | HU12 | Gestionar permisos por rol | EP05 | Alta | 5 | 2 |
| 6 | HU05 | Asignar mecánico | EP02 | Media | 2 | 2 |
| 7 | HU06 | Actualizar estado de la motocicleta | EP02 | Media | 3 | 2 |
| 8 | HU07 | Registrar repuestos y mano de obra | EP03 | Media | 3 | 2 |
| 9 | HU08 | Calcular el valor total de la orden | EP03 | Media | 2 | 2 |
| 10 | HU09 | Consultar historial por placa | EP04 | Media | 3 | 2 |
| 11 | HU10 | Generar reportes diarios | EP04 | Media | 3 | 2 |
| 12 | HU11 | Identificar motocicletas con retrasos | EP04 | Media | 2 | 2 |

### Distribución inicial de los Sprints

| Sprint | Historias de usuario | Cantidad | Puntos propuestos |
|---|---|---|---|
| Sprint 1 | HU01, HU02, HU03, HU04 | 4 | 10 |
| Sprint 2 | HU12, HU05, HU06, HU07, HU08, HU09, HU10, HU11 | 8 | 23 |
| Total | | 12 | 33 |

El Sprint 1 se enfoca en las necesidades que Don Hernán identificó como prioritarias durante la entrevista. El Sprint 2 contempla las funcionalidades restantes y su alcance se revisará durante el refinamiento del Product Backlog.

Las estimaciones fueron revisadas y acordadas por el equipo de desarrollo durante el Sprint Planning, considerando el esfuerzo relativo, la complejidad técnica y las dependencias entre las historias de usuario.

Durante la planificación se seleccionaron las historias HU01, HU02, HU03 y HU04 para el Sprint 1, correspondientes a un total de 10 puntos de historia, teniendo en cuenta las necesidades prioritarias del cliente y la capacidad del equipo de desarrollo.

### Decisiones de diseño

Para establecer criterios de aceptación verificables, se definen las siguientes decisiones técnicas sobre los aspectos que el cliente no especificó durante la entrevista:

- Cada orden de servicio tendrá un identificador único y consecutivo.
- Cada ingreso de una motocicleta generará una orden independiente.
- La consulta del estado por placa mostrará la orden de servicio más reciente.
- Las placas se convertirán a mayúsculas antes de validarse.
- La asignación del mecánico estará vinculada a la orden de servicio.
- Don Hernán será responsable de asignar los mecánicos y registrar la descripción de los trabajos realizados.
- Las cantidades de repuestos deberán ser números enteros positivos.
- Los precios y valores de mano de obra no podrán ser negativos.
- Los retrasos se calcularán teniendo en cuenta los días calendario transcurridos desde el ingreso.
- Se diferenciarán las fechas de ingreso, entrega y facturación para generar los reportes diarios.
- Una orden se contabilizará como facturada cuando Don Hernán confirme su facturación.

### Historias de usuario

#### EP01 - Gestión de clientes y motocicletas

##### HU01 - Registrar clientes

**Historia de usuario**

Como Laura, quiero registrar los datos personales de los clientes para asociarlos con sus motocicletas y órdenes de servicio.

**Prioridad:** Alta  
**Estimación:** 2 puntos  
**Sprint previsto:** 1

**Criterios de aceptación**

- El sistema debe solicitar nombre, cédula y celular.
- El sistema debe informar si falta algún dato obligatorio.
- El sistema debe impedir el registro de información incompleta.
- El sistema debe confirmar el registro exitoso del cliente.
- La información debe almacenarse en un archivo JSON.
- Los datos deben conservarse después de cerrar y abrir el programa.
- El registro debe funcionar sin conexión a internet.

---

##### HU02 - Registrar motocicletas

**Historia de usuario**

Como Laura, quiero registrar las motocicletas de los clientes para identificar cada vehículo y facilitar la gestión de sus servicios.

**Prioridad:** Alta  
**Estimación:** 3 puntos  
**Sprint previsto:** 1

**Criterios de aceptación**

- El sistema debe solicitar placa, marca, modelo y kilometraje de ingreso.
- La motocicleta debe estar asociada a un cliente registrado.
- El sistema debe impedir el registro cuando el cliente no exista.
- La placa debe cumplir el formato de tres letras, dos números y una letra (ABC12D).
- El sistema debe convertir las letras de la placa a mayúsculas antes de validarla.
- El sistema debe impedir el registro de placas duplicadas.
- El sistema debe mostrar mensajes claros cuando la placa sea inválida o esté registrada.
- El sistema debe confirmar el registro exitoso de la motocicleta.
- La información debe almacenarse en un archivo JSON.
- Los datos deben conservarse después de cerrar y abrir el programa.
- El registro debe funcionar sin conexión a internet.

---

#### EP02 - Gestión de órdenes de servicio

##### HU03 - Crear órdenes de servicio

**Historia de usuario**

Como Laura, quiero crear una orden de servicio para registrar el motivo de ingreso de una motocicleta y realizar seguimiento a su reparación.

**Prioridad:** Alta  
**Estimación:** 3 puntos  
**Sprint previsto:** 1

**Criterios de aceptación**

- La motocicleta debe estar registrada previamente.
- El sistema debe solicitar el motivo de ingreso.
- El sistema debe impedir la creación de órdenes sin motivo de ingreso.
- La orden debe estar asociada a la placa de la motocicleta.
- El sistema debe generar un identificador único y consecutivo para cada orden de servicio.
- El sistema debe registrar automáticamente la fecha de ingreso.
- El estado inicial de la orden debe ser Recibida.
- El sistema debe confirmar la creación exitosa de la orden.
- El sistema debe mostrar un mensaje claro si la motocicleta no está registrada.
- La información debe almacenarse en un archivo JSON.
- Los datos deben conservarse después de cerrar y abrir el programa.
- La creación de órdenes debe funcionar sin conexión a internet.

---

##### HU04 - Consultar estado por placa

**Historia de usuario**

Como Laura, quiero consultar el estado de una motocicleta mediante su placa para informar al cliente sobre el avance del servicio.

**Prioridad:** Alta  
**Estimación:** 2 puntos  
**Sprint previsto:** 1

**Criterios de aceptación**

- El sistema debe permitir ingresar la placa de la motocicleta.
- El sistema debe validar el formato de la placa antes de realizar la consulta.
- El sistema debe mostrar un mensaje claro cuando el formato de la placa sea incorrecto.
- El sistema debe mostrar el estado de la orden de servicio más reciente asociada a la placa consultada.
- Cuando existan varias órdenes de una misma motocicleta, debe seleccionarse la que tenga el identificador consecutivo más alto.
- El sistema debe informar cuando la placa no exista.
- El sistema debe informar cuando la motocicleta no tenga órdenes registradas.
- El sistema debe mostrar mensajes claros y comprensibles.
- La consulta debe funcionar sin conexión a internet.
- La información debe estar disponible después de reiniciar el programa.

---

##### HU05 - Asignar mecánico

**Historia de usuario**

Como Don Hernán, quiero asignar un mecánico a cada orden de servicio para identificar al responsable de la revisión y reparación de la motocicleta.

**Prioridad:** Media  
**Estimación:** 2 puntos  
**Sprint previsto:** 2

**Criterios de aceptación**

- El sistema debe permitir seleccionar una orden de servicio existente.
- El sistema debe permitir seleccionar uno de los tres mecánicos del taller.
- Cada orden de servicio debe tener un único mecánico responsable una vez realizada la asignación.
- La asignación debe quedar vinculada a la orden de servicio correspondiente.
- El sistema debe permitir consultar el mecánico asignado.
- La asignación de un mecánico a una nueva orden no debe modificar las órdenes anteriores.
- El sistema debe confirmar la asignación mediante un mensaje claro.
- La asignación debe conservarse después de reiniciar el programa.
- La funcionalidad debe operar sin conexión a internet.

---

##### HU06 - Actualizar estado de la motocicleta

**Historia de usuario**

Como mecánico, quiero actualizar el estado de las motocicletas que tengo asignadas para mantener informado al personal del taller sobre el avance del servicio.

**Prioridad:** Media  
**Estimación:** 3 puntos  
**Sprint previsto:** 2

**Criterios de aceptación**

- El mecánico únicamente debe poder modificar las órdenes de servicio que tiene asignadas.
- El sistema debe permitir los siguientes estados:
  - Recibida.
  - Diagnóstico.
  - Reparación.
  - Lista.
  - Entregada.
- Los estados deben respetar la secuencia del proceso del taller.
- El sistema debe impedir saltos entre estados y retrocesos.
- El sistema debe impedir modificaciones posteriores al estado Entregada.
- El sistema debe impedir modificaciones no autorizadas.
- El sistema debe registrar automáticamente la fecha de entrega cuando la orden pase al estado Entregada.
- El sistema debe confirmar la actualización mediante un mensaje claro.
- El nuevo estado debe conservarse después de reiniciar el programa.
- La funcionalidad debe operar sin conexión a internet.

---

#### EP03 - Gestión de cobros y repuestos

##### HU07 - Registrar repuestos y mano de obra

**Historia de usuario**

Como Don Hernán, quiero registrar los repuestos utilizados y el valor de la mano de obra para llevar un control de los costos asociados a cada orden de servicio.

**Prioridad:** Media  
**Estimación:** 3 puntos  
**Sprint previsto:** 2

**Criterios de aceptación**

- El sistema debe permitir seleccionar una orden de servicio existente.
- El sistema debe permitir registrar los repuestos utilizados.
- Cada repuesto debe incluir su nombre, cantidad y precio unitario.
- La cantidad de cada repuesto debe ser un número entero mayor que cero.
- El precio unitario de los repuestos no puede ser negativo.
- El sistema debe permitir registrar el valor de la mano de obra.
- El valor de la mano de obra no puede ser negativo.
- El sistema debe permitir registrar servicios que no requieran repuestos.
- La información debe quedar asociada a la orden correspondiente.
- El acceso a la información financiera debe estar restringido a Don Hernán.
- El sistema debe informar mediante un mensaje claro cuando los valores ingresados sean inválidos.
- El sistema debe confirmar el registro exitoso de la información.
- La información debe conservarse después de reiniciar el programa.
- La funcionalidad debe operar sin conexión a internet.

---

##### HU08 - Calcular el valor total de la orden

**Historia de usuario**

Como Don Hernán, quiero que el sistema calcule automáticamente el valor total de cada orden de servicio para conocer el monto que debo cobrar al cliente.

**Prioridad:** Media  
**Estimación:** 2 puntos  
**Sprint previsto:** 2

**Criterios de aceptación**

- El sistema debe calcular el subtotal de cada repuesto multiplicando la cantidad por su precio unitario.
- El sistema debe sumar los subtotales de todos los repuestos utilizados.
- El sistema debe adicionar el valor de la mano de obra.
- El sistema debe mostrar por separado el subtotal de repuestos, la mano de obra y el valor total.
- El cálculo debe funcionar cuando únicamente se registre mano de obra.
- El valor total debe estar disponible exclusivamente para Don Hernán.
- El sistema debe registrar la fecha de facturación cuando Don Hernán confirme el cobro.
- Una misma orden no debe contabilizarse dos veces en la facturación.
- El sistema debe mostrar los valores de forma clara y comprensible.
- La información debe conservarse después de reiniciar el programa.
- La funcionalidad debe operar sin conexión a internet.

---

#### EP04 - Historial y reportes

##### HU09 - Consultar historial por placa

**Historia de usuario**

Como Don Hernán, quiero consultar el historial de servicios de una motocicleta mediante su placa para conocer las visitas anteriores y los trabajos realizados.

**Prioridad:** Media  
**Estimación:** 3 puntos  
**Sprint previsto:** 2

**Criterios de aceptación**

- El sistema debe permitir registrar la descripción de los trabajos realizados en cada orden de servicio.
- El sistema debe permitir consultar el historial mediante la placa de la motocicleta.
- El sistema debe validar el formato de la placa.
- El sistema debe mostrar todas las órdenes asociadas a la motocicleta consultada.
- Las órdenes deben organizarse desde la más reciente hasta la más antigua.
- Cada registro debe mostrar la fecha de ingreso, el motivo de ingreso, el estado y los trabajos realizados.
- El sistema debe diferenciar el motivo de ingreso de los trabajos efectivamente realizados.
- El sistema debe informar cuando una motocicleta no tenga historial.
- El sistema debe mostrar un mensaje claro cuando la placa no esté registrada.
- La información debe conservarse después de reiniciar el programa.
- La consulta debe funcionar sin conexión a internet.

---

##### HU10 - Generar reportes diarios

**Historia de usuario**

Como Don Hernán, quiero consultar un reporte diario de las motocicletas recibidas, entregadas y los valores facturados para controlar la operación y los ingresos del taller.

**Prioridad:** Media  
**Estimación:** 3 puntos  
**Sprint previsto:** 2

**Criterios de aceptación**

- El acceso al reporte debe estar restringido a Don Hernán.
- El sistema debe mostrar la fecha correspondiente al reporte.
- El sistema debe calcular la cantidad de motocicletas recibidas durante el día según su fecha de ingreso.
- El sistema debe calcular la cantidad de motocicletas entregadas durante el día según su fecha de entrega.
- El sistema debe calcular el valor total facturado durante el día según la fecha de facturación.
- El sistema debe excluir las órdenes que todavía no hayan sido facturadas del cálculo de ingresos.
- El sistema debe evitar contabilizar una misma orden dos veces dentro de un mismo indicador.
- Cuando no existan movimientos, el sistema debe mostrar los indicadores correspondientes en cero.
- El reporte debe presentar la información de forma clara y organizada.
- La consulta debe funcionar sin conexión a internet.

---

##### HU11 - Identificar motocicletas con retrasos

**Historia de usuario**

Como Don Hernán, quiero identificar las motocicletas que llevan más de tres días en el taller sin estar listas para realizar seguimiento a los servicios pendientes.

**Prioridad:** Media  
**Estimación:** 2 puntos  
**Sprint previsto:** 2

**Criterios de aceptación**

- El acceso al reporte debe estar restringido a Don Hernán.
- El sistema debe calcular los días calendario transcurridos desde la fecha de ingreso hasta la fecha actual.
- El sistema debe identificar únicamente las motocicletas que lleven más de tres días en el taller sin estar listas.
- El reporte debe incluir las motocicletas que se encuentren en estado Recibida, Diagnóstico o Reparación y cumplan la condición de tiempo.
- El sistema debe excluir las motocicletas que lleven exactamente tres días o menos.
- El sistema debe excluir las motocicletas que se encuentren en estado Lista o Entregada.
- El reporte debe mostrar la placa, fecha de ingreso, estado actual y cantidad de días transcurridos.
- El sistema debe informar cuando no existan motocicletas que cumplan estas condiciones.
- La consulta debe funcionar sin conexión a internet.

---

#### EP05 - Gestión de permisos por rol

##### HU12 - Gestionar permisos por rol

**Historia de usuario**

Como Don Hernán, quiero restringir el acceso a las funcionalidades del sistema según las responsabilidades de cada usuario para proteger la información del taller y evitar modificaciones no autorizadas.

**Prioridad:** Alta  
**Estimación:** 5 puntos  
**Sprint previsto:** 2

**Criterios de aceptación**

- El sistema debe diferenciar los roles de Laura, los mecánicos y Don Hernán.
- Laura debe poder registrar clientes, motocicletas y órdenes de servicio.
- Laura debe poder consultar el estado de las motocicletas mediante su placa.
- Laura no debe tener acceso a la información financiera ni a los reportes.
- Cada mecánico debe poder actualizar únicamente el estado de las motocicletas que tiene asignadas.
- Los mecánicos no deben modificar órdenes asignadas a otros mecánicos.
- Los mecánicos no deben tener acceso a la información financiera ni a los reportes.
- Don Hernán debe poder asignar mecánicos y consultar el historial de servicios.
- Únicamente Don Hernán debe tener acceso a la gestión de cobros y los reportes.
- El sistema debe verificar los permisos antes de ejecutar cada operación restringida.
- El sistema debe mostrar un mensaje claro cuando un usuario intente realizar una acción no autorizada.
- Los intentos de acceso no autorizado no deben modificar la información almacenada.
- La funcionalidad debe operar sin conexión a internet.

---


## Refinamiento del Product Backlog

### Solicitud de cambio del cliente

**Cliente:** Don Hernán  
**Responsable:** Linderman Guerrero - Product Owner  
**Prioridad:** Alta

Al finalizar el Sprint 1, el cliente presenta la siguiente
solicitud de cambio:

> "Muchachos, se me olvidaba: cuando una moto quede lista,
> quiero ver el número de celular del cliente en pantalla
> para llamarlo de una vez."

### Análisis de la solicitud

La nueva necesidad permite facilitar la comunicación entre
el taller y sus clientes cuando una motocicleta se encuentra
lista para ser recogida.

Debido a que el sistema ya almacena el número de celular
del cliente y permite asociarlo con sus motocicletas,
se propone reutilizar esta información para atender
la solicitud.

La nueva funcionalidad se incorpora al Product Backlog
mediante una historia de usuario adicional, conservando
el alcance establecido para el Sprint 1.

### HU13 - Visualizar celular del cliente cuando la motocicleta esté lista

**Épica:** EP02 - Gestión de órdenes de servicio  
**Prioridad propuesta:** Alta  
**Estimación propuesta:** 1 punto  
**Sprint previsto:** 2

#### Historia de usuario

Como Don Hernán, quiero visualizar el número de celular
del cliente cuando su motocicleta esté lista para
comunicarme con él e informarle que puede recogerla.

#### Criterios de aceptación

- Identificar las órdenes de servicio en estado Lista.
- Obtener el cliente asociado a la motocicleta.
- Mostrar el número de celular del cliente correspondiente.
- Presentar la información de manera clara y comprensible.
- Evitar mostrar información de otro cliente.
- Informar cuando el número de celular no esté disponible.
- Funcionar sin conexión a internet.
- Conservar la información después de reiniciar el programa.

#### Dependencias

- HU01 - Registrar clientes.
- HU02 - Registrar motocicletas.
- HU03 - Crear órdenes de servicio.
- HU06 - Actualizar estado de la motocicleta.

#### Justificación de la prioridad

Se propone una prioridad alta debido a que esta
funcionalidad permite atender una necesidad expresa
del cliente y facilita la comunicación durante
el proceso de entrega de las motocicletas.

#### Justificación de la estimación

Se propone una estimación de 1 punto de historia debido
a que la información del cliente ya se encuentra
almacenada y puede reutilizarse, reduciendo el esfuerzo
necesario para implementar la funcionalidad.

## Repriorización del Product Backlog

La incorporación de la HU13 requiere revisar el orden
de las historias pendientes, considerando el valor
aportado al cliente y las dependencias funcionales.

Se propone modificar las siguientes prioridades:

| Historia | Prioridad inicial | Nueva prioridad | Justificación |
|---|---|---|---|
| HU05 | Media | Alta | Permite asignar las órdenes a los mecánicos responsables. |
| HU06 | Media | Alta | Permite actualizar el estado de las motocicletas y determinar cuándo están listas. |
| HU13 | Nueva solicitud | Alta | Facilita la comunicación con el cliente cuando su motocicleta está lista. |

Las demás historias conservan su prioridad inicial.

### Product Backlog actualizado

| Orden | ID | Historia de usuario | Épica | Prioridad | Puntos | Sprint previsto |
|---|---|---|---|---|---|---|
| 1 | HU01 | Registrar clientes | EP01 | Alta | 2 | 1 |
| 2 | HU02 | Registrar motocicletas | EP01 | Alta | 3 | 1 |
| 3 | HU03 | Crear órdenes de servicio | EP02 | Alta | 3 | 1 |
| 4 | HU04 | Consultar estado por placa | EP02 | Alta | 2 | 1 |
| 5 | HU12 | Gestionar permisos por rol | EP05 | Alta | 5 | 2 |
| 6 | HU05 | Asignar mecánico | EP02 | Alta | 2 | 2 |
| 7 | HU06 | Actualizar estado de la motocicleta | EP02 | Alta | 3 | 2 |
| 8 | HU13 | Visualizar celular del cliente | EP02 | Alta | 1 | 2 |
| 9 | HU07 | Registrar repuestos y mano de obra | EP03 | Media | 3 | Futuro |
| 10 | HU08 | Calcular el valor total de la orden | EP03 | Media | 2 | Futuro |
| 11 | HU09 | Consultar historial por placa | EP04 | Media | 3 | Futuro |
| 12 | HU10 | Generar reportes diarios | EP04 | Media | 3 | Futuro |
| 13 | HU11 | Identificar motocicletas con retrasos | EP04 | Media | 2 | Futuro |

### Comparación del Product Backlog

| Indicador | Inicial | Actualizado |
|---|---|---|
| Épicas | 5 | 5 |
| Historias de usuario | 12 | 13 |
| Puntos de historia totales | 33 | 34 |
| Historias completadas | 0 | 4 |
| Historias pendientes | 12 | 9 |
| Puntos pendientes | 33 | 24 |

## Planificación propuesta del Sprint 2

### Objetivo del Sprint

Permitir la asignación de mecánicos, controlar los permisos
de los usuarios según sus responsabilidades, actualizar
el estado de las motocicletas y facilitar la comunicación
con los clientes cuando sus motocicletas estén listas
para ser recogidas.

### Historias de usuario seleccionadas

| ID | Historia de usuario | Prioridad | Puntos |
|---|---|---|---|
| HU12 | Gestionar permisos por rol | Alta | 5 |
| HU05 | Asignar mecánico | Alta | 2 |
| HU06 | Actualizar estado de la motocicleta | Alta | 3 |
| HU13 | Visualizar celular del cliente | Alta | 1 |
| Total | 4 historias de usuario | | 11 |

### Justificación de la selección

- HU12 permite establecer los permisos correspondientes
  a las responsabilidades de cada usuario.

- HU05 permite identificar al mecánico responsable
  de cada orden de servicio.

- HU06 permite realizar seguimiento al avance de las
  motocicletas durante el proceso de reparación.

- HU13 permite atender la nueva solicitud del cliente,
  aprovechando la información registrada anteriormente.

### Capacidad del equipo

Se toma como referencia la velocidad del Sprint 1,
correspondiente a 10 puntos de historia.

Para el Sprint 2 se propone una planificación de 11 puntos,
considerando la reutilización de funcionalidades existentes
y las dependencias entre las historias seleccionadas.

La capacidad y las estimaciones deberán ser confirmadas
por el equipo de desarrollo durante la planificación.

### Distribución propuesta de los Sprints

| Sprint | Historias | Cantidad | Puntos |
|---|---|---|---|
| Sprint 1 | HU01, HU02, HU03, HU04 | 4 | 10 |
| Sprint 2 | HU12, HU05, HU06, HU13 | 4 | 11 |
| Sprints futuros | HU07, HU08, HU09, HU10, HU11 | 5 | 13 |
| Total | | 13 | 34 |

### Alcance del Sprint 2

El Sprint 2 queda planteado únicamente para su planificación,
de acuerdo con el alcance académico del proyecto.

Las historias correspondientes a esta etapa no serán
implementadas durante la presente entrega.