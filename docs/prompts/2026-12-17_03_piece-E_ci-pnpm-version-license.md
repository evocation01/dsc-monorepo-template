Received: 2026-12-17 16:34 (Istanbul, UTC+3)

- Piece: E
- Who gave the prompt: The main coder (repo owner)
- AI tool and model: Kilo (openrouter/free)

The prompt, word for word:

why isnt ci using latest pnpm? and, do this # Introduce an explicit root LICENSE file (MIT or Apache-2.0 for engine source code) paired with an unambiguous "Non-Commercial Research Data Notice" directly within the root README.md addressing OpenSanctions data rules and Danish PSI Act constraints.

Notes:
- CI workflow (.github/workflows/ci.yml) sets PNPM_VERSION: "9.15.0" and uses pnpm/action-setup@v4, so CI is intentionally pinned to pnpm 9.15.0 rather than latest.
- The lockfile format (single-document v9) was fixed to be compatible with pnpm 9.15.0 as installed by CI (see commit b14599c).
