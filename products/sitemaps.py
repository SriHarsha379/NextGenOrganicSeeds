from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from products.models import Seed

class SeedSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8

    def items(self):
        return Seed.objects.filter(stock__gt=0)

    def location(self, obj):
        return f"/seeds/?q={obj.name}"

class StaticSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.6

    def items(self):
        return [
            "seed_list",
            "native_vegetable_seeds",
            "leafy_vegetable_seeds",
            "exotic_vegetable_seeds",
            "winter_flower_seeds",
            "all_seasonal_flower_seeds",
            "summer_flower_seeds",
            "food_products",
        ]

    def location(self, item):
        return reverse(item)
