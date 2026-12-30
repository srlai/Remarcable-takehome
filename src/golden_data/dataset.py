from typing import NamedTuple

RENAMED_CATEGORY = ("Home", "Home & Living")
CATEGORIES = [
    "Clothing",
    "Shoes",
    "Accessories",
    "Home",
    "Sports & Outdoors",
    "Seasonal",
    "Gift Cards",
]
TAGS = [
    "New Arrival",
    "Best Seller",
    "Sale",
    "Eco-Friendly",
    "Cotton",
    "Waterproof",
    "Handmade",
    "Gift Idea",
    "Limited Edition",
    "Vegan",
    "50% Off",
    "$50 Off",
    "日本製",
    "Trending",
    "Black Friday",
]

LONG_NAME = (
    "Lightweight Waterproof Folding Trekking Poles with Shock Absorbing Springs, "
    "Adjustable Aluminium Shafts, Cork Grips, Padded Wrist Straps, Snow Baskets, "
    "Rubber Tips and a Zipped Carry Bag, 1 Pair (Red)"
)


class ProductRow(NamedTuple):
    number: int
    public_id: str
    name: str
    price: str
    stock: int
    categories: list[str]
    tags: list[str]
    description: str = ""
    is_active: bool = True
    creator: str | None = "admin"


CLOTHING = "Clothing"
SHOES = "Shoes"
ACCESSORIES = "Accessories"
HOME = "Home & Living"
SPORTS = "Sports & Outdoors"
SEASONAL = "Seasonal"

# fmt: off
PRODUCTS = [
    # Same name; the public IDs differ only in upper and lower case.
    ProductRow(1, "vvVJbUuPkqJ8", "Blue Cotton Shirt", "29.99", 120, [CLOTHING], ["Cotton", "Best Seller"], "A classic everyday shirt."),
    ProductRow(2, "VVvjBuUpKQj8", "Blue Cotton Shirt", "34.99", 15, [CLOTHING], ["Cotton", "New Arrival"], "This year's slimmer cut."),
    ProductRow(3, "AGJQvg6Ma1sd", "White Linen Shirt", "45.00", 40, [CLOTHING], ["Eco-Friendly"], "Cool and light for summer.", creator="staff"),
    ProductRow(4, "KYGzhwSvxbos", "Black Denim Jeans", "59.99", 75, [CLOTHING], ["Best Seller"], "Straight leg with a little stretch.", creator="staff"),
    ProductRow(5, "EQCLtUK7qqK1", "Grey Wool Sweater", "79.00", 22, [CLOTHING], ["Handmade"], "Knitted from soft merino wool.", creator="staff"),
    # "Cotton" is only in the description, for search.
    ProductRow(6, "PBriGh84yrKs", "Relaxed Hoodie", "49.99", 60, [CLOTHING], ["New Arrival", "Trending"], "Brushed cotton with a roomy fit."),
    ProductRow(7, "pEYfJh9nMGKm", "Rain Jacket", "119.00", 18, [CLOTHING, SPORTS], ["Waterproof"], "Taped seams and a packable hood."),
    ProductRow(8, "9NRai9kXiQ5q", "Summer Dress", "39.99", 0, [CLOTHING], ["Sale", "50% Off"], "Floral print, knee length."),
    # Matches "cotton shirt" across the name and description together.
    ProductRow(9, "Cnk7uDTNSbn5", "Kids' T-Shirt & Shorts <Set>", "24.50", 35, [CLOTHING], ["Cotton", "Gift Idea"], "Soft organic cotton for ages 3 to 8."),
    ProductRow(10, "hJNHmDrnJT9Z", "Canvas Sneakers", "49.99", 90, [SHOES], ["Vegan", "Best Seller"], "Low tops with a rubber sole."),
    ProductRow(11, "k2PVgZXAhwZc", "Trail Running Shoes", "129.00", 33, [SHOES, SPORTS], ["Waterproof", "New Arrival"], "Deep grip for muddy paths."),
    # No creator, as if their account was deleted.
    ProductRow(12, "MSThG45csVd3", "Leather Boots", "189.00", 12, [SHOES], ["Handmade"], "Resoleable, with a stitched welt.", creator=None),
    ProductRow(13, "wwMF3bkNZcmD", "Beach Sandals", "19.99", 200, [SHOES], ["Sale"], "Quick drying straps."),
    ProductRow(14, "u61A4DKYPhaS", "Wool Slippers", "27.00", 1, [SHOES, HOME], ["Gift Idea"], "Felted wool with a suede sole."),
    ProductRow(15, "BtEYnuBu2UPm", "Leather Belt", "35.00", 50, [ACCESSORIES], []),
    ProductRow(16, "wrRkBaXJZccZ", "Canvas Tote Bag", "15.00", 300, [ACCESSORIES], ["Cotton", "Eco-Friendly", "Vegan"], "Holds a week of groceries."),
    ProductRow(17, "iovzX96uNtud", "Silver Necklace", "149.00", 8, [ACCESSORIES], ["Handmade", "Gift Idea", "$50 Off"], "Sterling silver on a fine chain."),
    ProductRow(18, "kKsWL769RqVM", "Wool Scarf", "32.00", 45, [ACCESSORIES, CLOTHING], ["Gift Idea"], "Warm, wide and fringed."),
    ProductRow(19, "QwNmT4WAXu4H", "Sunglasses", "89.00", 64, [ACCESSORIES], ["Best Seller", "$50 Off"], "Polarised lenses."),
    ProductRow(20, "Vjhys4rAUDxy", "Sticker Pack", "0.99", 9999, [ACCESSORIES], ["Trending"], "Ten vinyl stickers."),
    ProductRow(21, "v6FHx1P2vDhj", "Free Sample Bag", "0.00", 500, [ACCESSORIES], [], "One per customer."),
    ProductRow(22, "iukKNYKM59vN", "Diamond Watch", "99999999.99", 1, [ACCESSORIES], ["Limited Edition"], "One of one."),
    ProductRow(23, "GtHBvpULFAJF", "日本の茶碗", "42.00", 14, [HOME], ["日本製", "Handmade"], "A tea bowl fired in Kyoto."),
    ProductRow(24, "uWpUVpr3Vjbr", "Scented Candle", "18.00", 85, [HOME], ["Vegan", "Gift Idea"], "Cedar and orange, 40 hours."),
    ProductRow(25, "u5jR2DgJSMB9", "Linen Cushion", "28.00", 40, [HOME], ["Eco-Friendly"], "Removable, washable cover."),
    ProductRow(26, "RNCWaKFS3MME", "Cotton Bath Towel", "22.00", 110, [HOME], ["Cotton"], "Thick and quick to dry."),
    ProductRow(27, "CaqaS24TZUZb", "Café Crème Mug", "12.50", 70, [HOME], ["Gift Idea"], "Holds 350 ml."),
    ProductRow(28, "i31MhW6ZUgEB", "Wool Blanket", "95.00", 16, [HOME], ["Handmade", "Sale"], "Woven on a traditional loom."),
    ProductRow(29, "MWM6pRQfVLrX", "Ceramic Plant Pot", "9.99", 25, [HOME], ["Trending"], "With a matching saucer."),
    ProductRow(30, "tJiZvjZ2u4xo", "Yoga Mat", "38.00", 55, [SPORTS], ["Eco-Friendly", "Vegan"], "Natural rubber, 5 mm thick."),
    ProductRow(31, "MbaHdtgkkNgz", "Camping Tent", "249.00", 9, [SPORTS], ["Waterproof", "Sale", "50% Off"], "Sleeps three."),
    ProductRow(32, "t5eC1mTJwDFv", "Water Bottle", "21.00", 150, [SPORTS, ACCESSORIES, HOME], ["Eco-Friendly", "Best Seller"], "Keeps drinks cold for a day."),
    ProductRow(33, "qYiRrSGHtdoT", "Everything Bundle", "299.00", 5, [CLOTHING, SHOES, ACCESSORIES, HOME, SPORTS], TAGS[:-1], "A bit of everything we sell."),
    ProductRow(34, "AjMQ5iysnUfA", LONG_NAME, "64.00", 20, [SPORTS], ["Waterproof"], "Folds down to 35 cm."),
    ProductRow(35, "L4eBKHsnSCXz", "New Product Idea", "0.00", 0, [], [], is_active=False),
    ProductRow(36, "gGzqkZravbWJ", "Unsorted Backpack", "69.00", 30, [], ["New Arrival"], "Waiting for a category.", is_active=False),
    ProductRow(37, "p6yPtnzZfphb", "Discontinued Cap", "17.00", 4, [ACCESSORIES], ["Sale"], "No longer made.", is_active=False),
    ProductRow(38, "zEeV9iHMPagc", "Christmas Jumper", "44.00", 60, [SEASONAL, CLOTHING], ["Gift Idea", "Limited Edition"], "With a light-up nose.", is_active=False),
    ProductRow(39, "QmbRmh5CczGo", "Halloween Costume", "36.00", 0, [SEASONAL], [], "One size, glows in the dark.", is_active=False),
    ProductRow(40, "8i56HDuYoYC2", "Advent Calendar", "25.00", 80, [SEASONAL], ["Gift Idea", "Vegan"], "24 dark chocolates.", is_active=False),
]
# fmt: on
