from django.urls import path

from . import views

urlpatterns = [
    path("",views.Login.as_view(),name="login"),
    path("login/",views.Login.as_view(),name="login"),
    path("index/",views.Index.as_view(),name="index"),
    path("proflie/",views.Profile.as_view(),name="profile"),
    path("newblog/",views.NewBlog.as_view(),name="newBlog"),
    path("hackerlor",views.TestFailed.as_view(),name="hack"),
]