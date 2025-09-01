from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Question, Choice
from .serializers import QuestionSerializer, ChoiceSerializer


@api_view(['GET', 'POST'])
def question_list(request):
  if request.method == 'GET':
    questions = Question.objects.filter(is_active=True)
    serializer = QuestionSerializer(questions, many=True)
    return Response(serializer.data)
  
  elif request.method == 'POST':
    serializer = QuestionSerializer(data=request.data)
    if serializer.is_valid():
      serializer.save()
      return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
  
@api_view(['GET', 'PUT', 'DELETE'])
def question_detail(request, pk):
  try:
    question = Question.objects.get(pk=pk, is_active=True)
  except Question.DoesNotExist:
    return Response(status=status.HTTP_404_NOT_FOUND)
  
  if request.method == 'GET':
    serializer = QuestionSerializer(question)
    return Response(serializer.data)
  
  elif request.method == 'PUT':
    serializer = QuestionSerializer(question, data=request.data)
    if serializer.is_valid():
      serializer.save()
      return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
  
  elif request.method == 'DELETE':
    question.is_active = False
    question.save()
    return Response(status=status.HTTP_204_NO_CONTENT)
  
@api_view(['GET'])
def question_choices(request, pk):
  try:
    question = Question.objects.get(pk=pk, is_active=True)
  except Question.DoesNotExist:
    return Response(status=status.HTTP_404_NOT_FOUND)
  
  choices = question.choices.all()
  serializer = ChoiceSerializer(choices, many=True)
  return Response(serializer.data)