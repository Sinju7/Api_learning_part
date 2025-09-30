from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Student


class StudentAPI(APIView):
    def get(self, request):
        all_students = Student.objects.all()
        student_list = []
        for s in all_students:
            student_dict = {
                "id": s.id,
                "name": s.name,
                "age": s.age,
                "subject": s.subject,
                "date_of_birth": s.date_of_birth
            }
            student_list.append(student_dict)
        return Response(student_list)

    def post(self, request):
        print(request.data)
        new_student = Student(name = request.data['name'],age = request.data['age'],subject = request.data['subject'],date_of_birth = request.data['date_of_birth'])
        new_student.save()
        return Response("New student created !!")
    
    def patch(self,request,student_id):
        #print(student_id, "student_id")
        student_data=Student.objects.filter(id = student_id)
        #print(request.data)
        student_data.update(name = request.data['name'],age = request.data['age'],subject = request.data['subject'],date_of_birth = request.data['date_of_birth'])
        return Response("Student data updated !!")
    
    def delete(self,request,student_id):
        student_data=Student.objects.get(id=student_id)
        student_data.delete()
        return Response('student data deleted successfully !!')