from django.shortcuts import render, redirect, get_object_or_404

# Create your views here.
import datetime

from todo.models import Todo

def Home(request):
    todo = Todo.objects.all()
    print(todo)
    
    return render(request, "index.html", {'todo': todo})

def add(request):
    if request.method == "POST":
        task_name = request.POST.get('tasks')
        Todo.objects.create(task_name = task_name)
        
    return redirect('home')
def delete(request, id):
    if request.method == "POST":
        task = Todo.objects.get(id = id)
        task.delete()
        
    return redirect('home')

def update_task(request, id):
    task = get_object_or_404(Todo, id=id)
    
    if request.method == "POST":
        new_task = request.POST.get('task_name')
        task.task_name = new_task
        task.save()
        
        return redirect('home')
    return render(request, "index.html", {'task': task})