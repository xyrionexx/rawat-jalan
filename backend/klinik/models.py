from django.db import models

class Pasien(models.Model):
    JENIS_KELAMIN_CHOICES = [
        ('Laki-laki', 'Laki-laki'),
        ('Perempuan', 'Perempuan'),
    ]
    
    id_pasien = models.AutoField(primary_key=True)
    nama_pasien = models.CharField(max_length=100, verbose_name="Nama Lengkap Pasien")
    no_ktp = models.CharField(max_length=20, unique=True, verbose_name="Nomor KTP Pasien")
    alamat = models.CharField(max_length=150, verbose_name="Alamat Pasien")
    no_telp = models.CharField(max_length=15, verbose_name="Nomor Telepon Pasien")
    tanggal_lahir = models.DateField(verbose_name="Tanggal Lahir Pasien")
    jenis_kelamin = models.CharField(
        max_length=10, 
        choices=JENIS_KELAMIN_CHOICES,
        verbose_name="Jenis Kelamin Pasien"
    )
    
    class Meta:
        db_table = 'pasien'
        verbose_name = 'Pasien'
        verbose_name_plural = 'Pasien'
    
    def __str__(self):
        return f"{self.nama_pasien} - {self.no_ktp}"


class Dokter(models.Model):
    JENIS_KELAMIN_CHOICES = [
        ('Laki-laki', 'Laki-laki'),
        ('Perempuan', 'Perempuan'),
    ]
    
    id_dokter = models.AutoField(primary_key=True)
    nama_dokter = models.CharField(max_length=100, verbose_name="Nama Lengkap Dokter")
    spesialisasi = models.CharField(
        max_length=100, 
        verbose_name="Bidang Spesialisasi Dokter",
        help_text="Contoh: Umum, Anak, Gigi, dll"
    )
    no_str = models.CharField(
        max_length=30, 
        unique=True,
        verbose_name="Nomor Surat Tanda Registrasi (STR) Dokter"
    )
    alamat = models.CharField(max_length=150, verbose_name="Alamat Tempat Tinggal Dokter")
    no_telp = models.CharField(max_length=15, verbose_name="Nomor Telepon Dokter")
    jenis_kelamin = models.CharField(
        max_length=10, 
        choices=JENIS_KELAMIN_CHOICES,
        verbose_name="Jenis Kelamin Dokter"
    )
    jadwal_praktek = models.CharField(
        max_length=100,
        verbose_name="Jadwal Praktek Dokter",
        help_text="Contoh: Senin-Jumat 08.00-15.00"
    )
    
    class Meta:
        db_table = 'dokter'
        verbose_name = 'Dokter'
        verbose_name_plural = 'Dokter'
    
    def __str__(self):
        return f"Dr. {self.nama_dokter} - {self.spesialisasi}"


class Kunjungan(models.Model):
    id_kunjungan = models.AutoField(primary_key=True)
    id_pasien = models.ForeignKey(
        Pasien, 
        on_delete=models.CASCADE,
        db_column='id_pasien',
        related_name='kunjungan',
        verbose_name="Pasien yang Berkunjung"
    )
    id_dokter = models.ForeignKey(
        Dokter, 
        on_delete=models.CASCADE,
        db_column='id_dokter',
        related_name='kunjungan',
        verbose_name="Dokter yang Menangani"
    )
    tanggal_kunjungan = models.DateField(verbose_name="Tanggal Pasien Berkunjung")
    keluhan = models.TextField(verbose_name="Keluhan Pasien")
    diagnosa = models.TextField(verbose_name="Hasil Diagnosa Dokter")
    biaya = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        verbose_name="Biaya Pemeriksaan"
    )
    
    class Meta:
        db_table = 'kunjungan'
        verbose_name = 'Kunjungan'
        verbose_name_plural = 'Kunjungan'
        ordering = ['-tanggal_kunjungan']
    
    def __str__(self):
        return f"Kunjungan {self.id_kunjungan} - {self.id_pasien.nama_pasien} ({self.tanggal_kunjungan})"