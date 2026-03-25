from django.shortcuts import render
from .models import Project

def portfolio_home(request):
    projects = Project.objects.all()
    return render(request, 'projects/index.html', {'projects': projects})

def project_detail(request, pk):
    project = Project.objects.get(pk=pk) # yoki get_object_or_404(Project, pk=pk)
    return render(request, 'projects/detail.html', {'project': project})