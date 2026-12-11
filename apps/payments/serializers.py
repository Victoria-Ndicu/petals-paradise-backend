from rest_framework import serializers

from apps.core.phone import normalize_ke_phone


class MpesaPaymentInitSerializer(serializers.Serializer):
    phoneNumber = serializers.CharField(max_length=20, write_only=True)

    def validate_phoneNumber(self, value):
        phone = normalize_ke_phone(value)
        if not phone:
            raise serializers.ValidationError("Enter a valid Kenyan mobile number.")
        return phone
