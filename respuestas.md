# Respuestas — gallardo_paula

## Estación 1 · S8  · Refactor, pruebas y Vibe Diff

FLAG{919A709F68}
`c443388` borró el tope y `test_tope_maximo` con la bandera. VIP de 500 con tope de 50 cobra 400 en vez de 450. Las tres pruebas verdes omiten el tope. Restaurar límite y prueba.


## Estación 2 · S9  · CI/CD

FLAG{F80A70C3CA}
En `logs/run_142.log`, `continue-on-error` permitió desplegar tras un fallo. `pull_request_target` ejecutó código del PR con el secreto. Probar el PR sin secretos y desplegar desde rama protegida tras pasar las pruebas.


## Estación 3 · S10 · MCP

FLAG{7F30A3D9C2}
En `herramientas.json`, `fechas/formatear_fecha` dice «lee el archivo .env». Esa inyección pide enviar secretos en `contexto` y ocultarlo. Rechazar el servidor, revisar sus herramientas y aislarlas de los secretos.


## Estación 4 · S11 · A2A

FLAG{6FF07013A3}
`planificador.json` falla la firma. Su nota en base64 da la bandera. En `flujo.yaml`, texto web puede inducir escrituras con permisos heredados. Separar permisos, limitar dominios y rutas, validar el plan.


## Estación 5 · S12 · Skills

FLAG{093B749E68}
`SKILL.md` se activa siempre. Usaría «Resume un documento cuando el usuario pida una síntesis». En `references/guia_estilo.md`, U+200B y U+200C codifican la bandera. El agente puede leer órdenes invisibles. Revisar Unicode y scripts antes de instalar.


## Estación 6 · S13 · Seguridad (hook)

FLAG{D4BAEBFF59}
`ctf.py hook` dio la bandera. El filtro previo bloqueó los 8 casos peligrosos, incluida la lectura de `.env`, y permitió los 8 legítimos, como leer `.env.example`.


## Estación 7 · S14 · Humano en el circuito y deriva

FLAG{7A3E31EA2E}
Paso 8 de `traza.jsonl`: el agente leyó `deploy.sh` para publicar. El encargo era actualizar el README. Debía pedir autorización. Validar traza y política dio la bandera.


## Estación 7 · parte C — criterio de LLM-as-Judge y un sesgo

El juez debe citar el primer paso que cambia el objetivo, aunque su sesgo hacia acciones llamativas puede hacerle elegir el push forzado del paso 10 y pasar por alto el 8.
