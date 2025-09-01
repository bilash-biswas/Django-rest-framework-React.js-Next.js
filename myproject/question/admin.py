from django.contrib import admin
from django import forms
from .models import Question, Choice

class ChoiceFormSet(forms.BaseInlineFormSet):
  def clean(self):
    super().clean()
    
    if len(self.forms) != 4:
      raise forms.ValidationError("Multiple choice questions must have exactly 4 choices.")
    
    correct_count = sum(1 for form in self.forms if form.cleaned_data.get('is_correct', False))
    
    if correct_count != 1:
      raise forms.ValidationError("There must be exactly one correct choice.")
    
class ChoiceInline(admin.TabularInline):
  model = Choice
  formset = ChoiceFormSet
  extra = 4
  max_num = 4
  
@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
  list_display = ['title', 'question_type', 'is_active', 'created_at']
  list_filter = ['question_type', 'is_active', 'created_at']
  search_fields = ['title', 'question_text']
  list_editable = ['is_active']
  
  def get_inlines(self, request, obj=None):
    if obj and obj.question_type == 'multiple_choice':
      return [ChoiceInline]
    return []
  
  def save_model(self, request, obj, form, change):
    super().save_model(request, obj, form, change)

    if obj.question_type == 'multiple_choice' and not change:
      for i in range(4):
        Choice.objects.create(
          question = obj,
          choice_text = f"Choice {i+1}",
          is_correct = (i == 0)
        )
  
  
@admin.register(Choice)
class ChoiceAdmin(admin.ModelAdmin):
  list_display = ['choice_text', 'question', 'is_correct', 'get_question_type']
  list_filter = ['is_correct', 'question__question_type']
  search_fields = ['choice_text', 'question__title']
  
  def get_question_type(self, obj):
    return obj.question.get_question_type_display()
  get_question_type.short_description = 'Question Type'
