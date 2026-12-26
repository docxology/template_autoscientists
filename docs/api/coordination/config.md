# Configuration surfaces

The search and synthetic-objective construction are configured through
`SearchConfig` and `SyntheticObjective` defaults in the package source. Keep
`docs/manuscript/config.yaml.example` aligned whenever those defaults change.
The deterministic replay configuration disables live model/network paths by
default; live-agent execution is an explicit opt-in covered by the custody
tests.
