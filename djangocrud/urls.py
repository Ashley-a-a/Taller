"""
URL configuration for djangocrud project.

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
from tasks import views
from empleados import views as emp_views
from empleados import views_cbv as emp_cbv

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("signup/", views.signup, name="signup"),
    path("tasks/", views.tasks, name="tasks"),
    path("task_completed/", views.task_completed, name="task_completed"),
    path("task/create/", views.create_task, name="create_task"),
    path("task/<int:task_id>/", views.task_detail, name="task_detail"),
    path("task/<int:task_id>/complete", views.complete_task, name="complete_task"),
    path("task/<int:task_id>/delete", views.delete_task, name="delete_task"),
    path("logout/", views.signout, name="logout"),
    path("signin/", views.signin, name="signin"),
    
     # ---------- Empleados / Cargos — VBF ----------
    path("cargos/", emp_views.cargo_list, name="cargo_list"),
    path("cargos/crear/", emp_views.cargo_create, name="cargo_create"),
    path("cargos/<int:cargo_id>/editar/", emp_views.cargo_update, name="cargo_update"),
    path("cargos/<int:cargo_id>/eliminar/", emp_views.cargo_delete, name="cargo_delete"),

    path("empleados/", emp_views.empleado_list, name="empleado_list"),
    path("empleados/crear/", emp_views.empleado_create, name="empleado_create"),
    path("empleados/<int:empleado_id>/editar/", emp_views.empleado_update, name="empleado_update"),
    path("empleados/<int:empleado_id>/eliminar/", emp_views.empleado_delete, name="empleado_delete"),
    
    # ---------- Empleados / Cargos — VBC ----------
    path("cbv/cargos/", emp_cbv.CargoListView.as_view(), name="cargo_list_cbv"),
    path("cbv/cargos/crear/", emp_cbv.CargoCreateView.as_view(), name="cargo_create_cbv"),
    path("cbv/cargos/<int:pk>/editar/", emp_cbv.CargoUpdateView.as_view(), name="cargo_update_cbv"),
    path("cbv/cargos/<int:pk>/eliminar/", emp_cbv.CargoDeleteView.as_view(), name="cargo_delete_cbv"),

    path("cbv/empleados/", emp_cbv.EmpleadoListView.as_view(), name="empleado_list_cbv"),
    path("cbv/empleados/crear/", emp_cbv.EmpleadoCreateView.as_view(), name="empleado_create_cbv"),
    path("cbv/empleados/<int:pk>/editar/", emp_cbv.EmpleadoUpdateView.as_view(), name="empleado_update_cbv"),
    path("cbv/empleados/<int:pk>/eliminar/", emp_cbv.EmpleadoDeleteView.as_view(), name="empleado_delete_cbv"),
]

