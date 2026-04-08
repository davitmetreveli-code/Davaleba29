from rest_framework import serializers
from .models import Review
from products.models import Product

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'

    def validate_rating(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError("Rating must be between 1 and 5")
        return value

    def validate_product(self, value):
        if not Product.objects.filter(id=value.id).exists():
            raise serializers.ValidationError("Product does not exist")
        return value

    def validate_content(self, value):
        if len(value.strip()) < 5:
            raise serializers.ValidationError("Content is too short")
        return value