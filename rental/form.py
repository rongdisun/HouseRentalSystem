from datetime import date

from django import forms
from django.forms import inlineformset_factory
from django_flatpickr.schemas import FlatpickrOptions
from django_flatpickr.widgets import DatePickerInput

from .models import PropertyReview, Community, HouseType, Facility, Property, PropertyImage
from django.core.exceptions import ValidationError


class PropertyReviewForm(forms.ModelForm):
    class Meta:
        model = PropertyReview
        fields = ['rating', 'comment']
        widgets = {
            'comment': forms.Textarea(attrs={'rows': 3, 'maxlength': 500}),
        }

    def __init__(self, *args, user=None, property_obj=None, **kwargs):
        # 初始化表单，接收用户和房源对象以进行重复评论验证
        super().__init__(*args, **kwargs)
        self.user = user
        self.property_obj = property_obj

    def clean(self):
        # 清理和验证表单数据
        cleaned_data = super().clean()
        rating = cleaned_data.get('rating')

        # 验证评分是否在1-5之间
        if rating is None or rating < 1 or rating > 5:
            raise ValidationError('请提供1-5星的评分')

        # 检查是否已存在该用户的评论
        if self.user and self.property_obj:
            if PropertyReview.objects.filter(property=self.property_obj, tenant=self.user).exists():
                raise ValidationError('您已评论过此房源')

        return cleaned_data


class DateRangeForm(forms.Form):
    start_date = forms.DateField(
        label="开始日期",
        widget=DatePickerInput(
            options=FlatpickrOptions(
                altFormat="Y-m-d",
            ),
        ),
    )
    end_date = forms.DateField(
        label="结束日期",
        widget=DatePickerInput(
            range_from="start_date",
            options=FlatpickrOptions(
                altFormat="Y-m-d",
            ),
        ),
    )

    def clean(self):
        cleaned_data = super().clean()
        start_date = cleaned_data.get('start_date')
        end_date = cleaned_data.get('end_date')

        # 校验 start_date 大于当前日期
        if start_date and start_date < date.today():
            raise ValidationError({'start_date': '开始日期必须大于当前日期'})

        # 校验 end_date 大于 start_date
        if start_date and end_date and end_date < start_date:
            raise ValidationError({'end_date': '结束日期必须大于开始日期'})

        return cleaned_data


class PropertyForm(forms.ModelForm):
    class Meta:
        model = Property
        fields = [
            'title', 'cover', 'description', 'community', 'house_type', 'beds', 'bedrooms',
            'bathrooms', 'garage', 'property_size', 'price', 'deposit', 'deposit_option',
            'rental_type', 'property_type', 'orientation', 'facilities', 'is_available'
        ]
        widgets = {
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'facilities': forms.SelectMultiple(attrs={'class': 'form-select'}),
            'community': forms.Select(attrs={'class': 'form-select'}),
            'house_type': forms.Select(attrs={'class': 'form-select'}),
            'deposit_option': forms.Select(attrs={'class': 'form-select'}),
            'rental_type': forms.Select(attrs={'class': 'form-select'}),
            'property_type': forms.Select(attrs={'class': 'form-select'}),
            'orientation': forms.Select(attrs={'class': 'form-select'}),
            'is_available': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'cover': forms.FileInput(attrs={'class': 'form-control'}),
            'beds': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'bedrooms': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'bathrooms': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'garage': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'property_size': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'step': '0.01'}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'step': '0.01'}),
            'deposit': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'step': '0.01'}),
        }
        labels = {
            'title': '房源标题',
            'cover': '房屋封面',
            'description': '描述',
            'community': '所属小区',
            'house_type': '户型',
            'beds': '床位数量',
            'bedrooms': '卧室数量',
            'bathrooms': '卫生间数量',
            'garage': '车位数量',
            'property_size': '面积（平方米）',
            'price': '租金（每月）',
            'deposit': '押金',
            'deposit_option': '押金方式',
            'rental_type': '租赁方式',
            'property_type': '房源类型',
            'orientation': '朝向',
            'facilities': '房间设施',
            'is_available': '是否可租',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['community'].queryset = Community.objects.all()
        self.fields['house_type'].queryset = HouseType.objects.all()
        self.fields['facilities'].queryset = Facility.objects.all()


# PropertyImage 表单
class PropertyImageForm(forms.ModelForm):
    class Meta:
        model = PropertyImage
        fields = ['image', 'caption']
        widgets = {
            'image': forms.FileInput(attrs={'class': 'form-control'}),
            'caption': forms.TextInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'image': '图片',
            'caption': '图片描述',
        }


# 创建内联表单集
PropertyImageFormSet = inlineformset_factory(
    Property,
    PropertyImage,
    form=PropertyImageForm,
    extra=3,  # 默认显示 1 个图片表单
    can_delete=True
)
