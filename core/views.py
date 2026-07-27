from django.shortcuts import render
from rest_framework.exceptions import NotFound
from rest_framework.response import Response
from rest_framework.views import APIView
from core.models import Telefon
from core.serializers import TelefonSerializer

# Create your views here.

class TelefonListCreateView(APIView):
    def get(self, request):
        telefonlar = Telefon.objects.all()
        serializer = TelefonSerializer(telefonlar, many=True)
        return Response(serializer.data)

    def post(self,request):
        serializer = TelefonSerializer(data=request.data)
        if serializer.is_valid():
            telefon = Telefon.objects.create(**serializer.validated_data)
            s = TelefonSerializer(telefon)
            return Response(s.data)
        else:
            return Response(serializer.errors, status=400)


class TelefonDetailView(APIView):
    def get(self, request, id):
        try:
            telefon = Telefon.objects.get(id=id)
        except Telefon.DoesNotExist:
            raise NotFound("Telefon topilmadi")
        serializer = TelefonSerializer(telefon)
        return Response(serializer.data)

    def put(self, request, id):
        try:
            telefon = Telefon.objects.get(id=id)
        except Telefon.DoesNotExist:
            raise NotFound("Telefon topilmadi")

        s = TelefonSerializer(data=request.data)

        if s.is_valid():
            telefon.nomi = s.validated_data['nomi']
            telefon.brend = s.validated_data['brend']
            telefon.narxi = s.validated_data['narxi']
            telefon.xotira = s.validated_data['xotira']
            telefon.save()

            return Response(TelefonSerializer(telefon).data)

        return Response(s.errors, status=400)

    def delete(self, request, id):
        try:
            telefon = Telefon.objects.get(id=id)
        except Telefon.DoesNotExist:
            raise NotFound("Telefon topilmadi")
        telefon.delete()
        return Response(status=204)