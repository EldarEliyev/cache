from rest_framework.views import APIView
from rest_framework.response import Response
from django.core.cache import cache
from .models import Electronic
from .serializers import ElectronicSerializer

class ElectronListAPI(APIView):
    def get(self, request):
        cache_key = "all_electronic"
        cached_data = cache.get(cache_key)

        if cached_data is not None:
            print("Melumat Redis-den geldi (Cache Hit!)")
            return Response(cached_data)
        
        print("Melumat Bazadan geldi (Cache Miss!)")
        electronics = Electronic.objects.all()
        serializer = ElectronicSerializer(electronics, many=True)

        # Məlumatı Redis-ə yazırıq
        cache.set(cache_key, serializer.data, timeout=60)

        return Response(serializer.data)