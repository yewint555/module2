from django.contrib import admin
from .models import BannerModel,SocialModel,AboutNoteModel,AboutMe,AboutData,uiux,CategoryModel,ProjectModel,LastserviceModel,SvgModel

# Register your models here.


admin.site.register(BannerModel)
admin.site.register(SocialModel)
admin.site.register(AboutNoteModel)
admin.site.register(AboutMe)
admin.site.register(AboutData)
admin.site.register(uiux)
admin.site.register(CategoryModel)
admin.site.register(ProjectModel)
admin.site.register(LastserviceModel)
admin.site.register(SvgModel)