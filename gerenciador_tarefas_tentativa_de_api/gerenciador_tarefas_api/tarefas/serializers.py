from rest_framework import serializers
from .models import Tarefa, Categoria


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ["id", "nome"]


class TarefaSerializer(serializers.ModelSerializer):
    # Exibe o nome da categoria em vez de apenas o id (Desafio 01)
    categoria_nome = serializers.CharField(
        source="categoria.nome",
        read_only=True,
    )

    class Meta:
        model = Tarefa
        fields = [
            "id",
            "titulo",
            "descricao",
            "prioridade",
            "concluida",
            "categoria",
            "categoria_nome",
            "criada_em",
            "atualizada_em",
        ]
        read_only_fields = ["id", "criada_em", "atualizada_em", "categoria_nome"]

    # ── Validação de campo único ──────────────────────────────────────────────
    def validate_titulo(self, valor):
        """Título deve ter ao menos 3 caracteres."""
        if len(valor.strip()) < 3:
            raise serializers.ValidationError(
                "O título deve ter ao menos 3 caracteres."
            )
        return valor.strip()

    # ── Validação cruzada — Desafio 03 ────────────────────────────────────────
    def validate(self, dados):
        """
        Não permite criar tarefa com prioridade ALTA se já existem
        3 ou mais tarefas de alta prioridade não concluídas.
        """
        prioridade = dados.get("prioridade", "MED")
        concluida = dados.get("concluida", False)

        if prioridade == "HIGH" and not concluida:
            # Na edição, exclui a própria instância da contagem
            qs = Tarefa.objects.filter(prioridade="HIGH", concluida=False)
            if self.instance:
                qs = qs.exclude(pk=self.instance.pk)

            if qs.count() >= 3:
                raise serializers.ValidationError(
                    "Limite atingido: já existem 3 tarefas de alta prioridade "
                    "não concluídas. Conclua uma delas antes de criar outra."
                )

        return dados
