class DomainError(Exception):
    """
    Base exception for all domain-level errors.
    """


class ValidationError(DomainError):
    """
    Domain validation error.
    """


class BusinessRuleViolation(DomainError):
    """
    Business rule violation.
    """


class EntityNotFound(DomainError):
    """
    Requested entity was not found.
    """


class PermissionDenied(DomainError):
    """
    Domain permission violation.
    """
