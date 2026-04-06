# Referência D2 para Diagramas C4 — Buildbox

**Versão:** 2.0 | **Ferramenta:** D2 (d2lang.com) | **Escopo:** Sintaxe D2, estética Buildbox, exemplos e regras

---

## Por que D2

- Layout ELK com roteamento profissional de setas
- Temas dark nativos (200 = Dark Mauve)
- Containers aninhados com boundaries visuais
- Sem dependência de browser/Puppeteer
- SVG vetorial nativo → PNG transparente via rsvg-convert

## Pré-requisitos

```bash
brew install d2        # v0.7+
brew install librsvg   # rsvg-convert
```

---

## Pipeline de renderização

```bash
# 1. D2 → SVG (tema 200, layout ELK, escala 2x, padding 60)
d2 --theme 200 --layout elk --pad 60 --scale 2 diagram.d2 diagram.svg

# 2. Fundo transparente (remover cor do tema via CSS)
sed -i '' 's/\.fill-N7{fill:#1E1E2E;}/\.fill-N7{fill:none;}/g' diagram.svg

# 3. SVG → PNG transparente (192 DPI = 2x resolução)
rsvg-convert -d 192 -p 192 -o diagram.png diagram.svg
```

---

## Regras obrigatórias

1. **`direction: right`** no nível raiz — SEMPRE horizontal/widescreen
2. **Sem título/subtítulo** — o slide da apresentação já tem
3. **Sem `shape: person`** — usar `rectangle` com `border-radius: 20` para atores
4. **Sem `|md ... |` dentro de containers aninhados** — usar strings com `\n`
5. Blocos `|md ... |` permitidos APENAS em elementos de nível raiz
6. **Fundo transparente** nos PNGs finais
7. **Max 15 elementos** por diagrama
8. **Textos em português**
9. **Protocolo nas relações** — "REST/JSON", "HTTPS", "TCP/SQL"
10. **Labels de relação** com `font-color: "#555555"` (legível em fundo claro e escuro)

---

## Paleta Buildbox

### Cores por tipo de elemento

| Tipo | fill | stroke | font-color |
|------|------|--------|------------|
| Ator principal | `#3EB489` | `#2d8a6a` | `#ffffff` |
| Ator secundário | `#4da6ff` | `#3a8ad6` | `#ffffff` |
| Ator terciário | `#7B61FF` | `#5a3fbe` | `#ffffff` |
| Sistema principal | `#3EB489` | `#2d8a6a` | `#ffffff` |
| API/Serviço externo | `#7B61FF` | `#5a3fbe` | `#ffffff` |
| WhatsApp/Social | `#25D366` | `#1da851` | `#ffffff` |
| Analytics/Firebase | `#FF8C42` | `#d6732f` | `#ffffff` |
| Erro/Crash | `#ff6b6b` | `#cc5555` | `#ffffff` |
| Cache/Storage | `#4a3a2a` | `#FF8C42` | `#ffffff` |
| Secure Storage | `#4a2a2a` | `#ff6b6b` | `#ffffff` |
| Worker/Mock | `#333344` | `#888888` | `#aaaaaa` |
| Boundary | `#111122` | `#333355` | `#888899` |
| Inativo/Secundário | `#555577` | `#444466` | `#D9D9D9` |

### Gradiente de camadas (C4 Container)

```
Presentation:    fill="#1a4a3a"  stroke="#3EB489"
Application:     fill="#2a3a5a"  stroke="#4da6ff"
Domain:          fill="#3a2a5a"  stroke="#7B61FF"
Infrastructure:  fill="#4a2a5a"  stroke="#9B71FF"
```

### Shapes por tipo

| Tipo | shape | extras |
|------|-------|--------|
| Ator | `rectangle` | `border-radius: 20`, `bold: true` |
| Serviço/API | `rectangle` | `border-radius: 8-12` |
| Sistema principal | `rectangle` | `border-radius: 12`, `shadow: true` |
| Banco/Cache | `cylinder` | — |
| Fila/Worker | `hexagon` | — |
| Boundary | container D2 | label + estilos boundary |

### Font sizes

| Contexto | font-size |
|----------|-----------|
| Sistema principal | 18 |
| Boundary label | 16-18 |
| Ator | 16 |
| Camada interna | 15 |
| Sistema externo | 14 |
| Storage/Worker | 12-13 |
| Labels de relação | 12-13 |

---

## Exemplos de código D2

### C4 Contexto (Nível 1)

Visão de alto nível: atores, sistema central, sistemas externos.

```d2
direction: right

# --- Atores ---
mecanico: {
  label: "Mecanico\nde Oficina"
  shape: rectangle
  style.fill: "#3EB489"
  style.stroke: "#2d8a6a"
  style.font-color: "#ffffff"
  style.font-size: 16
  style.border-radius: 20
  style.bold: true
}

admin: {
  label: "Administrador"
  shape: rectangle
  style.fill: "#4da6ff"
  style.stroke: "#3a8ad6"
  style.font-color: "#ffffff"
  style.font-size: 16
  style.border-radius: 20
  style.bold: true
}

# --- Sistema central ---
app: {
  label: "App Mobile\nReact Native + Expo\niOS & Android"
  shape: rectangle
  style.fill: "#3EB489"
  style.stroke: "#2d8a6a"
  style.font-color: "#ffffff"
  style.font-size: 18
  style.shadow: true
  style.border-radius: 12
  style.bold: true
}

# --- Sistemas externos ---
api: {
  label: "API REST V4\nCatalogo 2M+ SKUs"
  shape: rectangle
  style.fill: "#7B61FF"
  style.stroke: "#5a3fbe"
  style.font-color: "#ffffff"
  style.font-size: 14
  style.border-radius: 8
}

firebase: {
  label: "Firebase Analytics\nMetricas de uso"
  shape: rectangle
  style.fill: "#FF8C42"
  style.stroke: "#d6732f"
  style.font-color: "#ffffff"
  style.font-size: 14
  style.border-radius: 8
}

# --- Relações ---
mecanico -> app: "Busca pecas" {
  style.stroke: "#3EB489"
  style.font-size: 13
  style.font-color: "#555555"
}

app -> api: "REST/JSON" {
  style.stroke: "#7B61FF"
  style.font-size: 13
  style.font-color: "#555555"
}

app -> firebase: "Eventos de uso" {
  style.stroke: "#FF8C42"
  style.font-size: 13
  style.font-color: "#555555"
}
```

### C4 Contêineres (Nível 2)

Camadas internas do sistema + integrações.

```d2
direction: right

# --- App Boundary ---
app: {
  label: "App Mobile (React Native + Expo)"
  style.fill: "#1a2a3a"
  style.stroke: "#3EB489"
  style.font-color: "#3EB489"
  style.font-size: 18
  style.border-radius: 16

  presentation: {
    label: "Presentation Layer\nScreens — Components — Navigation"
    style.fill: "#1a4a3a"
    style.stroke: "#3EB489"
    style.font-color: "#ffffff"
    style.font-size: 15
    style.border-radius: 10
  }

  application: {
    label: "Application Layer\nHooks — State — Queries"
    style.fill: "#2a3a5a"
    style.stroke: "#4da6ff"
    style.font-color: "#ffffff"
    style.font-size: 15
    style.border-radius: 10
  }

  domain: {
    label: "Domain Layer\nInterfaces — Transforms"
    style.fill: "#3a2a5a"
    style.stroke: "#7B61FF"
    style.font-color: "#ffffff"
    style.font-size: 15
    style.border-radius: 10
  }

  infra: {
    label: "Infrastructure Layer\nAPI Client — Cache — Auth"
    style.fill: "#4a2a5a"
    style.stroke: "#9B71FF"
    style.font-color: "#ffffff"
    style.font-size: 15
    style.border-radius: 10
  }

  presentation -> application: "" {style.stroke: "#666666"}
  application -> domain: "" {style.stroke: "#666666"}
  domain -> infra: "" {style.stroke: "#666666"}
}

# --- Storages ---
cache: {
  label: "Cache Local\nstale-while-revalidate"
  shape: cylinder
  style.fill: "#4a3a2a"
  style.stroke: "#FF8C42"
  style.font-color: "#ffffff"
  style.font-size: 13
}

# --- Sistemas externos ---
api: {
  label: "API REST\nBackend"
  shape: rectangle
  style.fill: "#7B61FF"
  style.stroke: "#5a3fbe"
  style.font-color: "#ffffff"
  style.font-size: 14
  style.border-radius: 8
}

# --- Relações ---
app.application -> cache: "Query cache" {
  style.stroke: "#FF8C42"
  style.font-size: 12
  style.font-color: "#555555"
}

app.infra -> api: "REST/JSON" {
  style.stroke: "#7B61FF"
  style.font-size: 13
  style.font-color: "#555555"
}
```

### Fluxo de Dados / Autenticação

Para fluxos que não são C4 puro (auth tiers, data flow, etc.).

```d2
direction: right

# --- Boundaries com elementos internos ---
fluxo: {
  label: "Fluxo Principal"
  style.fill: "#111122"
  style.stroke: "#333355"
  style.font-color: "#888899"
  style.font-size: 16
  style.border-radius: 16

  step1: {
    label: "① Entrada\nUsuario busca"
    style.fill: "#2d5a3d"
    style.stroke: "#3EB489"
    style.font-color: "#ffffff"
    style.font-size: 14
    style.border-radius: 10
  }

  step2: {
    label: "② Processamento\nCache + API"
    style.fill: "#4a3a2a"
    style.stroke: "#FF8C42"
    style.font-color: "#ffffff"
    style.font-size: 14
    style.border-radius: 10
  }

  step3: {
    label: "③ Resultado\nDados processados"
    style.fill: "#3EB489"
    style.stroke: "#2d8a6a"
    style.font-color: "#ffffff"
    style.font-size: 14
    style.border-radius: 10
  }

  step1 -> step2: "" {style.stroke: "#888888"}
  step2 -> step3: "Dados" {
    style.stroke: "#3EB489"
    style.font-size: 12
    style.font-color: "#555555"
  }
}
```

---

## Kits de diagramas por complexidade

| Kit | Critério | Diagramas |
|-----|----------|-----------|
| **Enxuto** | BX Start, ≤4 meses, integrações simples | c4_context + c4_container |
| **Intermediário** | BX Engage, 4-8 meses, 1-2 integrações | c4_context + c4_container + auth_data_flow |
| **Robusto** | BX Accelerate/Pro, 8+ meses, múltiplas integrações | c4_context + c4_container + c4_component + deployment + integration_flow |

---

## Estrutura de output

```
output/{slug}/diagrams/
├── c4_context.d2               ← fonte D2
├── c4_context.svg              ← SVG transparente
├── c4_context.png              ← PNG transparente (TrueColorAlpha)
├── c4_container.d2
├── c4_container.svg
├── c4_container.png
├── [auth_data_flow.d2]         ← kit intermediário+
├── [auth_data_flow.svg]
├── [auth_data_flow.png]
├── [c4_component.d2]           ← kit robusto
├── [c4_deployment.d2]          ← kit robusto
├── [integration_flow.d2]       ← se integrações enterprise
└── diagrams_manifest.json
```
