from rest_framework import serializers

from WorkSpace.models import WorkSpace


class WorkspaceSerializer(serializers.ModelSerializer,serializers.Serializer):
    name=serializers.CharField(allow_blank=True)
    is_active=serializers.BooleanField(allow_null=True)
    class Meta:
        model = WorkSpace
        fields = ['name','is_active','create_at','owner']
        read_only_fields = ['create_at','owner','is_active','name']
    






class WorkspaceDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = WorkSpace
        fields = '__all__'
