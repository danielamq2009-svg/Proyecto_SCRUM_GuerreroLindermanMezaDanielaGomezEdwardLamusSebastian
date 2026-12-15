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

![Tablero Kanban 1](evidencias/tablero_kanban_1.png)

![Tablero Kanban 2](evidencias/tablero_kanban_2.png)

**Captura del Daily Standup #1:**

![Daily Standup 1](evidencias/05_daily_01.png)