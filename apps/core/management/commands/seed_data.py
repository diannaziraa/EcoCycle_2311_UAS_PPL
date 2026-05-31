from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils import timezone

from apps.articles.models import Article
from apps.core.models import Notification
from apps.partners.models import PartnerProfile, PickupSchedule
from apps.waste.models import WasteCategory, WasteTransaction


class Command(BaseCommand):
    help = 'Seed sample data for EcoCycle aplikasi'

    def handle(self, *args, **options):
        User = get_user_model()

        admin_user, _ = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@example.com',
                'role': User.ADMIN,
                'first_name': 'Admin',
                'last_name': 'Sistem',
                'is_staff': True,
                'is_superuser': True,
            },
        )
        admin_user.set_password('admin123')
        admin_user.save()

        customer, _ = User.objects.get_or_create(
            username='customer1',
            defaults={
                'email': 'customer1@example.com',
                'role': User.USER,
                'first_name': 'Nina',
                'last_name': 'Rumah',
                'phone': '081234567890',
                'address': 'Jl. Melati No. 12',
                'city': 'Banda Aceh',
            },
        )
        customer.set_password('password123')
        customer.save()

        partner_user, _ = User.objects.get_or_create(
            username='partner1',
            defaults={
                'email': 'partner1@example.com',
                'role': User.PARTNER,
                'first_name': 'Eko',
                'last_name': 'Daur',
                'phone': '081298765432',
                'address': 'Jl. Hijau No. 8',
                'city': 'Banda Aceh',
            },
        )
        partner_user.set_password('partner123')
        partner_user.save()

        partner_profile, _ = PartnerProfile.objects.get_or_create(
            user=partner_user,
            defaults={
                'company_name': 'Mitra Daur Aceh',
                'description': 'Mitra daur ulang sampah rumah tangga dengan layanan jemput cepat.',
                'phone': partner_user.phone,
                'address': partner_user.address,
                'city': partner_user.city,
                'approved': True,
                'is_active': True,
            },
        )

        categories = [
            {'name': 'Plastik', 'slug': 'plastik', 'description': 'Botol, kantong plastik, dan kemasan', 'is_active': True},
            {'name': 'Kertas', 'slug': 'kertas', 'description': 'Koran, kardus, dan kertas bekas', 'is_active': True},
            {'name': 'Logam', 'slug': 'logam', 'description': 'Kaleng, besi, dan logam lainnya', 'is_active': True},
            {'name': 'Organik', 'slug': 'organik', 'description': 'Sisa sayur, buah, dan limbah organik rumah tangga', 'is_active': True},
        ]

        for category_data in categories:
            WasteCategory.objects.get_or_create(**category_data)

        article_data = [
            {
                'title': 'Cara Mudah Memilah Sampah Rumah Tangga',
                'excerpt': 'Pelajari teknik sederhana memilah sampah plastik, kertas, dan organik di rumah agar lebih ramah lingkungan dan bernilai ekonomi.',
                'content': 'Memilah sampah rumah tangga adalah langkah pertama menuju gaya hidup berkelanjutan. Mulailah dengan menyiapkan tiga tempat terpisah: plastik, kertas, dan organik. Pastikan semua botol plastik dan kemasan dicuci bersih agar tidak menarik serangga dan mudah diproses oleh mitra daur ulang.\n\nUntuk sampah kertas, seperti koran, kardus, dan kotak makanan, pastikan dalam kondisi kering dan tidak tercampur dengan sisa makanan. Kertas yang basah atau berminyak dapat menurunkan kualitas daur ulang. Sedangkan sampah organik seperti sisa sayur dan buah bisa dikomposkan di rumah atau diserahkan ke mitra jika mereka menyediakan layanan komposting.\n\nSetelah sampah dipilah, bungkus setiap jenis sampah secara rapi. Plastik sebaiknya dikumpulkan dalam satu kantong terpisah, sedangkan kertas disusun rata. Dengan pengemasan yang baik, proses penjemputan menjadi lebih cepat dan nilai sampah yang diterima pun lebih optimal.',
                'author': admin_user,
                'is_published': True,
                'published_at': timezone.now(),
            },
            {
                'title': 'Mengapa Sampah Plastik Sangat Berharga',
                'excerpt': 'Temukan alasan mengapa sampah plastik rumah tangga menjadi komoditas daur ulang yang bernilai dan layak dikumpulkan.',
                'content': 'Sampah plastik sering dianggap tidak berguna, namun sebenarnya banyak jenis plastik yang dapat didaur ulang dan diubah menjadi produk baru. Botol minuman, kemasan sabun, dan kantong plastik bisa dikumpulkan secara terpisah agar lebih mudah diproses.\n\nNilai ekonominya datang dari kemampuan plastik untuk didaur ulang berulang kali jika tetap bersih dan tidak tercampur dengan jenis lain. Ketika Anda menyerahkan sampah plastik yang sudah dipilah dan dibersihkan, mitra daur ulang dapat menghitungnya sebagai bahan baku berkualitas.\n\nSelain nilai ekonomi, memilah sampah plastik juga membantu mengurangi pencemaran lingkungan. Plastik yang dibuang sembarangan cenderung mencemari tanah, sungai, dan laut, sedangkan plastik yang disalurkan ke mitra akan mendapat kesempatan kedua untuk menjadi produk baru.',
                'author': admin_user,
                'is_published': True,
                'published_at': timezone.now(),
            },
            {
                'title': 'Tips Pengemasan Sampah untuk Penjemputan Mitra',
                'excerpt': 'Panduan cepat agar sampah rumah tangga Anda siap diambil oleh mitra dengan aman dan rapi.',
                'content': 'Pengemasan yang baik sangat penting ketika Anda menggunakan layanan penjemputan sampah. Berikut beberapa tips yang bisa diikuti: \n\n1. Pisahkan sampah berdasarkan jenis: plastik, kertas, logam, dan organik.\n2. Pastikan sampah plastik dicuci dan dikeringkan sebelum dimasukkan ke dalam kantong.\n3. Satukan kertas dan kardus dalam satu bundel supaya tidak bertebaran.\n4. Tulis label pada setiap kantong jika memungkinkan, misalnya "Plastik" atau "Organik".\n\nDengan melakukan langkah-langkah sederhana tersebut, mitra dapat menjemput barang Anda lebih cepat dan memprosesnya dengan lebih efektif. Ini juga membantu memberikan nilai jual yang lebih baik bagi sampah yang Anda kumpulkan.',
                'author': admin_user,
                'is_published': True,
                'published_at': timezone.now(),
            },
        ]

        for article in article_data:
            Article.objects.update_or_create(title=article['title'], defaults=article)

        category_plastik = WasteCategory.objects.get(slug='plastik')
        transaction, _ = WasteTransaction.objects.get_or_create(
            user=customer,
            title='Penjemputan Sampah Plastik dan Kertas',
            defaults={
                'category': category_plastik,
                'description': 'Sampah plastik botol dan kertas bekas dalam kondisi bersih.',
                'weight_kg': 7.50,
                'status': WasteTransaction.STATUS_PENDING,
                'price_estimate': 25000.00,
                'pickup_address': customer.address,
                'partner': partner_profile,
            },
        )

        PickupSchedule.objects.get_or_create(
            transaction=transaction,
            defaults={
                'partner': partner_profile,
                'scheduled_date': timezone.now() + timezone.timedelta(days=2),
                'pickup_address': transaction.pickup_address,
                'notes': 'Penjemputan diantar oleh mitra terverifikasi.',
                'status': PickupSchedule.STATUS_REQUESTED,
            },
        )

        Notification.objects.get_or_create(
            user=customer,
            title='Selamat datang di EcoCycle',
            defaults={
                'message': 'Akun Anda sudah aktif. Mulai jual sampah dan ajukan penjemputan sekarang.',
                'link': '/',
                'is_read': False,
            },
        )

        self.stdout.write(self.style.SUCCESS('Sample data berhasil dibuat.'))
        self.stdout.write('Admin: admin/admin123')
        self.stdout.write('Customer: customer1/password123')
        self.stdout.write('Partner: partner1/partner123')
