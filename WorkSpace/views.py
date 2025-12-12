from OpenSSL.rand import status
from rest_framework import generics
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response

from WorkSpace.models import *
from User.models import UserCustom
from WorkSpace.permissions import IsWorkSpaceOwner, IsWorkSpaceMember, IsWorkspaceAdmin, IsOwnerOrIsAdminUser
from WorkSpace.serializers import *
# Create your views here.
class WorkSpaceCreateGenericApi(generics.CreateAPIView):
    serializer_class=WorkspaceSerializer
    permission_classes = [AllowAny]
    # def perform_create(self, serializer):
    #     serializer.save(owner=self.request.user)
    owner = UserCustom.objects.get(id=1)
    def perform_create(self, serializer):
        serializer.save(owner=self.owner)

# class WorkSpaceDeleteGenericApiView(generics.DestroyAPIView):
#     queryset = WorkSpace.objects.all()
#     serializer_class = WorkspaceSerializer
#     permission_classes = [AllowAny]
#     def perform_destroy(self, instance):
#         instance.delete()

class WorkSpaceGenericApiView(generics.RetrieveDestroyAPIView,generics.UpdateAPIView):
    queryset = WorkSpace.objects.all()
    def get_serializer_class(self):
        if self.request.method=="GET":
            return WorkspaceDetailSerializer
        return WorkspaceSerializer
    def get_permissions(self):
        if self.request.method in ["PUT","PATCH"]:
            return [IsOwnerOrIsAdminUser()]

        if self.request.method == "DELETE":
            return [IsWorkSpaceOwner()]

        return [IsWorkSpaceMember()]
    def perform_update(self, serializer):
        print(serializer.validated_data)
        serializer.save()

    #     data=serializer.validated_data
    #     if 'name' in data:
    #         new_name = data['name']
    #         is_active=data['is_active']
    #         if new_name.strip()=="":
    #             new_name=serializer.instance.name
    #         if not is_active:
    #             is_active=serializer.instance.is_active
    #         serializer.save()







class WorkSpaceListGenericApiView(generics.ListAPIView):
    queryset = WorkSpace.objects.all()
    serializer_class = WorkspaceSerializer
    permission_classes = [AllowAny]
    def get_queryset(self):
        qs=super().get_queryset()
        user=UserCustom.objects.get(id=1)
        # if self.request.user.is_authenticated:
        #     qs=qs.filter(memberships__user=self.request.user)
        #     return qs
        qs=qs.filter(memberships__user=user)
        return qs

