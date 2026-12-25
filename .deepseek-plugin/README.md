# Superpowers GIS for DeepSeek Harness

This bundle exposes the repository's GIS skills and `using-superpowers`
bootstrap to DeepSeek Harness profiles.

Install from a local checkout:

```bash
dsh plugin --profile web add ./.deepseek-plugin
```

The bundle is compatible with DeepSeek Harness `0.3.x` and discovers skills
from the installed repository checkout through the bundled skill provider.

DeepSeek Harness exposes the legacy `movingpandas_skill` entry as
`movingpandas-skill`, because its skill registry requires kebab-case names.
