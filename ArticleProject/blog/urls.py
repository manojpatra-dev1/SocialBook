from django.urls import path

from . import views


urlpatterns=[
    # path('',views.home_view,name='home-page'),
    path('',views.PostListView.as_view(),name='home-page'),
    path("post/create/",views.PostCreateView.as_view(),name="create-page"),
    path(
        'post/<int:pk>/detail/',
        views.PostDetailView.as_view(),
        name='post-detail'
    ),
    path(
        'post/<int:pk>/update/',
        views.PostUpdateView.as_view(),
        name='post-update'
    ),
    path(
        'post/<int:pk>/delete/',
        views.PostDeleteView.as_view(),
        name='post-delete'
    ),
    path("post<str:username>/list/",views.UserPostListView.as_view(),name="user-post-list"),

    path("about/",views.about_view,name="about-page"),

    path("contact/",views.contact_view,name="contact-page"),
    path("interview/",views.interview_view,name="Interview-page")

    



]