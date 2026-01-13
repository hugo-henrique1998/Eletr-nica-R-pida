from django.urls import path
from components.api.views import (
    componente_search_api,
    componente_update_stock_api,
    dashboard_api,
    ComponenteListCreateAPIView
)

urlpatterns = [
    path('components/', ComponenteListCreateAPIView.as_view()),
    path('components/search/', componente_search_api),
    path('components/<int:pk>/stock/', componente_update_stock_api),
    path('dashboard/', dashboard_api),
]
