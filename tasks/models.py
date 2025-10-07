from django.db import models

STATUS_CHOICES = [
    ('Backlog', 'Backlog'),
    ('Started', 'Started'),
    ('In Progress', 'In Progress'),
    ('Done', 'Done'),
]

class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Backlog')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
