from rest_framework import serializers
from .models import Student, Room, Seat, Allocation

# The SeatAllocationSerializer is for the LLM endpoint and remains the same
class SeatAllocationSerializer(serializers.Serializer):
    event_description = serializers.CharField(max_length=500)
    number_of_seats = serializers.IntegerField()
    attendee_list = serializers.JSONField()
    allocation_constraints = serializers.CharField(required=False, allow_blank=True)

# New serializers to handle the other API endpoints
class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ['name', 'student_id', 'department', 'subject']

class RoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ['room_number', 'capacity']

class SeatSerializer(serializers.ModelSerializer):
    class Meta:
        model = Seat
        fields = ['room', 'seat_number', 'is_occupied']

class AllocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Allocation
        fields = ['student', 'seat']
