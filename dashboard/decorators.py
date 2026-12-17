"""Role-based access decorators for Staff and Admin portal."""
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied


def is_admin_user(user):
    return user.is_authenticated and (user.is_superuser or user.groups.filter(name='Admin').exists())


def is_staff_user(user):
    return user.is_authenticated and (
        is_admin_user(user) or user.groups.filter(name='Staff').exists()
    )


def staff_required(view_func):
    """Allow Admin or Staff users; deny Visitors."""
    @login_required
    def _wrapped(request, *args, **kwargs):
        if not is_staff_user(request.user):
            raise PermissionDenied('Staff or Admin access required.')
        return view_func(request, *args, **kwargs)
    return _wrapped


def admin_required(view_func):
    """Allow Admin users only; deny Staff and Visitors."""
    @login_required
    def _wrapped(request, *args, **kwargs):
        if not is_admin_user(request.user):
            raise PermissionDenied('Admin access required.')
        return view_func(request, *args, **kwargs)
    return _wrapped
