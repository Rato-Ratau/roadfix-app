class StatusHistory(models.Model):
    report = models.ForeignKey(IssueReport, on_delete=models.CASCADE, related_name='status_history')
    status = models.CharField(max_length=20, choices=IssueReport.STATUS_CHOICES)
    changed_at = models.DateTimeField(auto_now_add=True)
    changed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    notes = models.TextField(blank=True)
    
    def __str__(self):
        return f"{self.report.reference_number} - {self.status} at {self.changed_at}"