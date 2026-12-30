from django import forms
from .models import Salesperson


class SalespersonForm(forms.ModelForm):
    """新增/修改业务员表单"""

    class Meta:
        model = Salesperson
        fields = ['name', 'phone', 'catalog', 'status', 'sex']
        labels = {
            'name': '姓名',
            'phone': '电话',
            'catalog': '类别',
            'status': '状态',
            'sex': '性别',
        }
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': '请输入姓名', 'autofocus': True}),
            'phone': forms.TextInput(attrs={'placeholder': '请输入手机号'}),
        }
