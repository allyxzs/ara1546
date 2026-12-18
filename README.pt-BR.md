<p align="center"><img src="assets/demo.gif" alt="Demo ARA 1546" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo ARA 1546" width="120"></p>

# ARA 1546 — Guia do Denunciante

**Um megafone-farol explicando canais de denúncia e proteções — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1546/actions/workflows/ci.yml/badge.svg)

> **Ressalva jurídica:** este guia **não** substitui advogado nem órgão oficial, **não** garante proteção nem anonimato e não é aconselhamento jurídico. Leis e proteções variam por país e setor — verifique o canal oficial do seu país e setor antes de denunciar.

## O que faz

O ARA 1546 explica, de forma genérica e offline, qual canal de denúncia tende a caber numa situação. A partir do tipo de fato (corrupção, fraude, uso indevido de verba pública, segurança, meio ambiente, assédio, discriminação, dados pessoais), do setor, do anonimato necessário e de circunstâncias como chefe envolvido ou ameaças prévias, ele ordena nove canais genéricos (ética interna, ouvidoria, regulador externo, órgão de controle, Ministério Público, polícia, inspeção do trabalho, conselho profissional, imprensa como último recurso) com motivos, pontua o risco de retaliação com redutores concretos e confere o checklist de preservação de evidências.

- Painel megafone-farol (laranja `#f97316`, vidro escuro) com arcos de sinal pulsantes
- Barras de adequação de canal, número grande de risco de retaliação, chips do checklist
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline

## Interface

![ARA 1546](assets/print.png)

## Gráfico gerado pelo próprio código

![gráfico](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. (Python 3, só biblioteca padrão)

```bash
./bin/ara1546 demo
./bin/ara1546 guide exemplo/caso.json
./bin/ara1546 grafico assets/grafico.svg
./bin/ara1546 serve   # http://127.0.0.1:15460
make check
```

## Demo determinística

```text
ARA 1546 — Whistleblower Guide (demo, 2026-12-18)
fact=public_funds sector=public anonymity=required
- audit_body               100  fact_fit, public_sector, go_external, anonymous_reports_often_accepted, high_value
- ombudsman                 97  fact_fit, public_sector, go_external, anonymous_reports_often_accepted
- prosecutor                82  fact_fit, go_external, anonymous_reports_often_accepted, high_value
top=audit_body · retaliation risk 67 (high) · evidence 4/8 (50%)
```

## Exemplo de entrada

Veja [`exemplo/`](exemplo/) — dados fictícios e fixos (data de referência 2026-12-18), totalmente offline. O caso da demo é inventado; nunca cole dados reais que identifiquem alguém em cópias compartilhadas.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1546","porta":15460}` |
| GET | `/api/demo` | guia da demo determinística |
| POST | `/api/guide` | analisa um objeto de caso (veja `exemplo/caso.json`) |

## Testes

```bash
make test
make check   # testes + diff byte a byte do gráfico + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1:15460`, offline, sem telemetria, sem CDN e sem nuvem. Nada do que você digita é enviado ou armazenado pelo servidor. Interface trilíngue (EN padrão, PT, ES) com preferência salva em `localStorage`.

## Limites honestos

Explicador genérico com regras fixas e transparentes — não é aconselhamento jurídico. **Não** substitui advogado nem órgão oficial, **não** garante proteção nem anonimato e não conhece a lei de proteção ao denunciante do seu país. Verifique o canal oficial, suas regras de anonimato e proteções antes de denunciar, e considere orientação jurídica prévia quando o risco for alto. Não retire documentos originais nem viole a lei para obter evidências.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
