from django import forms
from django.contrib import admin
from django.utils.safestring import mark_safe

from .models import Community, Facility, Property, PropertyImage, LeaseContract, MaintenanceRequest, PropertyReview, \
    UserFavorite, HouseType


class CommunityAdminModelForm(forms.ModelForm):
    class Meta:
        model = Community
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # 为 address 字段添加 id 属性
        self.fields['city'].widget.attrs.update({
            'id': 'selectedAddress',
            'placeholder': '点击选择省市区',
        })


@admin.register(Community)
class CommunityAdmin(admin.ModelAdmin):
    form = CommunityAdminModelForm
    # 列表视图中显示的字段
    list_display = ('name', 'city', 'address', 'zip_code', 'created_at', 'updated_at')

    # 侧边栏过滤字段
    list_filter = ('city', 'created_at')

    # 可搜索的字段
    search_fields = ('name', 'city', 'address', 'description')

    # 字段分组，优化表单布局
    fieldsets = (
        ('基础信息', {
            'fields': ('name', 'cover')
        }),
        ('位置信息', {
            'fields': ('city', 'address', 'zip_code', 'latitude', 'longitude')
        }),
        ('描述', {
            'fields': ('description',)
        }),
    )

    # 列表排序
    ordering = ('name', 'city')

    # 列表中可点击进入编辑页的字段
    list_display_links = ('name',)

    # 每页显示的记录数
    list_per_page = 25

    # 确保 unique_together 约束在 admin 中也能体现
    def get_queryset(self, request):
        return super().get_queryset(request).order_by('city', 'name')

    class Media:
        """添加媒体文件，优化自动完成样式"""
        css = {
            'all': ('/static/cum/area_code_bs5.css',)
        }
        js = ('/static/cum/admin_area_bs4.js',)


@admin.register(Facility)
class FacilityAdmin(admin.ModelAdmin):
    # 显示的字段
    list_display = ('name', 'icon')

    # 可搜索的字段
    search_fields = ('name',)

    # 可过滤的字段
    list_filter = ('name',)

    # 每页显示的记录数
    list_per_page = 25

    # 表单字段（可选，如果需要控制表单显示）
    # fields = ('name', 'icon')

    # 字段分组（可选，如果需要更复杂的表单布局）
    fieldsets = (
        (None, {
            'fields': ('name', 'icon')
        }),
    )


@admin.register(HouseType)
class HouseTypeAdmin(admin.ModelAdmin):
    # 显示的字段列表
    list_display = (
        'name',
        'description_preview',
        'created_at',
        'updated_at',
    )

    # 可搜索的字段
    search_fields = (
        'name',
        'description',
    )

    # 过滤器
    list_filter = (
        'created_at',
        'updated_at',
    )

    # 分页，每页显示数量
    list_per_page = 20

    # 字段分组
    fieldsets = (
        ('基本信息', {
            'fields': (
                'name',
                'description',
            )
        }),
        ('时间信息', {
            'fields': (
                'created_at',
                'updated_at',
            ),
            'classes': ('collapse',),  # 可折叠显示
        }),
    )

    # 只读字段
    readonly_fields = ('created_at', 'updated_at')

    # 自定义显示方法
    def description_preview(self, obj):
        """显示描述的前50个字符"""
        return obj.description[:50] + '...' if obj.description and len(obj.description) > 50 else obj.description
    description_preview.short_description = '描述预览'

    def get_queryset(self, request):
        """优化查询"""
        return super().get_queryset(request)


# 定义 PropertyImage 的 Inline 类
class PropertyImageInline(admin.TabularInline):  # 或者使用 admin.StackedInline
    model = PropertyImage
    extra = 1  # 默认显示的空白图片上传表单数量
    fields = ('image', 'caption')  # 指定显示的字段
    verbose_name = "房屋图片"
    verbose_name_plural = "房屋图片"


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    inlines = [PropertyImageInline]
    # 列表页显示的字段
    list_display = (
        'title',
        'community',
        'rental_type',
        'property_type',
        'price',
        'deposit_option',
        'is_available',
        'created_at'
    )

    # 列表页的过滤器
    list_filter = (
        'rental_type',
        'property_type',
        'deposit_option',
        'is_available',
        'community',
        'orientation'
    )

    # 搜索字段，支持模糊查询
    search_fields = (
        'title',
        'description',
        'community__name',
        'owner__username'
    )

    # 可在列表页直接编辑的字段
    list_editable = ('is_available',)

    # 每页显示的记录数
    list_per_page = 25

    # 按创建时间进行日期导航
    date_hierarchy = 'created_at'

    # 表单字段分组
    fieldsets = (
        ('基本信息', {
            'fields': (
                'title',
                'cover',
                'description',
                'community',
                'owner'
            )
        }),
        ('房源详情', {
            'fields': (
                'rental_type',
                'property_type',
                'house_type',
                'orientation',
                'property_size',
                'bedrooms',
                'bathrooms',
                'beds',
                'garage'
            )
        }),
        ('财务信息', {
            'fields': (
                'price',
                'deposit',
                'deposit_option'
            )
        }),
        ('设施', {
            'fields': ('facilities',)
        }),
        ('状态', {
            'fields': (
                'is_available',
                'created_at',
                'updated_at'
            )
        }),
    )

    # 只读字段，防止修改
    readonly_fields = ('created_at', 'updated_at')

    # 多对多字段使用水平过滤器，方便选择
    filter_horizontal = ('facilities',)

    # 外键字段使用自动补全，提高效率
    autocomplete_fields = ['community', 'house_type', 'owner']

    # 自定义显示方法
    def rental_type_display(self, obj):
        """显示租赁类型的中文名称"""
        return obj.get_rental_type_display()
    rental_type_display.short_description = '租赁方式'

    def property_type_display(self, obj):
        """显示物业类型的中文名称"""
        return obj.get_property_type_display()
    property_type_display.short_description = '房源类型'

    def deposit_option_display(self, obj):
        """显示押金方式的中文名称"""
        return obj.get_deposit_option_display()
    deposit_option_display.short_description = '押金方式'

    def orientation_display(self, obj):
        """显示朝向的中文名称"""
        return obj.get_orientation_display()
    orientation_display.short_description = '朝向'

    def get_queryset(self, request):
        """优化查询，预加载相关数据"""
        return super().get_queryset(request).select_related(
            'community', 'house_type', 'owner'
        ).prefetch_related('facilities')

    class Media:
        """添加媒体文件，优化自动完成样式"""
        css = {
            'all': ('/static/cum/admin_area.css',)
        }
        js = ('/static/cum/admin_area_bs4.js',)


@admin.register(PropertyImage)
class PropertyImageAdmin(admin.ModelAdmin):
    # 列表视图显示的字段
    list_display = ('property', 'caption', 'uploaded_at', 'image_preview')

    # 侧边栏过滤字段
    list_filter = ('uploaded_at', )

    # 可搜索的字段
    search_fields = ('property__title', 'caption')

    # 列表中可点击进入编辑页的字段
    list_display_links = ('property',)

    # 列表排序
    ordering = ('-uploaded_at',)

    # 每页显示的记录数
    list_per_page = 25

    # 编辑视图的字段分组
    fieldsets = (
        (None, {
            'fields': ('property', 'image', 'caption')
        }),
    )

    # 自动完成字段（用于外键）
    autocomplete_fields = ['property']

    # 只读字段
    readonly_fields = ('uploaded_at', 'image_preview')

    def image_preview(self, obj):
        """在列表和编辑页显示图片预览"""
        if obj.image:
            return mark_safe(f'<img src="{obj.image.url}" style="max-height: 100px;" />')
        return "无图片"

    image_preview.short_description = "图片预览"

    def get_queryset(self, request):
        """优化查询，预加载相关字段"""
        return super().get_queryset(request).select_related('property')


@admin.register(LeaseContract)
class LeaseContractAdmin(admin.ModelAdmin):
    # 列表视图显示的字段
    list_display = (
        'property', 'tenant', 'status', 'start_date', 'end_date',
        'monthly_rent', 'deposit', 'created_at', 'contract_file_link'
    )

    # 侧边栏过滤字段
    list_filter = ('status', 'start_date', 'end_date')

    # 可搜索的字段
    search_fields = ('property__title', 'tenant__username', 'tenant__email')

    # 列表中可点击进入编辑页的字段
    list_display_links = ('property',)

    # 列表排序
    ordering = ('-created_at',)

    # 每页显示的记录数
    list_per_page = 25

    # 编辑视图的字段分组
    fieldsets = (
        ('基本信息', {
            'fields': ('property', 'tenant', 'status')
        }),
        ('租赁期限', {
            'fields': ('start_date', 'end_date')
        }),
        ('费用信息', {
            'fields': ('monthly_rent', 'deposit')
        }),
        ('合同文件', {
            'fields': ('contract_file', 'contract_file_link')
        }),
    )

    # 自动完成字段（用于外键）
    autocomplete_fields = ['property', 'tenant']

    # 只读字段
    readonly_fields = ('created_at', 'updated_at', 'contract_file_link')

    def contract_file_link(self, obj):
        """显示合同文件的链接或提示无文件"""
        if obj.contract_file:
            return mark_safe(f'<a href="{obj.contract_file.url}" target="_blank">查看合同</a>')
        return "无合同文件"

    contract_file_link.short_description = "合同文件"

    def get_queryset(self, request):
        """优化查询，预加载相关字段"""
        return super().get_queryset(request).select_related('property', 'tenant')


@admin.register(MaintenanceRequest)
class MaintenanceRequestAdmin(admin.ModelAdmin):
    # 列表视图显示的字段
    list_display = (
        'lease', 'tenant', 'status', 'priority', 'request_date',
        'resolved_at', 'attachment_link'
    )

    # 侧边栏过滤字段
    list_filter = ('status', 'priority', 'request_date')

    # 可搜索的字段
    search_fields = ('lease__property__title', 'tenant__username', 'tenant__email', 'description')

    # 列表中可点击进入编辑页的字段
    list_display_links = ('lease',)

    # 列表排序
    ordering = ('-request_date',)

    # 每页显示的记录数
    list_per_page = 25

    # 编辑视图的字段分组
    fieldsets = (
        ('基础信息', {
            'fields': ('lease', 'tenant', 'status', 'priority')
        }),
        ('请求详情', {
            'fields': ('description', 'request_date', 'resolved_at')
        }),
        ('附件', {
            'fields': ('attachment', 'attachment_link')
        }),
    )

    # 自动完成字段（用于外键）
    autocomplete_fields = ['lease', 'tenant']

    # 只读字段
    readonly_fields = ('request_date', 'attachment_link')

    def attachment_link(self, obj):
        """显示附件的链接或提示无附件"""
        if obj.attachment:
            return mark_safe(f'<a href="{obj.attachment.url}" target="_blank">查看附件</a>')
        return "无附件"

    attachment_link.short_description = "附件"

    def get_queryset(self, request):
        """优化查询，预加载相关字段"""
        return super().get_queryset(request).select_related('lease__property', 'tenant')

    def get_readonly_fields(self, request, obj=None):
        """根据状态动态设置只读字段"""
        readonly = ['request_date', 'attachment_link']
        if obj and obj.status in ['resolved', 'closed']:
            readonly.extend(['status', 'resolved_at'])
        return readonly


@admin.register(PropertyReview)
class PropertyReviewAdmin(admin.ModelAdmin):
    # 列表视图显示的字段
    list_display = (
        'property', 'tenant', 'rating', 'is_approved',
        'created_at', 'comment_preview'
    )

    # 侧边栏过滤字段
    list_filter = ('is_approved', 'rating', 'created_at')

    # 可搜索的字段
    search_fields = ('property__title', 'tenant__username', 'tenant__email', 'comment')

    # 列表中可点击进入编辑页的字段
    list_display_links = ('property',)

    # 列表排序
    ordering = ('-created_at',)

    # 每页显示的记录数
    list_per_page = 25

    # 编辑视图的字段分组
    fieldsets = (
        ('基础信息', {
            'fields': ('property', 'tenant', 'rating', 'is_approved')
        }),
        ('评论内容', {
            'fields': ('comment',)
        }),
    )

    # 自动完成字段（用于外键）
    autocomplete_fields = ['property', 'tenant']

    # 只读字段
    readonly_fields = ('created_at', 'comment_preview')

    def comment_preview(self, obj):
        """显示评论的预览（截取前50字符）"""
        return obj.comment[:50] + ('...' if len(obj.comment) > 50 else '')

    comment_preview.short_description = "评论预览"

    def get_queryset(self, request):
        """优化查询，预加载相关字段"""
        return super().get_queryset(request).select_related('property', 'tenant')

    def get_readonly_fields(self, request, obj=None):
        """编辑现有记录时，限制修改 property 和 tenant"""
        if obj:
            return self.readonly_fields + ('property', 'tenant')
        return self.readonly_fields


@admin.register(UserFavorite)
class UserFavoriteAdmin(admin.ModelAdmin):
    # 列表视图显示的字段
    list_display = ('user', 'house', 'created_at')

    # 侧边栏过滤字段
    list_filter = ('created_at',)

    # 可搜索的字段
    search_fields = ('user__username', 'user__email', 'house__title')

    # 列表中可点击进入编辑页的字段
    list_display_links = ('house',)

    # 列表排序
    ordering = ('-created_at',)

    # 每页显示的记录数
    list_per_page = 25

    # 编辑视图的字段分组
    fieldsets = (
        ('基础信息', {
            'fields': ('user', 'house')
        }),
    )

    # 自动完成字段（用于外键）
    autocomplete_fields = ['user', 'house']

    # 只读字段
    readonly_fields = ('created_at',)

    def get_queryset(self, request):
        """优化查询，预加载相关字段"""
        return super().get_queryset(request).select_related('user', 'house')

    def get_readonly_fields(self, request, obj=None):
        """编辑现有记录时，限制修改 user 和 house"""
        if obj:
            return self.readonly_fields + ('user', 'house')
        return self.readonly_fields
