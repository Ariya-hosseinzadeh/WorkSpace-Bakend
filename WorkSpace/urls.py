from django.urls import path
from WorkSpace.views import *
urlpatterns = [
    path('work-space-create/',WorkSpaceCreateGenericApi.as_view(),name='workspace-create'),
    # path('work-space-delete/<int:pk>',WorkSpaceDeleteGenericApiView.as_view(),name='workspace-delete'),
    path('my-work-space/',WorkSpaceListGenericApiView.as_view(),name='workspace-list'),
    path('my-work-space/<int:pk>',WorkSpaceGenericApiView.as_view(),name='workspace-list'),

]