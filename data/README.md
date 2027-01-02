# Configuration data (design only)

- [Item catalog](items/README.md): canonical IDs, parameters, recipes, affinities and flight data.
- [World layout](world/layout_data.json): normalized top-down coordinate sketches and routes, scoped by region.
- [Quest progression](world/progression.json): canonical story order and region gate graph.
- [Input bindings](combat/input_bindings.json): PC default hotkeys and semantic action IDs; see the [Control Map](../docs/combat/CONTROL_MAP.md).
- [Prototype combat](combat/prototype.json): R6 lab settings and observations alongside provisional tuning.

The Markdown gameplay specs give semantics. Import only these active data; validate reference IDs before any runtime build. These files are design data. See [local Play Solo evidence](../docs/combat/SILVERFANG.md).
