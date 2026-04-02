from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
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
            
            # Send email notification
            try:
                if request.user.email:
                    send_mail(
                        f'RoadFix: Report Confirmation - {report.reference_number}',
                        f'''Hello {request.user.username},

Your road damage report has been received!

Reference Number: {report.reference_number}
Category: {report.get_category_display()}
Location: {report.location_lat}, {report.location_lng}
Status: {report.get_status_display()}

You can track your report at:
http://127.0.0.1:8000/reports/{report.pk}/

Thank you for helping improve our community!

- RoadFix Team''',
                        'noreply@roadfix.gov.za',
                        [request.user.email],
                        fail_silently=True,
                    )
            except:
                pass  # Don't crash if email fails
            
            messages.success(request, f'Report submitted! Reference: {report.reference_number}')
            return redirect('reports:report_detail', pk=report.pk)
        else:
            messages.error(request, 'Please fix the errors below.')
    else:
        form = IssueReportForm()
    
    return render(request, 'reports/report_form.html', {'form': form})

@login_required
def report_detail(request, pk):
    report = get_object_or_404(IssueReport, pk=pk, submitted_by=request.user)
    return render(request, 'reports/report_detail.html', {'report': report})

@login_required
def update_status(request, pk):
    report = get_object_or_404(IssueReport, pk=pk)
    
    # Only allow staff/admin to update status
    if not request.user.is_staff:
        messages.error(request, 'You do not have permission to update status.')
        return redirect('reports:report_detail', pk=report.pk)
    
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in dict(IssueReport.STATUS_CHOICES):
            old_status = report.status
            report.status = new_status
            report.save()
            
            # Send email on status change
            try:
                if report.submitted_by.email:
                    send_mail(
                        f'RoadFix: Status Update - {report.reference_number}',
                        f'''Hello {report.submitted_by.username},

Your report has been updated!

Reference: {report.reference_number}
Old Status: {dict(IssueReport.STATUS_CHOICES).get(old_status, old_status)}
New Status: {dict(IssueReport.STATUS_CHOICES).get(new_status, new_status)}

Track your report at:
http://127.0.0.1:8000/reports/{report.pk}/

- RoadFix Team''',
                        'noreply@roadfix.gov.za',
                        [report.submitted_by.email],
                        fail_silently=True,
                    )
            except:
                pass
            
            messages.success(request, f'Status updated to {report.get_status_display()}')
        else:
            messages.error(request, 'Invalid status.')
    
    return redirect('reports:report_detail', pk=report.pk)