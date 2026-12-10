---
name: "Saberes Vivos"
description: "Sistema de design contemporâneo, orgânico e visual-primeiro para explorar tradições de bebidas, saberes locais e transformações ambientais em dispositivos móveis."
---

## Overview

**Saberes Vivos** é um sistema de design móvel pensado para públicos fora dos grandes centros urbanos, com leitura imediata, baixa carga textual e comunicação fortemente apoiada em cenas em camadas e pictogramas mudos. A estética combina **argila orgânica contemporânea** e **camadas tonais quentes**: superfícies claras em creme mineral, tons profundos de folha de mandioca e argila rosada, tipografia expressiva e amigável, e zero estereótipos folclóricos.

## Colors

A paleta parte de um verde-oliva profundo (`#3E411D`) inspirado em folhas e roças sombreadas, equilibrado por terracota suave (`#88503A`) para ações de partilha e ouro-palha (`#695E2B`) para marcações de tempo e maturação.

```yaml
colors:
  light:
    primary: "#3E411D"
    on-primary: "#FFFFFF"
    primary-container: "#555832"
    on-primary-container: "#CBCE9E"
    secondary: "#88503A"
    on-secondary: "#FFFFFF"
    secondary-container: "#FEB59A"
    on-secondary-container: "#7A442F"
    tertiary: "#695E2B"
    on-tertiary: "#FFFFFF"
    tertiary-container: "#B9AB70"
    on-tertiary-container: "#493F0F"
    error: "#BA1A1A"
    on-error: "#FFFFFF"
    error-container: "#FFDAD6"
    on-error-container: "#93000A"
    background: "#FCF9F3"
    on-background: "#1C1C18"
    surface: "#FCF9F3"
    surface-dim: "#DDDAD4"
    surface-bright: "#FCF9F3"
    surface-container-lowest: "#FFFFFF"
    surface-container-low: "#F7F3ED"
    surface-container: "#F1EDE8"
    surface-container-high: "#EBE8E2"
    surface-container-highest: "#E5E2DC"
    on-surface: "#1C1C18"
    surface-variant: "#E5E3D5"
    on-surface-variant: "#47473D"
    outline: "#78786C"
    outline-variant: "#C9C7B9"
    inverse-surface: "#31302D"
    inverse-on-surface: "#F4F0EA"
    inverse-primary: "#C7CA9A"
    shadow: "#000000"
    scrim: "#000000"
  dark:
    primary: "#C7CA9A"
    on-primary: "#303310"
    primary-container: "#555832"
    on-primary-container: "#CBCE9E"
    secondary: "#FEB59A"
    on-secondary: "#502411"
    secondary-container: "#6C3925"
    on-secondary-container: "#EBA48A"
    tertiary: "#D5C789"
    on-tertiary: "#393002"
    tertiary-container: "#B9AB70"
    on-tertiary-container: "#493F0F"
    error: "#FFB4AB"
    on-error: "#690005"
    error-container: "#93000A"
    on-error-container: "#FFDAD6"
    background: "#141310"
    on-background: "#E5E2DC"
    surface: "#141310"
    surface-dim: "#141310"
    surface-bright: "#3A3935"
    surface-container-lowest: "#0E0E0B"
    surface-container-low: "#1C1C18"
    surface-container: "#20201C"
    surface-container-high: "#2A2A26"
    surface-container-highest: "#353531"
    on-surface: "#E5E2DC"
    surface-variant: "#47473D"
    on-surface-variant: "#C9C7B9"
    outline: "#929185"
    outline-variant: "#47473D"
    inverse-surface: "#E5E2DC"
    inverse-on-surface: "#31302D"
    inverse-primary: "#5E613A"
    shadow: "#000000"
    scrim: "#000000"
```

## Typography

**DynaPuff** traz personalidade calorosa e contemporânea para títulos e nomes de sistemas; **Varela Round** oferece leitura limpa e acolhedora em telas pequenas; **Source Code Pro** marca códigos de catálogo (`#01`–`#27`) e tempos de fermentação.

```yaml
typography:
  display-lg:
    fontFamily: "DynaPuff"
    fontSize: 40px
    fontWeight: 600
    lineHeight: 46px
    letterSpacing: -0.5px
  display-lg-mobile:
    fontFamily: "DynaPuff"
    fontSize: 28px
    fontWeight: 600
    lineHeight: 34px
    letterSpacing: -0.25px
  headline-lg:
    fontFamily: "DynaPuff"
    fontSize: 34px
    fontWeight: 600
    lineHeight: 40px
    letterSpacing: -0.25px
  headline-lg-mobile:
    fontFamily: "DynaPuff"
    fontSize: 24px
    fontWeight: 600
    lineHeight: 30px
    letterSpacing: 0px
  headline-md:
    fontFamily: "DynaPuff"
    fontSize: 22px
    fontWeight: 500
    lineHeight: 28px
    letterSpacing: 0px
  title-lg:
    fontFamily: "Varela Round"
    fontSize: 18px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: 0px
  title-md:
    fontFamily: "Varela Round"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 22px
    letterSpacing: 0.1px
  body-lg:
    fontFamily: "Varela Round"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 22px
    letterSpacing: 0.1px
  body-md:
    fontFamily: "Varela Round"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: 0.1px
  label-lg:
    fontFamily: "Varela Round"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 18px
    letterSpacing: 0.1px
  label-sm:
    fontFamily: "Source Code Pro"
    fontSize: 11px
    fontWeight: 500
    lineHeight: 14px
    letterSpacing: 0.4px
```

## Layout & Spacing

Layout em grade fluida móvel (`390px` base) com margens laterais de `16px` e espaçamento em múltiplos de `4px` e `8px`. A cena interativa ocupa o topo em destaque, seguida por abas de inspeção sem rolagem excessiva.

```yaml
spacing:
  gutter-xs: 4px
  gutter-sm: 8px
  gutter-md: 12px
  gutter-lg: 16px
  gutter-xl: 24px
  section: 32px
  page-margin: 16px
```

## Elevation & Depth

A profundidade usa **camadas tonais** (`surface` → `surface-container-low` → `surface-container` → `surface-container-lowest`) combinadas com **contornos sutis de 1px** (`outline-variant`). Evitamos sombras pesadas ou desfoque (`backdrop-blur`), mantendo a nitidez das ilustrações e pictogramas.

## Shapes

Cantos arredondados em **argila orgânica suave**: `20px`–`24px` para cartões de cena e recipientes principais, `12px` para botões de ação e `9999px` (pílula) para seletores de estado e pictogramas mudos.

```yaml
rounded:
  sm: 6px
  DEFAULT: 12px
  md: 16px
  lg: 20px
  xl: 24px
  full: 9999px
```

## Motion & Micro-interaction

Transições suaves e orgânicas. Trocas de estado do ambiente (cotidiano, festa, pressão externa) usam transição de opacidade e escala leve sem deslocar o layout.

```yaml
motion:
  state-change:
    duration: 180ms
    delay: 0ms
    timingFunction: ease-out
  surface-enter:
    duration: 240ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
  surface-exit:
    duration: 160ms
    delay: 0ms
    timingFunction: cubic-bezier(0.3, 0, 1, 1)
```

## Voice & Content Strategy

- **Tom de voz**: Direto, acolhedor e respeitoso. Sem jargão acadêmico, sem exotização e sem clichês.
- **Capitalização**: Frase normal (*Sentence case*) em títulos, abas e botões.
- **Economia de texto**: Cada cartão exibe no máximo 1 título curto e 1 linha de apoio, deixando o protagonismo para a cena em camadas e os pictogramas mudos.

## Components

Component implementations live as individual HTML sticker sheet files in
`components/`. Each file contains the canonical, styled HTML components with
`<!-- COMPONENT: name -->` comment markers. Read each file before use.

- **Button** → `@components/button.html` — `button-primary`, `button-icon`, `button-with-icon`
- **Card** → `@components/card.html` — `card-elevated`, `card-action`, `card-interactive`, `card-interactive-2`
- **Chip** → `@components/chip.html` — `chip-action`, `chip-input`, `chip-with-icon`
- **Tabs** → `@components/tabs.html` — `tabs-horizontal`, `tabs-with-icon`
