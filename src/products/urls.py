from rest_framework.routers import SimpleRouter

from products.views.api import CategoryViewSet, ProductViewSet, TagViewSet

router = SimpleRouter()
router.register("products", ProductViewSet)
router.register("categories", CategoryViewSet)
router.register("tags", TagViewSet)

urlpatterns = router.urls
