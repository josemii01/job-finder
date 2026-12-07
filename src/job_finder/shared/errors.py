"""Errores de negocio. Catálogo mínimo; las fases siguientes añaden tipos."""


class DomainError(Exception):
    def __init__(
        self,
        *,
        kind: str,
        code: str,
        message: str,
        field: str | None = None,
        path: str | None = None,
    ) -> None:
        super().__init__(message)
        self.kind = kind
        self.code = code
        self.message = message
        self.field = field
        self.path = path

    def __str__(self) -> str:
        return self.message


def validation_error(
    *, code: str, message: str, field: str | None = None
) -> DomainError:
    return DomainError(kind="VALIDATION", code=code, message=message, field=field)


def not_found_error(*, code: str, message: str, path: str | None = None) -> DomainError:
    return DomainError(kind="NOT_FOUND", code=code, message=message, path=path)
