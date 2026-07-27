from rest_framework import serializers

class TelefonSerializer(serializers. Serializer):
    id = serializers.IntegerField(read_only=True)
    nomi = serializers.CharField(max_length=200)
    brend = serializers.CharField(max_length=50)
    narxi = serializers.IntegerField()
    xotira = serializers.IntegerField()