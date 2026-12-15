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