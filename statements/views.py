from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from .models import Statement
from .serializers import StatementSerializer
from django.shortcuts import get_object_or_404
from .permissions import IsAuthorOrReadOnly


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

class StatementDetailView(APIView):
    permission_classes = [IsAuthorOrReadOnly]

    def get_object(self, pk):
        statement = get_object_or_404(
            Statement.objects.select_related('author'),
            pk=pk
        )

        self.check_object_permissions(self.request, statement)

        return statement

    def get(self, request, pk):
        statement = self.get_object(pk)
        serializer = StatementSerializer(statement)

        return Response(serializer.data)

    def put(self, request, pk):
        statement = self.get_object(pk)

        serializer = StatementSerializer(
            statement,
            data=request.data
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data)

    def patch(self, request, pk):
        statement = self.get_object(pk)

        serializer = StatementSerializer(
            statement,
            data=request.data,
            partial=True
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data)

    def delete(self, request, pk):
        statement = self.get_object(pk)
        statement.delete()

        return Response(status=status.HTTP_204_NO_CONTENT)

class MyStatementsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        statements = Statement.objects.filter(
            author=request.user
        )

        serializer = StatementSerializer(
            statements,
            many=True
        )

        return Response(serializer.data)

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