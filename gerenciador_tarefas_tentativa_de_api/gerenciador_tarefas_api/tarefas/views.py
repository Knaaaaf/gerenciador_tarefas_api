from django.utils import timezone
from datetime import timedelta

from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend

from .models import Tarefa, Categoria
from .serializers import TarefaSerializer, CategoriaSerializer


class CategoriaViewSet(viewsets.ModelViewSet):
    """
    CRUD completo de categorias.

    list:   GET  /api/categorias/
    create: POST /api/categorias/
    ...
    """

    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["nome"]
    ordering_fields = ["nome"]
    ordering = ["nome"]


class TarefaViewSet(viewsets.ModelViewSet):
    """
    CRUD completo de tarefas com ações customizadas.

    Endpoints padrão gerados pelo Router:
      GET    /api/tarefas/              → lista todas
      POST   /api/tarefas/              → cria nova
      GET    /api/tarefas/{id}/         → detalha uma
      PUT    /api/tarefas/{id}/         → atualiza tudo
      PATCH  /api/tarefas/{id}/         → atualiza parcialmente
      DELETE /api/tarefas/{id}/         → exclui

    Ações customizadas:
      POST /api/tarefas/{id}/concluir/  → marca como concluída
      GET  /api/tarefas/atrasadas/      → lista tarefas atrasadas (Desafio 02)
    """

    queryset = Tarefa.objects.select_related("categoria").all()
    serializer_class = TarefaSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]

    # Filtros exatos por campo
    filterset_fields = ["prioridade", "concluida", "categoria"]

    # Busca textual: GET /api/tarefas/?search=django
    search_fields = ["titulo", "descricao"]

    # Ordenação: GET /api/tarefas/?ordering=-criada_em
    ordering_fields = ["criada_em", "prioridade", "titulo"]
    ordering = ["-criada_em"]

    # ── Ação: marcar como concluída ───────────────────────────────────────────
    @action(detail=True, methods=["post"], url_path="concluir")
    def concluir(self, request, pk=None):
        """
        Marca a tarefa como concluída.

        POST /api/tarefas/{id}/concluir/
        Retorna: 200 OK com status e id da tarefa.
        """
        tarefa = self.get_object()

        if tarefa.concluida:
            return Response(
                {"detalhe": "Esta tarefa já está concluída.", "id": tarefa.id},
                status=status.HTTP_200_OK,
            )

        tarefa.concluida = True
        tarefa.save()
        return Response(
            {"status": "tarefa concluída com sucesso", "id": tarefa.id},
            status=status.HTTP_200_OK,
        )

    # ── Ação: listar tarefas atrasadas — Desafio 02 ───────────────────────────
    @action(detail=False, methods=["get"], url_path="atrasadas")
    def atrasadas(self, request):
        """
        Retorna tarefas não concluídas criadas há mais de 7 dias.

        GET /api/tarefas/atrasadas/
        Retorna: 200 OK com lista de tarefas atrasadas.
        """
        limite = timezone.now() - timedelta(days=7)
        qs = Tarefa.objects.filter(
            concluida=False,
            criada_em__lt=limite,
        ).select_related("categoria")

        serializer = self.get_serializer(qs, many=True)
        return Response(
            {
                "total": qs.count(),
                "tarefas": serializer.data,
            }
        )
