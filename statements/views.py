from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated

from .models import Statement
from .serializers import StatementSerializer


class StatementListCreateView(APIView):

    def get_permissions(self):
        if self.request.method == 'GET':
            return [AllowAny()]

        return [IsAuthenticated()]

    def get(self, request):
        statements = Statement.objects.select_related('author').all()

        serializer = StatementSerializer(statements, many=True)

        return Response(serializer.data)

    def post(self, request):
        serializer = StatementSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        statement = serializer.save(author=request.user)

        return Response(
            StatementSerializer(statement).data,
            status=status.HTTP_201_CREATED
        )