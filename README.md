# Examen práctico: biblioteca de préstamos con un agente

Vas a completar el módulo de préstamos de una biblioteca con OpenCode (u otro agente), siguiendo el mismo flujo del laboratorio S3: memoria del proyecto, plan, test primero, implementación, verificación y commit.
Trabajo individual. Se evalúa cómo diriges y compruebas al agente, no cuánto código escribe.

## Requisitos

- Python 3.10 o superior, con pytest:

  ```
  python -m pip install pytest
  ```

- Git con tu identidad configurada:

  ```
  git config --global user.name "Tu Nombre"
  git config --global user.email "tu@correo.com"
  ```

- OpenCode instalado y conectado a un modelo (`/connect`).

## Los archivos

| Archivo | Qué es |
|---|---|
| `prestamos.py` | Las funciones de la biblioteca. `prestar` y `dias_de_atraso` ya están escritas; `devolver`, `calcular_multa` y `renovar` están por implementar. Las reglas de cada una están en su docstring. **Aquí trabajas.** |
| `test_prestamos.py` | Los tests que vienen con el proyecto, que sirven de modelo. **Tus tests van aquí.** |
| `reporte.py` | Muestra en la terminal una tabla con préstamos de ejemplo. No lo modifiques. |
| `catalogo.py` | Guarda los préstamos en `prestamos.json`. No lo modifiques. |
| `ai-log.md` | Tu bitácora de IA: una plantilla, un ejemplo y la declaración de uso de IA. |
| `.gitignore` | Lo que Git no debe guardar: `prestamos.json` y las cachés de Python y pytest. |

El dinero se maneja en **céntimos** (enteros): `50` significa S/ 0.50.

No asumas que el código provisto está libre de errores.

## Paso 0: mira el proyecto

```
python -m pytest
```

Deben pasar los 10 tests. Luego:

```
python reporte.py
```

La tabla muestra `pendiente` en las columnas que dependen de funciones que aún no están implementadas. Vuelve a ejecutar `python reporte.py` cada vez que implementes una función.

## Paso 1: Git y memoria del proyecto

Si creaste tu repositorio con **Use this template** en GitHub, clónalo con `git clone`. Si descargaste la carpeta, conviértela en un repositorio:

```
git init
git add .
git commit -m "chore: proyecto base"
```

Solo después abre OpenCode en la carpeta del proyecto (recuerda: `/undo` restaura archivos solo dentro de un repositorio de Git):

```
opencode
```

Ejecuta `/init` y revisa el `AGENTS.md` que propone (si `/init` no existe en tu versión, escríbelo tú). Debe:

- [ ] incluir los comandos `python -m pytest` y `python reporte.py`;
- [ ] decir que no se tocan `catalogo.py` ni `reporte.py`;
- [ ] permitir solo la biblioteca estándar (pytest solo para los tests);
- [ ] pedir los mensajes de error exactos de los docstrings;
- [ ] decir que el dinero se maneja en céntimos enteros;
- [ ] prohibir cambiar un test solo para que pase.

Borra lo que el agente puede deducir leyendo el código: la descripción archivo por archivo y los consejos genéricos. Anota en `ai-log.md` qué cambiaste y por qué:

```
git add AGENTS.md ai-log.md
git commit -m "docs: AGENTS.md revisado"
```

## Paso 2: plan

Pulsa Shift+Tab para cambiar al agente **Plan** y pide un plan, sin código:

> Quiero implementar `devolver` y `calcular_multa` de `prestamos.py` con TDD, una función a la vez. Propón un plan: para cada función, qué tests escribirías (uno por cada regla del docstring, incluidos los casos límite) y en qué orden. No escribas código todavía.

Critica el plan antes de aceptarlo:

- ¿Cubre cada regla del docstring y sus casos límite?
- ¿Empieza por los tests?
- ¿Propone tocar `catalogo.py` o `reporte.py`, o agregar dependencias?

Ajústalo con otro prompt si hace falta y anota en `ai-log.md` qué aceptaste, qué rechazaste y por qué.

## Paso 3: RED de `devolver`

Cambia al agente **Build** (Shift+Tab) y pide solo los tests, sin implementar la función. También puedes escribirlos tú.

> Escribe en `test_prestamos.py` los tests de `devolver`, uno por cada regla de su docstring, con el mismo estilo que los tests de `prestar`. No modifiques `prestamos.py`.

```
!python -m pytest
```

Los tests nuevos deben fallar con `NotImplementedError`: eso es RED. Si alguno pasa con la función sin implementar, ese test no prueba lo que crees. Haz el commit del RED:

```
git add test_prestamos.py
git commit -m "test: devolver (RED)"
```

## Paso 4: GREEN de `devolver`

> Implementa `devolver` en `prestamos.py` para que pasen los tests. No modifiques los tests.

Verifica tú mismo con `!python -m pytest` y `!python reporte.py`. Revisa el cambio con `git diff` y haz el commit:

```
git add prestamos.py
git commit -m "feat: devolver"
```

## Paso 5: `calcular_multa`

Repite el ciclo: primero los tests (RED, con su commit), luego la implementación (GREEN, con su commit). Tus tests deben cubrir el caso normal, los errores y los casos límite que indican los docstrings de `calcular_multa` y de las funciones que usa.

> Escribe en `test_prestamos.py` los tests de `calcular_multa`: el caso normal, los errores y los casos límite que indican su docstring y los de las funciones que usa. Los valores esperados deben salir de los docstrings, no de lo que devuelve el código. No modifiques `prestamos.py`.

```
git add test_prestamos.py
git commit -m "test: calcular_multa (RED)"
```

> Implementa `calcular_multa` en `prestamos.py` para que pasen los tests. No modifiques los tests.

```
git add prestamos.py
git commit -m "feat: calcular_multa"
```

Los valores esperados de tus tests salen del **docstring**, no de lo que devuelve el código. Ejecuta `python reporte.py` y revisa la tabla con atención.

### Si encuentras un error en el código provisto

No cambies el test ni compenses el error dentro de otra función: corrígelo en su origen, en este orden.

1. Si tienes cambios sin commit en `prestamos.py`, apártalos con `git stash`.
2. Pide un test que demuestre el error y comprueba que falla:

   > Escribe en `test_prestamos.py` un test de `<función con el error>` que demuestre este error: `<qué esperabas según el docstring y qué obtuviste>`. No modifiques `prestamos.py`.

   ```
   git add test_prestamos.py
   git commit -m "test: <función con el error> (RED)"
   ```

3. Corrige la función en su origen, comprueba que todo pasa y haz el commit:

   ```
   git add prestamos.py
   git commit -m "fix: <qué corregiste>"
   ```

4. Recupera tus cambios con `git stash pop` y sigue con el ciclo de `calcular_multa`.

Anota el error, cómo lo detectaste y cómo lo corregiste en una entrada de `ai-log.md`.

## Paso 6 (opcional): `renovar`

Si te queda tiempo, haz `renovar` con el mismo ciclo.

## Paso 7: cierre

Completa la **declaración de uso de IA** al final de `ai-log.md`, haz el último commit y sube tu repositorio:

```
git push
```

## Comandos útiles de OpenCode

| Comando | Para qué sirve |
|---|---|
| Shift+Tab | Cambiar entre los agentes Plan y Build |
| `@archivo` | Adjuntar un archivo al prompt, por ejemplo `@prestamos.py` |
| `!comando` | Ejecutar un comando en la terminal, por ejemplo `!python -m pytest` |
| `/init` | Crear o actualizar `AGENTS.md` |
| `/undo` y `/redo` | Deshacer o rehacer el último cambio (Ctrl+X U / Ctrl+X R) |
| `/compact` | Resumir la sesión cuando se hace larga |
| `/connect` | Conectar otro proveedor de modelos |

## Restricciones

- No modifiques `catalogo.py` ni `reporte.py`.
- Solo la biblioteca estándar de Python (pytest solo para los tests).
- Los mensajes de error deben ser exactamente los de los docstrings.
- El dinero se maneja en céntimos enteros.
- Nunca cambies un test para que pase.
- No subas `prestamos.json`.

## Entregable

Tu repositorio público en GitHub con:

- `AGENTS.md` revisado por ti;
- todos los tests en verde (`python -m pytest`), incluidos los tuyos de `devolver` y `calcular_multa`;
- al menos 6 commits, con cada RED antes de su GREEN (compruébalo con `git log --oneline`);
- `catalogo.py` y `reporte.py` sin cambios, sin dependencias nuevas y sin `prestamos.json`;
- `ai-log.md` con al menos 4 entradas (AGENTS.md, plan, RED/GREEN y cualquier error detectado) con los prompts literales y tus decisiones;
- la declaración de uso de IA completa.

Pega la URL de tu repositorio en la página del examen antes de la hora límite.

## Problemas frecuentes

| Problema | Solución |
|---|---|
| `python` abre la Microsoft Store (Windows) | Usa `py` en lugar de `python`, o desactiva el alias en Configuración > Aplicaciones > Alias de ejecución |
| En Mac, `python` no existe | Usa `python3` |
| Al extraer el ZIP quedó una carpeta dentro de otra | Abre la terminal en la carpeta que contiene `prestamos.py` |
| `git commit` pide tu identidad | Ejecuta los dos comandos `git config --global` de los requisitos |
| `git push` pide usuario y contraseña | GitHub no acepta tu contraseña: usa el inicio de sesión del navegador que abre Git o un token personal |
| `No module named pytest` | `python -m pip install pytest` |
| El modelo gratuito deja de responder | Conecta otro proveedor con `/connect` |
| `/undo` no restauró los archivos | Revisa que hiciste `git init` (o `git clone`) y el primer commit |
