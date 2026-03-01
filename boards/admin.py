from django.contrib import admin
from .models import Board,Topic
from django.contrib.auth.models import Group 

admin.site.site_header = 'Boards Admin Panel'
admin.site.site_title = 'Boards Admin Panel'

class InlineTopic(admin.StackedInline): # الوسيط عشان نعرض موديل جوا موديل
    model = Topic
    extra = 1

class BoardAdmin(admin.ModelAdmin):
    inlines = [InlineTopic]
    pass


class TopicAdmin(admin.ModelAdmin):
    fields = ('subject','board','created_by','views') #بنحدد اي اللي هيظهر في صفحة تعديل التوبيك 
    list_display = ('subject','board','created_by','combine_subject_and_board') #بنحدد اي اللي هيظهر في صفحةالتوبيك 
    list_display_links = ('board','created_by') #هنحدد اي اللي هنخليه يكون لينك يدخلنا على صفحة تعديل
    list_editable = ('subject',) # نقدر نعدل عليه علطول من غير ما نروح لصفحة تانية
    list_filter = ('created_by','board') #بيعمل فلتر في الجانب عشان نقدر نختار منه علطول
    search_fields = ('board','created_by') # عشان نعمل سيرش بار

    def combine_subject_and_board(self,obj):  
        return "{} - {}".format(obj.subject,obj.board)

    pass

admin.site.register(Topic,TopicAdmin)
admin.site.register(Board,BoardAdmin)
admin.site.unregister(Group)