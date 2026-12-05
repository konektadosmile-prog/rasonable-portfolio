from django.contrib import admin
from .models import ContactMessage, Hobby, Project, SiteProfile, Skill

admin.site.site_header = 'Eldredge Prescie Portfolio Admin'
admin.site.site_title = 'EPR Portfolio Admin'
admin.site.index_title = 'Manage Portfolio Content'


@admin.register(SiteProfile)
class SiteProfileAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'phone', 'updated_at')
    fieldsets = (
        ('Identity & Hero', {
            'fields': (
                'full_name', 'short_name', 'monogram', 'status_badge',
                'hero_heading', 'hero_subheading',
                'hero_intro_primary', 'hero_intro_secondary',
                'profile_image',
            ),
        }),
        ('About Me & Journey', {
            'fields': (
                'about_image', 'about_bio_1', 'about_bio_2', 'about_bio_3',
                'student_journey', 'personal_interests', 'future_aspirations',
            ),
        }),
        ('Contact & Social Links', {
            'fields': (
                'phone', 'email',
                'facebook_url', 'instagram_url', 'github_url', 'linkedin_url',
            ),
        }),
    )


@admin.register(Hobby)
class HobbyAdmin(admin.ModelAdmin):
    list_display = ('title', 'tag', 'icon_name', 'order')
    list_editable = ('order',)
    search_fields = ('title', 'description')


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'tagline', 'order')
    list_filter = ('category',)
    list_editable = ('order',)
    search_fields = ('name', 'tagline')


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'year', 'is_featured', 'order')
    list_filter = ('category', 'is_featured', 'year')
    list_editable = ('is_featured', 'order')
    search_fields = ('title', 'short_description', 'tools_used')


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'subject', 'created_at', 'is_read')
    list_filter = ('is_read', 'created_at')
    list_editable = ('is_read',)
    search_fields = ('full_name', 'email', 'subject', 'message')
    readonly_fields = ('full_name', 'email', 'subject', 'message', 'created_at')
