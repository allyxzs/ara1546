<p align="center"><img src="assets/demo.gif" alt="Demo ARA 1546" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo ARA 1546" width="120"></p>

# ARA 1546 — Guía del Denunciante

**Un megáfono-faro que explica canales de denuncia y protecciones — solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1546/actions/workflows/ci.yml/badge.svg)

> **Advertencia jurídica:** esta guía **no** sustituye a un abogado ni a un organismo oficial, **no** garantiza protección ni anonimato y no es asesoramiento jurídico. Las leyes y protecciones varían por país y sector — verifica el canal oficial de tu país y sector antes de denunciar.

## Qué hace

ARA 1546 explica, de forma genérica y sin conexión, qué canal de denuncia tiende a encajar en una situación. A partir del tipo de hecho (corrupción, fraude, mal uso de fondos públicos, seguridad, medio ambiente, acoso, discriminación, datos personales), el sector, el anonimato necesario y circunstancias como un jefe implicado o amenazas previas, ordena nueve canales genéricos (ética interna, defensoría, regulador externo, órgano de auditoría, fiscalía, policía, inspección laboral, colegio profesional, prensa como último recurso) con motivos, puntúa el riesgo de represalias con reductores concretos y revisa la lista de preservación de evidencias.

- Panel megáfono-faro (naranja `#f97316`, vidrio oscuro) con arcos de señal pulsantes
- Barras de encaje de canal, número grande de riesgo de represalias, fichas de la lista
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión

## Interfaz

![ARA 1546](assets/print.png)

## Gráfico generado por el propio código

![gráfico](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. (Python 3, solo biblioteca estándar)

```bash
./bin/ara1546 demo
./bin/ara1546 guide exemplo/caso.json
./bin/ara1546 grafico assets/grafico.svg
./bin/ara1546 serve   # http://127.0.0.1:15460
make check
```

## Demo determinista

```text
ARA 1546 — Whistleblower Guide (demo, 2026-12-18)
fact=public_funds sector=public anonymity=required
- audit_body               100  fact_fit, public_sector, go_external, anonymous_reports_often_accepted, high_value
- ombudsman                 97  fact_fit, public_sector, go_external, anonymous_reports_often_accepted
- prosecutor                82  fact_fit, go_external, anonymous_reports_often_accepted, high_value
top=audit_body · retaliation risk 67 (high) · evidence 4/8 (50%)
```

## Ejemplo de entrada

Mira [`exemplo/`](exemplo/) — datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión. El caso de la demo es inventado; nunca pegues datos reales que identifiquen a alguien en copias compartidas.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1546","porta":15460}` |
| GET | `/api/demo` | guía de la demo determinista |
| POST | `/api/guide` | analiza un objeto de caso (mira `exemplo/caso.json`) |

## Pruebas

```bash
make test
make check   # pruebas + diff byte a byte del gráfico + demo + ejemplo
```

## Privacidad

Funciona solo en `127.0.0.1:15460`, sin conexión, sin telemetría, sin CDN y sin nube. Nada de lo que escribes se envía ni se almacena en el servidor. Interfaz trilingüe (EN predeterminado, PT, ES) con preferencia guardada en `localStorage`.

## Límites honestos

Explicador genérico con reglas fijas y transparentes — no es asesoramiento jurídico. **No** sustituye a un abogado ni a un organismo oficial, **no** garantiza protección ni anonimato y no conoce la ley de protección al denunciante de tu país. Verifica el canal oficial, sus reglas de anonimato y protecciones antes de denunciar, y considera asesoramiento jurídico previo cuando el riesgo sea alto. No retires documentos originales ni infrinjas la ley para obtener evidencias.

## Licencia

MIT © 2026 allyxzs. Mira [LICENSE](LICENSE).
