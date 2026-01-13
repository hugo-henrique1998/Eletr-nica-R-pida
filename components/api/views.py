from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from django.db.models import Q

from components.models import Componente
from components.api.serializers import ComponenteSerializer

from rest_framework.generics import ListCreateAPIView
from rest_framework.permissions import IsAuthenticated


from rest_framework.decorators import api_view
from rest_framework import status
from django.shortcuts import get_object_or_404

class ComponenteListCreateAPIView(ListCreateAPIView):
    queryset = Componente.objects.all()
    serializer_class = ComponenteSerializer
    permission_classes = [IsAuthenticated]

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def componente_search_api(request):
    query = request.GET.get('q', '')

    if not query:
        return Response([])

    componentes = Componente.objects.filter(
        Q(nome__icontains=query) |
        Q(descricao__icontains=query) |
        Q(localizacao__icontains=query)
    )

    serializer = ComponenteSerializer(componentes, many=True)
    return Response(serializer.data)

@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def componente_update_stock_api(request, pk):
    componente = get_object_or_404(Componente, pk=pk)

    quantidade = request.data.get('quantidade')

    if quantidade is None:
        return Response(
            {'error': 'Campo quantidade é obrigatório'},
            status=status.HTTP_400_BAD_REQUEST
        )

    componente.quantidade = quantidade
    componente.save()

    serializer = ComponenteSerializer(componente)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard_api(request):
    data = {
        "mais_pesquisados": ComponenteSerializer(
            Componente.objects.order_by('-total_buscas')[:10],
            many=True
        ).data,
        "estoque_critico": ComponenteSerializer(
            Componente.objects.filter(quantidade__lte=2),
            many=True
        ).data,
        "nunca_buscados": ComponenteSerializer(
            Componente.objects.filter(total_buscas=0),
            many=True
        ).data,
    }

    return Response(data)