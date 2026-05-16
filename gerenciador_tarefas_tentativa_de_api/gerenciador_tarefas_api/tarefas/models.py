from django.db import models


class Categoria(models.Model):
    """Categoria para agrupar tarefas."""

    nome = models.CharField(max_length=80, unique=True)

    class Meta:
        verbose_name = "Categoria"
        verbose_name_plural = "Categorias"
        ordering = ["nome"]

    def __str__(self):
        return self.nome


class Tarefa(models.Model):
    """Tarefa principal do sistema."""

    PRIORIDADE_CHOICES = [
        ("LOW", "Baixa"),
        ("MED", "Média"),
        ("HIGH", "Alta"),
    ]

    titulo = models.CharField(max_length=120)
    descricao = models.TextField(blank=True)
    prioridade = models.CharField(
        max_length=4,
        choices=PRIORIDADE_CHOICES,
        default="MED",
    )
    concluida = models.BooleanField(default=False)
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="tarefas",
    )
    criada_em = models.DateTimeField(auto_now_add=True)
    atualizada_em = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Tarefa"
        verbose_name_plural = "Tarefas"
        ordering = ["-criada_em"]

    def __str__(self):
        return self.titulo
