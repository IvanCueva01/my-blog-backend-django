from rest_framework.serializers import ModelSerializer
from comments.models import Comment
from user.api.serializers import UserSerializer
from posts.api.serializers import PostSerializer

class CommentSerializer(ModelSerializer):
    # user = UserSerializer()
    # post = PostSerializer()
    
    class Meta:
        model = Comment
        fields = ['content','created_at','user','post']
