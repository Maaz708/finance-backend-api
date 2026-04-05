from rest_framework import serializers
from .models import FinancialRecords

class RecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = FinancialRecords
        fields = '__all__'
        read_only_fields = ['user']
    
    def validate_amount(self, value):
        if value < 0:
            raise serializers.ValidationError("Amount must be positive")
        return value
    
    def validate_type(self, value):
        if value not in ['INCOME', 'EXPENSE']:
            raise serializers.ValidationError("Type must be Income or Expense")
        return value