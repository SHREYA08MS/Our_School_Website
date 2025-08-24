from django.contrib import admin
from .models import Faculty, Achievement, SSLCResult, Facility

@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ("name", "designation")   # valid fields
    search_fields = ("name", "designation")

@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "prize", "date")  # matches your model
    list_filter = ("category", "date")
    search_fields = ("title", "prize")

@admin.register(SSLCResult)
class SSLCResultAdmin(admin.ModelAdmin):
    list_display = ("rank", "student_name", "roll_number", "marks", "percentage")
    ordering = ("rank",)  
    search_fields = ("student_name", "roll_number")

@admin.register(Facility)
class FacilityAdmin(admin.ModelAdmin):
    list_display = ("name",)  
    search_fields = ("name",)
