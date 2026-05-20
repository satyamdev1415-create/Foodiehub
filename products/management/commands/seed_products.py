from django.core.management.base import BaseCommand
from products.models import Category, Product, ProductMetaInformation
from django.utils.text import slugify


class Command(BaseCommand):
    help = 'Seed database with 10 sample products'

    def handle(self, *args, **options):
        sample_products = [
            {'name': 'Curd', 'price': 50, 'description': 'Fresh dairy curd', 'quantity': '1', 'measure': 'KG'},
            {'name': 'Onion', 'price': 40, 'description': 'Fresh red onion', 'quantity': '1', 'measure': 'KG'},
            {'name': 'Cooking Oil', 'price': 180, 'description': 'Mustard oil', 'quantity': '1', 'measure': 'L'},
            {'name': 'Potato', 'price': 25, 'description': 'Fresh potato', 'quantity': '1', 'measure': 'KG'},
            {'name': 'Turmeric Powder', 'price': 120, 'description': 'High-quality turmeric', 'quantity': '250', 'measure': 'ML'},
            {'name': 'Water Bottle', 'price': 20, 'description': '1 liter mineral water', 'quantity': '1', 'measure': 'L'},
            {'name': 'Cold Drink', 'price': 80, 'description': '500ml cola soda', 'quantity': '500', 'measure': 'ML'},
            {'name': 'LPG Gas Cylinder', 'price': 900, 'description': '14.2 kg cooking gas cylinder', 'quantity': '14.2', 'measure': 'KG'},
            {'name': 'Mobile Phone', 'price': 12000, 'description': 'Latest smartphone', 'quantity': '1', 'measure': None},
            {'name': 'Book', 'price': 250, 'description': 'Popular paperback book', 'quantity': '1', 'measure': None},
        ]

        category, _ = Category.objects.get_or_create(category_name='General Grocery', slug='general-grocery')

        created = 0
        for p in sample_products:
            slug = slugify(p['name'])
            product, created_flag = Product.objects.get_or_create(
                product_slug=slug,
                defaults={
                    'product_name': p['name'],
                    'product_description': p['description'],
                    'product_price': p['price'],
                    'product_demo_price': p['price'],
                    'quantity': f"{p['quantity']} {p['measure']}",
                    'category': category,
                }
            )
            if created_flag:
                ProductMetaInformation.objects.update_or_create(
                    product=product,
                    defaults={
                        'product_measuring': p['measure'] if p['measure'] in ['KG', 'L', 'ML'] else None,
                        'product_quantity': p['quantity'],
                    }
                )
                created += 1

        self.stdout.write(self.style.SUCCESS(f"Seed complete: {created} new products added."))
