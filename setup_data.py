import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from django.db import connection

# Ensure missing columns exist in PostgreSQL before ANY ORM query executes
with connection.cursor() as cursor:
    cursor.execute("""
        DO $$
        BEGIN
            IF EXISTS (SELECT 1 FROM information_schema.tables WHERE table_name='products_category') THEN
                IF NOT EXISTS (
                    SELECT 1 FROM information_schema.columns 
                    WHERE table_name='products_category' AND column_name='slug'
                ) THEN
                    ALTER TABLE products_category ADD COLUMN slug VARCHAR(200) DEFAULT '';
                END IF;
            END IF;

            IF EXISTS (SELECT 1 FROM information_schema.tables WHERE table_name='products_product') THEN
                IF NOT EXISTS (
                    SELECT 1 FROM information_schema.columns 
                    WHERE table_name='products_product' AND column_name='slug'
                ) THEN
                    ALTER TABLE products_product ADD COLUMN slug VARCHAR(200) DEFAULT '';
                END IF;

                IF NOT EXISTS (
                    SELECT 1 FROM information_schema.columns 
                    WHERE table_name='products_product' AND column_name='image_url'
                ) THEN
                    ALTER TABLE products_product ADD COLUMN image_url VARCHAR(1000) DEFAULT '';
                END IF;
            END IF;
        END $$;
    """)

from django.utils.text import slugify
from django.contrib.auth import get_user_model
from products.models import Product, Category

# 1. Superuser
User = get_user_model()
username = 'admin'
email = 'admin@example.com'
password = 'AdminPassword123!'

if not User.objects.filter(username=username).exists():
    User.objects.create_superuser(username=username, email=email, password=password)
    print("Superuser created successfully: admin / AdminPassword123!")

# 2. Seed Initial Products with reliable HTTPS Unsplash image URLs
sample_products = [
    {
        "name": "Wireless Noise-Canceling Headphones",
        "description": "High-fidelity audio with active noise cancellation and 30-hour battery life.",
        "price": 199.99,
        "stock": 25,
        "category_name": "Audio & Studio",
        "image_url": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600&auto=format&fit=crop&q=80"
    },
    {
        "name": "StudioGlide Desktop Condenser Mic",
        "description": "Studio-grade USB condenser microphone with desktop shock mount and cardioid pattern.",
        "price": 129.99,
        "stock": 28,
        "category_name": "Audio & Studio",
        "image_url": "https://images.unsplash.com/photo-1590658268037-6bf12165a8df?w=600&auto=format&fit=crop&q=80"
    },
    {
        "name": "VibeBeam Portable Bluetooth Speaker",
        "description": "Rugged outdoor stereo speaker with dual passive bass radiators and utility strap.",
        "price": 149.00,
        "stock": 30,
        "category_name": "Audio & Studio",
        "image_url": "https://images.unsplash.com/photo-1545454675-3531b543be5d?w=600&auto=format&fit=crop&q=80"
    },
    {
        "name": "Mechanical Gaming Keyboard",
        "description": "RGB backlit mechanical keyboard with hot-swappable tactile switches.",
        "price": 89.99,
        "stock": 40,
        "category_name": "Computer Peripherals",
        "image_url": "https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=600&auto=format&fit=crop&q=80"
    },
    {
        "name": "Ergonomic Office Chair",
        "description": "Adjustable lumbar support and breathable mesh for all-day comfort.",
        "price": 249.50,
        "stock": 15,
        "category_name": "Furniture",
        "image_url": "https://images.unsplash.com/photo-1776548759455-310ef8cd49ec?w=400&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D"
    },
    {
        "name": "Stainless Steel Water Bottle",
        "description": "Vacuum insulated 1-liter water bottle keeps drinks cold for 24 hours.",
        "price": 24.99,
        "stock": 60,
        "category_name": "Fitness",
        "image_url": "https://images.unsplash.com/photo-1602143407151-7111542de6e8?w=600&auto=format&fit=crop&q=80"
    },
    {
        "name": "Wireless Ergonomic Mouse",
        "description": "Contour-shaped wireless mouse with adjustable DPI, silent clicks, and USB-C charging.",
        "price": 49.99,
        "stock": 35,
        "category_name": "Computer Peripherals",
        "image_url": "https://images.unsplash.com/photo-1722437697582-18710e8ebda9?w=600&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D"
    },
    {
        "name": "USB-C Multiport Hub",
        "description": "Compact aluminum hub featuring 4K HDMI output, 100W power delivery, and USB 3.2 ports.",
        "price": 59.99,
        "stock": 22,
        "category_name": "Computer Peripherals",
        "image_url": "https://images.unsplash.com/photo-1760376789487-994070337c76?w=600&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D"
    },
    {
        "name": "Minimalist Desk Lamp",
        "description": "LED task lamp with touch dimming, three color temperatures, and a weighted metal base.",
        "price": 39.50,
        "stock": 20,
        "category_name": "Furniture",
        "image_url": "https://images.unsplash.com/photo-1621447980929-6638614633c8?w=600&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D"
    },
    {
        "name": "Non-Slip Yoga Mat",
        "description": "High-density 6mm cushioned exercise mat with textured grip for workouts and stretching.",
        "price": 34.99,
        "stock": 45,
        "category_name": "Fitness",
        "image_url": "https://images.unsplash.com/photo-1763004871583-4183d64096b1?w=600&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D"
    },
    {
        "name": "Everyday Commuter Backpack",
        "description": "Water-resistant 20L laptop backpack with padded 16-inch sleeve and hidden pocket.",
        "price": 79.00,
        "stock": 18,
        "category_name": "Accessories",
        "image_url": "https://images.unsplash.com/photo-1585501954260-372cec60d355?w=700&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D"
    },
    {
        "name": "Adjustable Dumbbell Set",
        "description": "Space-saving dial-adjustable dumbbell pair ranging from 5 to 50 lbs with non-slip grip.",
        "price": 179.99,
        "stock": 16,
        "category_name": "Fitness",
        "image_url": "https://images.unsplash.com/photo-1703668984128-b506579acdd2?w=400&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D"
    },
    {
        "name": "Compact Standing Desk",
        "description": "Height-adjustable sit-stand desk with smooth motorized lift and cable management tray.",
        "price": 299.00,
        "stock": 12,
        "category_name": "Furniture",
        "image_url": "https://images.unsplash.com/photo-1678799192752-5653daac08d0?w=400&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D"
    },
    {
        "name": "Minimalist Leather Wallet",
        "description": "Slim bifold wallet crafted from full-grain leather with quick-access card slots.",
        "price": 44.99,
        "stock": 35,
        "category_name": "Accessories",
        "image_url": "https://images.unsplash.com/photo-1612023395494-1c4050b68647?w=400&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D"
    },
    {
        "name": "Classic Polarized Sunglasses",
        "description": "Lightweight everyday frames with UV400 polarized lenses and anti-glare coating.",
        "price": 64.99,
        "stock": 28,
        "category_name": "Accessories",
        "image_url": "https://images.unsplash.com/photo-1531380096452-2c5fa9bb9589?w=400&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D"
    },
    # Home & Kitchen (3 items)
    {
        "name": "Electric Gooseneck Kettle",
        "description": "Fast-boiling stainless steel kettle with precision spout for pour-over coffee and tea.",
        "price": 54.99,
        "stock": 25,
        "category_name": "Home & Kitchen",
        "image_url": "https://images.unsplash.com/photo-1795204788957-f0181f0c0ba1?w=400&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D"
    },
    {
        "name": "Ceramic Coffee Mug Set",
        "description": "Set of four stoneware mugs with comfortable handles, microwave and dishwasher safe.",
        "price": 29.99,
        "stock": 40,
        "category_name": "Home & Kitchen",
        "image_url": "https://images.unsplash.com/photo-1687158179173-b9f3eac1fde9?w=400&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D"
    },
    {
        "name": "Airtight Glass Food Containers",
        "description": "Set of five borosilicate glass meal-prep containers with snap-lock leakproof lids.",
        "price": 38.50,
        "stock": 30,
        "category_name": "Home & Kitchen",
        "image_url": "https://images.unsplash.com/photo-1586585571612-bbc4176c9bf2?w=400&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D"
    },

    # Electronics (3 items)
    {
        "name": "20000mAh Fast Charging Power Bank",
        "description": "High-capacity portable battery pack with USB-C PD fast charging and LED level indicator.",
        "price": 45.00,
        "stock": 35,
        "category_name": "Electronics",
        "image_url": "https://media.istockphoto.com/id/2222431597/photo/portable-power-bank-white-color-mockup-multi-angle-views-3d-rendering.webp?a=1&b=1&s=612x612&w=0&k=20&c=ss2P7JK8VxFAC9Bj5OkI1M2EabOw_LGlXlp62mQQIBo="
    },
    {
        "name": "Smart Digital Alarm Clock",
        "description": "Bedside digital clock with dimmable LED display, indoor temperature readout, and dual alarms.",
        "price": 27.99,
        "stock": 28,
        "category_name": "Electronics",
        "image_url": "https://images.unsplash.com/photo-1754487436530-11d3140ec634?w=400&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D"
    },
    {
        "name": "Universal Travel Adapter",
        "description": "Compact all-in-one wall charger with international plug pins and dual USB ports.",
        "price": 22.99,
        "stock": 50,
        "category_name": "Electronics",
        "image_url": "https://images.unsplash.com/photo-1763161786687-43d0c9babdf0?w=400&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D"
    },
    # Books & Stationery (3 items)
    {
        "name": "Hardcover Dotted Bullet Journal",
        "description": "A5 lay-flat notebook with 160gsm bleed-proof pages, elastic band, and ribbon bookmark.",
        "price": 18.99,
        "stock": 50,
        "category_name": "Books & Stationery",
        "image_url": "https://plus.unsplash.com/premium_photo-1685287729807-51daa164f458?w=400&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D"
    },
    {
        "name": "Fine-Tip Gel Pen Set",
        "description": "Pack of 12 quick-drying 0.5mm black gel ink pens with ergonomic matte grip.",
        "price": 14.50,
        "stock": 65,
        "category_name": "Books & Stationery",
        "image_url": "https://images.unsplash.com/photo-1782829581553-3dc3bfd1569b?w=800&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D"
    },
    {
        "name": "Bamboo Desk Organizer Tray",
        "description": "Multi-compartment desktop caddy for pens, sticky notes, notebooks, and small supplies.",
        "price": 26.00,
        "stock": 30,
        "category_name": "Books & Stationery",
        "image_url": "https://images.unsplash.com/photo-1644463589256-02679b9c0767?w=400&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D"
    },

    # Personal Care (3 items)
    {
        "name": "Sonic Electric Toothbrush",
        "description": "Rechargeable toothbrush with 3 brushing modes, 2-minute smart timer, and travel case.",
        "price": 49.00,
        "stock": 32,
        "category_name": "Personal Care",
        "image_url": "https://media.istockphoto.com/id/2264618607/photo/modern-sonic-electric-toothbrush-with-replacement-head-and-protective-cover.webp?a=1&b=1&s=612x612&w=0&k=20&c=DJwOhll_eeSWMpALGgH_berrS2SgkQPS7d-jSd6umnM="
    },
    {
        "name": "Cordless Beard & Hair Trimmer",
        "description": "Precision stainless steel blades with adjustable length guards and 90-minute runtime.",
        "price": 42.99,
        "stock": 24,
        "category_name": "Personal Care",
        "image_url": "https://plus.unsplash.com/premium_photo-1679448062600-fa19409db20e?w=400&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D"
    },
    {
        "name": "Hydrating Daily Face Moisturizer",
        "description": "Lightweight, fragrance-free daily moisturizer with hyaluronic acid for all skin types.",
        "price": 21.50,
        "stock": 45,
        "category_name": "Personal Care",
        "image_url": "https://images.unsplash.com/photo-1763503839418-2b45c3d7a3c3?w=400&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D"
    },

    # Apparel (3 items)
    {
        "name": "Heavyweight Cotton Pullover Hoodie",
        "description": "Soft brushed fleece pullover hoodie in heathered charcoal with ribbed cuffs and hem.",
        "price": 54.00,
        "stock": 28,
        "category_name": "Apparel",
        "image_url": "https://images.unsplash.com/photo-1738486260590-23c954cf29b8?w=400&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D"
    },
    {
        "name": "Classic Crewneck Cotton T-Shirt",
        "description": "Breathable 100% combed organic cotton everyday tee with a tailored regular fit.",
        "price": 22.00,
        "stock": 60,
        "category_name": "Apparel",
        "image_url": "https://images.unsplash.com/photo-1581655353564-df123a1eb820?w=400&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D"
    },
    {
        "name": "Canvas Everyday Low-Top Sneakers",
        "description": "Minimalist monochrome canvas sneakers with cushioned insole and vulcanized rubber sole.",
        "price": 58.00,
        "stock": 22,
        "category_name": "Apparel",
        "image_url": "https://images.unsplash.com/photo-1627361673902-c80df14aecdd?w=400&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D"
    }
]

for p in sample_products:
    cat_slug = slugify(p["category_name"])
    category_obj, _ = Category.objects.get_or_create(
        name=p["category_name"],
        defaults={"slug": cat_slug}
    )

    prod_slug = slugify(p["name"])
    obj, created = Product.objects.get_or_create(
        name=p["name"],
        defaults={
            "description": p["description"],
            "price": p["price"],
            "stock": p["stock"],
            "category": category_obj,
            "slug": prod_slug,
            "image_url": p["image_url"]
        }
    )
    # Always update existing products to apply the working image URL
    obj.category = category_obj
    obj.description = p["description"]
    obj.price = p["price"]
    obj.stock = p["stock"]
    obj.slug = prod_slug
    obj.image_url = p["image_url"]
    obj.save()

print("Initial catalog sync with HTTPS image URLs completed successfully.")