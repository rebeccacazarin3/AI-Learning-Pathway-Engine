# Project Decisions

This document organizes the engineering decisions recorded in `docs/DEVLOG.md` by the project's current development phases.

The phase grouping follows the current project roadmap. Some entries were recorded under earlier phase numbers or milestone names in the chronological DEVLOG; they are grouped here by their current subject area rather than renumbering the historical entries.

Only decisions and implementation details supported by the DEVLOG are included. Where the DEVLOG identifies a completed phase but does not record its individual decisions, that gap is noted rather than filled with assumptions.

---

## Phase 0 — Occupational Data Pipeline Structuring

**Status:** Completed

### 0.1 Data ingestion and organization

- Raw O*NET dataset ingestion was completed.
- Dataset inspection and validation were performed before designing downstream application behavior.

### 0.2 Decisions still to be documented

The DEVLOG identifies this phase as completed, but does not contain a dedicated Phase 0 decision record describing the initial pipeline structure in detail. Add those decisions here if they are recorded elsewhere.

---

## Phase 1 — Data Discovery & Validation

**Status:** Completed

### 1.1 O*NET as the occupational evidence source

O*NET occupational data was selected as the evidence foundation for identifying occupational tasks, skills, work activities, and software technologies.

### 1.2 Occupation identifier

- Use the O*NET-SOC Code as the primary identifier for connecting occupational datasets.
- Software Developers (`15-1252.00`) was selected as the initial test occupation.

### 1.3 Task-to-DWA relationship

- Treat the tasks-to-DWAs dataset as a relationship or bridge table.
- Preserve the one-to-many relationship: one task may be associated with multiple Detailed Work Activities (DWAs).

### 1.4 Essential Skills measurements

- Preserve Importance and Level as separate measurements.
- Do not directly compare Importance and Level because they represent different dimensions.

### 1.5 Technology data limitations

- O*NET software technology associations are too broad to be used directly as a learning curriculum.
- Technology associations may include outdated, specialized, or career-direction-specific technologies.
- Additional normalization and filtering are required before these associations can support learning recommendations.

### 1.6 Occupational evidence is not a curriculum

Raw occupational data should not be used directly as a learning curriculum. It must first be transformed into an occupation profile and then processed through skill/technology normalization, career direction or specialization, gap analysis, and prioritization.

---

## Phase 2 — Backend Architecture & Data Models

**Status:** Completed

### 2.1 Modular application structure

- Organize application code into a Python package under `src/ai_learning_pathway/`.
- Separate application code into `data/`, `models/`, and `services/` packages.
- Keep raw and processed datasets outside the application source directory.
- Keep tests in the root-level `tests/` directory.
- Keep exploratory scripts in the root-level `exploratory/` directory.

### 2.2 Python packaging

- Use `pyproject.toml` for project configuration.
- Use setuptools as the build backend.
- Use package discovery under the `src/` layout.
- Install the project in editable mode during local development.

### 2.3 Project path resolution

- Resolve the project root from the loader's file location.
- Keep raw data in the repository's root-level `data/raw/` directory.
- Correct the loader's parent-directory reference so paths resolve to the project root.

### 2.4 Separation of responsibilities

Keep data retrieval separate from data transformation and user-facing presentation.

- Services retrieve and assemble source data.
- Transformation logic converts source data into application-ready structures.
- The presentation layer can simplify what users see without requiring the underlying source data to be discarded.

### 2.5 Data model and service boundaries

The skill-model refactor established the following boundaries, which are also relevant to the Phase 4 user-skill workflow:

- The canonical Skill model represents a skill independently of any particular user.
- UserSkill represents a user's proficiency record for a canonical skill.
- The Skill Registry owns canonical skill identity and name resolution.
- The User Profile Service owns user-specific skill records and proficiency management.

### 2.6 Testing after architectural changes

- Test implementation code by importing it into test modules rather than redefining the implementation in the test file.
- Run regression tests after package or structural refactoring to verify that existing behavior remains intact.

---

## Phase 3 — Occupation Profiling Engine

**Status:** Completed

### 3.1 Occupation data retrieval

Create occupation service functions that retrieve records by O*NET-SOC Code, including:

- Occupation
- Tasks
- DWAs
- Essential Skills
- Transferable Skills

### 3.2 Occupation profile structure

Use `get_occupation_profile()` to assemble the individual retrieval results into a single Python dictionary.

The profile dictionary contains Pandas DataFrames for the retrieved datasets. The dictionary is the container; its values remain DataFrames.

### 3.3 DWA transformation

- Extract unique DWA Element Names.
- Convert the unique names into a standard Python list for the transformed representation.

### 3.4 Transferable Skills transformation

- Separate Importance and Level records.
- Rename the measurements to Importance and Level.
- Merge the measurements by Element Name.
- Sort by Importance in descending order.
- Add a sequential Rank.
- Return the Rank, Element Name, Importance, and Level fields.
- Raise a ValueError for empty transferable-skill input.

### 3.5 Software Skills transformation

- Group software technology records by Element Name.
- Preserve each Workplace Example together with its Hot Technology and In Demand flags.
- Represent workplace examples as a list of dictionaries rather than combining them into a comma-separated string.
- Preserve the association between each example and its flags.

### 3.6 Preserve source relationships

Transformation logic should preserve meaningful relationships in the source data. Simplifying presentation must not discard information needed for filtering, analysis, or future features.

### 3.7 Transformation testing

- Keep transformation implementation in the transformation module.
- Test the imported implementation.
- Validate expected output structure, record counts where applicable, ranking, and empty-input behavior.

---

## Phase 4 — User Skill Modeling

**Status:** In progress

### 4.1 Skill submission classification

Classify submitted user skills into three outcomes:

- **NEW:** No matching skill exists in the user's profile.
- **DUPLICATE:** The matching skill already exists with the same proficiency.
- **CONFLICT:** The matching skill exists with a different proficiency.

### 4.2 Explicit conflict review

- Create a review when a submitted skill conflicts with an existing proficiency.
- Do not silently overwrite the existing proficiency.
- Preserve the existing value until the conflict is explicitly resolved.

### 4.3 Review resolution behavior

Use the following review statuses:

- PENDING
- ACCEPTED
- DECLINED

Resolution behavior:

- **Accepted:** Update the existing skill's proficiency to the proposed proficiency.
- **Declined:** Preserve the existing proficiency.
- Reject attempts to resolve a review more than once.
- Reject PENDING as a resolution decision and prevent unintended profile or review changes.

### 4.4 Enum-based statuses

Use Enum values for skill proficiency and review status rather than relying on arbitrary strings for these modeled states.

### 4.5 Canonical Skill model

The canonical Skill model represents a skill independently of a user and contains:

- `skill_id`: unique, stable identifier
- `name`: official skill name
- `aliases`: alternative names and common spellings
- `description`: skill definition
- `category`: skill classification

### 4.6 UserSkill model

UserSkill represents the user's relationship to a canonical skill and contains:

- `skill_id`: reference to the canonical skill
- `proficiency`: user's proficiency level
- `source`: origin of the proficiency information

The UserSkill model does not store the canonical skill name. The Skill Registry is intended to be the single source of truth for canonical names.

### 4.7 Canonical skill identifiers

- Use stable canonical skill IDs independent of skill names.
- User profiles reference canonical skills through `skill_id`.
- The Skill Registry is responsible for generating canonical IDs.

### 4.8 Name resolution and aliases

- Name normalization and alias resolution belong to the Skill Registry.
- The User Profile Service classifies skills by canonical `skill_id`, not by normalized skill names.
- The previous name-normalization dependency was removed from the User Profile Service as part of this separation.

### 4.9 Skill Registry workflow

The intended workflow is:

1. Receive a submitted skill name.
2. Search canonical names and aliases.
3. Resolve the matching canonical skill.
4. Retrieve its `skill_id`.
5. Pass the canonical skill reference into the user skill submission workflow.

### 4.10 Unknown skills and governance

Unknown skills are intended to enter an AI-assisted proposal and governance workflow rather than being automatically registered.

The following work is still outstanding according to the DEVLOG:

- Skill Registry service
- Lookup by canonical name and alias
- Canonical skill ID generation
- Registry integration with user skill submissions
- Skill proposal and approval workflow
- Governance controls for registering new canonical skills

---

## Architecture-wide decisions

### A. Modular monolith

The project continues to follow a modular monolith architecture.

### B. Preserve source information

Retain meaningful relationships and measurements from source data. Transform data for usability without prematurely discarding information.

### C. Separate identity from user-specific state

Canonical skill identity belongs to the Skill Registry and Skill model. User proficiency and review state belong to the user-profile domain.

### D. No silent conflict resolution

When a user submits a different proficiency for an existing skill, require explicit review before changing the profile.

---

## Decision record maintenance

- Keep this document organized by the current development phases.
- Keep `DEVLOG.md` as the chronological record of development progress, experiments, and milestones.
- When a decision changes, document the new decision and identify the previous decision as superseded rather than silently deleting the history.
