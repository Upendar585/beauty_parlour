from django.shortcuts import render,redirect
from django.db import IntegrityError
from uppi.models import details
import MySQLdb

def upendar(request):
    con=MySQLdb.connect(user='root',host='localhost',password='Nagaraju@143',database='beauty_parlour')
    k=con.cursor()
    if request.method=='POST':
        Customer_Name=request.POST.get('Customer_Name')
        Mobile_Number=request.POST.get('Mobile_Number')
        Email_Address=request.POST.get('Email_Address')
        select_services=request.POST.get('select_services')
        Booking_Date=request.POST.get('Booking_Date')
        Booking_Time=request.POST.get('Booking_Time')

        sql = """
        INSERT INTO uppi_details
        (Customer_Name, Mobile_Number, Email_Address,
        select_services, Booking_Date, Booking_Time)
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        k.execute(sql, (
            Customer_Name,
            Mobile_Number,
            Email_Address,
            select_services,
            Booking_Date,
            Booking_Time
        ))

        con.commit()

        details.objects.create(
            Customer_Name=Customer_Name,
            Mobile_Number=Mobile_Number,
            Email_Address=Email_Address,
            select_services=select_services,
            Booking_Date=Booking_Date,
            Booking_Time=Booking_Time
        )
        return redirect(request.path)

    return render (request,'home.html')