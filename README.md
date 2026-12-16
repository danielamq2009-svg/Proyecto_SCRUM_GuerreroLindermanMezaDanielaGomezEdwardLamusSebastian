# MotoRapido

Sistema de gestión local para un taller de motocicletas, desarrollado como proyecto colaborativo utilizando la metodología Scrum.

## Equipo y roles

| Integrante | Rol | Responsabilidad |
|---|---|---|
| Daniela Meza | Scrum Master | Facilitar Scrum, coordinar reuniones, organizar el tablero y documentar el Planning y los avances. |
| Linderman Guerrero | Product Owner | Definir la visión del producto, gestionar el Product Backlog y priorizar las historias de usuario. |
| Edward Gomez | Developer 1 | Desarrollar el almacenamiento local en JSON y las funcionalidades de registro de clientes y motos. |
| Sebastian Lamus | Developer 2 | Desarrollar el menú de consola, las órdenes de servicio y la consulta de estados. |

## Gestión del proyecto

- **Repositorio GitHub:** https://github.com/danielamq2009-svg/Proyecto_SCRUM_GuerreroLindermanMezaDanielaGomezEdwardLamusSebastian.git

- **Tablero Trello:** https://trello.com/invite/b/6b20aa04f859afad60d19e41/ATTI74a00c3ffc6f8536dce92173390f891109B86D1B/motorapido

- [Video de sustentación en YouTube](https://youtu.be/4Mrwy1Z-uMo)

## Visión y Product Backlog

MotoRápido digitaliza el registro que Don Hernán llevaba en un cuaderno. El sistema reúne la información de clientes, motocicletas y órdenes de servicio para que el taller pueda consultar el estado de una moto por placa. Funciona sin internet y conserva los datos localmente en JSON.

[Consultar la visión, las épicas, las historias de usuario y sus criterios de aceptación](producto.md)

## Sprint Planning – Sprint 1

### Objetivo del Sprint

Laura podrá registrar al cliente y su moto, abrir una orden y consultar su estado por placa sin internet. La información se conservará al cerrar el programa.

### Historias de usuario seleccionadas

| ID | Historia de usuario | Prioridad | Puntos |
|---|---|---|---:|
| HU01 | Registrar clientes | Alta | 2 |
| HU02 | Registrar motos | Alta | 3 |
| HU03 | Abrir orden de servicio | Alta | 3 |
| HU04 | Consultar por placa | Alta | 2 |
| **Total** | | | **10** |

### Distribución de tareas

| ID | Responsable | Tarea |
|---|---|---|
| T01 | Edward Gomez | Leer y guardar JSON para HU01 a HU04. |
| T02 | Edward Gomez | Registrar clientes para HU01. |
| T03 | Edward Gomez | Asociar motos y validar placas para HU02. |
| T04 | Sebastian Lamus | Abrir la orden para HU03. |
| T05 | Sebastian Lamus | Consultar por placa para HU04. |
| T06 | Sebastian Lamus | Integrar el menú con las cuatro historias. |
| T07 | Linderman Guerrero | Preparar pruebas para cada criterio de aceptación. |
| T08 | Daniela Meza | Documentar planning, tareas y Daily 1. |

### Acuerdos del equipo

- El Sprint 1 comprende las historias HU01, HU02, HU03 y HU04.
- La estimación total propuesta es de 10 puntos.
- Se prioriza el funcionamiento sin conexión a internet.
- La información debe conservarse mediante almacenamiento local en JSON.
- Las historias deben cumplir sus criterios de aceptación antes de considerarse terminadas.
- El tablero de Trello será utilizado para hacer seguimiento al trabajo mediante las columnas Por hacer, En progreso y Hecho.

## Daily Scrum – Sprint 1

### Daily Standup #1

**Fecha:** 14 de diciembre de 2026  
**Proyecto:** MotoRápido  
**Sprint:** Sprint 1

---

### 1. Daniela Meza – Scrum Master

**¿Qué hice hoy?**

- Creé el repositorio público de GitHub del proyecto MotoRápido y configuré el acceso para los integrantes del equipo.
- Invité a los integrantes como colaboradores del repositorio.
- Creé y organicé el tablero Kanban en Trello con las columnas Por hacer, En progreso y Hecho.
- Creé las cinco épicas y registré las doce historias de usuario en Trello.
- Clasifiqué las historias de usuario según su prioridad y las asocié con sus respectivas épicas.
- Participé en el Sprint Planning y documenté el objetivo, las historias seleccionadas y la distribución de tareas del Sprint 1.
- Elaboré el README del proyecto, incluyendo la descripción, los roles del equipo, los enlaces de GitHub y Trello y la planificación acordada.

**¿Qué voy a hacer mañana?**

- Dar seguimiento al cumplimiento de las tareas asignadas a cada integrante.
- Verificar que el tablero Trello se mantenga actualizado según el progreso real del equipo.
- Facilitar la comunicación y coordinación entre los integrantes.
- Documentar los avances, acuerdos e impedimentos identificados durante los Daily Scrum.
- Verificar que las evidencias y la documentación estén organizadas en el repositorio.
- Apoyar la integración de las funcionalidades desarrolladas por los integrantes.

**¿Qué impedimentos tuve?**

- No se presentaron impedimentos durante las actividades realizadas.

---

### 2. Linderman Guerrero – Product Owner

**¿Qué hice hoy?**

- Definí la visión, objetivos y funcionalidades del producto.
- Elaboré el Product Backlog con cinco épicas y doce historias de usuario.
- Establecí las prioridades y criterios de aceptación.
- Configuré las historias de usuario en Trello.
- Participé en el Sprint Planning y la validación de las estimaciones.
- Preparé 29 casos de prueba de aceptación para el Sprint 1.
- Realicé tres commits y subí los archivos `producto.md` y `pruebas.md` a mi rama `docs/product-owner` en GitHub.

**¿Qué haré mañana?**

- Revisar el incremento funcional desarrollado por el equipo.
- Ejecutar los 29 casos de prueba de aceptación.
- Verificar las validaciones, la persistencia JSON y el funcionamiento sin internet.
- Documentar los resultados y comunicar los errores encontrados.
- Apoyar la integración de la documentación en el README.
- Preparar mi intervención para la sustentación.

**¿Qué impedimentos tuve?**

- Presenté un inconveniente con la vinculación de mi rama local al repositorio remoto de GitHub, el cual solucioné utilizando `git push -u origin docs/product-owner`. Actualmente no tengo impedimentos.

---

### 3. Edward Gomez – Developer 1

**¿Qué hice hoy?**

- Cloné el repositorio y configuré mi rama de trabajo `feature/clientes-motos`.
- Definí la estructura de almacenamiento de clientes, motocicletas y órdenes mediante JSON.
- Implementé las funciones de carga y almacenamiento de información.
- Realicé mi primer Conventional Commit y subí los cambios a GitHub.
- Trabajé en la implementación del registro de clientes y motocicletas.
- Avancé en la validación de datos, formatos de placas y prevención de registros duplicados.
- Realicé pruebas individuales de las funcionalidades.
- Organicé las etiquetas de mis tareas en el tablero Trello.

**¿Qué voy a hacer mañana?**

- Finalizar y verificar las tareas T01, T02 y T03.
- Completar las pruebas de los criterios de aceptación de las historias HU01 y HU02.
- Comprobar que la información permanezca almacenada después de cerrar y reiniciar el programa.
- Verificar que el sistema funcione sin conexión a internet.
- Mejorar el manejo de errores y los mensajes presentados al usuario.
- Verificar que todos mis cambios estén registrados mediante Conventional Commits.
- Coordinar con Sebastian la integración de mis funciones con el menú principal y el módulo de órdenes.
- Revisar los cambios mediante Pull Requests y colaborar en la resolución de posibles conflictos.
- Actualizar el estado de mis tareas en Trello según su progreso real.

**¿Qué impedimentos tuve?**

- Inicialmente, Windows no reconocía los comandos de Python desde la terminal de Visual Studio Code.
- Durante las pruebas de validación de placas, identifiqué que la ejecución individual de la función finalizaba cuando se ingresaban datos incorrectos.
- Está pendiente verificar el funcionamiento conjunto de mis módulos con los desarrollados por Sebastian.

---

### 4. Sebastian Lamus – Developer 2

**¿Qué hice hoy?**

- Configuré mi usuario y correo electrónico en Git.
- Cloné el repositorio remoto del proyecto.
- Creé mi rama de trabajo `feature/ordenes-menu`.
- Desarrollé el menú principal en `main.py`, incluyendo la validación de opciones incorrectas y la salida del programa.
- Realicé mi primer commit y push a GitHub.
- Revisé los archivos desarrollados por Edward e inicié la integración de su rama con la mía.

**¿Qué voy a hacer mañana?**

- Finalizar la integración de los archivos de Edward.
- Desarrollar la funcionalidad de creación de órdenes de servicio (HU03).
- Implementar la consulta del estado de las motocicletas por placa (HU04).
- Integrar las funcionalidades con el menú principal.
- Realizar pruebas de funcionamiento, validaciones y persistencia de datos en JSON.
- Actualizar mis avances en GitHub y Trello.

**¿Qué impedimentos tuve?**

- Durante la integración de las ramas se presentó un inconveniente con la configuración de VS Code como editor predeterminado de Git, lo que impidió finalizar automáticamente el commit del merge. Quedó pendiente completar la integración mediante la terminal.

---

### 5. Observaciones generales

Durante la primera jornada se establecieron las bases organizativas y técnicas del proyecto MotoRápido. Se creó el repositorio, se organizó el Product Backlog, se definió el objetivo del Sprint 1 y se iniciaron las actividades de desarrollo correspondientes a las historias seleccionadas.

Se identificaron inconvenientes técnicos relacionados con la configuración del entorno de desarrollo, la validación de datos y la integración de ramas, a los cuales se les dará seguimiento durante la siguiente jornada.

### 6. Evidencias

**Captura del tablero inicial:**

![Tablero Kanban 1](evidencias/Evidencias_Daniela/tablero_kanban_1.png)

![Tablero Kanban 2](evidencias/Evidencias_Daniela/tablero_kanban_2.png)

**Captura del Daily Standup #1:**

![Daily Standup 1](evidencias/Evidencias_Daniela/05_daily_01.png)

## Daily Standup #2

**Fecha:** 15 de diciembre de 2026  
**Proyecto:** MotoRápido  
**Sprint:** Sprint 1

---

### 1. Daniela Meza – Scrum Master

**¿Qué hice hoy?**

- Realicé seguimiento a los avances y actividades de los integrantes del equipo durante el Sprint 1.
- Recopilé la información de los Daily Standup de cada integrante para documentar el progreso de la jornada.
- Actualicé el README del proyecto, incorporando los reportes del segundo Daily Scrum.
- Agregué nuevas evidencias gráficas a la carpeta `evidencias` del repositorio.
- Actualicé la documentación y organicé las capturas del tablero Kanban y del seguimiento del Sprint.
- Apoyé la revisión de los cambios realizados por los integrantes y el proceso de integración de las ramas en `main`.
- Gestioné las actualizaciones del README mediante Git, utilizando Conventional Commits.

**¿Qué voy a hacer mañana?**

- Facilitar la Sprint Review y coordinar la presentación del incremento desarrollado durante el Sprint 1.
- Facilitar la Sprint Retrospective y documentar las oportunidades de mejora identificadas por el equipo.
- Verificar que el tablero Trello refleje el estado final de las historias de usuario.
- Actualizar la documentación del proyecto con los resultados de la revisión y retrospectiva.
- Apoyar la planificación y organización de las actividades correspondientes al Sprint 2.
- Coordinar la preparación y grabación de la sustentación del proyecto.
- Verificar que el repositorio contenga el código, la documentación y las evidencias necesarias para la entrega final.

**¿Qué impedimentos tuve?**

- Presenté dificultades durante la sincronización de los cambios entre mi rama local y el repositorio remoto de GitHub, por lo que tuve que revisar el proceso de integración y publicación de los cambios.
- Identifiqué archivos temporales de macOS (`.DS_Store`) que aparecían como archivos sin seguimiento en Git y gestioné su eliminación para evitar que fueran incluidos en los commits.

---

### 2. Linderman Guerrero – Product Owner

**¿Qué hice hoy?**

- Ejecuté las 29 pruebas de aceptación del Sprint 1.
- Identifiqué y reporté dos incidencias relacionadas con la generación automática de la fecha de ingreso y la consulta de placas inexistentes.
- Verifiqué las correcciones realizadas por el equipo y documenté la segunda validación, obteniendo un 100 % de aprobación.
- Acepté las cuatro historias de usuario y actualicé el tablero de Trello.
- Integré la documentación y las evidencias de las pruebas en la rama `main`.

**¿Qué haré mañana?**

- Participaré en la Sprint Review y presentaré los resultados de aceptación del incremento.
- Participaré en la Sprint Retrospective.
- Revisaré y priorizaré el Product Backlog para el siguiente Sprint.
- Participaré en la grabación de la sustentación y revisión de la entrega final.

**¿Qué impedimentos tuve?**

Tuve una confusión al momento de integrar mi rama con `main`, ya que los cambios permanecían en mi repositorio local y no se reflejaban en GitHub. Identifiqué que debía realizar correctamente el merge y posteriormente ejecutar el push. Logré solucionarlo y actualmente no tengo impedimentos pendientes.

---

### 3. Edward Gomez – Developer 1

**¿Qué hice hoy?**

- Mejoré el manejo de errores y la seguridad del almacenamiento de información en archivos JSON.
- Implementé mensajes específicos para las validaciones de campos obligatorios en el registro de clientes y motocicletas.
- Sincronicé mi rama de trabajo con los avances realizados por mis compañeros.
- Ejecuté los 14 casos de prueba correspondientes a las historias HU01 y HU02, obteniendo resultados satisfactorios en todos ellos.
- Verifiqué la persistencia de los datos después de cerrar y reiniciar el programa, así como su funcionamiento sin conexión a internet.
- Registré los resultados de las validaciones mediante capturas de pantalla y publiqué las evidencias en el repositorio de GitHub.
- Realicé los Conventional Commits correspondientes a las mejoras implementadas.
- Integré correctamente mi rama `feature/clientes-motos` en la rama principal `main`, conservando el historial de commits y los avances de mis compañeros.

**¿Qué haré mañana?**

- Verificar el funcionamiento completo del programa integrado.
- Participar en la Sprint Review, demostrando el funcionamiento del registro de clientes, motocicletas, validaciones y persistencia de datos.
- Participar en la retrospectiva del Sprint 1, aportando propuestas de mejora para el trabajo en equipo.
- Colaborar en el refinamiento del Product Backlog y en la planificación del Sprint 2.
- Preparar y grabar mi participación en el video de sustentación.
- Apoyar la revisión final del repositorio, la documentación y las evidencias, asegurando el cumplimiento de los requisitos del proyecto.

**¿Qué impedimentos tuve?**

- Presenté dificultades para realizar el `git push` y sincronizar mis avances con GitHub debido a una caída masiva del servicio de internet de Movistar. Una vez restablecida la conexión, pude publicar mis cambios correctamente.
- Se generaron modificaciones en archivos temporales de Python (`__pycache__`), las cuales fueron gestionadas sin afectar el código fuente ni el historial del repositorio.

Actualmente no tengo impedimentos activos. Las tareas de desarrollo asignadas para el Sprint 1 fueron completadas, las 14 pruebas correspondientes a mis funcionalidades fueron aprobadas y mis cambios se encuentran correctamente integrados en la rama principal `main`.

---

### 4. Sebastian Lamus – Developer 2

**¿Qué hice hoy?**

- Actualicé mi repositorio local e integré los avances del equipo.
- Configuré el archivo `.gitignore` y retiré los archivos temporales del seguimiento de Git.
- Corregí CP19, implementando la generación automática de la fecha de ingreso.
- Corregí CP24, diferenciando motocicletas inexistentes y motocicletas registradas sin órdenes.
- Realicé el merge y push de las correcciones hacia la rama `main`.
- Ejecuté satisfactoriamente las 12 pruebas individuales, incluyendo la persistencia de datos y el funcionamiento sin conexión a internet.

**¿Qué voy a hacer mañana?**

- Atender posibles errores reportados durante las pruebas de aceptación.
- Participar en la Sprint Review y la retrospectiva.
- Preparar la demostración de las historias HU03 y HU04.
- Participar en la grabación de la sustentación.

**Impedimentos**

Sin bloqueos técnicos. Quedo pendiente de los resultados de las pruebas de aceptación del Product Owner.

**Evidencias**

- Commit de integración `661a2f1`.
- Código actualizado en GitHub.
- Capturas de las pruebas individuales realizadas en la terminal.

---

### 5. Observaciones generales

Durante la segunda jornada se completaron las actividades de desarrollo correspondientes a las cuatro historias de usuario seleccionadas para el Sprint 1: HU01, HU02, HU03 y HU04.

El equipo realizó las respectivas pruebas individuales, verificando las funcionalidades implementadas, las validaciones de datos, la persistencia de la información mediante archivos JSON y el funcionamiento del sistema sin conexión a internet.

El Product Owner ejecutó los 29 casos de prueba de aceptación, identificando dos incidencias relacionadas con la generación automática de la fecha de ingreso y la consulta de placas inexistentes. Después de implementar las correcciones, se realizó una segunda validación en la que se obtuvo un 100 % de aprobación y se aceptaron las cuatro historias de usuario.

Asimismo, se avanzó en la integración de los desarrollos en la rama principal `main`, la actualización de la documentación y la organización de las evidencias en el repositorio de GitHub.

Con estos resultados, el equipo finalizó las actividades previstas para el Sprint 1 y se prepara para realizar la Sprint Review y la Sprint Retrospective.

### 6. Evidencias

**Captura del tablero Kanban**

![Tablero Kanban 3](evidencias/Evidencias_Daniela/tablero_kanban_3.png)

**Captura del Daily #2:**

![Daily Standup 2](evidencias/Evidencias_Daniela/05_daily_02.png)

---

## Daily Standup #3

**Fecha:** miércoles 16 de diciembre de 2026  
**Proyecto:** MotoRápido  
**Sprint:** Sprint 1

---

### 1. Daniela Meza – Scrum Master

**¿Qué hice hoy?**

- Realicé seguimiento a los avances y actividades de los integrantes del equipo durante el Sprint 1.
- Tomé y organicé la captura intermedia del tablero Kanban en Trello.
- Eliminé el archivo `.DS_Store` de la carpeta `evidencias` para evitar que fuera incluido en el seguimiento de Git.
- Incorporé el contenido de `producto.md` al README del proyecto.
- Agregué las instrucciones necesarias para la ejecución del programa.
- Documenté el Daily Standup 2 y organicé las evidencias correspondientes.
- Realicé los procesos de commit, push y merge para integrar los cambios en la rama principal `main`.

**¿Qué voy a hacer mañana?**

- Coordinar el cierre de las actividades correspondientes al Sprint 1.
- Verificar que el README contenga la documentación y las evidencias actualizadas.
- Coordinar la integración de los cambios pendientes en la rama principal `main`.
- Apoyar la preparación de la sustentación y la entrega final del proyecto.
- Dar seguimiento a los acuerdos establecidos para el inicio del Sprint 2.

**¿Qué impedimentos tuve?**

- Presenté dificultades durante la sincronización e integración de los cambios entre mi rama local y el repositorio remoto de GitHub, por lo que fue necesario revisar el proceso de publicación y merge.
- Identifiqué archivos temporales de macOS (`.DS_Store`) dentro de la carpeta de evidencias, los cuales retiré del seguimiento de Git para mantener organizado el repositorio.

---

### 2. Linderman Guerrero – Product Owner

**¿Qué hice hoy?**

- Agregué la HU13 para que Don Hernán pueda consultar el celular del cliente cuando la motocicleta esté lista.
- Actualicé las prioridades en Trello y documenté en `producto.md` la propuesta del Sprint 2: HU12, HU05, HU06 y HU13, con un total de 11 puntos.
- Subí las cinco capturas del tablero antes y después del refinamiento e integré los cambios en `main`.

**¿Qué voy a hacer hoy?**

- Explicar en la Sprint Review por qué acepté las cuatro historias de usuario y presentar el resultado final de 29 de 29 pruebas aprobadas.
- Participar en la retrospectiva y revisar con el equipo si podemos asumir los 11 puntos propuestos.
- Grabar la sustentación junto a mi equipo de trabajo.

**¿Qué impedimentos tuve?**

- No tengo bloqueos técnicos. Queda pendiente confirmar el alcance del Sprint 2 con el equipo e incorporar al README las evidencias del cierre.

---

### 3. Sebastian Lamus – Developer 2

**¿Qué hice hoy?**

- Verifiqué el funcionamiento de la versión final del programa integrada en la rama `main`.
- Revisé los resultados de las pruebas de aceptación correspondientes a las historias HU03 y HU04.
- Participé en la Sprint Review, demostrando la creación de órdenes de servicio y la consulta del estado de las motocicletas por placa.
- Participé en la retrospectiva del Sprint 1, identificando oportunidades de mejora para futuros desarrollos.

**¿Qué voy a hacer mañana?**

- Realizar la grabación del video de sustentación junto con mis compañeros, explicando las funcionalidades desarrolladas bajo mi responsabilidad.
- Verificar que la transcripción del video corresponda con mi intervención.
- Revisar la documentación definitiva del README.
- Comprobar que las evidencias y los enlaces sean accesibles.
- Apoyar la revisión final del repositorio antes de la entrega oficial del proyecto.

**¿Qué impedimentos tuve?**

- No se presentaron bloqueos técnicos. Las funcionalidades bajo mi responsabilidad se encuentran implementadas, integradas y aprobadas por el Product Owner.

**Evidencias**

- Código fuente integrado en la rama `main`.
- Resultados de las pruebas de aceptación en `pruebas.md`.
- Capturas de las pruebas individuales.
- Participación en el video de sustentación.

---

### 4. Edward Gomez – Developer 1

**¿Qué hice desde el último Daily?**

- Finalicé la integración de mis funcionalidades de almacenamiento JSON, registro de clientes y motocicletas en la rama principal `main`.
- Organicé las evidencias de mis pruebas y actividades en la subcarpeta `evidencias/evidencias_edward/`.
- Publiqué la reorganización de los archivos mediante Conventional Commits.
- Verifiqué que mis 14 casos de prueba fueron aprobados por el Product Owner.
- Comprobé que los resultados finales del equipo registran 29 de 29 pruebas de aceptación aprobadas.
- Finalicé las responsabilidades de desarrollo asignadas para el Sprint 1.

**¿Qué haré hoy?**

- Participar en la Sprint Review, demostrando las funcionalidades de registro de clientes, motocicletas, validaciones y persistencia de datos.
- Participar en la retrospectiva, aportando recomendaciones para mejorar la comunicación, la organización y el trabajo colaborativo con Git.
- Apoyar el refinamiento del Product Backlog y la planificación del Sprint 2.
- Preparar y grabar mi participación en el video de sustentación.
- Colaborar en la revisión final del repositorio, la documentación y las evidencias, verificando el cumplimiento de los requisitos de entrega.

**¿Qué impedimentos tuve?**

- Durante la reorganización de mis evidencias, Git rechazó inicialmente el `push` porque la rama principal contenía nuevos cambios publicados por mis compañeros. Solucioné el inconveniente sincronizando los cambios sin perder mis commits ni afectar el trabajo del equipo.

Actualmente no tengo impedimentos activos. Mis responsabilidades de desarrollo están finalizadas y mis funcionalidades fueron aceptadas por el Product Owner. Queda pendiente mi participación en las actividades de cierre, sustentación y entrega final del proyecto.

---

### 5. Observaciones generales

Durante la tercera jornada se completó la integración del código, las pruebas y las evidencias en la rama `main`, alcanzando la aprobación de los 29 casos de prueba de aceptación por parte del Product Owner. Se identificaron pequeños inconvenientes de sincronización al publicar cambios simultáneamente en `main` y archivos temporales `.DS_Store`, los cuales fueron resueltos y motivaron los acuerdos de coordinación para el siguiente Sprint. El equipo queda listo para realizar la Sprint Review, la retrospectiva, el refinamiento del Sprint 2 y la grabación de la sustentación.

### 6. Resumen del Daily Standup #3

| Integrante | Avance desde el último Daily | Siguiente paso |
|---|---|---|
| Daniela Meza — Scrum Master | Documenté el Sprint Planning, los dos primeros Dailies y sus evidencias en el README. | Facilitar el cierre del Sprint 1 y consolidar la documentación de la entrega. |
| Linderman Guerrero — Product Owner | Incorporé HU13, actualicé las prioridades en Trello y documenté la propuesta del Sprint 2. Subí las cinco capturas del tablero e integré los cambios en `main`. | Presentar en la Sprint Review las cuatro historias aceptadas y las 29 pruebas aprobadas. Confirmar con el equipo el alcance del Sprint 2. |
| Edward Gomez — Developer | Integré el registro de clientes y motos, las validaciones de placa y el almacenamiento local en JSON. | Demostrar HU01 y HU02 con un registro válido, un caso de error y la persistencia de los datos. |
| Sebastian Lamus — Developer | Integré el menú, la creación de órdenes y la consulta por placa. Corregí la fecha de ingreso y el mensaje para las placas no registradas. | Demostrar HU03 y HU04 y mostrar las correcciones de CP19 y CP24. |

**Impedimentos:** Daniela y Edward reportaron rechazos iniciales al hacer `push` en `main` por cambios simultáneos del equipo y limpieza de archivos `.DS_Store` (ya resueltos). Actualmente no se reportan impedimentos activos.

### 7. Evidencias

**Captura del Daily Standup #3:**

![Evidencia del Daily Standup 3](evidencias/05_daily_03.png)

## Sprint Review – Sprint 1

El incremento permite registrar un cliente y su motocicleta, abrir una orden de servicio y consultar por placa el estado de la orden más reciente. La información se conserva localmente en JSON y el programa funciona sin conexión a internet.

| Historia | Decisión del Product Owner | Motivo |
|---|---|---|
| HU01 – Registrar clientes | Aceptada | Valida los datos obligatorios y conserva el registro del cliente en JSON. |
| HU02 – Registrar motocicletas | Aceptada | Asocia la moto con un cliente registrado, valida el formato de la placa y evita duplicados. |
| HU03 – Crear órdenes de servicio | Aceptada | Vincula la orden con la motocicleta, genera su identificador y la fecha de ingreso, y establece el estado inicial como «Recibida». |
| HU04 – Consultar estado por placa | Aceptada | Muestra el estado de la orden más reciente y distingue entre una placa no registrada y una moto registrada sin órdenes. |

En la primera validación, **27 de 29 casos** fueron satisfactorios. En **CP19**, el programa pedía la fecha de ingreso manualmente. En **CP24**, la consulta de una placa no registrada devolvía el mensaje de una motocicleta sin órdenes. Tras corregir ambas incidencias, se volvieron a ejecutar las pruebas. **Los 29 casos fueron satisfactorios y el Product Owner aceptó las cuatro historias.**

[Consultar los casos y resultados de aceptación](pruebas.md)

## Retrospectiva – Sprint 1

| Aspecto | Propuesta del equipo |
|---|---|
| Continuar | Documentar los errores con el resultado esperado, el resultado obtenido y la evidencia. Esto facilitó la corrección y la segunda validación de CP19 y CP24. |
| Comenzar | Avisar en el grupo antes de integrar cambios en `main` y actualizar la rama local antes de publicar. |
| Dejar de hacer | Publicar cambios simultáneamente en `main` sin avisar al equipo. Durante el Sprint se rechazó un `push` porque la rama remota ya tenía cambios que faltaban en la copia local. |

**Acción de mejora propuesta:** desde el primer día del siguiente Sprint, Daniela coordinará los turnos de integración. Cada integrante avisará en el grupo antes de publicar en `main` y confirmará cuando termine.

| Métrica | Resultado |
|---|---:|
| Historias terminadas y aceptadas | 4 de 4 |
| Velocidad | 10 puntos completados |
| Tasa de terminado | 100 % (10 de 10 puntos comprometidos) |

## Refinamiento y planificación del Sprint 2

Al finalizar el Sprint 1, Don Hernán pidió consultar el celular del cliente cuando la motocicleta quede en estado «Lista», para llamarlo y avisarle que puede recogerla. Incorporamos esa solicitud como **HU13**, con prioridad alta, en la épica de órdenes de servicio.

Subimos la prioridad de **HU05** y **HU06** para que el taller pueda asignar un mecánico y este pueda actualizar el estado de su orden. **HU12** mantiene su prioridad alta porque define qué acciones puede realizar cada rol. Estimamos **HU13 en un punto** porque el número ya se guarda en el registro del cliente y se puede recuperar a través de la motocicleta asociada a la orden.

**Objetivo propuesto del Sprint 2:** permitir que los mecánicos actualicen sus órdenes asignadas y que Don Hernán consulte el celular del cliente cuando la motocicleta esté lista.

| Historia propuesta | Puntos |
|---|---:|
| HU12 – Controlar permisos de acceso | 5 |
| HU05 – Asignar mecánico | 2 |
| HU06 – Actualizar estado de órdenes | 3 |
| HU13 – Visualizar celular del cliente cuando la motocicleta esté lista | 1 |
| **Total propuesto** | **11** |

Las historias HU07 a HU11 siguen en el Product Backlog para futuros sprints. El alcance del Sprint 2 corresponde a la planificación.

[Consultar el Product Backlog refinado y los criterios de HU13](producto.md)

## Evidencias del cierre y del refinamiento

### Tablero al cierre del Sprint 1

![Tablero final antes del refinamiento, primera vista](evidencias/Evidencias_Daniela/tableroKanban4_antesrefinar1.jpeg)
![Tablero final antes del refinamiento, segunda vista](evidencias/Evidencias_Daniela/tableroKanban4_antesrefinar2.jpeg)

### Tablero refinado y planificación del Sprint 2

![Product Backlog después del refinamiento](evidencias/Evidencias_Daniela/tableroKanban5_refinado.jpeg)
![Tarjeta HU13 y criterios de aceptación](evidencias/Evidencias_Daniela/hu13.jpeg)
![Historias propuestas para el Sprint 2](evidencias/Evidencias_Daniela/sprint2.jpeg)


## Transcripción del video

**Daniela Meza**

(0:14) Hola, profe Kevin, hoy vamos a mostrar nuestro proyecto de Scrum que se llama MotoRápido. (0:19) Yo soy Daniela, fui la encargada del rol de Scrum Master, hice las reuniones, hice el seguimiento al tablero y ayudé a resolver los impedimentos.

**Linderman Guerrero**

(0:27) Mi nombre es Linderman Guerrero, yo fui el Product Owner, fui la conexión entre el señor Hernan, dueño del taller y nosotros como equipo.
(0:34) Lo que hice fue entrevistarlo, escucharlo, entender sus necesidades y transformarle en historia de usuario para verificar que se cumplían todos los requisitos.

**Edward Gómez**

(0:42) Profe, mi nombre es Edward Gómez, en este proyecto me tocó el rol de developer uno. (0:47) Yo me encargué de desarrollar el almacenamiento en JSON, el registro de clientes y motocicletas y de hacer todas sus validaciones.

**Sebastián Lamus**

(0:54) Hola, profe, soy Sebastián Lamus, trabajé como el developer dos del equipo. (0:59) Me encargué de integrar el menú principal y desarrollar la creación de órdenes de servicio y la consulta por placa. (1:07) Listo, entonces ahora vamos a entrar más en el proyecto.

**Linderman Guerrero**

(1:10) Voy a compartir pantalla y vamos a entender cuál era el problema. (1:14) El problema básicamente era que don Hernan llevaba todo manual en un cuaderno, en hojas, y se le podía mojar, perder o pasar cualquier otra situación. (1:23) Él se apoyaba de su hija Laura, que es la que le ayudaba a recibir a los clientes y registrarlos, pero muchas veces necesitaban buscar la información y no lo podían hacer de manera rápida.
(1:33) Por eso nosotros decidimos una visión. ¿Cuál era la visión? (1:37) Básicamente lo que buscábamos era un sistema que reuniera la información de clientes, motocicletas y órdenes de servicio para que el taller pudiera consultar el estado de una moto por placa. (1:46) También queríamos que, muy cuidosamente, funcionara sin internet.
¿Y esto por qué se hacía? (1:51) Si abrimos acá el Product Backlog, nos damos cuenta que, durante la entrevista, don Hernan nos comentó que ellos lo van a trabajar en un computador que no es muy bueno, que la conexión de internet en el taller tampoco es muy buena, (2:04) y que ellos quieren que sea algo fácil, que pueda funcionar sin internet para que no lleguen a perder esa información, que todo se guarde apenas se cierre el programa. (2:13) Ahora bien, nosotros acá definimos, bueno, un objetivo general que era desarrollar esta aplicación en Python con sus respectivos objetivos específicos, (2:21) pero identificamos unas funcionalidades a través de la entrevista. Esto yo me encargué como Product Owner con la entrevista que tuvimos con el señor Hernan.
(2:29) Identificamos estas grandes funciones que, en que las transmitimos nosotros? en unas épicas. Entonces, para no hacer esto tan largo, bajemos de una vez al Product Backlog. (2:37) Miremos acá.
Esas funciones que vimos en la entrevista, ¿cuáles fueron? A nivel grande, fueron gestión de clientes y motocicletas, gestión de órdenes de servicios, gestión de cobros y repuestos, historial y reportes (2:47) y gestión de permisos por rol. Todo esto, tras el diálogo con él, lo desglosamos en una serie de funciones más pequeñas, que son las historias de usuario. (2:58) Y pues, cada una dependía de una épica.
Por ejemplo, la primera épica era de gestión de clientes y de motos, y entre esas salieron dos historias, que son las que están acá abajo, (3:07) registrar clientes y registrar motocicletas. En total, nosotros creamos doce historias de usuario y les dimos una clasificación por prioridad, ya sea alta, media o baja, como se ve acá, (3:19) y le clasificamos unos puntos. Nosotros nos apoyamos en la secuencia de Fibonacci, simplificada obviamente, que esta escala mide en 1, 2, 3, 4, perdón, 1,2,3,5 y 8 para saber y considerar el nivel de esfuerzo, (3:34) complejidad y dependencia de cada historia, que fueron los factores que nosotros definimos para darle ese peso.
¿Cómo se explica esto mejor? Por lo menos, (3:40) registrar clientes tiene un valor de 2, porque de pronto lleva menos esfuerzo, menos complejidad y depende menos de la épica de la historia que, por decir algo, (3:49) gestionar permisos por rol, que es la historia de usuario 12, porque esta, si lleva más esfuerzo, más complejo, busca que nadie se meta en lo que otro usuario puede hacer. (3:59) Con esto que hicimos nosotros, definimos los sprints. En el sprint 1, utilizamos las primeras cuatro historias de usuario, que van desde registrar clientes, registrar motos, crear órdenes y consultar estado por placa, (4:09) que ya lo vamos a ver, y en el sprint 2, inicialmente, dejamos todas las otras historias de usuario.
Ahora bien, para nosotros continuar, vamos a revisar un poco como hicimos (4:19) las historias de usuario. Como vimos, definimos a qué épica pertenecían, cómo se iban a llamar y cómo lo hicimos con la estructura base, con el cómo quiero y para. Por lo menos, (4:29) Laura se encarga del registro de los clientes y la escribimos de la siguiente forma.
Como Laura, quiero registrar los datos personales de los clientes para asociarlos con sus motocicletas y órdenes de servicio. (4:40) Pusimos la prioridad y la estimación y los criterios de aceptación. Estos fueron como un checklist para saber que realmente se estaba cumpliendo.
Lo mismo con la dos que es con el registro de motos, (4:50) como Laura, quiero registrar las motocicletas de los clientes para identificar cada vehículo y facilitar la gestión de sus servicios. Lo mismo, prioridad, estimación de cuántos puntos leímos (5:00) y para el sprint que estaba previsto. Ahora bien, para todo este sprint planning, vamos a continuar con Daniela.

**Daniela Meza**

(5:10) Bueno, como decía Linderman, tenemos en total para el sprint 1, tenemos 4 historias y de ahí sacamos 8 tareas. Las tareas se repartieron, las primeras 3 las hizo Edward, (5:22) las 4, 5 y 6 las hizo Sebastián, las 7 Linderman y yo hice la octava. Ahí podemos ver el ID, el responsable y el texto de cada tarea.
También definimos unos acuerdos del equipo (5:34) y aquí en el readme podemos encontrar el daily de cada día. Voy a hacerles un resumen de cada día del daily. En el primer daily, ahí sale cada integrante que fue lo que hizo, (5:48) pero en general identificamos problemas iniciales de configuración, de integración y empezamos a repartir las tareas y a realizarlas.
En el segundo daily, bueno pues, ahí están las imágenes y la fotografía del daily 1. (6:04) En el segundo daily, en general tuvimos una caída de internet, pero lo pudimos solucionar y seguimos realizando las funcionalidades del proyecto y haciendo validaciones. (6:17) Está ahí lo que cada uno hizo, las observaciones generales y al final tenemos el progreso que se iba haciendo en el tablero y la imagen de la reunión del daily 2. (6:29) Y en el daily 3, revisamos los pendientes, hicimos validaciones, las correcciones y dejamos todo listo para finalizar con el programa y prepararnos para la presentación. (6:43) Entonces ahí está por cada persona un resumen de las observaciones generales y también está la captura de la llamada que tuvimos.

**Edward Gómez**

(6:59) Ahora vamos a mostrar el resultado en la sprint review, entonces porfa Linderman abra el main, ejecútelo y ponga la opción 1. (7:10) Vamos a rellenar con datos ficticios dejando primero el nombre vacío, ahí podemos observar que el sistema nos va a pedir que el campo es obligatorio y rechace el registro. (7:23) Ahora ingresamos los datos completos de cliente prueba, como podemos ver el registro es exitoso y queda guardado en el json. (7:42) Ahora como apareció cliente registrado vamos a continuar con la opción 2 del menú, ponga la cédula de cliente que se registró, una placa en mayúscula que tiene que ser 3 letras, 2 números y una letra.
(7:59) Y rellenamos la marca, el modelo y el kilometraje. (8:06) Podemos ver que la motocicleta quedó registrada correctamente y se guardó en el json. (8:13) Volvamos a entrar a la opción 2 del menú, ingrese la misma placa pero en minúscula.
(8:29) Ahí podemos ver que nos dice que la motocicleta ya está registrada porque no importa si se ingresan las letras en mayúscula o en minúscula, el sistema mediante funciones que se crearon lo convierte todo en mayúscula para que no haya errores de placas duplicadas. (8:47) Ahora registra otra placa y registrala correctamente y dejemosla sin prueba para comprobar la consulta después.
Entonces pues ahora, (9:03) Después de que la cree sin cerrar el programa, le dejo la palabra a Sebastián para que continúe con sus dos pruebas.

**Sebastián Lamus**

(9:15) Continuando con la demostración, voy a presentar la historia de usuario HU03, esto corresponde a la creación de órdenes de servicio. (9:27) Linder puede porfavor, seleccionar la opción 3 e ingresar la placa abc13f. (9:34) Ahora como motivo, puede por favor dar un enter para dejarlo en blanco.
(9:39) Ahí validamos que no se puede seguir sin un motivo obligatorio. (9:43) Entonces, ahorita ingresemos por favor cambio de aceite. (9:50) Ahora, como podemos ver, quedó satisfactoriamente guardado y podemos ver esto reflejado en el JSON.
(9:58) Ahora podemos por favor intentar, vamos a comprobar la persistencia de la información. (10:06) Seleccionamos la opción 5. (10:09) Aquí acabamos de cerrar el programa y por favor puede ponerlo nuevamente a correr. (10:15) Ahora si ingreso la opción 4 correspondiente a la consulta de estado, ingresamos la misma placa abc13f.
(10:25) Podemos comprobar que ahí se encuentra el último registro. (10:31) Adicionalmente cada una de las motocicletas tiene varias órdenes registradas y el sistema solo va a identificar aquella que tiene el mayor identificador. (10:42) Permitiendo que Laura, la hija de Don Hernan consulte la última visita registrada.
(10:48) Ahora voy a mostrar dos escenarios que identificamos durante las pruebas de aceptación. (10:53) Primero consultamos una placa cualquiera. (10:58) ZZZ99Z, Y Como podemos ver, la motocicleta no está registrada.
Es decir, no se puede crear ninguna orden, no se puede hacer nada hasta que se registre la motocicleta. (11:17) Y podemos ingresar nuevamente la placa que Edward registró previamente. (11:29) Como podemos ver, ahí aparece el último registro que se hizo de la placa de esa moto.
(11:37) Haciendo estas dos persistencias podemos resolver y corregimos los casos CP24 y CP09. (11:48) Y le dejo la palabra nuevamente con Linderman.

**Linderman Guerrero**

(11:52) Listo, gracias Sebas.
(11:55) Entonces vamos a analizar un poco qué fue lo que hicimos. (11:58) Básicamente lo que hicimos fue aceptar las historias de usuario. (12:02) Como bien mencionó Edward, él hizo las pruebas de las dos primeras de la 1 y 2. (12:05) Registro de usuarios y registro de motocicletas.
(12:09) Sebas la que hizo fue la 3 y 4, que fue crear órdenes y consultar estado por placa. (12:13) Como Product Owner aceptó todas porque se cumplió con la validación de datos, (12:17) con la asociación de datos a clientes y con la vinculación y persistencia de los datos. (12:22) Lo que Sebas mencionaba fue que nosotros realizamos una serie de pruebas, (12:26) que está acá en pruebas.md
(12:28) Pruebas de 29 en total para cada una de las historias de usuario, (12:32) de las cuales sólo fallamos en dos, en la 19 y en la 24. (12:36) ¿Cuáles eran? (12:37) La 19 era que el sistema solicitaba ingresar manualmente la fecha, (12:41) ya eso lo cambiamos y lo hace automático. (12:43) Y el 24 que el sistema informaba que no existían órdenes para una moto que no estaba registrada.
(12:47) Entonces ya vemos que el sistema, si hay una moto que no está registrada, (12:51) pues notifica que evidentemente primero hay que registrarla, que no existe pues la moto. (12:57) Y pues como Product Owner ya vuelvo a digo, le doy aceptación a estos casos de usuario. (13:02) Ahora bien, le doy un paso a Daniela con la retrospectiva.

**Daniela Meza**

(13:06) Bueno, en la retrospectiva tenemos cuatro aspectos. (13:09) Queremos continuar documentando los errores con un resultado (13:12) y pues hacer las correcciones y validando pues todo y documentando. (13:19) Queremos comenzar a, que es como algo por mejorar, (13:23) avisar en el grupo antes de integrar cambios en main, (13:26) porque pues cuando hacíamos muchos cambios al mismo tiempo se presentaban errores.
(13:30) Y eso mismo es la parte de dejar de hacer, que publicar cambios sin avisar el equipo, (13:36) pues para evitar los errores, porque durante el sprint se rechazó un push, (13:40) porque pues la rama presentaba diferentes cambios. (13:44) Y en las métricas tenemos que las cuatro historias que pusimos están aceptadas, (13:49) la velocidad fueron 10 puntos completados y la tasa determinada fue el 100%, (13:53) pues porque se completaron los 10 puntos correspondientes. (13:57) Finalmente vamos a cerrar con el refinamiento y planificación del segundo sprint.

**Linderman Guerrero**

(14:01) ¿Qué es el refinamiento? Básicamente revisamos el sprint y dialogamos nuevamente con don Hernán. (14:06) Él se le olvidó comentarnos algo, eso no pasa nada, nos adaptamos (14:09) y creamos la nueva historia de usuario. ¿Qué era lo que él quería? (14:13) Él quería que cuando la moto estuviera lista se le mostrara el celular del cliente para él llamarlo.
(14:19) Entonces creamos esto como historia de usuario 13 y le dimos una alta prioridad, (14:22) porque es algo que a él le urge, que se le ocurre y significa que es importante. (14:27) Como nosotros vimos, teníamos las cuatro historias de usuario del sprint 1 bien finalizadas en un 100%. (14:31) Ahora para el siguiente sprint teníamos todo el resto de historias de usuario, (14:35) pero nosotros decidimos solo dejar estas cuatro.
(14:37) Control de permisos de acceso, asignar mecánicos, actualizar estado de órdenes (14:41) y la nueva, visualizar celular del cliente cuando la moto está lista. (14:46) Inicialmente solo eran 10 puntos propuestos, pero lo dejamos en 11 (14:49) porque esta, a pesar de que solo le dimos el valor de un punto, es muy importante, (14:53) ya que el funcionamiento del negocio lo sabe don Hernán y no vamos a contradecirlo. (14:58) Finalmente, para concluir, podemos ver cómo se trabajó el tablero.
(15:02) Acá ya no hay nada en progreso porque todo quedó listo. (15:05) Nuevamente vemos acá que ya las historias se pasaron de un lado a otro, (15:08) se finalizaron, como vemos acá, se cumplían los requisitos y se creó la historia de usuario 13 (15:12) con sus criterios de aceptación. (15:15) Y pues finalmente solo queda por decir que el sprint terminó 1 con 4 historias de usuario (15:20) bien desarrolladas y aceptadas.
(15:22) El sprint 2 lo dejamos nuevamente con 4 historias de usuario aceptadas (15:25) y nos quedan historias de usuario de la HU7 a la 11 en el product backlog (15:29) para otros sprints y poder completar el proyecto de moto rápido. (15:34) Así que esto sería todo, profe. (15:36) Le agradecemos la atención prestada.