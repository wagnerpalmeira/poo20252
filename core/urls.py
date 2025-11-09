from django.contrib import admin
from django.urls import path
from promotions.views import ProductListView

urlpatterns = [
    path('', ProductListView.as_view()),
    path('admin/', admin.site.urls),
]
