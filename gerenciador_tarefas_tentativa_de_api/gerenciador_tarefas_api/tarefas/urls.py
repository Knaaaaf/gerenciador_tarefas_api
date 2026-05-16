from rest_framework.routers import DefaultRouter
from .views import TarefaViewSet, CategoriaViewSet

router = DefaultRouter()
router.register(r"tarefas", TarefaViewSet, basename="tarefa")
router.register(r"categorias", CategoriaViewSet, basename="categoria")

urlpatterns = router.urls
