from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response

class QuotesApiView(APIView):

    def get(self, request):
        quotes=[
            {
                "id": 1,
                "quote":"Everyone has two lives, the second one starts when they know they only have one",
            },
            {
                "id": 2,
                "quote":"Everyone is a loser until they win nfor the first time",
            },
            {
                "id": 3,
                "quote":"If you dont like to do anything , you can be good at it but you will never be better than the person who likes to do it"
            }
        ]

        return Response(quotes)
    
    