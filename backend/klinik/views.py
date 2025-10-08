# klinik/views.py (atau buat file baru: klinik/api_views.py)
from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.http import JsonResponse
from django.utils import timezone
from rest_framework import status
import json
from django.db.models.functions import Coalesce
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import get_object_or_404
from .models import Pasien, Dokter, Kunjungan
from .serializers import (
    PasienSerializer, 
    DokterSerializer, 
    KunjunganSerializer,
)

@api_view(['GET'])
def pasien_list(request):
    pasien = Pasien.objects.all()
    serializer = PasienSerializer(pasien, many=True)
    return Response(serializer.data)
@api_view(['GET'])
def dokter_list(request):
    dokter = Dokter.objects.all()
    serializer = DokterSerializer(dokter, many=True)
    return Response(serializer.data)
@api_view(['GET'])
def kunjungan_list(request):
    kunjungan = Kunjungan.objects.all().order_by('-tanggal_kunjungan')
    data = []
    
    for k in kunjungan:
        pasien = k.id_pasien
        dokter = k.id_dokter
        
        kunjungan_data = {
            'id_kunjungan': k.id_kunjungan,
            'tanggal_kunjungan': k.tanggal_kunjungan,
            'keluhan': k.keluhan,
            'diagnosa': k.diagnosa,
            'biaya': k.biaya,
            'id_pasien': {
                'id_pasien': pasien.id_pasien,
                'nama_pasien': pasien.nama_pasien
            },
            'id_dokter': {
                'id_dokter': dokter.id_dokter,
                'nama_dokter': dokter.nama_dokter,
                'spesialisasi': dokter.spesialisasi
            }
        }
        data.append(kunjungan_data)
    
    return Response(data)

@api_view(['POST'])
def dokter_create(request):
    serializer = DokterSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def pasien_create(request):
    serializer = PasienSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def kunjungan_create(request):
    serializer = KunjunganSerializer(data=request.data)
    if serializer.is_valid():
        kunjungan = serializer.save()
        
        # Get the complete objects for nested data
        pasien = kunjungan.id_pasien
        dokter = kunjungan.id_dokter
        
        # Create response with nested data
        response_data = {
            'id_kunjungan': kunjungan.id_kunjungan,
            'tanggal_kunjungan': kunjungan.tanggal_kunjungan,
            'keluhan': kunjungan.keluhan,
            'diagnosa': kunjungan.diagnosa,
            'biaya': kunjungan.biaya,
            'id_pasien': {
                'id_pasien': pasien.id_pasien,
                'nama_pasien': pasien.nama_pasien
            },
            'id_dokter': {
                'id_dokter': dokter.id_dokter,
                'nama_dokter': dokter.nama_dokter,
                'spesialisasi': dokter.spesialisasi
            }
        }
        
        return Response(response_data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)