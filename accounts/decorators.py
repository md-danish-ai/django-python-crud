from django.shortcuts import redirect


def admin_required(view_func):

    def wrapper(request, *args, **kwargs):

        if request.user.role == "ADMIN":
            return view_func(request, *args, **kwargs)

        return redirect("dashboard")

    return wrapper
