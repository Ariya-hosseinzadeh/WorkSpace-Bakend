from django.contrib import admin

import Project
from Bilding.models import *

# Register your models here.
admin.site.register(Wallet)
admin.site.register(Transaction)
admin.site.register(Invoice)
admin.site.register(Subscription)
admin.site.register(Plan)
