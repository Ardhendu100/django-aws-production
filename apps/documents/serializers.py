from rest_framework import serializers
from .models import Document

class DocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields = [
            "id", "title", "description", "file", "original_file_name",
            "file_size", "content_type", "status", "created_at", "updated_at",
        ]
        read_only_fields = [
            "id", "original_file_name", "file_size", "content_type",
            "status", "created_at", "updated_at",
        ]

    def create(self, validated_data):
        uploaded_file = validated_data.get("file")
        if uploaded_file:
            validated_data["original_file_name"] = uploaded_file.name
            validated_data["file_size"] = uploaded_file.size
            validated_data["content_type"] = getattr(uploaded_file, "content_type", "")
        return super().create(validated_data)
