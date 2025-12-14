"""
URL configuration for funcionario project.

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

from app.views import FuncionarioCreateView, FuncionarioDeleteView, FuncionarioDetailView, FuncionarioListView, FuncionarioUpdateView

urlpatterns = [
    path('form_funcionario/', FuncionarioCreateView.as_view(), name="form_funcionario"),
    path('lista_funcionarios', FuncionarioListView.as_view(), name = "lista_funcionarios"),
    path('form_funcionario/<int:pk>', FuncionarioUpdateView.as_view(), name = "editar_funcionario"),
    path('lista_funcionario/<int:pk>', FuncionarioDetailView.as_view(), name = "listar_funcionario"),
    path('remover_funcionario/<int:pk>', FuncionarioDeleteView.as_view(), name="remover_funcionario"),
    path('admin/', admin.site.urls),
]
