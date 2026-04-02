from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import IssueReport
from django import forms

class IssueReportForm(forms.ModelForm):
    class Meta:
        model = IssueReport
        fields = ['category', 'description', 'location_lat', 'location_lng', 'photo']
        widgets = {
            'category': forms.RadioSelect(),
            'description': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Optional: Add details...'}),
            'location_lat': forms.HiddenInput(),
            'location_lng': forms.HiddenInput(),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['photo'].required = False
        self.fields['description'].required = False

@login_required
def report_list(request):
    reports = IssueReport.objects.filter(submitted_by=request.user)
    return render(request, 'reports/report_list.html', {'reports': reports})

@login_required
def report_create(request):
    if request.method == 'POST':
        form = IssueReportForm(request.POST, request.FILES)
        if form.is_valid():
            report = form.save(commit=False)
            report.submitted_by = request.user
            report.save()
            messages.success(request, f'Report submitted! Reference: {report.reference_number}')
            return redirect('reports:report_detail', pk=report.pk)
    else:
        form = IssueReportForm()
    return render(request, 'reports/report_form.html', {'form': form})

@login_required
def report_detail(request, pk):
    report = get_object_or_404(IssueReport, pk=pk, submitted_by=request.user)
    return render(request, 'reports/report_detail.html', {'report': report})