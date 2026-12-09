from django.db import models
from django.conf import settings

# Create your models here.
class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class Statement(TimeStampedModel):
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='statements'
    )

    content = models.TextField()

    def __str__(self):
        return f'{self.author.username}: {self.content[:50]}'

class Vote(TimeStampedModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='votes'
    )

    statement = models.ForeignKey(
        Statement,
        on_delete=models.CASCADE,
        related_name='votes'
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'statement'],
                name='unique_vote_per_user_statement'
            )
        ]

    def __str__(self):
        return f'{self.user.username} voted on {self.statement.id}'