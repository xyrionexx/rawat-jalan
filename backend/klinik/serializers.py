# klinik/serializers.py
from rest_framework import serializers
from .models import Pasien, Dokter, Kunjungan

class PasienSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pasien
        fields = '__all__'

class DokterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Dokter
        fields = '__all__'

class KunjunganSerializer(serializers.ModelSerializer):
    class Meta:
        model = Kunjungan
        fields = '__all__'
