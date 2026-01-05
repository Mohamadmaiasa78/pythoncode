from models import Product, ProductSpec

PRODUCTS = [
    Product(
        id=1, 
        name='Obsidian Beard Oil', 
        category='Beard', 
        price=42.00, 
        image='https://images.unsplash.com/photo-1594125350485-3bb334c4426b?auto=format&fit=crop&q=80&w=1200', 
        description='Deeply nourishing elixir from volcanic minerals.', 
        specs=[ProductSpec(label='Weight', value='30ml')], 
        notes=['Black Pepper', 'Vetiver']
    ),
    Product(
        id=2, 
        name='Volcanic Clay Pomade', 
        category='Hair', 
        price=38.00, 
        image='https://images.unsplash.com/photo-1626285861696-9f0bf5a49c6d?auto=format&fit=crop&q=80&w=1200', 
        description='High-hold styling clay with Etna ash.', 
        specs=[ProductSpec(label='Hold', value='Max')], 
        notes=['Sage', 'Eucalyptus']
    ),
    Product(
        id=3, 
        name='Midnight Face Scrub', 
        category='Face', 
        price=45.00, 
        image='https://images.unsplash.com/photo-1556228515-919086f74644?auto=format&fit=crop&q=80&w=1200', 
        description='Obsidian micro-granules for skin resurfacing.', 
        specs=[ProductSpec(label='Frequency', value='2x Weekly')], 
        notes=['Bergamot', 'Charcoal']
    ),
    Product(
        id=4, 
        name='Slate Body Wash', 
        category='Body', 
        price=34.00, 
        image='https://images.unsplash.com/photo-1631730359585-38a4935ccbb2?auto=format&fit=crop&q=80&w=1200', 
        description='Mineral-rich cleanser for the modern man.', 
        specs=[ProductSpec(label='PH', value='5.5')], 
        notes=['Sea Salt', 'Driftwood']
    ),
    Product(
        id=5, 
        name='Obsidian Essence', 
        category='Fragrance', 
        price=125.00, 
        image='https://images.unsplash.com/photo-1592945403244-b3fbafd7f539?auto=format&fit=crop&q=80&w=1200', 
        description='Definitive scent of CIVARO.', 
        specs=[ProductSpec(label='Conc', value='Extrait')], 
        notes=['Oud', 'Saffron']
    ),
    Product(
        id=6, 
        name='Basalt Shave Cream', 
        category='Shave', 
        price=36.00, 
        image='https://images.unsplash.com/photo-1619451427882-6aaacf0cc63e?auto=format&fit=crop&q=80&w=1200', 
        description='Non-foaming cushion for precision.', 
        specs=[ProductSpec(label='Type', value='Low Lather')], 
        notes=['Peppermint', 'Iron']
    ),
    Product(
        id=7, 
        name='Ember Home Scent', 
        category='Home', 
        price=55.00, 
        image='https://images.unsplash.com/photo-1603006905003-be475563bc59?auto=format&fit=crop&q=80&w=1200', 
        description='Atmospheric library and smoke aroma.', 
        specs=[ProductSpec(label='Longevity', value='3 Months')], 
        notes=['Leather', 'Smoke']
    ),
    Product(
        id=8, 
        name='Tungsten Shave Tool', 
        category='Lifestyle', 
        price=185.00, 
        image='https://images.unsplash.com/photo-1503706652255-ff3a58d63748?auto=format&fit=crop&q=80&w=1200', 
        description='High-density tungsten shave instrument.', 
        specs=[ProductSpec(label='Weight', value='240g')], 
        notes=['Brushed Metal']
    ),
    Product(
        id=9, 
        name='Carbon Cleansing Gel', 
        category='Face', 
        price=32.00, 
        image='https://images.unsplash.com/photo-1556228720-195a672e8a03?auto=format&fit=crop&q=80&w=1200', 
        description='Daily face cleansing with activated carbon.', 
        specs=[ProductSpec(label='Use', value='Daily')], 
        notes=['Citrus', 'Ash']
    ),
    Product(
        id=10, 
        name='Mica Eye Serum', 
        category='Face', 
        price=58.00, 
        image='https://images.unsplash.com/photo-1570191065620-d296b97a012e?auto=format&fit=crop&q=80&w=1200', 
        description='Brightening eye care for the sleepless.', 
        specs=[ProductSpec(label='Cooling', value='Roller')], 
        notes=['Tea', 'Zinc']
    ),
    Product(
        id=11, 
        name='Lunar Recovery Balm', 
        category='Body', 
        price=62.00, 
        image='https://images.unsplash.com/photo-1608248597279-f99d160bfcbc?auto=format&fit=crop&q=80&w=1200', 
        description='Overnight muscle and skin restoration.', 
        specs=[ProductSpec(label='Type', value='Heavy')], 
        notes=['Lavender', 'Mint']
    ),
    Product(
        id=12, 
        name='Santal Beard Balm', 
        category='Beard', 
        price=39.00, 
        image='https://images.unsplash.com/photo-1536514498073-50e69d39c6cf?auto=format&fit=crop&q=80&w=1200', 
        description='Taming balm with deep sandalwood notes.', 
        specs=[ProductSpec(label='Hold', value='Medium')], 
        notes=['Sandalwood', 'Clove']
    ),
    Product(
        id=13, 
        name='Ironwood Deodorant', 
        category='Deodorant', 
        price=28.00, 
        image='https://images.unsplash.com/photo-1594125350485-3bb334c4426b?auto=format&fit=crop&q=80&w=1200', 
        description='Aluminum-free mineral protection.', 
        specs=[ProductSpec(label='Last', value='24h')], 
        notes=['Oakmoss', 'Iron']
    ),
    Product(
        id=14, 
        name='Magnesium Multi-Bar', 
        category='Multi-usage', 
        price=22.00, 
        image='https://images.unsplash.com/photo-1603006905393-d2325372338c?auto=format&fit=crop&q=80&w=1200', 
        description='Hair, face, and body solid cleansing bar.', 
        specs=[ProductSpec(label='Eco', value='Plastic Free')], 
        notes=['Eucalyptus', 'Clarity']
    ),
    Product(
        id=15, 
        name='Aegean Sea Salt Spray', 
        category='Hair', 
        price=30.00, 
        image='https://images.unsplash.com/photo-1585751353481-0110300bb54e?auto=format&fit=crop&q=80&w=1200', 
        description='Texture and volume inspired by the Mediterranean.', 
        specs=[ProductSpec(label='Finish', value='Textured')], 
        notes=['Ocean', 'Lime']
    ),
    Product(
        id=16, 
        name='Brushed Steel Stand', 
        category='Lifestyle', 
        price=75.00, 
        image='https://images.unsplash.com/photo-1599305090598-fe179d501227?auto=format&fit=crop&q=80&w=1200', 
        description='Solid steel display stand for the Tungsten tool.', 
        specs=[ProductSpec(label='Material', value='316L Steel')], 
        notes=['Brushed Finish']
    )
]
