from django.urls import path
from klinik import views as v 

urlpatterns=[
    path('pasien/', v.pasien_list, name='pasien-list'),
    path('dokter/', v.dokter_list, name='dokter-list'),
    path('kunjungan/', v.kunjungan_list, name='kunjungan-list'),
    path('dokter/create/', v.dokter_create, name='dokter-create'),
    path('pasien/create/', v.pasien_create, name='pasien-create'),
    path('kunjungan/create/', v.kunjungan_create, name='kunjungan-create'),
]