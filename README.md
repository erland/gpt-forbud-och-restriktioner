# Förbud och Restriktioner

GPT för spårbar rättslig analys av import och export inom EU med officiella källor, versionskedja och AI-märkt PDF.

**Utvecklingsspår: ZIP.** GitHub är frivilligt.

## Distribution 0.6.0

Byggs med originalskript från GPT Byggaren 1.7.1. Sex jämbördiga mål: ChatGPT Chat, OpenAI Plugin, Claude Project, Claude Skills, Claude Plugin och OpenCode. Claude Plugin har kommandot `/forbud-och-restriktioner:start` för val av rätt Skill. Namn och ZIP-filer saknar gpt-prefix.

Den projektspecifika valfria Engine distribueras separat och behövs endast för deterministiska hjälpkontroller, inte vanlig analys. Den har eget integritetsmanifest. Chat ZIP innehåller inte GPT Byggarens offline-motor.

## Bygg och verifiera

```sh
export PYTHONDONTWRITEBYTECODE=1
python -m pip install 'pyyaml>=6,<7' 'jsonschema>=4,<5' 'pytest>=8,<9'
python -B scripts/build_distributions.py --project-root . --version 0.6.0
python -B -m unittest discover -s tests -p 'test_*.py' -v
python -B scripts/validate_generated_delivery.py --project-root . --version 0.6.0 --require-current-targets
python -B scripts/validate_distributions.py --project-root .
python -B scripts/assess_release_readiness.py --project-root . --include-build-state
python -B scripts/package_optional_engine.py --project-root . --version 0.6.0
```

GitHub Actions kör motsvarande kontroller; en publicerad release använder taggen som paketversion. Den valfria domänmotorn paketeras separat utanför det kanoniska leveransmanifestet.

## Förändringsbevakning

Jämför officiella källor mot en daterad baslinje vid begäran. Schemalagd bevakning kräver en faktiskt ansluten schemaläggare och är inte automatiskt aktiv.

Se [projektstatus](STATUS.md), [migrationschecklista](docs/migration-0.6.0.md) och [historisk runtimegranskning](docs/runtime-distribution-audit.md).
