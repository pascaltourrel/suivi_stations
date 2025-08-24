# planning/admin.py
from django.contrib import admin
from .models import Agent, Planning

@admin.register(Agent)
class AgentAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prenom')
    list_filter = ('nom',)

@admin.register(Planning)
class PlanningAdmin(admin.ModelAdmin):
    list_display = ('agent', 'jour', 'demi_journee', 'activite')
    list_filter = ('agent', 'jour', 'demi_journee')

