
Contents
1. System Overview
2. Architecture Style
3. Project Structure
4. Architectural Layers
5. Data Architecture and Flow
6. Domain Models
7. Skill Registry and Catalog
8. AI Integration and Responsibilities
9. Testing Architecture
10. Planned Components and Development
11. Architectural Principles

# 1. System Overview

## 1.1 Purpose
The AI Learning Pathway Engine is an evidence-driven career development platform designed to connect an individual's existing skills, knowledge, and experience with the 
requirements of their desired occupation or a specific job opportunity.

The system combines occupational data, structured skill intelligence, user-provided information, and AI-assisted analysis to identify skill gaps and generate personalized 
learning pathways. Its goal is to make career development more accessible and actionable by translating complex occupational and job requirements into practical development 
recommendations.

The engine is intended to support two primary forms of career analysis:
- **Occupation-based analysis:** Uses occupational data to evaluate the skills and capabilities associated with a selected career.
- **Job-specific analysis:** Evaluates an individual's profile against the requirements identified in a specific job posting.

## 1.2 User Profile and Input
The system supports multiple ways for users to establish their professional profiles:
- **Resume upload:** AI-assisted extraction of skills, education, certifications, and experience from an uploaded resume.
- **Manual profile creation:** Users enter and maintain their professional information directly.
- **Self-reported skills assessment:** Users enter their skills and assign themselves proficiency levels without needing to upload a resume.

Regardless of the input method, information is organized into a common user profile structure. Information extracted from resumes must be reviewed and confirmed by the user 
before being added to their profile.

## 1.3 Core Functionality
The intended system workflow consists of:
1. Collecting and organizing user skills, proficiency levels, education, certifications, and experience.
2. Retrieving occupational requirements or interpreting requirements from a specific job posting.
3. Identifying and normalizing skills across the user's profile and the selected career or job requirements.
4. Comparing the user's existing capabilities against the identified requirements.
5. Identifying skill gaps and areas for development.
6. Generating prioritized, personalized recommendations for closing those gaps.

Recommendations may include learning resources, courses, certifications, practical projects, experience development, and other relevant opportunities.

The system also maintains a developing user profile. Users can update their information, record completed learning activities, reassess their proficiency, and review their 
skill development history over time.

## 1.4 Role of Artificial Intelligence
Artificial intelligence supports tasks that require interpretation, information extraction, contextual analysis, and recommendation generation.

Examples include resume extraction, job posting interpretation, skill identification, and personalized learning recommendations.

Deterministic application logic remains responsible for structured data retrieval, validation, profile management, business rules, and skill-gap calculations. AI-generated 
information is subject to appropriate validation and user review rather than being treated as automatically authoritative.

## 1.5 Project Objectives
This project has two complementary objectives:

**Product objective:** Develop a career development platform that makes occupational intelligence and personalized skill development more accessible by connecting what 
individuals already know with what they need to learn to pursue their professional goals.

**Engineering and learning objective:** Explore how AI can be applied responsibly to complex information problems, including skill identification, occupational
intelligence, knowledge management, personalized recommendations, and continuous data improvement. The project also serves as a practical environment for developing
capabilities in software architecture, data engineering, AI integration, and application development.

# 2. Architecture Style

## 2.1 Modular Monolith
The AI Learning Pathway Engine follows a **modular monolithic architecture**. The application is designed as a single system with internally separated modules, each 
responsible for a specific area of functionality.

This approach provides a balance between architectural organization and implementation simplicity. It allows individual components to be developed, tested, and maintained 
independently while remaining part of one application.

## 2.2 Modular Organization
The application is divided into modules according to their responsibilities. Major functional areas include:
- **Data Management:** Responsible for loading, validating, and transforming external occupational data.
- **Domain Models:** Define the core entities and structures used throughout the application.
- **Registry and Catalog Management:** Maintains canonical skill identities and supports skill identification and lookup.
- **Business and Application Services:** Implement the operations that connect data, models, and application functionality.

As the system develops, additional modules will support user profile management, skill-gap analysis, AI-assisted processing, and personalized learning recommendations.

Each module should maintain a clearly defined responsibility and interact with other modules through appropriate interfaces. This separation helps isolate errors, simplifies 
testing, reduces unnecessary dependencies, and makes individual components easier to maintain.

## 2.3 Inter-Module Communication
Modules operate within the same application and communicate through Python functions, classes, and service interfaces rather than requiring network communication between 
independently deployed services.

Dependencies between modules should remain deliberate and limited. A module should use another module's functionality through its intended interface rather than directly 
managing or modifying its internal implementation.

This approach helps prevent tightly coupled components, where changes to one area create unintended consequences elsewhere.

## 2.4 Architectural Rationale
A modular monolith was selected because it provides the structure needed to develop a system with multiple interconnected capabilities without introducing unnecessary 
infrastructure complexity.

Its advantages include:
- **Maintainability:** Defined responsibilities make components easier to understand and modify.
- **Testability:** Individual modules and services can be tested independently.
- **Debugging:** Separation of responsibilities makes it easier to isolate and locate errors.
- **Reusability:** Shared functionality can be used by multiple parts of the application.
- **Scalability of development:** New capabilities can be introduced as additional modules without restructuring the entire application.

## 2.5 Future Architectural Considerations
Microservices are not part of the current architecture.

If the application eventually develops requirements for independently scaling, deploying, or maintaining specific capabilities, a transition toward distributed services 
may be evaluated.

However, any architectural change should be driven by demonstrated technical or operational requirements rather than anticipated complexity.

# 3. Project Structure

## 3.1 Repository Organization
The project uses a Python `src` layout to separate application code from tests, exploratory development, documentation, and supporting data.

The repository is organized as follows:

AI-Learning-Pathway-Engine/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── docs/
│
├── exploratory/
│
├── skill_catalog/
│   └── skills.json
│
├── src/
│   └── ai_learning_pathway/
│       ├── data/
│       │   ├── loader.py
│       │   └── transformations.py
│       │
│       ├── models/
│       │
│       └── services/
│
├── tests/
│
├── .gitignore
├── pyproject.toml
├── requirements.txt
└── README.md

## 3.2 Directory Responsibilities
**`src/ai_learning_pathway/` — Application Source Code**
Contains the primary application package and its internal modules. Application functionality is organized into separate areas according to responsibility.
- `data/`: Contains data-loading and transformation functionality used to prepare source data for application use.
- `models/`: Defines the application's domain models and structured data representations, including occupations, skills, user profiles, and skill reviews.
- `services/`: Contains application and business logic for retrieving occupational information, constructing occupation profiles, managing user skills, and interacting
with the skill registry.

**`data/` — Data Storage**
Contains the occupational datasets used by the engine.
- `raw/`: Stores original source datasets obtained from O*NET. 
- `processed/`: Reserved for processed datasets and intermediate data outputs.

Note - Raw O*NET source data is excluded from version control through `.gitignore`.

**`skill_catalog/` — Canonical Skill Catalog**
Contains the structured skill catalog used to maintain canonical skill records and their identifiers. The catalog currently uses `skills.json`.

**`exploratory/` — Data Exploration**
Contains exploratory scripts and analysis used during development and investigation of occupational data. This keeps experimentation separate from the main application 
package.

**`tests/` — Automated Tests**
Contains automated tests used to verify application behavior, data loading, transformations, models, and services.

**`docs/` — Project Documentation**
Contains technical documentation, architectural decisions, development logs, command references, and learning notes.

## 3.3 Package Configuration
The project uses `pyproject.toml` with setuptools to configure the Python package.

The application follows the `src` layout, allowing the package to be installed in editable mode during development. This supports importing the application package 
consistently during development and testing.

Dependencies are defined through the project configuration, with pytest included as a development dependency.

### 3.4 Organizational Principles
The repository structure follows several organizational principles:
- Separate application code from exploratory scripts and testing.
- Group related functionality into clearly defined modules.
- Keep domain models separate from business logic.
- Separate source data storage from data-loading and transformation code.
- Maintain documentation independently from application implementation.
- Keep raw external datasets out of version control where appropriate.

# 4. Architectural Layers
The AI Learning Pathway Engine follows a layered architecture in which components are organized according to their responsibilities. Each layer handles a specific part 
of the system, helping separate data management, domain representation, and application logic.

The current architecture consists of a data loading layer, data transformation layer, domain model layer, and application and business services layer. API and presentation 
layers are planned for future development.

## 4.1 Data Loading Layer
**Location:** `src/ai_learning_pathway/data/loader.py`
The data loading layer is responsible for accessing and loading the project's source datasets.

It provides functions for loading O*NET CSV files and the canonical skill catalog stored in JSON format.

Current responsibilities include:
- Loading occupational data.
- Loading task statements and task-to-Detailed Work Activity (DWA) relationships.
- Loading essential, transferable, and software skills data.
- Loading the canonical skill catalog.
- Resolving project data file paths.
- Checking whether required files exist and raising an error when a file cannot be found.

Pandas is used to load CSV files into DataFrames, while Python's JSON library is used to load the skill catalog into a list of dictionaries.

The loading layer focuses on retrieving source data. It does not perform occupation-specific business logic, skill-gap analysis, or recommendation generation.

## 4.2 Data Transformation Layer
**Location:** `src/ai_learning_pathway/data/transformations.py`
The data transformation layer prepares loaded source data for use by the application.

O*NET datasets contain information in formats designed for occupational data collection and reporting. Transformation functions reorganize this information into more useful 
structures for the engine.

Current transformations include:
- **Essential Skills:** Separates Importance and Level measurements, combines them by skill, and ranks skills according to importance.
- **Transferable Skills:** Separates Importance and Level measurements, combines them by skill, and ranks skills according to importance.
- **Tasks:** Organizes occupational task statements by task type, prioritizing Core tasks over Supplemental tasks.
- **Detailed Work Activities:** Extracts unique DWA element names from task-to-DWA relationship data.
- **Software Skills:** Groups software skills by element name while preserving workplace examples and their Hot Technology and In Demand indicators.

Transformation functions receive loaded data and return structured results for downstream application use.

Keeping transformations separate from data loading allows the engine to change how information is organized without changing how the original source files are accessed.

## 4.3 Domain Model Layer
**Location:** `src/ai_learning_pathway/models/`
The domain model layer defines the primary data structures used to represent occupational information, canonical skills, and user skill profiles.

These models establish consistent structures that application services can create, retrieve, and modify.

Current models include:
- **Occupation:** Represents an occupation using its O*NET-SOC code, title, and description.
- **Skill:** Represents a canonical skill in the skill catalog, including its skill ID, name, aliases, description, and category.
- **UserSkill:** Represents an individual's relationship to a canonical skill through its skill ID, proficiency level, and source.
- **UserProfile:** Represents a user's current profile, which currently contains a collection of UserSkill records.
- **SkillCheckResult:** Represents the outcome of evaluating a submitted skill, including whether it is new, a duplicate, or a conflict.
- **SkillReview:** Represents a skill conflict requiring a review decision.
- **ProficiencyLevel:** Defines the available proficiency levels: Not Learned, Beginner, Intermediate, Advanced, and Master.
- **SkillCheckStatus:** Defines the possible skill submission outcomes: NEW, DUPLICATE, and CONFLICT.
- **ReviewStatus:** Defines the possible review states: PENDING, ACCEPTED, DECLINED, and SUPERSEDED.

The domain models define the structure and relationships of application data. They do not independently retrieve source datasets or coordinate application workflows.

As the project develops, additional models may be introduced to represent education, certifications, work experience, proficiency history, learning activities, and learning 
progress.

## 4.4 Application and Business Services Layer
**Location:** `src/ai_learning_pathway/services/`
The application and business services layer coordinates the system's operations. It uses the data loading and transformation layers to retrieve and prepare information, 
while working with domain models to represent application data.

Current services include:

**Occupation Service — `occupation_service.py`**
Responsible for retrieving occupation-specific information from the O*NET datasets.

Its functions retrieve:
- Occupation details using an O*NET-SOC code.
- Associated task statements.
- Detailed Work Activities.
- Essential skills.
- Transferable skills.
- Software skills.

It also constructs an Occupation model using the retrieved occupation information.

**Occupation Profile Service — `occupation_profile.py`**
Responsible for assembling the retrieved and transformed occupational information into a structured occupation profile.

It coordinates the occupation service and transformation functions to produce a profile containing:
- An Occupation model.
- Transformed task statements.
- A list of unique Detailed Work Activities.
- Transformed essential skills.
- Transformed transferable skills.
- Transformed software skills.

The resulting profile provides a consolidated representation of an occupation's requirements.

**Skill Registry Service — `skill_registry_service.py`**
Responsible for retrieving canonical skill records from the skill catalog and identifying skills by name.

The current implementation supports exact, case-insensitive skill name matching and returns the corresponding catalog record when a match is found.

Alias resolution, fuzzy matching, and more advanced skill identification are planned enhancements.

**User Profile Service — `user_profile.py`**
Responsible for managing user skill submissions and maintaining the integrity of the user's skill profile.

Current responsibilities include:
- Generating validated UserSkill records.
- Classifying submitted skills as new, duplicate, or conflicting.
- Adding new skills to a user profile.
- Creating skill reviews when proficiency conflicts occur.
- Generating messages explaining proficiency conflicts.
- Resolving pending reviews through acceptance or rejection.

This service helps prevent duplicate records and ensures that conflicting proficiency submissions are reviewed rather than silently overwriting existing information.

**Skill Submission Service — `skill_submission_service.py`**
Responsible for coordinating the skill-submission workflow by connecting canonical skill identification, user profile classification, review creation, and message generation.

The service acts as an orchestration layer. It delegates individual responsibilities to the existing registry, user profile, and message-generation services rather than duplicating their internal logic.

Current responsibilities include:
- Looking up submitted skill names in the canonical skill registry.
- Generating a validated `UserSkill` record for recognized skills.
- Classifying the proposed skill against the user's existing profile.
- Returning a confirmation request when a recognized skill is not yet present in the profile.
- Identifying duplicate submissions and returning the existing profile information.
- Creating a `SkillReview` when a submitted proficiency conflicts with an existing profile entry.
- Generating appropriate messages for the different submission outcomes.
- Raising an exception when an unexpected classification status is encountered.

The service returns a structured response containing the submission status, relevant skill information, any associated review, and a user-facing message.
Submitting a skill does not automatically modify the user's profile. New skills require explicit user confirmation, while conflicting proficiency submissions require review before the existing profile information can be changed.

This separation keeps workflow coordination distinct from canonical skill lookup, profile management, and message generation.

## 4.5 API and Presentation Layer
**Status: Planned — Not yet implemented**
The API and presentation layers will provide the interface through which users and external applications interact with the engine.

The API layer will expose application functionality and manage communication between the presentation layer and the underlying services.

The presentation layer will provide the user-facing experience for activities such as:
- Creating and maintaining user profiles.
- Uploading resumes or entering skills manually.
- Selecting occupations or submitting specific job postings for analysis.
- Reviewing occupational requirements.
- Exploring skill gaps and personalized learning pathways.
- Tracking learning activities and progress.

The API and presentation layers will communicate with the application services rather than directly implementing business logic.

This separation will allow the underlying engine to remain independent of the user interface, making it possible to support different interfaces without duplicating 
application functionality.

## 4.6 Component Interaction and Data Flow
The architectural layers work together to transform source information into structured application data.

The main occupational data flow is:
1. **Data Loading:** The loader retrieves the required O*NET datasets.
2. **Data Retrieval:** The occupation service filters the loaded datasets using an O*NET-SOC code and retrieves the relevant occupational information.
3. **Data Transformation:** Transformation functions reorganize the retrieved information into structured representations.
4. **Profile Assembly:** The occupation profile service coordinates retrieval and transformation, assembling the results into a consolidated occupation profile.
5. **Domain Models:** Domain models provide the structures used to represent information, such as the Occupation model created during occupation retrieval.

The skill registry and user profile services follow a separate but related flow:
1. The skill registry service loads the canonical skill catalog and searches for a matching skill.
2. The canonical skill record provides the identifier used to create a UserSkill record.
3. The user profile service evaluates the submitted UserSkill against the existing UserProfile.
4. The submission is classified as new, duplicate, or conflicting.
5. New skills can be added to the profile, while conflicts require a review decision.

Domain models are shared structures used across the application services. They are not a separate processing step that all data must pass through. For example, the 
occupation service constructs an Occupation model, while the user profile service works with UserProfile and UserSkill models.

The current architecture establishes the foundation for connecting occupational requirements with individual capabilities. Future services will extend this interaction 
to support skill-gap analysis, recommendation prioritization, AI-assisted processing, and personalized learning pathways.

# 5. Data Architecture and Flow

## 5.1 Data Sources
The engine currently uses two primary data sources:
**O*NET Occupational Data**

The O*NET dataset provides structured occupational information used to build occupation profiles. The project currently uses the following source files:
- `occupation_data.csv` – occupation codes, titles, and descriptions.
- `task_statements.csv` – tasks associated with occupations.
- `tasks_to_dwas.csv` – relationships between tasks and Detailed Work Activities (DWAs).
- `essential_skills.csv` – essential skills associated with occupations.
- `transferable_skills.csv` – transferable skills associated with occupations.
- `software_skills.csv` – software skills, workplace examples, and technology and demand indicators.

These datasets provide the occupational evidence used by the engine to describe the requirements and characteristics of different occupations.

**Skill Catalog**
The project maintains a separate JSON-based skill catalog at `skill_catalog/skills.json`.

The catalog provides a structured collection of canonical skills, each identified by a unique skill ID. It supports consistent skill identification and provides the 
reference data used when processing user skill submissions.

The O*NET datasets and skill catalog serve different purposes: O*NET provides occupational information, while the skill catalog maintains the engine's standardized skill 
records.

## 5.2 Data Loading
The data loading layer is responsible for accessing and reading the project's source data.

The implementation is located in `src/ai_learning_pathway/data/loader.py`.

The loading process uses:
- **Pandas** to read O*NET CSV files into DataFrames.
- **JSON** to load the canonical skill catalog into a list of dictionaries.
- **Pathlib** to resolve project data locations and check whether required files exist.

The loader provides dedicated functions for retrieving each O*NET dataset and the skill catalog. It also raises a `FileNotFoundError` when a required source file cannot 
be located.

The loading layer does not perform occupation-specific filtering, skill interpretation, or recommendation generation. Its responsibility is to make source data available 
to the application.

## 5.3 Occupational Data Retrieval
The occupation service, located in `src/ai_learning_pathway/services/occupation_service.py`, retrieves information associated with a specific occupation.

The service uses an O*NET-SOC occupation code to filter the relevant source datasets and retrieve the corresponding records.

Its responsibilities include:
- Retrieving occupation information.
- Retrieving associated task statements and Detailed Work Activities.
- Retrieving essential and transferable skills.
- Retrieving associated software skills.
- Creating an `Occupation` domain model from the occupation's code, title, and description.

The occupation code acts as the identifier connecting the occupation to its associated information across the different datasets.

## 5.4 Data Transformation
The transformation layer, located in `src/ai_learning_pathway/data/transformations.py`, prepares retrieved occupational data for application use.

Rather than exposing the raw source records directly, transformation functions organize the information into more useful structures.

Current transformations include:
- **Essential skills:** Combines importance and level measurements, ranks skills by importance, and produces a structured DataFrame.
- **Transferable skills:** Applies the same organization to transferable skills.
- **Tasks:** Organizes task descriptions by task type, prioritizing core tasks before supplemental tasks.
- **Detailed Work Activities:** Extracts unique DWA element names.
- **Software skills:** Groups software skills by element name while preserving workplace examples and associated technology and demand indicators.

This separation allows source data to remain distinct from the representations used by the application.

## 5.5 Occupation Profile Assembly
The occupation profile service, located in `src/ai_learning_pathway/services/occupation_profile.py`, coordinates occupational data retrieval and transformation.

The `get_occupation_profile()` function brings together the results of the occupation service and transformation functions.

It returns a structured dictionary containing:
- An `Occupation` model.
- A transformed task DataFrame.
- A list of unique Detailed Work Activities.
- A transformed essential skills DataFrame.
- A transformed transferable skills DataFrame.
- A transformed software skills DataFrame.

This provides a consolidated occupational profile that other application components can use without independently retrieving and transforming each source dataset.

## 5.6 Skill Catalog and User Profile Data Flow
The skill catalog follows a separate data flow from the occupational datasets.

The `skill_registry_service.py` service uses the loader to retrieve the canonical skill catalog and identify skills by name. Current matching uses case-insensitive exact 
name comparison.

When a canonical skill is identified, the user profile service can use its skill ID to create a `UserSkill` record containing the skill's proficiency and source.

The user profile service also manages skill submissions by determining whether a proposed skill is new, a duplicate, or a conflict with an existing skill. Conflicting 
proficiency submissions can be handled through a `SkillReview` process.

This approach maintains a distinction between the canonical definition of a skill and the user's individual record of that skill.

## 5.7 Planned Data Flow
Future development will expand the engine's data architecture to support additional input sources and analysis capabilities.

Planned data sources and processes include:
- Resume uploads and AI-assisted extraction of skills, education, and experience.
- Manual user profile creation and self-reported skills assessments.
- Employer job postings and their associated requirements.
- Additional structured occupational and skill information as the catalog develops.

These inputs will be reviewed, validated, and organized into consistent application structures before being used for career analysis.

Occupational requirements and employer job requirements will remain distinguishable by their source. This preserves the context and provenance of the evidence used during 
analysis.

The resulting data structures will support future skill-gap analysis, career comparisons, personalized learning recommendations, and ongoing user profile maintenance.

## 5.8 Data Architecture Principles
The engine follows several principles when managing and processing data:
- **Separation of source and application data:** Original datasets remain distinct from transformed representations.
- **Consistent identification:** Occupations use O*NET-SOC codes, while catalog skills use unique skill IDs.
- **Reusable transformations:** Data preparation is separated from retrieval and application workflows.
- **Data provenance:** The origin of occupational and user-provided information should remain identifiable.
- **Validation before use:** User submissions and AI-extracted information should be validated before becoming part of a confirmed user profile.
- **Extensibility:** The data architecture should allow additional occupational sources, job postings, and user input methods to be incorporated without requiring the
existing data-loading and transformation responsibilities to be combined.

# 6. Domain Models

## 6.1 Overview
The domain model layer defines the core entities and data structures used throughout the AI Learning Pathway Engine.

These models establish consistent representations of occupational information, canonical skills, user-reported skills, and skill-submission reviews.

The current models are implemented using Python dataclasses and enumerations. Dataclasses provide structured objects with defined attributes, while enumerations restrict 
certain fields to a predefined set of valid values.

The models are located in `src/ai_learning_pathway/models/`.

## 6.2 Occupation Model
**File:** `models/occupation.py`
The `Occupation` model represents an occupation retrieved from the O*NET dataset.

It contains:
- `code` – the O*NET-SOC occupation code.
- `title` – the occupation title.
- `description` – the occupation description.

The occupation model provides a structured representation of an occupation that can be used by application services and other components.

## 6.3 Skill Model
**File:** `models/skill.py`
The `Skill` model represents a canonical skill maintained by the engine's skill catalog.

It contains:
- `skill_id` – the unique identifier assigned to the skill.
- `name` – the canonical skill name.
- `aliases` – alternative names associated with the skill. Note that this is currently not implemented.
- `description` – a description of the skill.
- `category` – the skill's classification.

The unique skill ID provides a consistent reference to a skill, independent of variations in how its name may be submitted or displayed.

The skill model represents the canonical definition of a skill. It is separate from a user's individual proficiency or experience with that skill.

## 6.4 UserSkill Model
**File:** `models/user_skill.py`
The `UserSkill` model represents an individual user's record of a particular skill.

It contains:
- `skill_id` – the identifier linking the user's skill to the canonical skill catalog.
- `proficiency` – the user's reported proficiency level.
- `source` – the source associated with the skill submission.

The model uses the `ProficiencyLevel` enumeration to ensure that proficiency is represented using an established set of values.

Separating `UserSkill` from `Skill` allows the engine to maintain one canonical skill definition while representing different users' individual proficiency levels and 
sources.

## 6.5 UserProfile Model
**File:** `models/user_profile_model.py`
The `UserProfile` model currently represents a user's collection of skills.

It contains:
- `skills` – a list of `UserSkill` records.

The skills list uses a default factory to provide each profile with its own list rather than sharing a mutable default list between instances.

The current model is intentionally limited to user skills. Additional profile information, such as education, certifications, work experience, and learning activity, may be 
incorporated as the application develops.

## 6.6 ProficiencyLevel Enumeration
**File:** `models/proficiency.py`
The `ProficiencyLevel` enumeration defines the proficiency levels available for a user's reported skill.

The current levels are:
1. Not Learned
2. Beginner
3. Intermediate
4. Advanced
5. Master

Using an enumeration provides a consistent set of permitted proficiency values throughout the application.

These levels represent user-reported proficiency rather than independently verified or objectively measured ability.

## 6.7 SkillCheckResult Model
**File:** `models/skill_check_result.py`

The `SkillCheckResult` model represents the outcome of comparing a proposed skill submission with the skills already recorded in a user profile.

It contains:
- `status` – the result of the comparison.
- `proposed_skill` – the submitted `UserSkill`.
- `existing_skill` – the matching skill already in the profile, when applicable.

The `existing_skill` field is optional because a new skill submission does not have an existing record to compare against.

The model uses the `SkillCheckStatus` enumeration to identify the result of the comparison.

## 6.8 SkillCheckStatus Enumeration
**File:** `models/skill_check_status.py`
The `SkillCheckStatus` enumeration defines the possible outcomes when a user submits a skill.

The current statuses are:
- **NEW:** The skill does not already exist in the user's profile.
- **DUPLICATE:** The skill already exists with the same proficiency level.
- **CONFLICT:** The skill already exists, but the proposed proficiency differs from the existing record.

These statuses allow the user profile service to apply different handling rules depending on the submission result.

## 6.9 SkillReview Model
**File:** `models/skill_review.py`
The `SkillReview` model represents a review created when a proposed skill submission conflicts with an existing user skill.

It contains:
- `existing_skill` – the current skill record.
- `proposed_skill` – the newly submitted skill record.
- `category` – the category assigned to the review.
- `reason` – the reason for the review.
- `review_status` – the current status of the review.

The default review status is `PENDING`.

The model supports a review process in which a proposed proficiency change can be accepted or declined rather than silently overwriting the existing record.

## 6.10 ReviewStatus Enumeration
**File:** `models/review_status.py`
The `ReviewStatus` enumeration defines the available states of a skill review.

The current statuses are:
- **PENDING:** The review has not yet been resolved.
- **ACCEPTED:** The proposed change has been accepted.
- **DECLINED:** The proposed change has been declined.
- **SUPERSEDED:** The review has been replaced by a newer review.

These statuses provide a consistent way to represent the review lifecycle.

## 6.11 Model Relationships
The current domain models have the following relationships:
- An `Occupation` represents an occupational record retrieved from O*NET.
- A `Skill` represents a canonical skill in the skill catalog.
- A `UserSkill` references a canonical skill through its `skill_id` and stores the user's proficiency and source.
- A `UserProfile` contains a collection of `UserSkill` records.
- A `SkillCheckResult` records the outcome of comparing a proposed skill with an existing profile skill.
- A `SkillReview` holds the existing and proposed skill records when a proficiency conflict requires review.
- `ProficiencyLevel`, `SkillCheckStatus`, and `ReviewStatus` provide controlled values used by the other models.

## 6.12 Planned Domain Model Extensions
The current domain models provide the foundation for the engine's existing occupational and user-skill functionality. Future development will require additional structures 
to support the broader career development workflow.

Potential extensions include:
- **Education and certifications:** Structured records of a user's educational background and earned credentials.
- **Work experience:** Records of previous roles, responsibilities, and relevant experience.
- **Proficiency history:** Historical records of proficiency changes, including previous and updated levels and timestamps.
- **Learning activities:** Records of courses, projects, certifications, and other learning activities.
- **Learning progress:** Records of activity status and completion, kept separate from a user's reported proficiency.
- **Career analysis:** Structured representations of occupation or job requirements and identified skill gaps.
- **Learning pathways:** Records of recommended learning activities and their relationship to identified skill gaps.

These extensions will allow the user profile and career analysis capabilities to expand without placing unrelated responsibilities into the existing models.

## 6.13 Domain Model Design Principles
The domain model layer follows these principles:
- **Clear representation:** Each model represents a specific concept within the application.
- **Separation of concerns:** Models define data structures, while services manage application operations and business rules.
- **Consistent identifiers:** Canonical skills are referenced through unique skill IDs.
- **Controlled values:** Enumerations provide consistent values for proficiency levels and review statuses.
- **Extensibility:** Additional models can be introduced as new application capabilities are developed.
- **Data integrity:** Conflicting skill submissions are identified and reviewed rather than silently overwriting existing information.

# 7. Skill Registry and Catalog

## 7.1 Overview
The Skill Registry and Catalog provide a centralized approach to identifying and managing skills within the AI Learning Pathway Engine.

The skill catalog maintains the canonical definitions of recognized skills, while the skill registry service provides the application functionality for retrieving and 
identifying those skills.

This separation helps maintain consistent skill identification across user profiles and future career analysis components.

The current implementation uses a JSON file as the catalog and a Python service to retrieve and search its contents.

## 7.2 Skill Catalog Structure
**Location:** `skill_catalog/skills.json`
The skill catalog stores recognized skills as structured records.

Each current catalog entry contains:
- `skill_id` – a unique identifier assigned to the skill.
- `name` – the canonical name of the skill.

The current catalog includes:
- `SKL-0001` – Python
- `SKL-0002` – SQL

The `Skill` domain model defines additional fields for future catalog entries:
- `aliases` – alternative names or terms associated with the skill.
- `description` – a description of the skill.
- `category` – the skill's classification.

These fields are defined in the domain model but are not currently populated in the JSON catalog.

## 7.3 Skill Registry Service
**File:** `src/ai_learning_pathway/services/skill_registry_service.py`
The skill registry service is responsible for retrieving canonical skills from the catalog and identifying a skill by its submitted name.

The current implementation provides the `find_skill_by_name()` function.

Its process is:
1. Load the skill catalog using `load_skill_catalog()`.
2. Iterate through the catalog entries.
3. Compare the submitted skill name against each canonical skill name using case-insensitive comparison.
4. Return the matching skill record when a match is found.
5. Return `None` when no matching skill is found.

The use of `casefold()` allows names with different capitalization to match without requiring the user to enter the exact capitalization stored in the catalog.

For example, `python`, `Python`, and `PYTHON` resolve to the same canonical catalog entry.

The current implementation does not yet support alias matching, fuzzy matching, or automatic skill registration.

## 7.4 Canonical Skill Identification
A canonical skill is the standardized record representing a particular skill within the engine.

Each recognized skill receives a unique skill ID. This ID is used when creating a `UserSkill` record, allowing the user's profile to reference the canonical skill rather 
than relying on the submitted name alone.

This approach helps prevent different spellings or representations of the same recognized skill from creating unnecessary duplicate records.

The canonical skill definition and the user's individual proficiency record remain separate:
- `Skill` represents the skill itself.
- `UserSkill` represents a user's reported proficiency and source for that skill.

## 7.5 Skill Submission and Validation
When a user submits a skill, the registry service first attempts to identify it in the catalog.
- If a matching canonical skill is found, the application can use that record to create a `UserSkill` entry.
- If no matching skill is found, the current lookup function returns `None`. The broader user profile workflow can then determine how the submission should be handled.

Future development will expand this process to distinguish between:
- An existing skill submitted with a different capitalization or recognized alias.
- A misspelled or incorrectly submitted skill.
- A genuinely new skill that is not yet in the catalog.

A skill should not be added to the catalog solely because it was not found. The engine should establish that the submission represents a legitimate skill rather than a 
spelling variation, duplicate, or misunderstanding.

## 7.6 Planned Skill Registration and Governance
As the catalog grows, the engine will require a controlled process for introducing new skills.

Proposed requirements for a new skill submission include:
- A valid and sufficiently complete skill definition.
- Supporting evidence that the proposed skill exists and is meaningfully distinct from existing catalog entries.
- Verification that the submission is not an existing skill under another name or a misspelling.
- An appropriate category and description.
- A unique skill ID when the skill is approved for registration.

AI may assist with evaluating submissions, identifying possible matches, researching supporting evidence, and assessing whether a skill appears to be emerging or established.

However, AI-generated assessments should not independently authorize changes to the canonical catalog. New skill registration should include appropriate validation and human 
review.

Skills with limited established information may be identified as emerging or having limited evidence. This distinction would help communicate uncertainty rather than
presenting every proposed skill as equally established.

## 7.7 Future Catalog Capabilities
Future development may extend the catalog to include:
- Expanded skill descriptions and aliases.
- Skill categories and relationships between related skills.
- Evidence and references supporting skill definitions.
- Emerging-skill indicators and confidence or evidence assessments.
- Review and approval status for proposed skills.
- Community resources and learning references associated with recognized skills.

These additions would support a more comprehensive skill intelligence system, allowing the engine to maintain and improve its understanding of skills as occupational 
requirements and technologies evolve.

## 7.8 Skill Registry Design Principles
The registry and catalog follow these principles:
- **Canonical identification:** Each recognized skill should have a unique and stable identifier.
- **Consistency:** Different user submissions should resolve to the same canonical skill when they represent the same underlying concept.
- **Validation:** Unrecognized submissions should be evaluated before becoming part of the catalog.
- **Evidence-based registration:** New skills should be supported by relevant evidence.
- **Human oversight:** AI may assist with skill evaluation, but catalog changes should follow a controlled review process.
- **Extensibility:** The catalog should support additional skill attributes and relationships as the engine develops.

# 8. AI Integration and Responsibilities
**Implementation Status**

AI integration has not yet been implemented. This section documents the intended AI architecture, responsibilities, and design principles that will guide future development. 
All AI capabilities described below are planned features rather than existing application functionality.

## 8.1 Overview
The future artificial intelligence feature is intended to support the interpretation, analysis, and personalization capabilities of the AI Learning Pathway Engine.

The engine is designed around a hybrid approach that combines AI-assisted processing with conventional application logic.

AI will be used for tasks that require contextual interpretation, language understanding, and reasoning. Conventional application logic will remain responsible for 
deterministic operations, data management, validation, and business rules.

This approach allows the engine to benefit from AI capabilities while maintaining predictable application behavior, structured data, and appropriate control over important 
operations.

AI integration is a planned component of the architecture and is not yet implemented in the current application.

## 8.2 Responsibilities of AI Components
The planned AI components are intended to support several areas of the engine.

**Resume and Profile Extraction**

AI will assist in interpreting uploaded resumes and extracting relevant information, including:
- Skills and technical competencies.
- Work experience and responsibilities.
- Education and qualifications.
- Certifications and credentials.
- Projects and other relevant experience.

Extracted information will be converted into structured data for review.

AI-extracted information will remain proposed data until the user has reviewed and confirmed it. Users must be able to correct, add, or remove information before it becomes 
part of their confirmed profile.

**Job Posting Interpretation**

AI may assist with interpreting employer job postings and identifying their relevant requirements.

This may include:
- Required and preferred skills.
- Education and certification requirements.
- Experience requirements.
- Responsibilities and job-specific competencies.

The extracted requirements will be organized into structured representations for comparison with the user's profile.

**Skill Interpretation and Normalization**

AI may assist in interpreting user-submitted skills and determining whether different terms refer to the same underlying skill.

This capability may help identify:
- Alternative names and terminology.
- Potential spelling variations.
- Related or overlapping skills.
- Skills that may represent genuinely new catalog entries.

AI-assisted interpretation will support the skill registry but will not independently authorize new canonical skill registrations.

**Career and Skill-Gap Analysis**

AI may assist with interpreting the results of comparisons between a user's profile and occupational or employer requirements.

It may provide contextual explanations of:
- Existing strengths and transferable skills.
- Missing or underdeveloped skills.
- The relevance of particular skills to a target occupation.
- Potential pathways between a user's current capabilities and career goals.

Deterministic application logic may remain responsible for performing structured comparisons and applying established business rules.

**Learning Pathway Recommendations**

AI may assist with generating personalized recommendations based on the user's profile, identified skill gaps, and career objectives.

Potential recommendations include:
- Courses and learning resources.
- Certifications and educational opportunities.
- Practical projects and portfolio development.
- Opportunities to develop relevant experience.
- Prioritization of skills and learning activities.
- Adjacent occupations or alternative career pathways.

Recommendations should consider the user's existing capabilities rather than treating every occupational requirement as a completely new learning objective.

## 8.3 Responsibilities of Conventional Application Logic
Not every operation requires AI. Predictable operations should remain within the application's existing data, model, and service layers.

Conventional application logic will be responsible for:
- Loading and retrieving occupational and catalog data.
- Validating structured inputs.
- Maintaining user profiles.
- Identifying canonical skills.
- Applying proficiency and review rules.
- Comparing structured skill records.
- Calculating and organizing skill gaps.
- Managing application workflows and state changes.
- Recording confirmed profile updates and learning activity.

Keeping these responsibilities within conventional application logic makes application behavior easier to test, validate, and maintain.

## 8.4 AI and Application Logic Interaction
The planned AI components will operate as supporting components within the modular monolithic architecture.

They will receive relevant information from application services, perform the required interpretation or analysis, and return structured results.

Application services will remain responsible for validating those results and determining how they are used within the application.

The intended interaction follows this general process:
1. An application service identifies a task that requires AI-assisted interpretation.
2. Relevant structured information is provided to the AI component.
3. The AI component processes the information and returns a result.
4. The application validates and interprets the returned result.
5. The appropriate service applies established business rules and manages any resulting state changes.

The planned AI components should not independently modify canonical catalog records, user profiles, or other application data without going through the appropriate 
application services and validation processes.

## 8.5 Structured AI Outputs
AI-generated results should be converted into structured formats before being used by the application.

Where appropriate, AI components should return data that follows defined schemas or expected structures.

This allows application services to validate required fields, data types, and permitted values before accepting the results.

Structured outputs also make AI-assisted components easier to integrate with existing domain models and future API or presentation layers.

## 8.6 Validation, Reliability, and Human Oversight
AI-generated information may contain inaccuracies, incomplete interpretations, or unsupported conclusions.

The engine must therefore distinguish between AI-proposed information and confirmed application data.

Important safeguards include:
- Validating AI-generated structured outputs before use.
- Requiring user confirmation before extracted resume information becomes part of a confirmed profile.
- Preserving the source of information used in career analysis.
- Requiring appropriate review before new skills are registered in the canonical catalog.
- Avoiding automatic changes to user proficiency based solely on AI recommendations or completed learning activities.
- Providing users with the ability to review and correct relevant information.

AI should support user decision-making rather than independently determine a user's abilities, qualifications, or career suitability.

## 8.7 AI Component Organization
The future AI functionality will be organized into separate components within the existing modular monolithic architecture.

Potential components include:
- Resume extraction.
- Job posting analysis.
- Skill interpretation and normalization.
- Career and skill-gap analysis support.
- Learning pathway generation.

These components should have clearly defined responsibilities and interact with the application through service-level interfaces.

The specific implementation and organization of AI components will be established as these capabilities are developed.

## 8.8 AI Architecture Principles
The engine's future AI integration will follow these principles:
- **Purposeful AI usage:** Use AI where contextual interpretation or reasoning provides meaningful value.
- **Separation of responsibilities:** Keep deterministic application logic separate from AI-assisted processing.
- **Structured outputs:** Convert AI results into defined application structures before use.
- **Validation:** Validate AI-generated information before incorporating it into application workflows.
- **Human oversight:** Preserve user authority over personal profile information and appropriate human review over catalog governance.
- **Traceability:** Maintain the origin of information used in analysis and recommendations.
- **Maintainability:** Organize AI capabilities into components with clear responsibilities.
- **Responsible recommendations:** Present AI-generated recommendations as decision-support information rather than guaranteed outcomes.

# 9. Testing Architecture

## 9.1 Testing Framework
The project uses **pytest** as its testing framework. Pytest is included as a development dependency and is used to verify application behavior, validate data processing, 
and identify errors as new components are developed.

Tests are maintained in the root `tests/` directory, separate from the application package.

## 9.2 Current Test Organization
The current test suite is organized around the application's existing components.
- **Data Loading:** Tests verify that O*NET datasets load successfully and return the expected data structures.
- **Data Transformations:** Tests validate transformed data, expected columns, sorting, uniqueness, and handling of empty DataFrames.
- **Occupation Services:** Tests verify that occupation-related data can be retrieved using O*NET-SOC codes and that invalid codes produce appropriate errors.
- **Occupation Profile Assembly:** Tests verify that occupation profiles contain the expected occupation model, task information, DWAs, and skill datasets.
- **Skill Registry:** Tests verify exact and case-insensitive skill name matching, as well as behavior when a skill is not found.
- **Domain Models:** Tests verify model construction and the expected structure and values of model attributes.
- **User Profile Services:** Tests verify skill submission classification, duplicate detection, proficiency conflicts, skill additions, review creation, and review resolution.

## 9.3 Testing Approach
The project uses a combination of unit-level and integration-style tests.

**Unit-level testing** verifies individual functions and components independently where practical. Examples include testing skill lookup behavior, model construction, input 
validation, and proficiency conflict classification.

**Integration-style testing** verifies that multiple components work together correctly. Examples include retrieving occupation data, transforming it, and assembling the 
resulting occupation profile.

Tests also cover failure scenarios, including invalid occupation codes, missing or invalid input values, empty datasets, and inappropriate skill review operations.

## 9.4 Testing Principles
The testing approach follows these principles:
- **Correctness:** Verify that functions return the expected values and data structures.
- **Input validation:** Confirm that invalid or incomplete inputs are handled appropriately.
- **Error handling:** Verify that expected exceptions are raised when operations cannot be completed.
- **Data integrity:** Ensure that transformations preserve required information and produce consistent results.
- **Profile integrity:** Prevent duplicate skills and unintended changes to existing proficiency information.
- **Regression prevention:** Run existing tests after changes to ensure that previously implemented functionality continues to work.

## 9.5 Planned Testing
As the application expands, the testing architecture will be extended to cover additional functionality.

Planned testing areas include:
- User profile creation, editing, and persistence.
- Resume extraction and validation.
- Job posting interpretation.
- Skill normalization and matching.
- Skill gap calculations and career comparisons.
- Learning pathway generation and recommendation validation.
- Proficiency history and learning activity tracking.
- API endpoints and frontend interactions.
- AI-generated output validation, including incomplete, inconsistent, or unsupported results.

AI-related tests will also evaluate whether generated outputs follow the required structure and whether application validation prevents unsupported AI responses from being 
accepted as confirmed user or application data.

## 9.6 Testing Principles for Future Development
Testing will remain part of the implementation process rather than being postponed until a feature is complete. Each new component should have tests that cover expected 
behavior, relevant edge cases, and failure scenarios.

As the application grows, tests should increasingly isolate individual components from external dependencies where appropriate. This will help distinguish errors in 
application logic from problems involving external data sources or AI services.

# 10. Planned Components and Development

## 10.1 Development Roadmap
The AI Learning Pathway Engine is being developed incrementally through a series of phases. Each phase establishes functionality and architectural foundations required by 
subsequent components.

The current development roadmap distinguishes completed functionality, work in progress, and planned capabilities.

## 10.2 Completed Development Phases
**Phase 0 — Occupational Data Pipeline Structuring**
Established the initial O*NET data foundation and organized source datasets for downstream processing.

**Phase 1 — Data Discovery and Validation**
- Explored and validated occupational datasets, including occupation records, task statements, Detailed Work Activities, essential skills, transferable skills, and software 
technologies.
- Validated key relationships between datasets and established O*NET-SOC codes as the primary identifiers for connecting occupational information.

**Phase 2 — Backend Architecture and Data Models**
- Established the modular monolith structure, Python application package, domain models, and foundational application services.
- Implemented the separation between canonical skills and user-specific skill records.

**Phase 3 — Occupation Profiling Engine**
- Developed the data loading, retrieval, and transformation components required to assemble structured occupation profiles from O*NET datasets.
- The occupation profile service combines occupation information, tasks, DWAs, essential skills, transferable skills, and software skills into a structured representation.

## 10.3 Current Development Phase
**Phase 4 — User Skill Modeling**
<text color=blue weight="medium" inline>In progress</text>

Develop the functionality required to represent and maintain a user's existing skills and proficiency levels.

Implemented functionality includes:
- Canonical Skill and UserSkill domain models.
- UserProfile model for maintaining a collection of user skills.
- Basic canonical skill lookup by exact, case-insensitive name matching.
- Skill submission classification into NEW, DUPLICATE, and CONFLICT.
- Conflict review creation and resolution.
- Validation of proficiency levels and skill submission data.

Remaining development includes:
- Expand the Skill Registry to support aliases and more comprehensive name resolution.
- Complete canonical skill ID generation and registry integration.
- Connect skill lookup and resolution to the complete user skill submission workflow.
- Develop skill proposal, evidence validation, and approval processes for unknown skills.
- Expand user profiles to support additional information such as education, certifications, and work experience.
- Establish profile persistence and user profile maintenance capabilities.

## 10.4 Planned Development Phases
**Phase 5 — Skill Gap Analysis Engine**
- Develop the application logic that compares a user's existing capabilities with the requirements of a selected occupation or career direction.

Planned functionality includes:
- Retrieve the user's confirmed skill profile.
- Retrieve the relevant occupation requirements.
- Match user skills against canonical occupational skill identities.
- Identify skills the user already possesses.
- Identify missing or underdeveloped skills.
- Account for differences in proficiency where applicable.
- Preserve the distinction between occupational measurements such as Importance and Level.

The output will provide a structured representation of the user's skill gaps for subsequent prioritization and recommendation processes.

**Phase 6 — Recommendation and Prioritization Logic**
- Develop the logic responsible for determining which skills and learning areas should be prioritized.
- Recommendations will consider occupational requirements, identified skill gaps, proficiency levels, and available learning opportunities.

Potential recommendations include:
- Skills to develop or strengthen.
- Courses and educational resources.
- Relevant certifications.
- Practical projects and portfolio development.
- Opportunities to develop relevant work experience.
- Learning priorities and recommended sequences.

The recommendation layer will build on the structured results of gap analysis rather than independently interpreting raw occupational datasets.

**Phase 7 — API and Application Layer**
- Develop an application interface that exposes the engine's functionality to external clients and user-facing components.

Planned responsibilities include:
- Accept user profile information and career selections.
- Coordinate application services.
- Expose occupation profiles and skill analysis results.
- Manage application requests and responses.
- Validate incoming data and handle application errors.

Business logic will remain within the application and service layers rather than being duplicated in API endpoints.

**Phase 8 — Professional UI and Visualization**
- Develop the user-facing experience for interacting with the engine.

Planned functionality includes:
- Resume upload and profile creation.
- Manual profile creation and skill assessment.
- Review and confirmation of extracted profile information.
- Occupation and career exploration.
- Visualization of existing skills and identified gaps.
- Presentation of prioritized learning pathways.
- Profile updates and learning progress tracking.

The interface will present occupational and skill information in a structured, accessible format without exposing unnecessary source-dataset complexity.

**Phase 9 — System Testing, Evaluation, and Deployment**
- Expand validation beyond individual components to evaluate the behavior and reliability of the complete application.

Planned activities include:
- Integration and end-to-end testing.
- Evaluation of skill matching and gap analysis accuracy.
- Assessment of recommendation relevance and usefulness.
- Validation of AI-generated outputs and application safeguards.
- Performance and reliability testing where appropriate.
- Deployment preparation and environment configuration.

Automated testing will continue throughout development. This phase focuses on broader system-level validation and deployment readiness.

## 10.5 Planned AI Integration
AI capabilities will be introduced as supporting components across the application rather than replacing its existing data and business logic.

Potential integration areas include:
- Resume information extraction and structured profile generation.
- Job posting interpretation and requirement extraction.
- Skill name normalization and contextual matching.
- Analysis of skill gaps and career requirements.
- Personalized learning pathway generation.
- Evaluation of proposed or emerging skills.

AI-generated information will be subject to application validation and appropriate user review before being treated as confirmed profile or registry data.

Further details about AI responsibilities and integration boundaries are documented in Section 8.

### 10.6 Planned Profile and Learning Management Capabilities
As the application develops, the user profile will evolve beyond its current collection of skill records.

Planned capabilities include:
- Maintaining education, certifications, and work experience.
- Updating and reviewing proficiency levels.
- Recording historical proficiency changes with timestamps.
- Tracking completed learning activities.
- Maintaining learning progress separately from current proficiency.
- Allowing users to reassess their proficiency after completing learning activities.

Completing a course or learning activity will not automatically increase a user's recorded proficiency. The user will retain control over whether their proficiency 
assessment should change.

These capabilities will require additional domain models and application services as the relevant development phases are implemented.

### 10.7 Roadmap and Architectural Evolution
The development roadmap provides an implementation sequence rather than a fixed or irreversible architecture.

As new requirements emerge, phases may be adjusted, divided into smaller milestones, or reordered where dependencies allow.

New functionality should preserve the project's established architectural principles:
- Separation of responsibilities.
- Reusable application services.
- Consistent domain models and canonical identifiers.
- Preservation of occupational data provenance.
- Validation and protection of user-provided information.
- Testing throughout implementation.
- Controlled AI integration and human oversight.

The objective is to expand the engine incrementally while maintaining a modular, testable, and maintainable application.

# 11. Architectural Principles
The AI Learning Pathway Engine follows a set of architectural principles intended to maintain consistency, reliability, and maintainability as the application evolves.

These principles guide the design of new components, the interaction between existing services, and the integration of future AI capabilities.

## 11.1 Separation of Responsibilities
Each component should have a clearly defined responsibility.

- Data loading components retrieve source information.
- Transformation components prepare data for application use.
- Domain models represent application entities and their relationships.
- Registry services manage canonical skill identity and lookup.
- Application services coordinate business logic and workflows.
- Future API and presentation layers manage external communication and user interaction.

Components should interact through defined interfaces rather than depending unnecessarily on the internal implementation details of other components.

## 11.2 Modular Monolith Architecture
The application will maintain a modular monolith architecture during its initial development.

Components will remain part of a single application while being organized into separate modules according to their responsibilities.

This approach supports maintainability, testability, and controlled development without introducing the operational complexity of distributed services prematurely.

The architecture may evolve if future requirements establish a clear need for independently deployed or scaled components.

## 11.3 Data Integrity and Source Preservation
Source data should be preserved accurately throughout loading, transformation, and analysis.

Transformations should retain meaningful relationships, measurements, and attributes required for downstream processing.

For example:
- O*NET Importance and Level measurements must remain distinct.
- Task-to-DWA relationships must preserve their one-to-many structure.
- Software workplace examples must retain their associated technology flags.

Simplifying information for presentation should not require discarding data needed for analysis or future functionality.

## 11.4 Consistent Domain Models and Canonical Identifiers
Application components should use consistent domain models and identifiers when representing the same entities.

Canonical skills should have stable identifiers independent of their names or individual users.

User-specific information, such as proficiency, should remain separate from the canonical definition of a skill.

This separation allows the same skill to be referenced consistently across multiple user profiles and application components.

## 11.5 Separation of Application Logic and AI Responsibilities
AI should support application functionality without replacing deterministic application logic.

Conventional application code should remain responsible for:
- Data retrieval and validation.
- Business rules and calculations.
- Profile updates and state management.
- Workflow coordination.
- Enforcement of application constraints.

Future AI features may assist with interpretation, extraction, contextual analysis, and recommendation generation.

AI-generated results must be validated before they are used in application workflows or treated as confirmed information.

## 11.6 User Control and Data Governance
User-provided information and AI-generated suggestions should not automatically become confirmed application data without appropriate validation.

Users should retain control over their profile information, including their recorded skills and proficiency levels.

Changes involving conflicting proficiency information should require explicit review rather than silently overwriting existing records.

New canonical skills should follow a controlled registration process supported by evidence and appropriate review.

## 11.7 Separation of Learning Progress and Proficiency
Learning activity and user proficiency represent different aspects of a user's development and should be modeled separately.

Recording completion of a course, certification, or project does not automatically establish that a user's proficiency has increased.

Proficiency changes should reflect an explicit reassessment or other appropriately validated evidence.

Historical proficiency information should be preserved as the profile evolves.

## 11.8 Testability and Reliability
New components should be designed so their behavior can be tested independently where practical.

Testing should cover:
- Expected behavior.
- Input validation.
- Relevant edge cases.
- Failure scenarios.
- Interactions between components.
- Regression of previously implemented functionality.

Automated tests should be maintained as the application expands to reduce the risk of introducing unintended changes.

## 11.9 Incremental and Maintainable Development
New functionality should build on the existing architecture rather than introducing unnecessary complexity.

Architectural changes should be supported by identifiable requirements and documented reasoning.

The application should favor reusable components, clear interfaces, and simple designs that satisfy current requirements while allowing reasonable future expansion.

## 11.10 Architectural Documentation and Decision Tracking
Significant architectural decisions should be documented with their rationale and relevant tradeoffs.

Project documentation should distinguish between:
- **Implemented:** Functionality currently present in the application.
- **In Progress:** Functionality actively being developed.
- **Planned:** Agreed future capabilities that have not yet been implemented.
- **Under Consideration:** Potential ideas that have not been established as requirements.

ARCHITECTURE.md documents the system design and component responsibilities.
DECISIONS.md records important engineering decisions and their rationale.
DEVLOG.md maintains the chronological record of development progress, experiments, and milestones.

Together, these documents help preserve architectural consistency as the project evolves.
