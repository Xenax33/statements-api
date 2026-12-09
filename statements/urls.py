from django.urls import path
from .views import StatementListCreateView

urlpatterns = [
    path('', StatementListCreateView.as_view(), name='statement-list-create'),
]