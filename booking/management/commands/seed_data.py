from django.core.management.base import BaseCommand
from booking.models import Bus
from datetime import time
class Command(BaseCommand):
    help='Create sample buses'
    def handle(self,*args,**kwargs):
        data=[('GJ01-101','City Express','Ahmedabad','Vadodara',time(7,30),time(10,0),40,250),('GJ01-202','Royal Travels','Ahmedabad','Surat',time(9,0),time(13,0),45,350),('GJ01-303','Green Line','Vadodara','Rajkot',time(14,0),time(19,0),40,450),('GJ01-404','Night Rider','Ahmedabad','Rajkot',time(21,0),time(2,0),50,550)]
        for x in data: Bus.objects.update_or_create(bus_number=x[0],defaults={'operator':x[1],'source':x[2],'destination':x[3],'departure_time':x[4],'arrival_time':x[5],'total_seats':x[6],'fare':x[7]})
        self.stdout.write(self.style.SUCCESS('Sample buses created.'))
