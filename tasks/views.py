from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

def task_board(request):
    status_groups = [
        ('Backlog', Task.objects.filter(status='Backlog')),
        ('Started', Task.objects.filter(status='Started')),
        ('In Progress', Task.objects.filter(status='In Progress')),
        ('Done', Task.objects.filter(status='Done')),
    ]
    return render(request, 'tasks/task_board.html', {'status_groups': status_groups})


def add_task(request):
    if request.method == 'POST':
        title = request.POST['title']
        description = request.POST['description']
        status = request.POST['status']
        Task.objects.create(title=title, description=description, status=status)
        return redirect('task_board')
    return render(request, 'tasks/add_task.html')


def update_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.title = request.POST['title']
        task.description = request.POST['description']
        task.status = request.POST['status']
        task.save()
        return redirect('task_board')
    return render(request, 'tasks/update_task.html', {'task': task})


def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return redirect('task_board')
