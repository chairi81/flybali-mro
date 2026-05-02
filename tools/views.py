from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
import io
from django.contrib import messages
import pandas as pd
from datetime import datetime
from .models import SpecialTool
from .forms import SpecialToolForm, XLSImportForm

@login_required
def tool_list(request):
    tools = SpecialTool.objects.all()
    return render(request, 'tools/tool_list.html', {'tools': tools})

@login_required
def tool_create(request):
    if request.method == 'POST':
        form = SpecialToolForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Tool successfully added!")
            return redirect('tool_list')
    else:
        form = SpecialToolForm()
    return render(request, 'tools/tool_form.html', {'form': form})

@login_required
def tool_import(request):
    if request.method == 'POST':
        form = XLSImportForm(request.POST, request.FILES)
        if form.is_valid():
            excel_file = request.FILES['xls_file']
            try:
                df = pd.read_excel(excel_file)
                import_count = 0
                for index, row in df.iterrows():
                    # Create or update, assuming 'serial_number' is unique
                    # Need to parse dates properly if needed
                    # Warning: The column names in the user's XLS must match our index/names
                    # E.g. Name, Part Number, Serial Number, Last Calibrated, Next Due Date
                    SpecialTool.objects.update_or_create(
                        serial_number=str(row.get('Serial Number', row.get('serial_number', ''))),
                        defaults={
                            'name': str(row.get('Name', row.get('name', ''))),
                            'part_number': str(row.get('Part Number', row.get('part_number', ''))),
                            'last_calibrated': pd.to_datetime(row.get('Last Calibrated', row.get('last_calibrated', datetime.now()))).date(),
                            'next_due_date': pd.to_datetime(row.get('Next Due Date', row.get('next_due_date', datetime.now()))).date()
                        }
                    )
                    import_count += 1
                messages.success(request, f"Successfully imported {import_count} tools.")
                return redirect('tool_list')
            except Exception as e:
                messages.error(request, f"Error processing file: {str(e)}")
    else:
        form = XLSImportForm()
    return render(request, 'tools/tool_import.html', {'form': form})

@login_required
def tool_edit(request, pk):
    tool = get_object_or_404(SpecialTool, pk=pk)
    if request.method == 'POST':
        form = SpecialToolForm(request.POST, request.FILES, instance=tool)
        if form.is_valid():
            form.save()
            messages.success(request, "Tool successfully updated!")
            return redirect('tool_list')
    else:
        form = SpecialToolForm(instance=tool)
    return render(request, 'tools/tool_form.html', {'form': form})

@login_required
def tool_delete(request, pk):
    tool = get_object_or_404(SpecialTool, pk=pk)
    if request.method == 'POST':
        tool.delete()
        messages.success(request, "Tool deleted successfully!")
        return redirect('tool_list')
    # If accessed via GET, redirect to list
    return redirect('tool_list')

@login_required
def tool_export_xls(request):
    tools = SpecialTool.objects.all()
    data = []
    for t in tools:
        data.append({
            'Name': t.name,
            'Part Number': t.part_number,
            'Serial Number': t.serial_number,
            'Last Calibrated': t.last_calibrated.strftime('%Y-%m-%d') if t.last_calibrated else '',
            'Next Due Date': t.next_due_date.strftime('%Y-%m-%d') if t.next_due_date else '',
            'Status': 'Serviceable'
        })
    df = pd.DataFrame(data)
    
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Special Tools')
    
    output.seek(0)
    response = HttpResponse(output.read(), content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename="special_tools.xlsx"'
    return response
