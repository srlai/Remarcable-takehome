from django.urls import path

from golden_data.views import reset

urlpatterns = [path("reset/", reset, name="golden_data_reset")]
