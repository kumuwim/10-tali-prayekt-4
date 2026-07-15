from rest_framework.serializers import ModelSerializer
from .models import Product

class ProductSerializer(ModelSerializer):
    class Meta:
        model=Product
        fields=["id","name","price","created_at","discriptions",]
        read_only_fields=["id"]