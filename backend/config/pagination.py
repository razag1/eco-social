from datetime import datetime

from django.core import signing
from django.db.models import Q
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from rest_framework.utils.urls import replace_query_param

PAGE_SIZE = 20


def page(request, queryset, serialize, *, newest_first=True):
    """Keyset pagination with a stable, unique boundary in both directions."""
    salt = f"eco:{request.user.pk}:{request.path}"
    token = request.query_params.get("cursor")
    backwards = False
    if token is not None:
        try:
            stamp, pk, backwards = signing.loads(token, salt=salt)
            stamp = datetime.fromisoformat(stamp)
        except (signing.BadSignature, ValueError, TypeError) as exc:
            raise ValidationError({"cursor": "Cursor inválido."}) from exc
        if newest_first != backwards:
            boundary = Q(created_at__lt=stamp) | Q(created_at=stamp, pk__lt=pk)
        else:
            boundary = Q(created_at__gt=stamp) | Q(created_at=stamp, pk__gt=pk)
        queryset = queryset.filter(boundary)

    order = (
        ("-created_at", "-pk") if newest_first != backwards else ("created_at", "pk")
    )
    rows = list(queryset.order_by(*order)[: PAGE_SIZE + 1])
    more = len(rows) > PAGE_SIZE
    rows = rows[:PAGE_SIZE]
    if backwards:
        rows.reverse()

    def link(row, reverse):
        key = signing.dumps([row.created_at.isoformat(), row.pk, reverse], salt=salt)
        return replace_query_param(
            request.build_absolute_uri(request.path), "cursor", key
        )

    has_next, has_previous = (bool(token), more) if backwards else (more, bool(token))
    return Response(
        {
            "results": serialize(rows),
            "next": link(rows[-1], False) if rows and has_next else None,
            "previous": link(rows[0], True) if rows and has_previous else None,
        }
    )
