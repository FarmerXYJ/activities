from django import forms
from .models import Salesperson,Activity,Join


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

class SalespersonImportForm(forms.Form):
    """从 Excel 导入业务员"""
    file = forms.FileField(label='Excel 文件 (.xlsx)')

    def clean_file(self):
        f = self.cleaned_data['file']
        if not f.name.lower().endswith('.xlsx'):
            raise forms.ValidationError('请上传 .xlsx 文件')
        return f




class ActivityForm(forms.ModelForm):
    """新增/修改活动表单"""

    class Meta:
        model = Activity
        fields = ['activity_number', 'activity_name', 'start_date', 'end_date', 'relative_employee','branch_company']
        labels = {
            'activity_number':'活动编号', 
            'activity_name':'活动名称', 
            'start_date':'开始日期', 
            'end_date':'结束日期', 
            'relative_employee':'关联业务员',
            'branch_company':'分公司'
        }
        widgets = {
            'activity_number': forms.TextInput(attrs={'placeholder': '如 A2026001'}),
            'activity_name': forms.TextInput(attrs={'placeholder': '请输入活动名称'}),
            'start_date': forms.DateInput(attrs={'type': 'date'}),   # 浏览器日期选择器
            'end_date': forms.DateInput(attrs={'type': 'date'}),
        }

class JoinForm(forms.ModelForm):
    """新增/修改参与记录表单"""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['salesperson'].queryset = Salesperson.objects.filter(status=True)

    class Meta:
        model = Join
        fields = ['salesperson', 'activity', 'customer_name', 'customer_num']
        labels = {
            'salesperson': '业务员',
            'activity': '活动',
            'customer_name': '客户名称',
            'customer_num': '客户编号',
        }




