# Learning Notes — AI Learning Pathway Engine

This document records technical concepts, engineering principles, and practical lessons learned while developing the AI Learning Pathway Engine.

The purpose is to understand not only how individual components work, but why particular implementation and architectural decisions are appropriate for this application.

Notes should connect technical concepts to actual project components wherever possible.

---

## 1. Python Data Modeling

### 1.1 Dataclasses

**What it is:**

A Python dataclass is a class designed primarily to store structured data. The `@dataclass` decorator automatically generates common methods, including an initializer.

**Why it matters:**

Dataclasses reduce repetitive code and provide a consistent way to represent application data.

**Project application:**

The project uses dataclasses for domain models, including:

- `UserProfile`
- `UserSkill`
- `SkillReview`
- `SkillCheckResult`

For example, `UserSkill` represents a user's relationship with a canonical skill through its identifier, proficiency, and source.

### 1.2 Enums

**What it is:**

An enumeration (Enum) defines a fixed collection of named values.

**Why it matters:**

Enums help prevent inconsistent values from being introduced into application logic. Instead of relying on arbitrary strings, the application can reference predefined members.

**Project application:**

The project uses enums for proficiency and workflow statuses.

Two important examples are:

- `SkillCheckStatus`: NEW, DUPLICATE, CONFLICT.
- `SkillSubmissionStatus`: NOT_FOUND, CONFIRMATION_REQUIRED, DUPLICATE, REVIEW_REQUIRED, ADDED.

These enums represent different levels of the workflow and therefore have separate responsibilities.

### 1.3 Canonical Identifiers

**What it is:**

A canonical identifier is a stable identifier assigned to a recognized entity, independent of its display name.

**Why it matters:**

Names can vary because of spelling, capitalization, aliases, or future naming changes. A stable identifier provides a consistent way to reference the same entity.

**Project application:**

The Skill Registry assigns canonical skill IDs, such as `SKL-0001` for Python.

`UserSkill` stores the `skill_id` rather than duplicating the canonical skill name.

The User Profile Service compares skill IDs when determining whether a skill is new, duplicated, or conflicting.

---

## 2. Python Validation and Error Handling

### 2.1 Input Validation

**What it is:**

Input validation checks whether supplied data meets the requirements expected by a function or component.

**Why it matters:**

Validating inputs prevents invalid information from entering application workflows and makes failures easier to identify.

**Project application:**

`generate_user_skill()` validates information such as:

- Skill identifier.
- Proficiency level.
- Source information.

`generate_new_skill_message()` validates that the supplied skill name is a non-empty string.

### 2.2 Exceptions

**What it is:**

Exceptions represent errors or unexpected conditions during program execution.

Python provides different exception types for different situations, including:

- `TypeError`: An operation receives an inappropriate type.
- `ValueError`: A value has an inappropriate value or format.
- `KeyError`: A required dictionary key is missing.
- `RuntimeError`: An unexpected application condition occurs during execution.

**Why it matters:**

Using appropriate exceptions makes errors more descriptive and helps distinguish invalid inputs from unexpected internal conditions.

**Project application:**

The project uses validation exceptions when generating user skills and messages.

The skill-submission service also raises a `RuntimeError` if it receives an unexpected classification status.

---

## 3. Software Architecture and Separation of Responsibilities

### 3.1 Separation of Concerns

**What it is:**

Separation of concerns means organizing software so that individual components have clearly defined responsibilities.

**Why it matters:**

When components have focused responsibilities, they are easier to understand, test, maintain, and modify.

**Project application:**

The Phase 4 services have distinct responsibilities:

| Component | Responsibility |
|---|---|
| Skill Registry Service | Resolves submitted names to canonical skills. |
| User Profile Service | Manages user skills, proficiency, and profile reviews. |
| Message Generation Service | Generates user-facing messages. |
| Skill Submission Service | Coordinates the submission workflow. |

This structure avoids placing unrelated responsibilities into one service.

### 3.2 Service Orchestration

**What it is:**

An orchestration service coordinates multiple components to complete a larger business workflow.

It does not necessarily implement all the underlying operations itself. Instead, it calls the appropriate services in the correct sequence and determines how their results should be handled.

**Why it matters:**

Orchestration allows individual services to remain focused while supporting workflows that involve several components.

**Project application:**

`handle_skill_submission()` coordinates:

1. Canonical skill lookup.
2. UserSkill generation.
3. Profile classification.
4. Review creation when necessary.
5. Message generation.
6. Returning the appropriate submission result.

This service brings existing functionality together without duplicating the responsibilities of the underlying services.

### 3.3 Separation of Canonical and User-Specific Data

**What it is:**

Canonical data describes an entity independently of a particular user. User-specific data describes an individual's relationship with that entity.

**Why it matters:**

Separating these concepts prevents duplicated information and allows multiple users to reference the same canonical record.

**Project application:**

- `Skill` describes the canonical skill.
- `UserSkill` describes the user's proficiency and the source of that information.

The canonical registry remains the source of truth for skill identity and naming.

---

## 4. Testing and Test Isolation

### 4.1 Unit Testing

**What it is:**

Unit testing verifies the behavior of an individual function or component under controlled conditions.

**Why it matters:**

Unit tests help identify defects early and verify that changes do not break previously implemented behavior.

**Project application:**

The project uses pytest to test models, services, validation, classification, and workflow behavior.

Tests should cover expected behavior, invalid inputs, edge cases, and relevant failure conditions.

### 4.2 Pytest Fixtures

**What it is:**

A pytest fixture provides reusable setup or resources to test functions.

Pytest automatically supplies a fixture when a test function declares it as a parameter and the fixture is available.

**Why it matters:**

Fixtures reduce repetitive setup code and help tests remain organized.

**Project application:**

The `monkeypatch` fixture is supplied by pytest when included in a test function's parameters.

### 4.3 Monkeypatch

**What it is:**

`monkeypatch` is a pytest fixture that temporarily modifies attributes, functions, or other dependencies during a test.

One commonly used method is:

`monkeypatch.setattr()`

This replaces a specified attribute with a controlled alternative.

**Why it matters:**

It allows tests to control dependency behavior without modifying the actual application implementation.

Pytest automatically restores the original attribute after the test finishes.

**Project application:**

In `test_handle_skill_submission_not_found()`, the real `find_skill_by_name()` function is temporarily replaced with a lambda that returns `None`.

This allows the test to simulate an unsuccessful registry lookup without depending on the actual skill catalog.

The replacement is applied to the function imported into `skill_submission_service`, because that is where the function is used.

### 4.4 Dependency Isolation

**What it is:**

Dependency isolation means controlling or replacing the dependencies of a component so its own behavior can be tested independently.

**Why it matters:**

Without isolation, a test may fail because of an unrelated dependency rather than because the component being tested is incorrect.

**Project application:**

`handle_skill_submission()` depends on the Skill Registry and other services.

Using controlled dependency behavior allows us to test how the submission service responds to different registry and classification outcomes.

### 4.5 Testing Exceptions with pytest.raises()

**What it is:**

`pytest.raises()` verifies that a particular operation raises an expected exception.

**Why it matters:**

Testing failure behavior is just as important as testing successful operations.

**Project application:**

The project uses `pytest.raises()` to verify validation behavior, such as rejecting empty skill names and invalid proficiency inputs.

### 4.6 Testing Behavior Rather Than Implementation Details

**What it is:**

A behavioral test verifies what a component should do, rather than depending unnecessarily on the exact internal steps used to achieve that result.

**Why it matters:**

Behavior-focused tests are generally more resilient when internal implementation details change.

**Project application:**

Tests for `handle_skill_submission()` should verify returned statuses, records, messages, and whether the profile was modified.

They should not need to reproduce the internal implementation of every service the orchestration layer calls.

---

## 5. User Control and Data Integrity

### 5.1 Explicit Confirmation Before Profile Changes

**Concept:**

Identifying information and accepting that information into an application record are separate operations.

**Why it matters:**

Applications should not silently modify user information when confirmation or review is required.

**Project application:**

When a recognized skill is not present in the user's profile, `handle_skill_submission()` returns `CONFIRMATION_REQUIRED`.

The skill is not automatically added to the profile.

### 5.2 Conflict Handling

**Concept:**

A conflict occurs when new information disagrees with an existing record.

**Why it matters:**

Automatically overwriting existing information can result in lost history or inaccurate records.

**Project application:**

When a user submits a different proficiency for an existing skill, the application creates a `SkillReview`.

The existing proficiency remains unchanged until the review is resolved.

### 5.3 Profile History and Registry Governance

**Concept:**

User-specific history and canonical catalog governance are separate data-management responsibilities.

**Why it matters:**

A change to an individual's profile should not automatically change the shared skill catalog.

**Project application:**

The project distinguishes between:

- Profile audit history: Changes to an individual's recorded skills and proficiency.
- Registry governance: Proposals, validation, approval, and changes to canonical skill records.

These workflows must remain separate.

---

## 6. Ongoing Learning

Additional notes should be added as new concepts are introduced during development.

Potential future topics include:

- API design and request validation.
- Database persistence and transactions.
- Data normalization and relational modeling.
- AI-assisted information extraction.
- Retrieval and evidence-based recommendations.
- AI output validation and human oversight.
- Integration testing.
- Application security and data privacy.

These topics should be documented as they become relevant to actual implementation rather than treated as completed learning milestones.