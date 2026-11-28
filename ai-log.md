# Bitácora de IA

Esta bitácora registra cómo trabajaste con el agente durante el laboratorio: qué le pediste, qué propuso, qué decidiste y cómo lo comprobaste. No se evalúa cuánto código escribió la IA, sino tu criterio: por qué aceptaste, rechazaste o ajustaste cada propuesta. Agrega una entrada por cada paso del laboratorio, otra cada vez que deshagas un cambio del agente y otra por cada error que detectes.

## Plantilla

Copia este bloque para cada entrada nueva:

```markdown
### Entrada N

- **Fecha:** AAAA-MM-DD
- **Paso del laboratorio:** (por ejemplo: memoria del proyecto, plan, RED de devolver, GREEN de devolver, error detectado)
- **Prompt clave (literal):**
  > Pega aquí el prompt exacto que usaste.
- **Qué propuso el agente:** resumen en una o dos líneas.
- **Decisión:** aceptado / rechazado / ajustado. Por qué: ...
- **Cómo lo verifiqué:** tests (`python -m pytest`), reporte (`python reporte.py`), lectura del cambio...
```

## Ejemplo

### Entrada 1

- **Fecha:** el día del laboratorio
- **Paso del laboratorio:** memoria del proyecto (`/init`)
- **Prompt clave (literal):**
  > /init
- **Qué propuso el agente:** creó `AGENTS.md` con un resumen del proyecto, cómo ejecutarlo y una descripción de los archivos.
- **Decisión:** ajustado. Quité la descripción archivo por archivo, porque el agente la puede deducir leyendo el código. Agregué lo que no puede adivinar: que `catalogo.py` y `reporte.py` no se modifican, que los mensajes de error deben ser exactamente los del docstring y que nunca se cambia un test solo para que pase.
- **Cómo lo verifiqué:** leí el archivo completo antes de guardarlo y comprobé que los comandos que menciona funcionan: `python -m pytest` pasa los tests que vienen con el proyecto y `python reporte.py` muestra la tabla.

### Entrada 2

- **Fecha:** 2026-11-28
- **Paso del laboratorio:** memoria del proyecto (creación/revisión de `AGENTS.md`)
- **Prompt clave (literal):**
  > Create or update `AGENTS.md` for this repository.
- **Qué propuso el agente:** un `AGENTS.md` compacto en español con comandos (`python -m pytest`, `python reporte.py`), reglas (no modificar `catalogo.py`/`reporte.py`, solo stdlib, mensajes de error exactos de los docstrings, dinero en céntimos enteros, no cambiar tests, no subir `prestamos.json`) y flujo TDD (RED→commit→GREEN→commit, valores de docstrings, corregir errores en su origen).
- **Decisión:** aceptado. Se descartó la descripción archivo por archivo y los consejos genéricos; se conservó solo lo que el agente no puede deducir leyendo el código.
- **Cómo lo verifiqué:** leí `README.md`, `prestamos.py`, `catalogo.py`, `test_prestamos.py` y confirmó que los comandos y restricciones coinciden con el README y el código.

### Entrada 3

- **Fecha:** 2026-11-28
- **Paso del laboratorio:** RED de `devolver`
- **Prompt clave (literal):**
  > Escribe en `test_prestamos.py` los tests de `devolver`, uno por cada regla de su docstring, con el mismo estilo que los tests de `prestar`. No modifiques `prestamos.py`.
- **Qué propuso el agente:** 3 tests (`test_devolver_no_existe_da_error`, `test_devolver_ya_devuelto_da_error`, `test_devolver_registra_la_fecha_y_devuelve_el_prestamo`) e import de `devolver`.
- **Decisión:** aceptado. Los 3 fallan con `NotImplementedError` (RED). `prestamos.py` no se tocó.
- **Cómo lo verifiqué:** `python -m pytest` → 10 pasan, 3 fallan con `NotImplementedError`.

### Entrada 4

- **Fecha:** 2026-11-28
- **Paso del laboratorio:** GREEN de `devolver`
- **Prompt clave (literal):**
  > Implementa `devolver` en `prestamos.py` para que pasen los tests. No modifiques los tests.
- **Qué propuso el agente:** bucle sobre préstamos buscando el id; si ya devuelto → `ValueError`; si no → asigna fecha y retorna; si no existe → `ValueError`.
- **Decisión:** aceptado. Todos los tests pasan (13/13). `reporte.py` muestra las devoluciones registradas (multa sigue pendiente).
- **Cómo lo verifiqué:** `python -m pytest` (13 passed) y `python reporte.py`.

### Entrada 5

- **Fecha:** 2026-11-28
- **Paso del laboratorio:** RED de `calcular_multa`
- **Prompt clave (literal):**
  > Escribe en `test_prestamos.py` los tests de `calcular_multa`: el caso normal, los errores y los casos límite que indican su docstring y los de las funciones que usa. Los valores esperados deben salir de los docstrings, no de lo que devuelve el código. No modifiques `prestamos.py`.
- **Qué propuso el agente:** 6 tests (no devuelto, sin atraso en límite, sin atraso antes, un día, varios días, tope máximo) e import de `calcular_multa`.
- **Decisión:** aceptado. Los 6 fallan con `NotImplementedError` (RED). `prestamos.py` no se tocó.
- **Cómo lo verifiqué:** `python -m pytest` → 13 pasan, 6 fallan con `NotImplementedError`.

### Entrada 6

- **Fecha:** 2026-11-28
- **Paso del laboratorio:** GREEN de `calcular_multa` (y fix de `dias_de_atraso`)
- **Prompt clave (literal):**
  > Implementa `calcular_multa` en `prestamos.py` para que pasen los tests. No modifiques los tests.
- **Qué propuso el agente:** implementación de `calcular_multa` usando `dias_de_atraso` × 50 con tope 1000. Detecté además un error en `dias_de_atraso`: devolver en la fecha límite daba 1 día en vez de 0 (condición `<` en lugar de `<=` y `+1` sobrante). Lo corregí en su origen.
- **Decisión:** aceptado. Todos los tests pasan (19/19). `reporte.py` muestra multas correctas (incluye S/ 10.00 tope).
- **Cómo lo verifiqué:** `python -m pytest` (19 passed) y `python reporte.py`.

### Entrada 7

- **Fecha:** 2026-11-28
- **Paso del laboratorio:** plan de `renovar`
- **Prompt clave (literal):**
  > propon un plan para la funcion de renovar(), lo haremos con el mismo ciclo de tests primero y segundo su implementacion
- **Qué propuso el agente:** plan con 6 tests (no existe, ya devuelto, ya renovado, vencido, caso normal, hoy == límite) y ciclo RED→GREEN con commits.
- **Decisión:** aceptado como plan; pendiente de ejecución.
- **Cómo lo verifiqué:** revisión del plan contra el docstring de `renovar`.

### Entrada 8

- **Fecha:** 2026-11-28
- **Paso del laboratorio:** RED de `renovar`
- **Prompt clave (literal):**
  > pasemos a los tests para la funcion 'renovar' en 'test_prestamos.py', recuerda que no modifiques 'prestamos.py' antes de la implementacion
- **Qué propuso el agente:** 6 tests (no existe, ya devuelto, ya renovado, vencido, en límite, extiende 7 días) e import de `renovar`.
- **Decisión:** aceptado. Los 6 fallan con `NotImplementedError` (RED). `prestamos.py` no se tocó.
- **Cómo lo verifiqué:** `python -m pytest` → 19 pasan, 6 fallan con `NotImplementedError`.

### Entrada 9

- **Fecha:** 2026-11-28
- **Paso del laboratorio:** GREEN de `renovar`
- **Prompt clave (literal):**
  > ahora pasemos a la implementacion y test final, agrega la funcion renovar en 'prestamos.py'. Termina agregando este paso en la bitacora de ai-log.md
- **Qué propuso el agente:** implementación de `renovar` con validaciones en orden (no existe, devuelto, ya renovado, vencido) y extensión de +7 días sobre la fecha límite anterior.
- **Decisión:** aceptado. Todos los tests pasan (25/25). `reporte.py` se ejecutó sin cambios.
- **Cómo lo verifiqué:** `python -m pytest` (25 passed) y `python reporte.py`.

## Declaración de uso de IA

Completa esta sección al final del examen:

- **Modelo y proveedor:** (por ejemplo: el modelo y el servicio que usaste en OpenCode)
Se utilizo el programa de OpenCode, modelo BeamFree en Medium, con el compilador de VisualStudioCode para revisar el codigo y mensajes agregados por el agente
- **Qué hizo la IA:** ...
Implemento el plan del ciclo de desarollo, primero tests y luego la implementacion, dentro de las restricciones dadas.
- **Qué hice yo:** ...
Discercion de los resultados dados por el agente, que esten dentro de las normas y restricciones dadas, como tambien el seguimiento paso a paso del plan propuesto y manejo de comandos git desde la terminal.
