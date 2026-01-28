from rest_framework import serializers
from .models import Produk

class ProdukSerializer(serializers.ModelSerializer):
    class Meta:
        model = Produk
        fields = ['id', 'nama_produk', 'harga', 'kategori', 'status']

    def validate_nama_produk(self, value):
        if not value:
            raise serializers.ValidationError("Nama produk harus diisi.")
        return value

    def validate_harga(self, value):
        try:
            int(value)
        except (ValueError, TypeError):
            raise serializers.ValidationError("Harga harus berupa angka.")
        return value