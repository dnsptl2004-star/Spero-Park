from django.contrib import admin
from .models import Activity, Attraction, Facility, ParkInfo

admin.site.register(ParkInfo)
admin.site.register(Facility)
admin.site.register(Attraction)
admin.site.register(Activity)
