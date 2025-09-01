from rest_framework import serializers
from .models import Question, Choice

class ChoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Choice
        fields = ['id', 'choice_text', 'is_correct']
    
class QuestionSerializer(serializers.ModelSerializer):
    choices = ChoiceSerializer(many=True, required=False)
    
    class Meta:
        model = Question
        fields = ['id', 'title', 'question_text', 'question_type', 'choices', 'created_at', 'updated_at', 'is_active']
        read_only_fields = ['created_at', 'updated_at']
  
    def create(self, validated_data):
        choices_data = validated_data.pop('choices', [])
        question = Question.objects.create(**validated_data)
        
        for choice_data in choices_data:
            Choice.objects.create(question=question, **choice_data)
            
        return question
    
    def update(self, instance, validated_data):
        choices_data = validated_data.pop('choices', [])
        
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        
        if choices_data:
            instance.choices.all().delete()
            for choice_data in choices_data:
                Choice.objects.create(question=instance, **choice_data)
        return instance
  
    def validate(self, data):
        # Only validate if question_type is multiple_choice AND choices are provided
        if data.get('question_type') == 'multiple_choice':
            choices_data = data.get('choices', [])
            
            # If choices are provided in the request, validate them
            if choices_data:
                if len(choices_data) != 4:
                    raise serializers.ValidationError("Multiple choice questions must have exactly 4 choices.")
                
                correct_choices = sum(1 for choice in choices_data if choice.get('is_correct', False))
                
                if correct_choices != 1:
                    raise serializers.ValidationError("There must be exactly one correct choice for multiple choice questions.")
            
            # If no choices are provided, that's okay - they can be added later
        return data