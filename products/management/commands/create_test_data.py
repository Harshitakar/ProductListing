from django.core.management.base import BaseCommand
from accounts.models import User
from products.models import Product
from decimal import Decimal


class Command(BaseCommand):
    help = 'Creates test data for users and products'
    
    def handle(self, *args, **kwargs):
        self.stdout.write('Creating test data...')
        
        if User.objects.filter(username='admin').exists():
            admin_user = User.objects.get(username='admin')
            self.stdout.write('Admin user already exists')
        else:
            admin_user = User.objects.create_user(
                username='admin',
                email='admin@example.com',
                password='admin123',
                role='admin',
                first_name='Admin',
                last_name='User'
            )
            self.stdout.write(self.style.SUCCESS('Created admin user: admin/admin123'))
        
        if User.objects.filter(username='testuser').exists():
            regular_user = User.objects.get(username='testuser')
            self.stdout.write('Regular user already exists')
        else:
            regular_user = User.objects.create_user(
                username='testuser',
                email='user@example.com',
                password='user123',
                role='user',
                first_name='Test',
                last_name='User'
            )
            self.stdout.write(self.style.SUCCESS('Created regular user: testuser/user123'))
        
        products_data = [
            {
                'title': 'Laptop Pro 15',
                'description': 'High-performance laptop with 16GB RAM and 512GB SSD',
                'price': Decimal('1299.99'),
                'discount': Decimal('10.00'),
                'ssn': 'PROD-001'
            },
            {
                'title': 'Wireless Mouse',
                'description': 'Ergonomic wireless mouse with 2.4GHz connectivity',
                'price': Decimal('29.99'),
                'discount': Decimal('5.00'),
                'ssn': 'PROD-002'
            },
            {
                'title': 'Mechanical Keyboard',
                'description': 'RGB mechanical keyboard with blue switches',
                'price': Decimal('89.99'),
                'discount': Decimal('15.00'),
                'ssn': 'PROD-003'
            },
            {
                'title': 'USB-C Hub',
                'description': '7-in-1 USB-C hub with HDMI, USB 3.0, and SD card reader',
                'price': Decimal('45.99'),
                'discount': Decimal('0.00'),
                'ssn': 'PROD-004'
            },
            {
                'title': 'Noise Cancelling Headphones',
                'description': 'Premium over-ear headphones with active noise cancellation',
                'price': Decimal('249.99'),
                'discount': Decimal('20.00'),
                'ssn': 'PROD-005'
            },
            {
                'title': 'Portable SSD 1TB',
                'description': 'Fast portable SSD with USB 3.2 Gen 2 support',
                'price': Decimal('129.99'),
                'discount': Decimal('12.00'),
                'ssn': 'PROD-006'
            },
            {
                'title': 'Webcam HD 1080p',
                'description': 'Full HD webcam with built-in microphone',
                'price': Decimal('69.99'),
                'discount': Decimal('8.00'),
                'ssn': 'PROD-007'
            },
            {
                'title': 'Monitor 27-inch 4K',
                'description': 'Ultra HD 4K monitor with IPS panel',
                'price': Decimal('399.99'),
                'discount': Decimal('25.00'),
                'ssn': 'PROD-008'
            },
            {
                'title': 'Desk Lamp LED',
                'description': 'Adjustable LED desk lamp with touch controls',
                'price': Decimal('34.99'),
                'discount': Decimal('0.00'),
                'ssn': 'PROD-009'
            },
            {
                'title': 'Phone Stand',
                'description': 'Adjustable aluminum phone stand for desk',
                'price': Decimal('19.99'),
                'discount': Decimal('5.00'),
                'ssn': 'PROD-010'
            },
        ]
        
        created_count = 0
        for product_data in products_data:
            if not Product.objects.filter(ssn=product_data['ssn']).exists():
                Product.objects.create(**product_data)
                created_count += 1
        
        self.stdout.write(self.style.SUCCESS(f'Created {created_count} products'))
        self.stdout.write(self.style.SUCCESS('Test data creation completed!'))
