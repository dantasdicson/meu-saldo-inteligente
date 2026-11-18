from django.contrib import admin
from .models import Movement, ReserveContribution, UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'gender', 'birth_date', 'work_profile')
    list_filter = ('work_profile',)
    search_fields = ('user__username', 'full_name', 'user__email', 'phone')


@admin.register(Movement)
class MovementAdmin(admin.ModelAdmin):
    list_display = ('date', 'user', 'kind', 'description', 'amount')
    list_filter = ('kind', 'date')
    search_fields = ('description', 'user__username')


@admin.register(ReserveContribution)
class ReserveContributionAdmin(admin.ModelAdmin):
    list_display = ('date', 'user', 'amount')
    list_filter = ('date',)
    search_fields = ('user__username',)
