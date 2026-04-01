from django.core.management.base import BaseCommand
from products.models import Category, Product

class Command(BaseCommand):
    help = 'Import products from frontend hardcoded data'

    def handle(self, *args, **options):
        # Clear existing products and categories
        Product.objects.all().delete()
        Category.objects.all().delete()
        self.stdout.write(self.style.SUCCESS('✓ Cleared existing data'))

        # Categories
        categories_data = ["Audio", "Laptops", "Wearables", "Accessories", "Cameras", "Displays"]
        
        for cat_name in categories_data:
            Category.objects.create(name=cat_name)
            self.stdout.write(self.style.SUCCESS(f'✓ Category: {cat_name}'))

        # Products (28 total from frontend)
        products_data = [
            {"id": 1, "name": "AirPods Pro Max", "cat": "Audio", "price": 24999, "old_price": 32000, "badge": "HOT", "emoji": "🎧", "image": "https://images.unsplash.com/photo-1613040809024-b4ef7ba99bc3?w=500&h=500&fit=crop", "rating": 4.9, "reviews": 2841},
            {"id": 2, "name": "Ultrabook X1", "cat": "Laptops", "price": 89999, "old_price": 109999, "badge": "NEW", "emoji": "💻", "image": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=500&h=500&fit=crop", "rating": 4.7, "reviews": 1203},
            {"id": 3, "name": "SmartWatch Pro", "cat": "Wearables", "price": 14999, "old_price": 19999, "badge": "DEAL", "emoji": "⌚", "image": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500&h=500&fit=crop", "rating": 4.8, "reviews": 3402},
            {"id": 4, "name": "MechKeyboard RGB", "cat": "Accessories", "price": 7499, "old_price": 9999, "badge": "", "emoji": "⌨️", "image": "https://images.unsplash.com/photo-1595225476474-87563907a212?w=500&h=500&fit=crop", "rating": 4.6, "reviews": 892},
            {"id": 5, "name": "4K Webcam Ultra", "cat": "Cameras", "price": 11999, "old_price": 15999, "badge": "HOT", "emoji": "📷", "image": "https://images.unsplash.com/photo-1587825137904-6e0881d9b5f0?w=500&h=500&fit=crop", "rating": 4.5, "reviews": 567},
            {"id": 6, "name": "Gaming Mouse X", "cat": "Accessories", "price": 4999, "old_price": 6999, "badge": "", "emoji": "🖱️", "image": "https://images.unsplash.com/photo-1527814050087-3793815479db?w=500&h=500&fit=crop", "rating": 4.7, "reviews": 2103},
            {"id": 7, "name": "Curved Monitor 32\"", "cat": "Displays", "price": 34999, "old_price": 42999, "badge": "DEAL", "emoji": "🖥️", "image": "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=500&h=500&fit=crop", "rating": 4.9, "reviews": 741},
            {"id": 8, "name": "NoiseBuds X3", "cat": "Audio", "price": 3999, "old_price": 5999, "badge": "NEW", "emoji": "🎵", "image": "https://images.unsplash.com/photo-1590658268037-6bf12165a8df?w=500&h=500&fit=crop", "rating": 4.4, "reviews": 1890},
            {"id": 9, "name": "MacBook Pro 16\"", "cat": "Laptops", "price": 249999, "old_price": 279999, "badge": "HOT", "emoji": "💻", "image": "https://images.unsplash.com/photo-1517336714731-489689fd1ca4?w=500&h=500&fit=crop", "rating": 4.9, "reviews": 4521},
            {"id": 10, "name": "Sony WH-1000XM5", "cat": "Audio", "price": 29999, "old_price": 34999, "badge": "DEAL", "emoji": "🎧", "image": "https://images.unsplash.com/photo-1618366712010-f4ae9c647dcb?w=500&h=500&fit=crop", "rating": 4.8, "reviews": 3892},
            {"id": 11, "name": "Dell XPS 15", "cat": "Laptops", "price": 129999, "old_price": 159999, "badge": "", "emoji": "💻", "image": "https://images.unsplash.com/photo-1593642632823-8f78536788c6?w=500&h=500&fit=crop", "rating": 4.6, "reviews": 987},
            {"id": 12, "name": "Fitbit Charge 6", "cat": "Wearables", "price": 12999, "old_price": 16999, "badge": "NEW", "emoji": "⌚", "image": "https://images.unsplash.com/photo-1576243345690-4e4b79b63288?w=500&h=500&fit=crop", "rating": 4.5, "reviews": 2341},
            {"id": 13, "name": "USB-C Hub Pro", "cat": "Accessories", "price": 3499, "old_price": 4999, "badge": "", "emoji": "🔌", "image": "https://images.unsplash.com/photo-1625842268584-8f3296236761?w=500&h=500&fit=crop", "rating": 4.3, "reviews": 1567},
            {"id": 14, "name": "Canon EOS R6", "cat": "Cameras", "price": 189999, "old_price": 219999, "badge": "HOT", "emoji": "📷", "image": "https://images.unsplash.com/photo-1516035069371-29a1b244cc32?w=500&h=500&fit=crop", "rating": 4.9, "reviews": 892},
            {"id": 15, "name": "LG OLED 55\"", "cat": "Displays", "price": 149999, "old_price": 179999, "badge": "DEAL", "emoji": "🖥️", "image": "https://images.unsplash.com/photo-1593784697956-ec9c9bbd8dc9?w=500&h=500&fit=crop", "rating": 4.8, "reviews": 1234},
            {"id": 16, "name": "JBL Flip 6", "cat": "Audio", "price": 8999, "old_price": 11999, "badge": "", "emoji": "🔊", "image": "https://images.unsplash.com/photo-1543515816-18c6837265ea?w=500&h=500&fit=crop", "rating": 4.6, "reviews": 2678},
            {"id": 17, "name": "HP Spectre x360", "cat": "Laptops", "price": 149999, "old_price": 179999, "badge": "NEW", "emoji": "💻", "image": "https://images.unsplash.com/photo-1544731612-de7f96afe55f?w=500&h=500&fit=crop", "rating": 4.7, "reviews": 756},
            {"id": 18, "name": "Garmin Fenix 7", "cat": "Wearables", "price": 64999, "old_price": 74999, "badge": "HOT", "emoji": "⌚", "image": "https://images.unsplash.com/photo-1508685096489-7aacd43bd3b1?w=500&h=500&fit=crop", "rating": 4.9, "reviews": 1892},
            {"id": 19, "name": "Wireless Charger Pad", "cat": "Accessories", "price": 1999, "old_price": 2999, "badge": "", "emoji": "🔋", "image": "https://images.unsplash.com/photo-1616169997363-2e3c3c0e0a7e?w=500&h=500&fit=crop", "rating": 4.2, "reviews": 3421},
            {"id": 20, "name": "GoPro Hero 12", "cat": "Cameras", "price": 39999, "old_price": 49999, "badge": "DEAL", "emoji": "📷", "image": "https://images.unsplash.com/photo-1565849904461-04a58ad377e0?w=500&h=500&fit=crop", "rating": 4.7, "reviews": 2134},
            {"id": 21, "name": "Samsung Odyssey G9", "cat": "Displays", "price": 99999, "old_price": 129999, "badge": "HOT", "emoji": "🖥️", "image": "https://images.unsplash.com/photo-1547082299-de196ea47f56?w=500&h=500&fit=crop", "rating": 4.8, "reviews": 567},
            {"id": 22, "name": "Sennheiser Momentum", "cat": "Audio", "price": 24999, "old_price": 29999, "badge": "", "emoji": "🎧", "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500&h=500&fit=crop", "rating": 4.7, "reviews": 1456},
            {"id": 23, "name": "Lenovo ThinkPad X1", "cat": "Laptops", "price": 169999, "old_price": 199999, "badge": "NEW", "emoji": "💻", "image": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=500&h=500&fit=crop", "rating": 4.8, "reviews": 892},
            {"id": 24, "name": "Apple Watch Ultra 2", "cat": "Wearables", "price": 79999, "old_price": 89999, "badge": "HOT", "emoji": "⌚", "image": "https://images.unsplash.com/photo-1508685096489-7aacd43bd3b1?w=500&h=500&fit=crop", "rating": 4.9, "reviews": 5678},
            {"id": 25, "name": "Razer Blade Stealth", "cat": "Accessories", "price": 12999, "old_price": 15999, "badge": "DEAL", "emoji": "🎮", "image": "https://images.unsplash.com/photo-1593305841991-05c29736760b?w=500&h=500&fit=crop", "rating": 4.5, "reviews": 1234},
            {"id": 26, "name": "Nikon Z8", "cat": "Cameras", "price": 279999, "old_price": 319999, "badge": "NEW", "emoji": "📷", "image": "https://images.unsplash.com/photo-1516035069371-29a1b244cc32?w=500&h=500&fit=crop", "rating": 4.9, "reviews": 456},
            {"id": 27, "name": "ASUS ROG Swift", "cat": "Displays", "price": 79999, "old_price": 99999, "badge": "", "emoji": "🖥️", "image": "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=500&h=500&fit=crop", "rating": 4.7, "reviews": 789},
            {"id": 28, "name": "Bose QuietComfort", "cat": "Audio", "price": 22999, "old_price": 27999, "badge": "DEAL", "emoji": "🎧", "image": "https://images.unsplash.com/photo-1524678606372-987d7e66c99f?w=500&h=500&fit=crop", "rating": 4.6, "reviews": 2345},
        ]

        for i, prod in enumerate(products_data):
            category = Category.objects.get(name=prod["cat"])
            Product.objects.create(
                name=prod["name"],
                slug=f'{prod["name"].lower().replace(" ", "-")}-{i+1}',
                category=category,
                price=prod["price"],
                stock=50,  # Default stock
                description=f"{prod['name']} - Premium {prod['cat']} product",
                image=prod["image"],
            )
            self.stdout.write(f'✓ Product: {prod["name"]}')

        self.stdout.write(self.style.SUCCESS('\n✅ All products imported successfully!'))
