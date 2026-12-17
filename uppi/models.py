from django.db import models

class details(models.Model):
    Customer_Name=models.CharField(max_length=30)
    Mobile_Number=models.CharField(unique=True)
    Email_Address=models.EmailField(unique=True)
    offering=[('Threading','Threading'),('Waxing','Waxing'),('Facials','Facials'),('Hair_Colouring','Hair_Colouring'),('Manicure','Manicure'), ('Manicure','Manicure')]
    select_services=models.CharField(max_length=30,choices=offering)
    Booking_Date=models.DateField()
    Booking_Time=models.TimeField()
def __str__(self):
    return self.Customer_Name