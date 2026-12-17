
from enum import Enum

class SkillSubmissionStatus(Enum):
    NOT_FOUND = "Not Found"
    CONFIRMATION_REQUIRED = "Confirmation Required"
    DUPLICATE = "Duplicate"
    REVIEW_REQUIRED = "Review Required"
    ADDED = "Added"