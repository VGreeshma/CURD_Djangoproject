from django.urls import path
from .views import home,add_student,delete_stud,edit_student

urlpatterns = [
    path('', home.as_view(),name='home'),
    path('add_students/',add_student.as_view(),name='add_student'),
    path('delete_stud/',delete_stud.as_view(),name='delete_stud'),
    path('edit_student/<int:id>/',edit_student.as_view(),name='edit_student')
]