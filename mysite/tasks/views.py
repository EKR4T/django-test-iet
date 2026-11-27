from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import TaskForm
from .models import Task


@login_required
def task_list(request):
    form = TaskForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        task = form.save(commit=False)
        task.owner = request.user
        task.save()
        return redirect('task_list')
    tasks = request.user.tasks.all()
    return render(request, 'tasks/task_list.html', {'form': form, 'tasks': tasks})


@login_required
@require_POST
def task_toggle(request, pk):
    # Filtering by owner means users can only ever change their own tasks.
    task = get_object_or_404(Task, pk=pk, owner=request.user)
    task.done = not task.done
    task.save(update_fields=['done'])
    return redirect('task_list')


@login_required
@require_POST
def task_delete(request, pk):
    get_object_or_404(Task, pk=pk, owner=request.user).delete()
    return redirect('task_list')
