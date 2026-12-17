from django.contrib import admin
from uppi.models import details


class customer_details(admin.ModelAdmin):
    list_display=['Customer_Name','Mobile_Number','Email_Address','select_services','Booking_Date','Booking_Time']
    ordering=['Booking_Date']
admin.site.register(details,customer_details)
# Register your models here.
