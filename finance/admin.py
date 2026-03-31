from django.contrib import admin
from finance.models import Expense, Income, Sponsor
# Register your models here.
admin.site.register(Expense)
admin.site.register(Income)
admin.site.register(Sponsor)
