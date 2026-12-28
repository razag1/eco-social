from pathlib import Path
from warnings import catch_warnings, simplefilter

from django.core.exceptions import ValidationError
from PIL import Image


AVATAR_FORMATS = {".jpg": "JPEG", ".jpeg": "JPEG", ".png": "PNG", ".webp": "WEBP"}


def validate_avatar(value):
    # Editing another field must not fetch an existing avatar from storage.
    if getattr(value, "_committed", False):
        return
    if value.size > 2 * 1024 * 1024:
        raise ValidationError("A foto deve ter até 2 MB.")

    expected = AVATAR_FORMATS.get(Path(value.name).suffix.lower())
    if not expected:
        raise ValidationError("Use uma imagem JPEG, PNG ou WebP.")

    try:
        with catch_warnings():
            simplefilter("error", Image.DecompressionBombWarning)
            with Image.open(value, formats=[expected]) as image:
                image.verify()
            # Verification alone can accept a truncated JPEG. Reopen to decode it.
            with Image.open(value, formats=[expected]) as image:
                image.load()
    except (
        OSError,
        ValueError,
        SyntaxError,
        Image.DecompressionBombWarning,
        Image.DecompressionBombError,
    ) as exc:
        raise ValidationError("O conteúdo da imagem é inválido.") from exc
    finally:
        value.seek(0)
