from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=255)
    student_id = models.CharField(max_length=50, unique=True)
    department = models.CharField(max_length=100)
    subject = models.CharField(max_length=100, default='General')
    
    def __str__(self):
        return f'{self.name} ({self.student_id})'

class Room(models.Model):
    room_number = models.CharField(max_length=50, unique=True)
    capacity = models.IntegerField()
    
    def __str__(self):
        return self.room_number

class Seat(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    seat_number = models.CharField(max_length=50)
    is_occupied = models.BooleanField(default=False)
    
    def __str__(self):
        return f'{self.room.room_number}-{self.seat_number}'

class Allocation(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE)
    seat = models.OneToOneField(Seat, on_delete=models.CASCADE)
    
    def __str__(self):
        return f'{self.student.name} allocated to {self.seat.room.room_number}-{self.seat.seat_number}'
