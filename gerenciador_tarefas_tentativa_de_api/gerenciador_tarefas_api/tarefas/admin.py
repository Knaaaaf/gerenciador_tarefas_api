from django.contrib import admin
from .models import Tarefa, Categoria


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("id", "nome")
    search_fields = ("nome",)


@admin.register(Tarefa)
class TarefaAdmin(admin.ModelAdmin):
    list_display = ("id", "titulo", "prioridade", "concluida", "categoria", "criada_em")
    list_filter = ("prioridade", "concluida", "categoria")
    search_fields = ("titulo", "descricao")
    list_editable = ("concluida",)
    date_hierarchy = "criada_em"
