from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Student, Room, Seat, Allocation
from .serializers import StudentSerializer, RoomSerializer, SeatSerializer, AllocationSerializer
import logging
import random

logging.basicConfig(level=logging.INFO)

@api_view(['GET', 'POST'])
def student_list(request):
    """
    Lists all students or creates a new student.
    """
    if request.method == 'GET':
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method == 'POST':
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'POST'])
def room_list(request):
    """
    Lists all rooms or creates a new room.
    """
    if request.method == 'GET':
        rooms = Room.objects.all()
        serializer = RoomSerializer(rooms, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method == 'POST':
        serializer = RoomSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'POST'])
def seat_list(request):
    """
    Lists all seats or creates a new seat.
    """
    if request.method == 'GET':
        seats = Seat.objects.all()
        serializer = SeatSerializer(seats, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method == 'POST':
        serializer = SeatSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def allocation_list(request):
    """
    Lists all allocations. This is the code for showing results.
    """
    allocations = Allocation.objects.all()
    formatted_allocations = []
    for allocation in allocations:
        formatted_allocations.append({
            "student": str(allocation.student),
            "seat": str(allocation.seat)
        })
    return Response(formatted_allocations, status=status.HTTP_200_OK)

@api_view(['POST'])
def allocate_seats(request):
    """
    API view to handle the logic for seat allocation.
    """
    # Delete all previous allocations to prevent unique constraint errors
    Allocation.objects.all().delete()
    Seat.objects.all().update(is_occupied=False)
    
    # Fetch all students and all available seats
    students = list(Student.objects.all())
    seats = list(Seat.objects.filter(is_occupied=False))

    # Check for sufficient seats
    if len(seats) < len(students):
        return Response(
            {"error": "Not enough seats to accommodate all students."},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # Shuffle both lists to ensure a random allocation
    random.shuffle(students)
    random.shuffle(seats)

    # Create allocations and format the response
    new_allocations = []
    formatted_response = []
    
    for i, student in enumerate(students):
        if i < len(seats):
            seat = seats[i]
            
            # Create a new Allocation object
            allocation = Allocation.objects.create(student=student, seat=seat)
            
            # Update the seat as occupied
            seat.is_occupied = True
            seat.save()

            # Append a formatted dictionary to the response list
            formatted_response.append({
                "student": str(student),
                "seat": str(seat)
            })

            new_allocations.append(allocation)

    # Return the human-readable formatted data
    return Response(formatted_response, status=status.HTTP_201_CREATED)
    
@api_view(['GET'])
def students_by_room(request, room_name):
    """
    Lists students allocated to a specific room.
    """
    try:
        room = Room.objects.get(room_number=room_name)
        allocations = Allocation.objects.filter(seat__room=room)
        
        formatted_allocations = []
        for allocation in allocations:
            formatted_allocations.append({
                "student": str(allocation.student),
                "seat": str(allocation.seat)
            })
        
        return Response(formatted_allocations, status=status.HTTP_200_OK)
    except Room.DoesNotExist:
        return Response(
            {"error": "Room not found."},
            status=status.HTTP_404_NOT_FOUND
        )
