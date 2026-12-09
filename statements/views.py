from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from .models import Statement
from .serializers import StatementSerializer
from django.shortcuts import get_object_or_404
from .permissions import IsAuthorOrReadOnly
from rest_framework.generics import GenericAPIView


class StatementListCreateView(GenericAPIView):
    queryset = Statement.objects.select_related('author')
    serializer_class = StatementSerializer

    def get_permissions(self):
        if self.request.method == 'GET':
            return [AllowAny()]

        return [IsAuthenticated()]

    def get(self, request):
        statements = self.get_queryset()

        serializer = self.get_serializer(
            statements,
            many=True
        )

        return Response(serializer.data)

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        serializer.save(author=request.user)

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

class StatementDetailView(GenericAPIView):
    queryset = Statement.objects.select_related('author')
    serializer_class = StatementSerializer
    permission_classes = [IsAuthorOrReadOnly]

    def get(self, request, pk):
        statement = self.get_object()

        serializer = self.get_serializer(statement)

        return Response(serializer.data)

    def put(self, request, pk):
        statement = self.get_object()

        serializer = self.get_serializer(
            statement,
            data=request.data
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data)

    def patch(self, request, pk):
        statement = self.get_object()

        serializer = self.get_serializer(
            statement,
            data=request.data,
            partial=True
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data)

    def delete(self, request, pk):
        statement = self.get_object()
        statement.delete()

        return Response(status=status.HTTP_204_NO_CONTENT)

class MyStatementsView(GenericAPIView):
    serializer_class = StatementSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Statement.objects.filter(
            author=self.request.user
        )

    def get(self, request):
        statements = self.get_queryset()

        serializer = self.get_serializer(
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