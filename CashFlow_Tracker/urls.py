"""
CashFlow_Tracker Project URL Configuration

This file routes URLs to views and includes app-specific URL configs.
For more info: https://docs.djangoproject.com/en/5.2/topics/http/urls/
"""

# Django imports
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Admin site
    path('admin/', admin.site.urls),

    # User accounts (login, register, profile, etc.)
    path('', include('accounts.urls')),

    # Categories management
    path('categories/', include('categories.urls')),

    # Transactions (income/expense)
    path('transactions/', include('transactions.urls')),
]
