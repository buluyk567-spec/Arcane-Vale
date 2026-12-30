# Configuration data (design only)

- [Item catalog](items/README.md): canonical IDs, parameters, recipes, affinities and flight data.
- [World layout](world/layout_data.json): normalized top-down coordinate sketches and routes, scoped by region.
- [Quest progression](world/progression.json): canonical story order and region gate graph.
- [Input bindings](combat/input_bindings.json): PC default hotkeys and semantic action IDs; see the [Control Map](../docs/combat/CONTROL_MAP.md).
- [Prototype combat](combat/prototype.json): starter tuning targets, not tested or final gameplay configuration.

The Markdown gameplay specs give semantics. Import only these active data; validate reference IDs before any runtime build. Not Luau scripts; no code has been executed in Roblox Studio.
