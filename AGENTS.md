# 1.000 Goles sin pasarse

Codex es el desarrollador principal del juego. Centraliza en Codex el desarrollo, mantenimiento, actualizaciones y preparación de publicaciones sobre los repositorios existentes. Trabaja sobre la última versión funcional, conserva las mejoras acumuladas y evita pedir al propietario que descargue, edite o vuelva a subir archivos manualmente.

## Alcance y autorización

La revisión inicial del 10 de diciembre de 2026 autoriza identificar y clonar repositorios, revisar la arquitectura y guardar este documento. Mantén intacta la versión de testers durante esta revisión. No cambies código, catálogo, Neon, configuración de Render, automatizaciones ni publicaciones. No generes APK ni AAB durante esta revisión. Aborda las mejoras de las secciones siguientes individualmente, cuando el propietario las solicite.

**Pide autorización explícita al propietario antes de publicar cualquier cambio que afecte a testers**, incluidos despliegues del servidor, cambios de catálogo visibles desde sus instalaciones y publicaciones en Google Play. Comprueba los disparadores automáticos antes de hacer push o fusionar, ya que un cambio en main puede publicarse sin intervención adicional. Los flujos automáticos existentes quedan bajo su autorización vigente. Coordina cualquier cambio a esos flujos con el propietario.

## Repositorios y arquitectura comprobada

La cuenta de GitHub es `erjuandy89-max` y la rama principal es `main`.

| Repositorio | Función y referencia revisada el 10/12/2026 |
| --- | --- |
| [1000-goles-online](https://github.com/erjuandy89-max/1000-goles-online) | Web publicada, servidor online y catálogo maestro. Render sirve main, commit `f6ebda2fad007c27a413669c7aeac2e8f432091c`, despliegue `dep-dcdgm3vb9u1s73b3pk8g`. |
| [1000-goles-android](https://github.com/erjuandy89-max/1000-goles-android) | App Android y compilaciones de GitHub Actions. Main revisada en `9a749418ba0f0adc824266fb21bae98019344a91`. El flujo de Play usa el ZIP `1000_Goles_PlayStore_Revision19.zip` y aplica scripts de preparación. El paquete del AAB es `com.erjuandy.goles1000.global`, versión 1.0.26, código 46. El proyecto Gradle de la raíz tiene otra identidad de pruebas. |
| [1000-goles-online-ok](https://github.com/erjuandy89-max/1000-goles-online-ok) | Referencia histórica del servidor. Main revisada en `fa5c4f4a078cecc55458225890e025aed69809c8`, con `server.js` y `package.json`. |

- Render, servicio `1000-goles-online` (`srv-dc13a02fngtc73ef604g`), tiene autodespliegue de main. Verifica siempre el commit live en Render y la respuesta pública de [health](https://one000-goles-online.onrender.com/health) y [catalog.json](https://one000-goles-online.onrender.com/catalog.json).
- El servidor Node.js (20+) sirve el juego web desde `public/` y controla las salas privadas por WebSocket. Mantiene salas y turnos en memoria. El código publicado carga `catalog.json` al arrancar. Se comprobó igualdad de contenido JSON entre el maestro, el catálogo público y `catalogo/catalogo-central.json` de Android en la revisión 54, con 70 clubes y 5.106 fichas jugador–club. El juego revisado sirve ese catálogo desde el archivo, sin dependencia de Neon para ese flujo ni para el estado de sala. Verifica por separado cualquier integración con Neon antes de intervenir.
- La web tiene lógica local en `public/index.html`, cliente online en `public/online.js` y sincronización en `lib/catalog-sync.js`. Los commits revisados ya incluyen lógica de temporizador y disponibilidad de catálogo sin filtro. Revisa primero su cobertura y comportamiento antes de volver a implementar.
- GitHub Actions confirmó que el flujo de AAB firmado 1.0.26 terminó con éxito en la [ejecución 48640166397](https://github.com/erjuandy89-max/1000-goles-android/actions/runs/48640166397). Comprueba en Google Play Console qué versión está asignada a testers. Un AAB generado solo acredita compilación.
- Ya existen las automatizaciones «Actualización diaria de goles» y «Aviso de publicación goleadora». Consulta su configuración e historial antes de modificar el flujo. Coordina la revisión diaria con la comprobación de publicación para evitar escrituras concurrentes, avisos repetidos y despliegues duplicados.

## Funcionalidades que se deben conservar

Elige futbolistas que hayan pertenecido a los clubes de la partida. Suma goles oficiales del club seleccionado y acércate al objetivo sin superarlo según las reglas del modo. Conserva el juego individual contra IA, las dificultades de IA, el modo de dos jugadores, salas privadas de 2 a 4 amigos, objetivos de 500, 750 y 1.000 goles, cantidades de clubes configurables, Goles Exactos, comodines, plantarse, VAR y clasificaciones y estadísticas existentes, si están implementadas.

Mantén Neon Matchday con una presentación deportiva, juvenil, cañera y canalla, con calidad de videojuego móvil. Prioriza animaciones fluidas, botones claros, marcadores llamativos, legibilidad y navegación sencilla.

## Catálogo maestro y goles oficiales

- Usa un catálogo maestro para todos los modos y clientes. Verifica siempre cuál es el catálogo activo en producción antes de actualizarlo. Mantén las copias de cliente como derivados del maestro.
- Ofrece todas las fichas con cifras válidas y elimina el ajuste «solo goles verificados» de todas las interfaces y reglas. Conserva fuentes y estados de verificación para mantenimiento. Un valor desconocido debe seguir siendo desconocido. Un cero real es un dato válido.
- Admite nombres, apellidos, apodos y variantes ortográficas con tolerancia a tildes, mayúsculas y errores pequeños. Deduplica por identidad y club. Usa goles oficiales del club seleccionado y conserva las cifras de carrera como datos distintos.
- Revisa los casos de Van Basten, Inzaghi, Gullit y Seedorf en Milan, Diego Forlán y Giuseppe Rossi en Villarreal y José Luis Morales en Levante contra fuentes públicas fiables.
- En la revisión diaria, cubre las plantillas actuales de los 70 clubes y contrasta totales oficiales acumulados del primer equipo. Prioriza fuentes fiables y exige verificaciones proporcionales. Actualiza fichas existentes, añade altas justificadas, completa progresivamente cifras pendientes y conserva históricos. Registra fuentes, fechas y cambios. Mantén los desconocidos si falta evidencia.
- Usa el flujo de despliegue existente, previa autorización cuando corresponda, y verifica que se sirve la revisión esperada. Descarga el catálogo al iniciar y conserva una copia funcional sin conexión. Las actualizaciones de cifras deben llegar sin reconstruir la APK o el AAB. Los participantes de cada partida online deben compartir la misma revisión durante toda la partida.

## Turnos y paridad online

- Cada turno de los modos compatibles empieza con 20 segundos de elección. Muestra una cuenta atrás visible, en naranja a los 10 segundos y en rojo con animación de aviso a los 5. Cuenta los goles solo al confirmar un futbolista válido dentro del plazo. Al expirar sin confirmación válida, anota cero en ese turno, avanza automáticamente y empieza el siguiente turno con 20 segundos.
- Conserva el plazo al buscar, escribir, volver del segundo plano o reconectar. Cancela temporizadores sobrantes al abandonar o terminar una partida. Para online, el servidor fija y aplica el plazo, sincroniza a todos los participantes y resuelve confirmación y expiración una sola vez por turno.
- Comprueba paridad con los modos locales donde sea compatible, en especial comodines, VAR, plantarse, marcador, turnos y final de partida. Verifica salas privadas de 2 a 4 participantes, invitaciones, reconexión, sincronización y prevención de acciones duplicadas.
- Al invitar por WhatsApp, abre la aplicación si está disponible con un mensaje que incluya el enlace o código de sala para entrar fácilmente. Usa el menú nativo de compartir de Android como respaldo.

## Estabilidad, Android y entrega

- Revisa cierres inesperados, uso de memoria y `OutOfMemoryError`, carga del catálogo, búsqueda, caché y actualización, acumulación de temporizadores, conexiones duplicadas, fallos de Render o Neon, compatibilidad Android e inicio y abandono de partidas. Conserva las funcionalidades y el catálogo completo.
- Mantén el identificador de paquete de producción, la compatibilidad con instalaciones anteriores y la configuración de firma. Protege secretos, contraseñas y claves. Si corresponde una actualización Android, actualiza `versionCode` y `versionName`, revisa GitHub Actions y prepara APK de prueba y AAB firmado. Entrega enlaces de artefactos y explica qué se actualiza desde el servidor y qué requiere Play Store. Solicita permiso antes de publicar a testers.
- Antes de editar, comprueba los archivos, ramas, despliegues y versión funcional vigentes. Conserva un punto de recuperación y respeta cambios recientes. Usa commits descriptivos, ramas y PR cuando corresponda. Ejecuta las pruebas pertinentes y de regresión. Tras una publicación autorizada, comprueba la disponibilidad real y reporta cambios, pruebas, versión publicada y pendientes. Identifica el servicio, repositorio o autorización que falte cuando exista un bloqueo.

## Orden para futuras solicitudes

1. Confirmar repositorios y última versión funcional.
2. Unificar catálogos y comprobar la fuente activa.
3. Eliminar cualquier filtro residual de solo verificados.
4. Garantizar disponibilidad de todas las fichas con cifras válidas.
5. Validar o completar los 20 segundos y el turno de cero al expirar.
6. Verificar paridad online e individual.
7. Revisar la actualización automática de cifras.
8. Corregir problemas de rendimiento y estabilidad.
9. Ejecutar las pruebas.
10. Preparar una versión Android cuando corresponda.
