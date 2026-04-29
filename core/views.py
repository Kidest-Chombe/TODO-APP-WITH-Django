from django.http import HttpResponseNotAllowed
from django.shortcuts import get_object_or_404, redirect, render
from .models import Todo, User


def create_todo(request):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])

    title = request.POST.get("title", "").strip()
    if not title:
        return redirect("core:get_todos")

    user = User.objects.first()
    if user is None:
        user = User.objects.create(
            username="guest",
            email="guest@example.com",
            password="guest1234",
            bio="Default user for todo app",
        )

    Todo.objects.create(title=title, user=user)
    return redirect("core:get_todos")


def get_todos(request):
    todos = Todo.objects.select_related("user").order_by("-created_at")
    return render(request, "index.html", {"todo_lists": todos})


def get_todo_by_id(request, todo_id):
    find_todo = get_object_or_404(Todo.objects.select_related("user"), pk=todo_id)
    return render(request, "detail.html", {"todo": find_todo})

def delete_todo(request, todo_id):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])

    todo = get_object_or_404(Todo, pk=todo_id)
    todo.delete()
    return redirect("core:get_todos")
