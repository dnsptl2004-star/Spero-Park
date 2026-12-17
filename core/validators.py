"""Custom validators for file uploads and model fields."""
import os
from django.core.exceptions import ValidationError


def validate_image_file(file):
    """Validate uploaded image extension and max size (5 MB)."""
    ext = os.path.splitext(file.name)[1].lower()
    allowed_extensions = ['.jpg', '.jpeg', '.png', '.webp']
    if ext not in allowed_extensions:
        raise ValidationError(
            f'Unsupported image format ({ext}). Allowed: {", ".join(allowed_extensions)}.'
        )
    max_size_mb = 5
    if file.size > max_size_mb * 1024 * 1024:
        raise ValidationError(f'Image file size must be under {max_size_mb} MB.')
