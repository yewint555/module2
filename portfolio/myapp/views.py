from django.shortcuts import render
from .models import BannerModel,SocialModel,AboutNoteModel,AboutMe,AboutData,uiux,CategoryModel,ProjectModel,LastserviceModel,SvgModel

# Create your views here.

def Home_view(request):
    banner = BannerModel.objects.all()
    social = SocialModel.objects.all()
    note = AboutNoteModel.objects.all()
    aboutme = AboutMe.objects.all()
    aboutdata = AboutData.objects.all()[:2]
    aboutuiux = uiux.objects.all()
    category = CategoryModel.objects.all()
    porject = ProjectModel.objects.all()
    lastservice = LastserviceModel.objects.all()
    svg = SvgModel.objects.all()[:4]

    contex = {
        'banner': banner,
        'social' : social,
        'note' : note,
        'aboutme' : aboutme,
        'aboutdata' : aboutdata,
        'aboutuiux' : aboutuiux,
        'category' : category,
        'porject' : porject,
        'lastservice' : lastservice,
        'svg' : svg

    }
    return render(request,'home.html',contex)
