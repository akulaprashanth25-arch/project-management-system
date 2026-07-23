from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Project,Issue,Task
from django.contrib.auth.models import User

#project created
@login_required
def create_project(request):

    if request.method == "POST":

        project_name = request.POST.get("project_name")
        description = request.POST.get("description")

        Project.objects.create(
            project_name=project_name,
            description=description,
            created_by=request.user
        )

        return redirect("project_list")

    return render(request, "create_project.html")

#project list
@login_required
def project_list(request):

    projects = Project.objects.filter(created_by=request.user)

    return render(
        request,
        "project_list.html",
        {
            "projects": projects
        }
    )


#updatae project
@login_required
def update_project(request, project_id):

    project = Project.objects.get(
        id=project_id,
        created_by=request.user
    )

    if request.method == "POST":

        project.project_name = request.POST.get("project_name")
        project.description = request.POST.get("description")

        project.save()

        return redirect("project_list")

    return render(
        request,
        "update_project.html",
        {
            "project": project
        }
    )

#delete project
@login_required
def delete_project(request, project_id):

    project = Project.objects.get(
        id=project_id,
        created_by=request.user
    )

    project.delete()

    return redirect("project_list")
#now about issue craeting ,deleting,adding,editing all


#create_issue
@login_required
def create_issue(request):

    projects = Project.objects.filter(created_by=request.user)

    if request.method == "POST":

        issue_title = request.POST.get("issue_title")
        description = request.POST.get("description")
        project_id = request.POST.get("project")

        project = Project.objects.get(
            id=project_id,
            created_by=request.user
        )

        Issue.objects.create(
            issue_title=issue_title,
            description=description,
            project=project,
            created_by=request.user
        )

        return redirect("issue_list")

    return render(request, "create_issue.html", {"projects": projects})

#issue_list
@login_required
def issue_list(request):

    issues = Issue.objects.filter(created_by=request.user)

    return render(
        request,
        "issue_list.html",
        {
            "issues": issues
        }
    )

#update_issyue
@login_required
def update_issue(request, issue_id):

    issue = Issue.objects.get(
        id=issue_id,
        created_by=request.user
    )

    projects = Project.objects.filter(created_by=request.user)

    if request.method == "POST":

        issue.issue_title = request.POST.get("issue_title")
        issue.description = request.POST.get("description")

        project_id = request.POST.get("project")

        issue.project = Project.objects.get(
            id=project_id,
            created_by=request.user
        )

        issue.save()

        return redirect("issue_list")

    return render(
        request,
        "update_issue.html",
        {
            "issue": issue,
            "projects": projects
        }
    )

#delete_issue
@login_required
def delete_issue(request, issue_id):

    issue = Issue.objects.get(
        id=issue_id,
        created_by=request.user
    )

    issue.delete()

    return redirect("issue_list")



#project _list

def project_detail(request, project_id):

    project = Project.objects.get(id=project_id)

    issues = Issue.objects.filter(project=project)

    context = {
        "project": project,
        "issues": issues,
    }

    return render(request, "project_detail.html", context)



#task details
#create_task
@login_required
def create_task(request):

    projects = Project.objects.filter(created_by=request.user)
    users = User.objects.all()

    if request.method == "POST":

        task_name = request.POST.get("task_name")
        description = request.POST.get("description")
        status = request.POST.get("status")

        project_id = request.POST.get("project")
        user_id = request.POST.get("assigned_to")

        project = Project.objects.get(
            id=project_id,
            created_by=request.user
        )

        assigned_user = User.objects.get(
            id=user_id
        )

        Task.objects.create(
            project=project,
            assigned_to=assigned_user,
            task_name=task_name,
            description=description,
            status=status
        )

        return redirect("task_list")

    return render(
        request,
        "create_task.html",
        {
            "projects": projects,
            "users": users
        }
    )


#task_list
@login_required
def task_list(request):

    tasks = Task.objects.filter(
        project__created_by=request.user
    )

    return render(
        request,
        "task_list.html",
        {
            "tasks": tasks
        }
    )

#update_task
@login_required
def update_task(request, task_id):

    task = Task.objects.get(id=task_id)

    projects = Project.objects.filter(created_by=request.user)

    users = User.objects.all()

    if request.method == "POST":

        task.task_name = request.POST.get("task_name")
        task.description = request.POST.get("description")
        task.status = request.POST.get("status")

        project_id = request.POST.get("project")
        user_id = request.POST.get("assigned_to")

        task.project = Project.objects.get(
            id=project_id,
            created_by=request.user
        )

        task.assigned_to = User.objects.get(
            id=user_id
        )

        task.save()

        return redirect("task_list")

    return render(
        request,
        "update_task.html",
        {
            "task": task,
            "projects": projects,
            "users": users
        }
    )

#delet_task
@login_required
def delete_task(request, task_id):

    task = Task.objects.get(id=task_id)

    task.delete()

    return redirect("task_list")