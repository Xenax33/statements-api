from rest_framework import serializers
from .models import Statement


class StatementSerializer(serializers.ModelSerializer):

    class Meta:
        model = Statement
        fields = [
            'id',
            'author',
            'content',
            'created_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'author',
            'created_at',
            'updated_at',
        ]

    def validate_content(self, value):
        if len(value.strip()) < 10:
            raise serializers.ValidationError(
                "Statement must contain at least 10 characters."
            )

        return value