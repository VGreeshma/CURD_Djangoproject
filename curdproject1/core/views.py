from django.shortcuts import render,redirect
from django.views import View
from .models import student

class home(View):
    def get(self, request):
        stu_data=student.objects.all()
        return render(request, 'core/home.html',{'studata':stu_data})

class add_student(View):
    def get(self,request):
        return render(request,'core/add_student.html')
    
    def post(self, request):
        name = request.POST.get('name')
        roll = request.POST.get('roll')
        city = request.POST.get('city')

        student.objects.create(name=name, roll=roll, city=city)
        return redirect('home')
    
class delete_stud(View):
    def post(self,request):
        data = request.POST
        id = data.get('id')
        studata = student.objects.get(id=id)
        studata.delete()
        return redirect('/')
    
class edit_student(View):
    def get(self, request, id):
        stud = student.objects.get(id=id)
        return render(request, 'core/edit_student.html', {'stud': stud})

    def post(self, request, id):
        stud = student.objects.get(id=id)
        stud.name = request.POST.get('name')
        stud.roll = request.POST.get('roll')
        stud.city = request.POST.get('city')
        stud.save()
        return redirect('/')