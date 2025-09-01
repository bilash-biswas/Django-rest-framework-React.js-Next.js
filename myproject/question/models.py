from django.db import models
from django.core.exceptions import ValidationError

class Question(models.Model):
  QUESTION_TYPES = [
    ('text', 'Text Answer'),
    ('multiple_choice', 'Multiple Choice'),
    ('boolean', 'True/False')
  ]
  
  title = models.CharField(max_length=255)
  question_text = models.TextField()
  question_type = models.CharField(max_length=20, choices=QUESTION_TYPES, default='multiple_choice')
  created_at = models.DateTimeField(auto_now_add=True)
  updated_at = models.DateTimeField(auto_now=True)
  is_active = models.BooleanField(default=True)
  
  def __str__(self):
    return f"{self.title} ({self.get_question_type_display()})"
  
  def clean(self):
    super().clean()
    
    if self.pk and self.question_type == 'multiple_choice':
      if self.choices.count() != 4:
        raise ValidationError("Multiple choice questions must have exactly 4 choices.")
      
      correct_choices = self.choices.filter(is_correct=True).count()
      if correct_choices != 1:
        raise ValidationError("There must be exactly one correct choice for multiple choice questions.")
      
class Choice(models.Model):
  question = models.ForeignKey(Question, related_name='choices', on_delete=models.CASCADE)
  choice_text = models.CharField(max_length=200)
  is_correct = models.BooleanField(default=False)
  
  def __str__(self):
    return f"{self.choice_text} - {'✓ Correct' if self.is_correct else '✗ Incorrect'}"
  
  class Meta:
    ordering = ['id']