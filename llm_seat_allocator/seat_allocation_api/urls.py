from django.urls import path
from .views import student_list, room_list, seat_list, allocation_list, allocate_seats

urlpatterns = [
    path('students/', student_list, name='student-list'),
    path('rooms/', room_list, name='room-list'),
    path('seats/', seat_list, name='seat-list'),
    path('allocations/', allocation_list, name='allocation-list'),
    path('allocate-seats/', allocate_seats, name='allocate-seats'),
]
