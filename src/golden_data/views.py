from django.contrib import admin, messages
from django.contrib.auth import login
from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods

from golden_data.services import reset_database


@require_http_methods(["GET", "POST"])
def reset(request):
    if not request.user.is_superuser:
        raise PermissionDenied

    if request.method == "POST":
        # The reset deletes your session, so log in again as the new admin.
        login(request, reset_database())
        messages.success(request, "The database was reset to the golden data.")
        return redirect("admin:index")

    context = admin.site.each_context(request) | {"title": "Reset to golden data"}
    return render(request, "golden_data/reset.html", context)
