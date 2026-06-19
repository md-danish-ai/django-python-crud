from django.shortcuts import render, redirect
from django.core.paginator import Paginator
from django.contrib import messages
from .forms import RegisterForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .decorators import admin_required
from .models import User, Contact
from .forms import UpdateUserForm, ContactForm


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            # Hash the password
            user.set_password(
                form.cleaned_data["password"]
            )
            user.save()
            return redirect("dashboard")
    else:
        form = RegisterForm()
    return render(
        request,
        "auth/register.html",
        {
            "form": form
        }
    )


def user_login(request):

    # If user already logged in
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
            # Create session
            login(request, user)
            print("Username:", user.username)
            print("Role:", user.role)
            # Role-based redirect
            if user.role == "ADMIN":
                return redirect("admin_dashboard")
            return redirect("dashboard")
        # Invalid credentials - save username for UX
        messages.error(request, "❌ Invalid username or password")
        request.session["login_username"] = username
        return redirect("login")

    # GET request — restore saved username if any
    saved_username = request.session.pop("login_username", "")
    return render(request, "auth/login.html", {"saved_username": saved_username})


@login_required
def dashboard(request):
    return render(
        request,
        "core/dashboard.html",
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
        "admin/admin_dashboard.html",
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
        "admin/edit_user.html",
        {
            "form": form,
            "edit_user": user
        }
    )


@login_required
@admin_required
def delete_user(request, user_id):
    user = User.objects.get(id=user_id)
    # Admin is not allowed to self-delete
    if user == request.user:
        messages.error(request, "❌ You cannot delete your own account.")
        return redirect("admin_dashboard")

    username = user.username
    user.delete()
    messages.success(request, f"🗑️ User '{username}' deleted successfully.")
    return redirect("admin_dashboard")


@login_required
def contact_list(request):
    contacts = Contact.objects.all().order_by("-created_at")
    paginator = Paginator(contacts, 10)
    page_number = request.GET.get("page")
    contacts_page = paginator.get_page(page_number)
    return render(
        request,
        "contact/contact_list.html",
        {"contacts": contacts_page, "total_contacts": paginator.count}
    )


@login_required
def contact_create(request):
    if request.method == "POST":
        form = ContactForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "✅ Contact added successfully!")
            return redirect("contact")
    else:
        form = ContactForm()

    return render(
        request,
        "contact/contact_form.html",
        {"form": form}
    )


@login_required
@admin_required
def edit_contact_status(request, contact_id):
    contact_msg = Contact.objects.get(id=contact_id)

    if request.method == "POST":
        is_resolved = request.POST.get("is_resolved") == "on"
        contact_msg.is_resolved = is_resolved
        contact_msg.save()
        messages.success(request, f"✅ Contact '{contact_msg.name}' updated.")
        return redirect("contact")
    return render(
        request,
        "contact/edit_contact.html",
        {"contact_msg": contact_msg}
    )


@login_required
@admin_required
def delete_contact(request, contact_id):
    contact_msg = Contact.objects.get(id=contact_id)
    name = contact_msg.name
    contact_msg.delete()
    messages.success(request, f"🗑️ Contact '{name}' deleted successfully.")
    return redirect("contact")
