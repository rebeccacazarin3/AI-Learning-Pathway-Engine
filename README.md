# AI Learning Pathway Engine
**An O*NET-based career intelligence and personalized learning pathway system**
An independent AI and data engineering project | Active development
[GitHub Repository](https://github.com/rebeccacazarin3/AI-Learning-Pathway-Engine)

## Overview
The AI Learning Pathway Engine is an independent software project designed to transform occupational data into structured, personalized learning 
pathways.

The project uses occupational information from O*NET to connect the requirements of a career—including tasks, skills, detailed work activities, 
and workplace technologies—with the capabilities a learner may need to develop.

The long-term goal is to help learners understand:
- What an occupation requires
- What tasks and responsibilities are associated with that occupation
- Which skills and technologies are relevant
- How their existing skills compare with occupational requirements
- Which skills they should prioritize learning

The engine is being developed incrementally, beginning with occupational data processing and progressing toward user skill modeling, gap analysis, 
and learning pathway recommendations.

## Note
This project is being developed as a practical exploration of data engineering, backend software development, and applied AI.

The emphasis is on building a maintainable system grounded in structured occupational evidence while developing the engineering skills required to 
design, implement, test, and evaluate AI-powered applications.

## Problem
Career exploration and professional development often require connecting information scattered across different sources.

A learner may understand their interests but have difficulty determining which skills are actually required to perform a target occupation.

Occupational information may describe job responsibilities, required skills, and workplace technologies separately. Connecting these requirements 
into a clear understanding of what someone needs to learn can be challenging.

The AI Learning Pathway Engine explores how occupational tasks, skills, work activities, and technology requirements can be analyzed to help users 
understand which skills they need to develop for a target career.

## Project Goals
The long-term goal is to develop an engine that can:
- Build structured occupational profiles from O*NET evidence
- Maintain a catalog of canonical skills
- Represent a user's existing skills and proficiency levels
- Identify gaps between user capabilities and occupational requirements
- Prioritize relevant skills for development
- Generate personalized learning pathway recommendations

The project is currently focused on establishing a reliable data foundation and maintainable backend architecture before implementing the recommendation
and application layers.

## Data Foundation
The AI Learning Pathway Engine uses publicly available O*NET occupational data as its foundation.

O*NET provides structured information about occupations, including the tasks workers perform, the skills associated with those occupations, and the 
work activities connected to those tasks.

The project currently analyzes the following datasets:
- Occupation data
- Task statements
- Task-to-Detailed Work Activity relationships
- Essential skills
- Transferable skills
- Software skills and workplace technology associations

Initial data validation identified:
- 1,016 occupation records
- 18,838 task records
- 923 occupations with associated tasks
- No unmatched occupation codes between the occupation and task datasets

O*NET-SOC codes are used as the primary identifiers for connecting occupational datasets.

## Example: Software Developers
The Software Developers occupation (O*NET-SOC `15-1252.00`) was selected as the initial test case.

The analysis identified:
- 17 occupational tasks
- 17 tasks connected to at least one Detailed Work Activity
- 18 unique Detailed Work Activities
- 10 unique essential skills
- 25 unique transferable skills

This test case helped validate the relationships between occupational tasks, work activities, and skills before expanding the engine to 
other occupations.

## Current Development Status
The project is being developed through a structured series of phases.

### Completed
- **Phase 0 — Occupational Data Pipeline Structuring**
- **Phase 1 — Data Discovery & Validation**
- **Phase 2 — Backend Architecture & Data Models**
- **Phase 3 — Occupation Profiling Engine**

### In Progress
- **Phase 4 — User Skill Modeling**

### Planned
- Phase 5 — Gap Analysis Engine
- Phase 6 — Recommendation / Prioritization Logic
- Phase 7 — API / Application Layer
- Phase 8 — Professional UI & Visualization
- Phase 9 — System Testing, Evaluation & Deployment

Phase names and numbering may evolve as development progresses.

The project already includes automated tests for implemented functionality. Phase 9 will focus on broader system validation, recommendation evaluation, 
and deployment readiness.

## Architecture
The AI Learning Pathway Engine follows a modular monolith architecture, separating data processing, domain models, and application services into
distinct components.

The intended system workflow connects occupational data with individual skill profiles to identify skill gaps and generate personalized learning pathways.

**Core workflow:**
O*NET Occupational Data → Occupation Profile → User Skill Profile → Skill Gap Analysis → Personalized Learning Pathway

The current project structure includes:
```text
data/                       Occupational source datasets
src/ai_learning_pathway/
    data/                   Data loading and transformation components
    models/                 Domain models
    services/               Application and business logic
skill_catalog/               Canonical skill catalog
tests/                       Automated tests
docs/                        Architecture, development history, and engineering decisions
exploratory/                 Exploratory analysis and development scripts
```

Each component has a defined responsibility, allowing the system to be developed, tested, and maintained incrementally.

## Technology Stack

### Core Development
- Python
- Pandas
- JSON

### Data Foundation
- O*NET occupational data

### Testing
- pytest

### Version Control
- Git
- GitHub

### Future Development
AI/LLM integration and a user-facing application are part of the broader project direction and will be developed as the engine progresses.

## Getting Started

### Requirements
- Python 3.13 or newer
- Git

### Clone the repository
```bash
git clone https://github.com/rebeccacazarin3/AI-Learning-Pathway-Engine.git
cd AI-Learning-Pathway-Engine
```

### Create a virtual environment
On Windows:
```bash
python -m venv .venv
.venv\Scripts\activate
```

### Install the project and development dependencies
```bash
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

### Run the tests
```bash
python -m pytest -v
```

## Testing
The project uses `pytest` to validate application functionality and maintain reliability as new components are developed.

Current test coverage includes:
- **Occupation Profiling:** Occupational data processing and profile generation.
- **User Skill Modeling:** Skill lookup, submission classification, duplicate detection, and conflict handling.

The test suite is expanded as new functionality is implemented.

## Documentation
Additional project documentation is available in the `docs/` directory:
- [DECISIONS.md](docs/DECISIONS.md) — Engineering decisions organized by development phase
- [DEVLOG.md](docs/DEVLOG.md) — Chronological development history
- [COMMAND_REFERENCE.md](docs/COMMAND_REFERENCE.md) — Development command reference
