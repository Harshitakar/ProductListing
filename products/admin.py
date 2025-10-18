from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['title', 'price', 'discount', 'ssn', 'is_active', 'created_on']
    list_filter = ['is_active', 'created_on']
    search_fields = ['title', 'description', 'ssn']
    readonly_fields = ['created_on', 'updated_on']
    list_per_page = 20
    
    actions = ['make_active', 'make_inactive']
    
    def make_active(self, request, queryset):
        queryset.update(is_active=True)
        self.message_user(request, f'{queryset.count()} products activated.')
    make_active.short_description = 'Activate selected products'
    
    def make_inactive(self, request, queryset):
        queryset.update(is_active=False)
        self.message_user(request, f'{queryset.count()} products deactivated.')
    make_inactive.short_description = 'Deactivate selected products'
