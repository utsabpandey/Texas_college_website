from django.contrib import admin
from .models import Announcement

@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ('title', 'date', 'created_by')
    list_filter = ('date',)
    search_fields = ('title', 'body')
