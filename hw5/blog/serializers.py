from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Post, Comment


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['id', 'author', 'post', 'text', 'likes_count', 'created_at', 'updated_at']
        read_only_fields = ['author', 'likes_count', 'created_at', 'updated_at']


class PostSerializer(serializers.ModelSerializer):
    comments_count = serializers.IntegerField(source='comments.count', read_only=True)

    class Meta:
        model = Post
        fields = ['id', 'author', 'title', 'text', 'likes_count', 'comments_count', 'created_at', 'updated_at']
        read_only_fields = ['author', 'likes_count', 'created_at', 'updated_at']
