"""DjangoDemo URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from django.conf import settings
from django.conf.urls.static import static
from . import views1, views2, views3, views4, views6, views5


urlpatterns = [
    path('admin/', admin.site.urls),
    path('object1_and_object2/', views1.object1_and_object2),
    path('object_common/', views1.object_common),
    path('DALLE_Start/', views2.DALLE_Start),
    path('Clip_Similarity/', views3.Clip_Similarity),
    path('get_spacy/', views4.get_spacy),
    path('object1_reason_att/', views5.object1_reason_att),
    path('transfor/', views6.transfor),
]+ static(settings.MEDIA_URL,document_root = settings.MEDIA_ROOT)
