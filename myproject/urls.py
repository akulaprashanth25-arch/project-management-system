"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from accounts.views import home
from accounts.views import register
from accounts.views import user_login
from accounts.views import user_logout
from core.views import create_project
from core.views import project_list
from core.views import update_project
from core.views import delete_project
from core.views import create_issue
from core.views import issue_list
from core.views import update_issue
from core.views import delete_issue
from core.views import project_detail
from core.views import create_task
from core.views import task_list
from core.views import update_task
from core.views import delete_task





urlpatterns =[
    path('admin/', admin.site.urls),
    #accounts url
    path('register/',register,name="register"),
    path('login/',user_login, name='login'),
    path('home/',home, name='home'),
    path('logout/',user_logout, name='logout'),
    #core url for project creation
    path('create-project/',create_project,name='create_project'),
    path("project-list/",project_list, name="project_list"),
    path("update-project/<int:project_id>/",update_project,name="update_project"),
    path("delete-project/<int:project_id>/",delete_project,name="delete_project"),
    #core url for issues
    
    path("create-issue/",create_issue,name="create_issue"),
    path("issue-list/",issue_list,name="issue_list"),
    path( "update-issue/<int:issue_id>/",update_issue,name="update_issue"),
    path("delete-issue/<int:issue_id>/",delete_issue,name="delete_issue"),

#project_list
    path("project-detail/<int:project_id>/",project_detail,name="project_detail",),

#core url for tasks
    path("create-task/", create_task, name="create_task"),
    path("task-list/", task_list, name="task_list"),
    path("update-task/<int:task_id>/", update_task, name="update_task"),
    path("delete-task/<int:task_id>/", delete_task, name="delete_task"),
    

   

    
    ]




