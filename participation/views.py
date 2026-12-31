from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import ProtectedError
from .models import Salesperson, Activity, Join
from .forms import SalespersonForm,ActivityForm,JoinForm, SalespersonImportForm
import openpyxl


# 其余 6 个先给占位，之后再逐步实现
def salesperson_list(request):
    salespersons = Salesperson.objects.all().order_by('name')     # 查全部活动
    return render(request, 'participation/salesperson_list.html', {'salespersons': salespersons})    

def salesperson_create(request):
    if request.method=='POST':
        form=SalespersonForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,'业务员添加成功')
            return redirect('participation:salesperson_list')
    else:
        form=SalespersonForm()
    return render(request,'participation/salesperson_form.html',{'form': form})

def salesperson_update(request, pk):
    salesperson = get_object_or_404(Salesperson, pk=pk)
    if request.method == 'POST':
        form = SalespersonForm(request.POST, instance=salesperson)
        if form.is_valid():
            form.save()
            messages.success(request, '业务员修改成功')
            return redirect('participation:salesperson_list')
    else:
        form = SalespersonForm(instance=salesperson)
    return render(request, 'participation/salesperson_form.html',
                  {'form': form, 'page_title': '修改业务员'})

def salesperson_disable(request):    return render(request, 'participation/base.html')





def activity_list(request):
    activities = Activity.objects.all().order_by('-id')     # 查全部活动
    return render(request, 'participation/activity_list.html', {'activities': activities})   

def activity_create(request):
    if request.method=='POST':
        form=ActivityForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,'活动添加成功')
            return redirect('participation:activity_list')
    else:
        form=ActivityForm()
    return render(request,'participation/activity_form.html',{'form': form})

def activity_delete(request, pk):
    activity = get_object_or_404(Activity, pk=pk)
    if request.method == 'POST':
        try:
            activity.delete()
            messages.success(request, '活动已删除')
        except ProtectedError:
            messages.error(request, '该活动已有参与记录，无法删除')
        return redirect('participation:activity_list')
    return redirect('participation:activity_list')

def activity_update(request, pk):
    activity = get_object_or_404(Activity, pk=pk)
    if request.method == 'POST':
        form = ActivityForm(request.POST, instance=activity)
        if form.is_valid():
            form.save()
            messages.success(request, '活动修改成功')
            return redirect('participation:activity_list')
    else:
        form = ActivityForm(instance=activity)
    return render(request, 'participation/activity_form.html',
                  {'form': form, 'page_title': '修改活动'})














def join_list(request):
    joins = Join.objects.select_related('salesperson', 'activity').all()
    return render(request, 'participation/join_list.html', {'joins': joins})


def join_create(request):
    if request.method == 'POST':
        form = JoinForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '参与记录添加成功')
            return redirect('participation:join_list')
    else:
        form = JoinForm()
    return render(request, 'participation/join_form.html', {'form': form})


# Excel 表头(中文) -> 模型字段
IMPORT_HEADERS = {'姓名': 'name', '电话': 'phone', '类别': 'catalog', '状态': 'status', '性别': 'sex'}
CATALOG_ALIASES = {'公司业务员': 'company', 'company': 'company', '经销商业务员': 'dealer', 'dealer': 'dealer'}
STATUS_ALIASES = {'启用': True, '是': True, 'True': True, '1': True,
                  '停用': False, '否': False, 'False': False, '0': False}
SEX_ALIASES = {'男': 'M', 'M': 'M', '女': 'F', 'F': 'F'}


def _s(v):
    return '' if v is None else str(v).strip()


def salesperson_import(request):
    if request.method == 'POST':
        form = SalespersonImportForm(request.POST, request.FILES)
        if form.is_valid():
            return _do_import(request, form.cleaned_data['file'])
    else:
        form = SalespersonImportForm()
    return render(request, 'participation/salesperson_import.html', {'form': form})


def _do_import(request, file):
    try:
        wb = openpyxl.load_workbook(file, read_only=True, data_only=True)
    except Exception as e:
        messages.error(request, f'无法读取文件：{e}')
        return redirect('participation:salesperson_import')

    ws = wb.active
    rows = ws.iter_rows(values_only=True)
    headers = next(rows, None)
    if not headers:
        messages.error(request, '文件没有内容')
        return redirect('participation:salesperson_import')

    # 建立 字段 -> 列号
    col = {}
    for i, h in enumerate(headers):
        field = IMPORT_HEADERS.get(_s(h))
        if field:
            col[field] = i

    created, errors = 0, []
    for rowno, row in enumerate(rows, start=2):
        def cell(field):
            i = col.get(field)
            return _s(row[i]) if i is not None and i < len(row) else ''

        name = cell('name')
        if not name:
            continue  # 跳过空行

        obj = Salesperson(
            name=name,
            phone=cell('phone'),
            catalog=CATALOG_ALIASES.get(cell('catalog'), cell('catalog')),
            status=STATUS_ALIASES.get(cell('status'), True),
            sex=SEX_ALIASES.get(cell('sex'), ''),
        )
        try:
            obj.full_clean()     # 触发模型校验：手机号格式、choices、主键唯一 等
            obj.save()
            created += 1
        except ValidationError as e:
            errors.append(f'第 {rowno} 行：' + '；'.join(sum(e.message_dict.values(), [])))
        except Exception as e:
            errors.append(f'第 {rowno} 行：{e}')

    messages.success(request, f'导入完成，成功新增 {created} 条')
    for err in errors[:20]:
        messages.warning(request, err)
    if len(errors) > 20:
        messages.warning(request, f'……还有 {len(errors) - 20} 条错误未显示')
    return redirect('participation:salesperson_list')







