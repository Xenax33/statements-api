from django.urls import path
from .views import StatementListCreateView , MyStatementsView, StatementDetailView
from .views import StatementListCreateView

urlpatterns = [
    path('', StatementListCreateView.as_view(), name='statement-list-create'),
    path('my/', MyStatementsView.as_view(), name='my-statements'),
    path('<int:pk>/', StatementDetailView.as_view(), name='statement-detail'),
]