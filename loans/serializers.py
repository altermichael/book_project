from rest_framework import serializers
from .models import Loan
import datetime


class LoanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Loan
        fields = ['id', 'user', 'book', 'borrowed_date', 'returned_date']

    def validate(self, data):
        """
        Перевірка валідності дат та наявності книг.
        """
        returned_date = data.get('returned_date')
        book = data.get('book')

        if not self.instance and book:
            if book.available_copies <= 0:
                raise serializers.ValidationError({
                    "book": "На жаль, зараз немає книг у наявності."
                })
            
        if returned_date:
            if self.instance and self.instance.borrowed_date:
                if returned_date < self.instance.borrowed_date:
                    raise serializers.ValidationError({
                        "returned_date": "Дата повернення не може бути раніше за дату видачі."
                    })
                
            else:
                if returned_date < datetime.date.today():
                    raise serializers.ValidationError({
                        "returned_date": "Дата повернення некоректна."
                    })
                
                return data
            
    def create(self, validated_data):
        book = validated_data['book']
        
        loan = Loan.objects.create(**validated_data)
        
        book.available_copies -= 1
        
        book.save()
        
        return loan
    
    def update(self, instance, validated_data):
        was_returned = instance.returned_date is not None

        instance = super().update(instance, validated_data)

        is_returned_now = instance.returned_date is not None
    
        if not was_returned and is_returned_now:
            instance.book.available_copies += 1
            instance.book.save()

        return instance