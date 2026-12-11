


from django.contrib import admin
from listings.models import Band, Listing


admin.site.register(Band)


class ListingAdmin(admin.ModelAdmin):
    list_display = ('name', 'band')


admin.site.register(Listing, ListingAdmin)