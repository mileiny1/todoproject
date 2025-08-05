from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

def index(request):
    if request.method == "POST":
        name = request.POST.get('task')
        if name:
            Task.objects.create(name=name)
        return redirect('index')

    tasks = Task.objects.all()
    return render(request, 'todo/index.html', {'tasks': tasks})

def delete_task(request, task_id):
    Task.objects.filter(id=task_id).delete()
    return redirect('index')

def edit_task(request, task_id):
    if request.method == 'POST':
        new_name = request.POST.get('task')
        task = get_object_or_404(Task, id=task_id)
        task.name = new_name
        task.save()
    return redirect('index')
