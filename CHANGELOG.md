# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Changed
- **Primacy figure corrected** (#28): `README.md`, the `prompt_generator.py` module docstring and
  `ROADMAP.md` motivated `dimension_order` with a "Run 15b" primacy effect of eta-sq=.217, which R15
  (Zharnikov 2026v) no longer reports. They now cite R15's Experiment E (2,400 calls, data DOI
  10.57967/hf/8436): in JSON allocation prompts a mean weight of about 15.4% at position 1 and 8.0%
  at position 8, Cohen's d = 1.39 for positions 1-2 against 7-8, and d = .22 in Likert format. The
  docstring also gives R15's current title. No code changed.

---

## [2.6.0] — 2026-12-11

### Changed
- **Capacity analyser labelled as a heuristic estimate** (#9): `capacity_analyzer.py` passes an
  Aitchison distance as the angular radius of a spherical cap on S^7 without a derived conversion
  between the two units, so its output is not the R4 bound (1/eps)^8. The module docstring, the
  constants' comments, the docstrings of `estimate_packing_capacity` and `CapacityReport`, the
  warning text, the `validate.py` summary line, `docs/validator_query_schema_v0.2.yaml`, `README.md`
  and `docs/FRAMEWORK.md` now call the figure a heuristic estimate. The warning no longer reads
  "R4 bound: S^7_+ supports at most ..."; it now reads "Capacity (heuristic estimate, not the R4
  bound): about N distinguishable positions ...". The computation is unchanged (2,011,078 positions
  at the default separation of 0.15). No public name changed: `CapacityReport.theoretical_max`
  and `utilization` keep their names and meaning, but both are heuristic. The new constant
  `CAPACITY_ESTIMATE_LABEL` defines the label.
- **Heuristics and calibrations labelled** (#10), in code, printed text and docs:
  - The absorption threshold of 2.0 (`ABSORPTION_THRESHOLD`) is a heuristic, not an R6 result. The
    risk warning and the velocity warning now say so, and the velocity warning names the heuristic
    threshold instead of "the absorbing boundary".
  - The blind-spot cut-offs (founder weight below 2%, cohort weight above 5%) and the severity
    bands are heuristics, not R7 results. The blind-spot warning no longer cites "R7 Prop 3" for
    them and no longer claims that blind spots cause strictly larger alignment gaps. It states the
    cut-offs and that R7 Proposition 3 covers only a founder weight of exactly zero. The same label
    is added to prompt 07, `templates/07_resource_allocation.yaml`,
    `templates/DIMENSION_GLOSSARY.yaml` (which said blind spots were "proven") and
    `templates/FRAMEWORKS.md`.
  - The 55-65% designed range of the D/A zone is a calibration on five illustrative cases, not a
    theorem or a proven optimum: `docs/FRAMEWORK.md` (§3.6.4 consequence 3, §5.4, H1),
    `docs/GLOSSARY.md`, prompts 04 and 05, `prompts/README.md`, `templates/04_coherence_audit.yaml`
    and `README.md`. `docs/FRAMEWORK.md` now says so in the computational-enforcement paragraph too.
- **Documentation matches the code for time-to-absorption** (#10): `docs/FRAMEWORK.md` and
  `docs/GLOSSARY.md` said the estimate counts periods until the absorbing-state floor of 1.0. The
  code counts periods until the heuristic threshold of 2.0. The docs now state the 2.0 threshold.
  The code is unchanged.
- **Withdrawn and superseded numbers** (#11): searched `docs/`, `prompts/`, `templates/` and the
  README for the quadratic R7 Theorem 2 bound (`H(f,c)^2 / (2 * lambda * alpha_bar)`), the .57 R3
  constant and values derived from them. No copy of either number remained. The Module 7 example
  values (alignment gap .053, efficiency loss .032, lower bound .032, Herfindahl indices .187 and
  .145) were recomputed from the founder and cohort weights stated in the example and agree with
  the validator output, so no number was changed or removed. One superseded description was
  corrected: the README validator table said the cohort check flags "false sharp boundaries"; it
  now states what the check reports (cohort cells with fuzzy boundaries under the uniform null,
  the R3 volume bound).
- **README sections merged** (#12): the unnumbered and numbered section sets are now one sequence
  without numbering. Citation and License appear once each. The README previously had two
  Citation sections (an article entry and a software entry) and two License sections; both BibTeX
  entries are kept under one Citation heading, and the two licence texts are merged. The numbered
  Getting Started, Project Layout and Dependencies content is kept as "Installation and Tests",
  as additions to the single Repository Structure tree (`output/`, `reproduce.sh`,
  `LICENSE-data`), and as "Dependencies". The DOI links are unchanged. The test count in the README
  is updated to 171.
- Version 2.6.0 in `pyproject.toml`, `CITATION.cff` (version and date-released; the DOI is
  unchanged), the README badge and the bug report template placeholder.

### Added
- Tests for the capacity label and the unchanged default estimate (`test_validators.py`, replacing
  `test_r4_warning_present`, which matched the text "R4 bound" and so would also match the new
  warning), for the labelled absorption threshold, and for the labelled blind-spot cut-offs
  (171 tests).

---

## [2.5.0] — 2026-11-26

### Changed
- **One signal scale** (#5): every brand signal is a real number in [1, 10], stated in
  `docs/FRAMEWORK.md` §3.6.1 ("Signal scale and structural zeros") and the README. Module 1
  (`prompts/01_BRAND_DECOMPOSITION.md`, `templates/01_brand_decomposition.yaml`) now asks for a 1-10
  strength instead of 0-5 stars; the template's example values are converted with
  `signal = 1 + 9 * strength / 5`. `scripts/cross_llm_consistency.py` keeps its 0-5 rating because it
  reproduces a recorded run, and its docstring states the conversion; its reported statistics do not
  depend on it. The 1-10 coherence-metric scores of Modules 3, 4 and 6 are a different quantity and
  are unchanged.
- The prompt generator takes its `<1-10>` range from `SIGNAL_MIN` and `SIGNAL_MAX` instead of a
  hard-coded string.
- The Patagonia example in Module 1 (prompt and template) is labelled as an illustrative output; the
  reference profile is `CANONICAL_BRANDS["Patagonia"]`.
- README licence lines name the licences (MIT for code, CC BY 4.0 for data and rendered artifacts).
- **Zero and negative signals** (#6): the rule is documented. A dimension with no detectable emission
  is recorded as 1.0, the floor of the scale; a designed restriction (dark signal) is scored on its own
  strength; no replacement value is imputed before the CLR transform. `clr_transform` and
  `validate_signal_profile` now name the dimension and state this rule (new constant
  `ZERO_SIGNAL_RULE` in `validators/_math.py`).

### Added
- `tests/test_signal_scale.py`: fails if a template or prompt states another range for a brand signal,
  or a numeric template strength lies outside [1, 10]. Tests for the zero rule in `test_validators.py`.
- `CONTRIBUTING.md` and a support statement in the README (#7).
- Issue templates for bug reports and feature requests, with a `config.yml` that points questions to
  the support statement (#8).

## [2.4.0] — 2026-10-21

### Fixed
- **Resource allocation, Theorem 2** (`resource_allocation_validator.py`): the alignment-gap lower
  bound `H(f,c)^2 / (2 * lambda * alpha_bar)` was withdrawn in R7 (Zharnikov 2026k) v2.0.0 because it
  is false in general: a uniform founder has zero gap against every cohort. The validator now uses the
  corrected bound `||w(f) - w(c)||^2 / (2 * lambda * alpha_bar)`, which holds only under uniform costs
  and condition C4 (`||w(c)|| <= ||w(f)||`, the founder at least as concentrated as the cohort).
  - `compute_alignment_gap_lower_bound()` returns `None` when the theorem does not apply, and the
    validator adds a warning naming the cohort.
  - `AllocationReport.alignment_gap_lower_bound` is now `float | None` (default `None`); new field
    `theorem2_applies`. New helper `satisfies_concentration_condition()`.
- **Cohort boundaries, R3 Theorem 2** (`cohort_validator.py`): `BOUNDARY_FUZZINESS_N8_D010` changes
  from .57, the superseded ambient-dimension variant, to `1 - 0.9^7` = .522 per R3 (Zharnikov 2026f)
  v2.0.0. The warning no longer claims sharp boundaries are "geometrically impossible". It states that
  the bound concerns volume near cell boundaries under the uniform null and that reassignment exposure
  (about two-thirds of observers, R3 Proposition 4) is a simulation result.
- **Metamerism detector**: when no scalar scores are passed, the report now warns that metameric pairs
  were not tested, so an empty list is no longer read as "none found". The `score_tolerance`
  docstring states its 0-100 sizing.
- Blind-spot thresholds (2% founder, 5% cohort) are documented as engineering heuristics; R7
  Proposition 3 concerns a founder weight of exactly zero.
- Template `07_resource_allocation.yaml` example bound recomputed (.043 to .032). Prompt 07
  attributes weight projection to R7 Failure Mode 1, not Theorem 2.

### Added
- Tests for the corrected Theorem 2 (C4 failure, non-uniform costs, 2,000 random Dirichlet pairs),
  the R3 constant, and the metamerism "not tested" warning (161 tests).

---

## [2.3.1] — 2026-04-15

### Added
- **`dimension_order` parameter for Module 7 prompt generation** (`src/spectral_branding/prompt_generator.py`):
  new `generate_prism_b_prompt()` function builds PRISM-B elicitation prompts with configurable
  dimension ordering to counterbalance primacy effects found in JSON-based LLM elicitation.
  - `"canonical"` (default): fixed S-N-I-E-So-Ec-C-T order — fully backward-compatible
  - `"latin_square"`: cyclic Latin square producing 8 balanced orderings; each dimension appears
    in every position exactly once across the 8-row cycle
  - `"random"`: random permutation per call with optional `seed=` for reproducibility
  - Finding motivating the fix: Run 15b synthetic cohort experiment, eta-sq=.217 — dimensions
    listed first in the JSON template received ~15.4% weight vs ~8.0% for last-listed dimensions
    (R15 Zenodo DOI 10.5281/zenodo.19422427)
- **`get_dimension_order()`**: lower-level function that returns the ordered dimension list given
  a mode; useful for custom prompt construction
- **`reset_latin_square_counter()`**: resets the auto-advance Latin-square row counter to 0
- **`LATIN_SQUARE`** module constant: all 8 cyclic Latin-square rows pre-computed
- **29 new unit tests** in `tests/test_prompt_generator.py` (total: 131 tests, up from 102)

### Changed
- `src/spectral_branding/__init__.py` updated to export `generate_prism_b_prompt`,
  `get_dimension_order`, `reset_latin_square_counter`, `CANONICAL_DIMENSIONS`, `LATIN_SQUARE`
- README updated: Module 7 feature count (3 → 4), test count (102 → 131), added usage examples
  for the three dimension ordering modes

---

## [2.3.0] — 2026-03-20

### Added
- **Mathematical Foundations** integrated into core framework (Section 3.6): formal metric axioms,
  simplex constraints, and geometric bounds previously documented only in companion papers (R0-R7)
  are now part of the framework itself
- **Module 7 — Resource Allocation**: complete prompt, YAML output template, and validator hardening.
  Three practitioner features: financial report input (P&L / 10-K → dimension mapping via
  DIMENSION_GLOSSARY), Code Execution Mode (deterministic Python math, zero hallucination on hard
  numbers), and a clarification protocol for ambiguous budget line items
- **R7 Resource Allocation validator** (`src/spectral_branding/validators/`): checks optimal
  dimensional investment, alignment gap, and multi-cohort allocation efficiency against bounds
  proved in R7 (Spectral Resource Allocation)
- **Velocity tracking**: per-dimension velocity computation (signed rate of change, direction,
  acceleration, time-to-absorption estimates from sequential snapshots). Operationalizes the R6
  drift vector formalism
- **Conformal prediction bands** on velocity estimates (Proposition 6 implementation): uncertainty
  envelopes with coverage guarantees, not point estimates
- **Data quality gates** in Module 7: every output tagged with data source (`survey`,
  `financial_report`, `llm_estimate`); estimated inputs trigger mandatory warnings; if >30% of
  budget cannot be mapped to dimensions the tool refuses output rather than guessing
- **Demand-side analysis** note in README: observer cohort weights decompose market demand into
  eight dimensions; metamerism detection, capacity analysis, and trajectory risk reframed as
  investment guides
- **Retroactive mathematical validation** for all 5 canonical brand profiles (Hermès, IKEA,
  Patagonia, Erewhon, Tesla): every profile passes metric axioms (R1), no metameric pairs exist
  (R2), positioning capacity is unconstrained (R4), and trajectory risk is low (R6)
- **102 unit tests** across 7 validators (up from 86 in v2.2)
- **Microscope allegory** added to README: "Aaker drew the anatomy chart. SBT built the microscope."
- **CITATION.cff** updated: canonical preferred-citation title, ORCID added
- R7 paper reference and Zenodo DOI added to Research section

### Changed
- Framework document (`docs/FRAMEWORK.md`) updated to v2.3: version references, Hermès accent
  corrected, private repo path references removed, book draft sections removed
- SSRN links replaced with Zenodo concept DOIs across all documentation
- Test count updated from 86 to 102 in README and framework docs
- "validated" language softened to "demonstrated" in public-facing README to reflect exploratory
  status of the analysis

### Fixed
- Hermès accent (`Hermes` → `Hermès`) in FRAMEWORK.md
- Black pinned to 26.3.1 (CVE-2026-32274)
- `.flake8` config added to exclude `.venv` from linting
- `uv.lock` committed for reproducible CI builds
- `dev` optional dependencies added to `pyproject.toml` so CI installs test tools correctly
- Private repo references removed from FRAMEWORK.md header

---

## [2.2.0] — 2026-03-08

### Added
- **Signal Dissemination Layer**: pre-encounter mechanics added to framework (Hypotheses H6-H10).
  Models how signals propagate before any observer encounter occurs
- **Fleet CI workflow**: GitHub Actions quality + security checks (black, flake8, mypy, pytest,
  Trivy vulnerability scan). Trivy updated to official Action to fix DB download 404
- **orgschema-toolkit cross-reference** added to Related Projects in README
- **alibi repo link** added to README Research section
- **Trademark notice** added to README

### Changed
- Framework version references updated to v2.1 in all docs
- Stale Mermaid diagram label fixed (version label in pipeline diagram)

### Fixed
- Ontological self-contradiction in core brand claim (C4): resolved inconsistency in the
  "brand in itself" assertion
- Validation hedging and exploratory analysis framing (C1, C3, M17): language tightened to
  distinguish empirical claims from theoretical propositions
- D/A ratio arithmetic (M2, M5): corrected to three-part D/A/S notation (Designed / Ambient /
  Structural absence)
- Re-collapse definition inconsistency: clarified that surviving evidence and priors persist
  through re-collapse (not a full wipe)
- Re-collapse alibi analogy: priors are an SBT extension, not an alibi feature
- Terminology reconciliation: literature gaps, sensitivity summary, L1/L2 example added following
  adversarial review
- SSRN URL placeholder replaced with live preprint link
- "novel" → "candidate" mechanisms: hedging language in README to reflect pre-peer-review status

---

## [2.1.0] — 2026-03-03

### Added
- **Non-ergodic perception** added to framework and glossary (v2.1): signals compound
  multiplicatively; sequence matters; perception path-dependent
- **AI Agent Observer** entry in GLOSSARY: LLM as a third observer type alongside human and
  search-engine observers
- **Search Engine Observer** entry in GLOSSARY: connected to the three-observer model (human /
  AI agent / search engine)
- **Coherence taxonomy derivation** added to Module 5 / FRAMEWORK.md: 5 coherence types with
  derivation logic (Ecosystem, Signal, Identity, Experiential asymmetry, Incoherent)
- **Dual-layer output architecture**: structured YAML + human-readable narrative output for all
  modules
- **Observer Cohort** glossary entry expanded: dynamic membership definition, perceptual (not
  demographic) grounding
- **Priors** glossary entry: cognitive science basis, objective vs. belief-weighted distinction
- **Discovery 7.11 — Cross-model pipeline robustness**: full 5-brand replication data across
  Claude, GPT-4, and Gemini models
- **Brand** foundational definition added to glossary
- **Brand Code** term added to glossary; `brand-code` repo linked in Research section

### Changed
- Observer model sharpened (M3, M11, M16, M2): precision improvements on cohort formation
  mechanics and signal filtering
- Theory status upgraded to hypothesis-stage with explicit H6-H10
- Related frameworks section expanded (M7, M8, M11): Aaker, Kapferer, Keller positioning clarified

### Fixed
- Collapse threshold specified (C5, M12, M13): re-collapse mechanics clarified
- Scarcity formula corrected
- Brand conviction terminology: "brand belief" → "brand conviction" throughout all documents

---

## [2.0.0] — 2026-02-26

### Added
- Initial public release of the Spectral Brand Theory framework
- **7 prompt modules** (copy-paste into any LLM):
  - Module 1: Brand Decomposition — 8-dimension signal inventory, D/A ratio
  - Module 2: Observer Mapping — 3-5 observer cohort profiles
  - Module 3: Cloud Prediction — per-cohort perception cloud map
  - Module 4: Coherence Audit — 7-metric coherence scoring (A+ to F)
  - Module 5: Emission Strategy — dimensionally specific action plan per cohort
  - Module 6: Re-collapse Simulation — disruption resilience testing
  - Module 7: Resource Allocation — optimal investment, alignment gaps, blind spots
- **7 YAML output templates** for structured results (one per module)
- **DIMENSION_GLOSSARY.yaml**: dual-purpose dimension reference (human-readable + LLM-parseable).
  Maps financial report line items to the 8 dimensions for Module 7 financial input mode
- **ATOM_TAXONOMY.yaml** (`data/`): signal classification reference
- **FRAMEWORK.md** (`docs/`): full theoretical framework document
- **GLOSSARY.md** (`docs/`): term definitions and relationships
- **Architecture diagrams** (`docs/architecture/`):
  - `BRAND_PIPELINE.mmd`: full signal pipeline (emission → cloud → collapse)
  - `OBSERVER_MODEL.mmd`: observer cohort spectral profiles
  - `ALIBI_ANALOGY.mmd`: structural analogy between alibi finance and SBT
- **Python validation module** (`src/spectral_branding/validators/`): 6 math-hardened validators
  (numpy + scipy) covering metric, metamerism, cohort, capacity, trajectory, and specification
  checks
- **86 unit tests** for validators (`tests/`)
- **5 canonical brand demonstrations**: Hermès, IKEA, Patagonia, Erewhon, Tesla — covering all
  5 coherence types with 25+ non-obvious findings and 9 candidate mechanisms
- **`pyproject.toml`** with hatchling build system, Python 3.12+, numpy + scipy dependencies
- **`CITATION.cff`** for machine-readable citation
- **Framework reference** (`docs/FRAMEWORKS.md`): mapping to Aaker, Kapferer, Keller frameworks
- **Mermaid landing-page diagram** in README: 8-dimension brand signal → perception pipeline

---

[2.3.0]: https://github.com/spectralbranding/sbt-framework/compare/v2.2.0...v2.3.0
[2.2.0]: https://github.com/spectralbranding/sbt-framework/compare/v2.1.0...v2.2.0
[2.1.0]: https://github.com/spectralbranding/sbt-framework/compare/v2.0.0...v2.1.0
[2.0.0]: https://github.com/spectralbranding/sbt-framework/releases/tag/v2.0.0
