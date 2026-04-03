from django.urls import path
from. import views
urlpatterns = [
    path('student/',views.student_list,name='student_list'),
    path ('student/add/',views.add_student,name='add_student'),
    path('students/update/<int:pk>/',views.update_student,name='update_student'),
    path('student/delete/<int:pk>/',views.delete_student,name='delete_student'),
    
]

