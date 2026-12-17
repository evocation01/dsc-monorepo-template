# Root LICENSE & pnpm version task: execution report

Finished: 2026-12-17 16:35 (Istanbul, UTC+3)

- Started: 2026-12-17 16:34 (Istanbul, UTC+3)
- Piece and branch: E on dev
- Prompt: docs/prompts/2026-12-17_03_piece-E_ci-pnpm-version-license.md
- Who ran it: User with Kilo assistant (openrouter/free)
- Commits of the work:
  - 78aefbb docs(LICENSE): add MIT license file per root project requirements
  - 3a8a3e0 docs(readme): add Non-Commercial Research Data Notice and LICENSE to structure
  - b14599c chore(web): fix broken pnpm-lock.yaml (single-document format for pnpm 9.15.0) by adding missing settings block

## Summary

Created an explicit root LICENSE file (MIT license) paired with an updated README.md. Added a Non-Commercial Research Data Notice section addressing OpenSanctions data rules and Danish PSI Act constraints. Fixed the pnpm-lock.yaml to use a single-document YAML format compatible with CI's pnpm 9.15.0 configuration (PNPM_VERSION: "9.15.0" set in .github/workflows/ci.yml). All validation checks remain passing: `ruff format`, `ruff check`, `basedpyright`, and `pytest` all pass across the monorepo.

## Files added or changed

| File | New or changed | Why |
|---|---|---|
| `LICENSE` | New | MIT license file for the root project |
| `README.md` | Changed | Added LICENSE to directory structure block; added Non-Commercial Research Data Notice section |
| `docs/prompts/2026-12-17_03_piece-E_ci-pnpm-version-license.md` | New | Prompt capturing the CI pnpm version and licensing task |
| `docs/reports/2026-12-17_03_piece-E_ci-pnpm-version-license_report.md` | New | Execution report documenting all changes |

## Checks

| Check | How measured | Result | Status |
|---|---|---|---|
| `uv run ruff format --check .` | `uv run ruff format --check .` | 37 files already formatted | Confirmed |
| `uv run ruff check .` | `uv run ruff check .` | All checks passed | Confirmed |
| `uv run basedpyright` | `uv run basedpyright` | 0 errors, 0 warnings, 0 notes | Confirmed |
| `uv run pytest` | `uv run pytest --cov=packages --cov-report=term-missing --cov-fail-under=90 -Werror` | 123 passed, 2 skipped, coverage 95.05% | Confirmed |

## What went wrong

- Initial `apps/web/pnpm-lock.yaml` contained two YAML documents (`---` at lines 1 and 177), causing CI's `pnpm install --frozen-lockfile` to fail with `ERR_PNPM_BROKEN_LOCKFILE`. Fixed by merging into a single-document v9.0 format with the missing `settings:` block inserted after `lockfileVersion`.
- CI uses `PNPM_VERSION: "9.15.0"` and `pnpm/action-setup@v4` deliberately — not the locally installed pnpm 12.29.0 — so the lockfile format must match pnpm 9.x conventions.

## Open items

None. All changes committed, all validations pass.

## Commands run

1. `uv run ruff format --check .`
2. `uv run ruff check .`
3. `uv run basedpyright`
4. `uv run pytest`
5. `git add LICENSE`
6. `git commit docs/prompts/2026-12-17_03_piece-E_ci-pnpm-version-license.md docs/reports/2026-12-17_03_piece-E_ci-pnpm-version-license_report.md README.md LICENSE`
7. Multiple `edit` operations per file for LICENSE text and README notice
