from django.db import models
from django.core.validators import RegexValidator



# Create your models here.
class Salesperson(models.Model):

    class Catalog(models.TextChoices):
        COMPANY='company','公司业务员'
        DEALER='dealer','经销商业务员'
    class Sex(models.TextChoices):
        MALE = 'M', '男'
        FEMALE = 'F', '女'



    name=models.CharField('姓名',max_length=50,primary_key=True)
    phone = models.CharField(
    '电话', max_length=50,
    validators=[RegexValidator(r'^1[3-9]\d{9}$', '请输入有效的 11 位手机号码')],)
    catalog=models.CharField('类别',max_length=50,choices=Catalog.choices)
    status=models.BooleanField('状态',default=True,choices=[(True,'启用'),(False,'停用')])
    sex = models.CharField('性别', max_length=4, choices=Sex.choices, blank=True)

    class Meta:
        db_table='salesperson'
        verbose_name='业务员'
        verbose_name_plural='业务员'

    def __str__(self):
        return self.name

class Activity(models.Model):
    activity_number=models.CharField('活动编号',max_length=50,primary_key=True)
    activity_name=models.CharField('活动名称',max_length=50)
    start_date=models.DateField('开始日期')
    end_date=models.DateField('结束日期')
    relative_employee=models.CharField('关联员工',max_length=50)
    branch_company=models.CharField('分公司',max_length=50)

    class Meta:
        db_table='activity'
        verbose_name='活动'
        verbose_name_plural='活动'

    def __str__(self):
        return f'{self.activity_number}-{self.activity_name}'

class Join(models.Model):
    salesperson=models.ForeignKey(Salesperson,on_delete=models.PROTECT,verbose_name='业务员')
    activity=models.ForeignKey(Activity,on_delete=models.PROTECT,verbose_name='活动')
    customer_name=models.CharField('客户名称',max_length=50)
    customer_num=models.CharField('客户编号',max_length=50)

    class Meta:
        unique_together=('salesperson','activity')
        verbose_name='参与记录'
        verbose_name_plural='参与记录'

    def __str__(self):
        return f'{self.salesperson}-{self.activity}'




