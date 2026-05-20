from django.contrib import admin
from django.utils.html import format_html
from .models import Product, ProductMetaInformation, ProductImage

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1

class ProductMetaInline(admin.StackedInline):
    model = ProductMetaInformation
    extra = 1

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['product_name', 'product_price', 'get_qty', 'get_pack_size', 'get_image']
    prepopulated_fields = {'product_slug': ('product_name',)}
    inlines = [ProductMetaInline, ProductImageInline]

    def get_qty(self, obj):
        return obj.quantity or '-'
    get_qty.short_description = 'Quantity'

    def get_pack_size(self, obj):
        meta = getattr(obj, 'meta_info', None)
        if not meta:
            return '-'
        if meta.product_quantity and meta.product_measuring:
            return f"{meta.product_quantity} {meta.product_measuring}"
        if meta.product_quantity:
            return f"{meta.product_quantity}"
        return '-'
    get_pack_size.short_description = 'Pack Size'

    def get_image(self, obj):
        image = obj.images.first()
        if image and image.product_image:
            return format_html('<img src="{}" style="height: 50px; width: auto;"/>', image.product_image.url)
        return '-'
    get_image.short_description = 'Image'

@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ['product']

@admin.register(ProductMetaInformation)
class ProductMetaAdmin(admin.ModelAdmin):
    list_display = ['product', 'product_measuring', 'is_restrict']

    