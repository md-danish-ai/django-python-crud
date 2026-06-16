from django.shortcuts import render, redirect
from django.core.paginator import Paginator
from django.contrib import messages
from .forms import RegisterForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .decorators import admin_required
from .models import User
from .forms import UpdateUserForm


def home(request):
    users = [
        "Danish",
        "Rahul",
        "Priya",
    ]

    return render(
        request,
        "home.html",
        {
            "users": users,
            "is_logged_in": True,
        },
    )


def register(request):

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save(commit=False)

            # Password hash hoga
            user.set_password(
                form.cleaned_data["password"]
            )

            user.save()

            return redirect("dashboard")

    else:
        form = RegisterForm()

    return render(
        request,
        "register.html",
        {
            "form": form
        }
    )


def user_login(request):

    # if user already loggedin
    if request.user.is_authenticated:

        if request.user.role == "ADMIN":
            return redirect("admin_dashboard")

        return redirect("dashboard")

    # Login form submitted
    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            # Session create
            login(request, user)

            print("Username:", user.username)
            print("Role:", user.role)

            # Role based redirect
            if user.role == "ADMIN":
                return redirect("admin_dashboard")

            return redirect("dashboard")

        # Invalid credentials — save username for UX
        messages.error(request, "❌ Invalid username or password")
        request.session["login_username"] = username
        return redirect("login")

    # GET request — restore saved username if any
    saved_username = request.session.pop("login_username", "")
    return render(request, "login.html", {"saved_username": saved_username})


@login_required
def dashboard(request):

    return render(
        request,
        "dashboard.html",
        {
            "user": request.user
        }
    )


@login_required
@admin_required
def admin_dashboard(request):

    users = User.objects.all().order_by("id")

    # Search by username
    search = request.GET.get("search", "").strip()
    if search:
        users = users.filter(username__icontains=search)

    # Role filter
    selected_role = request.GET.get("role", "").strip()
    if selected_role:
        users = users.filter(role=selected_role)

    total_users = users.count()

    # Pagination — 10 per page
    paginator = Paginator(users, 10)
    page_number = request.GET.get("page")
    users = paginator.get_page(page_number)

    context = {
        "users": users,
        "total_users": paginator.count,
        "search": search,
        "selected_role": selected_role,
    }

    return render(
        request,
        "admin_dashboard.html",
        context
    )


def user_logout(request):

    logout(request)

    return redirect("login")


@login_required
@admin_required
def edit_user(request, user_id):
    user = User.objects.get(id=user_id)

    if request.method == "POST":
        form = UpdateUserForm(
            request.POST,
            instance=user
        )
        if form.is_valid():
            form.save()
            messages.success(
                request, f"✅ User '{user.username}' updated successfully.")
            return redirect("admin_dashboard")
    else:
        form = UpdateUserForm(
            instance=user
        )
    return render(
        request,
        "edit_user.html",
        {
            "form": form,
            "edit_user": user
        }
    )


@login_required
@admin_required
def delete_user(request, user_id):

    user = User.objects.get(id=user_id)

    # Admin dont allow to self delete
    if user == request.user:
        messages.error(request, "❌ You cannot delete your own account.")
        return redirect("admin_dashboard")

    username = user.username
    user.delete()
    messages.success(request, f"🗑️ User '{username}' deleted successfully.")

    return redirect("admin_dashboard")
