from django.contrib import admin
from .models import IssueReport

class IssueReportAdmin(admin.ModelAdmin):
    list_display = ('reference_number', 'category', 'status', 'submitted_by', 'submitted_at')
    list_filter = ('status', 'category', 'submitted_at')
    search_fields = ('reference_number', 'description', 'submitted_by__username')
    readonly_fields = ('reference_number', 'submitted_at', 'updated_at')
    
    fieldsets = (
        ('Report Information', {
            'fields': ('reference_number', 'category', 'description', 'photo')
        }),
        ('Location', {
            'fields': ('location_lat', 'location_lng')
        }),
        ('Status Management', {
            'fields': ('status',)
        }),
        ('User Information', {
            'fields': ('submitted_by', 'submitted_at', 'updated_at')
        }),
    )
    
    actions = ['mark_in_progress', 'mark_resolved']
    
    def mark_in_progress(self, request, queryset):
        updated = queryset.update(status='in_progress')
        self.message_user(request, f'{updated} reports marked as In Progress.')
    mark_in_progress.short_description = "Mark selected reports as In Progress"
    
    def mark_resolved(self, request, queryset):
        updated = queryset.update(status='resolved')
        self.message_user(request, f'{updated} reports marked as Resolved.')
    mark_resolved.short_description = "Mark selected reports as Resolved"

admin.site.register(IssueReport, IssueReportAdmin)