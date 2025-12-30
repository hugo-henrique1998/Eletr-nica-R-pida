from django.urls import path
from . import views
from components import views as component_views

app_name = 'components'


urlpatterns = [
    path('', views.componente_list, name='componente_list'),
    path('create/', views.componente_create, name='componente_create'),
    path('<int:pk>/edit/', views.componente_update, name='componente_update'),
    path('<int:pk>/delete/', views.componente_delete, name='componente_delete'),

    path('buscar/', views.componente_search, name='componente_search'),
    path('<int:pk>/', views.componente_detail, name='componente_detail'),

    path('dashboard/', views.dashboard, name='dashboard'),
    path('dashboard/export-csv/', views.export_nunca_buscados_csv, name='export_nunca_buscados_csv'),

]