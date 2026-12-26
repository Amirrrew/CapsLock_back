from rest_framework.routers import DefaultRouter
from portfolio_module.views import ProjectViewSet, SkillCategoryViewSet, CoursesViewSet, ProjectCapabilitiesViewSet

router = DefaultRouter()
router.register('projects' ,ProjectViewSet ,basename='projects')
router.register('skills' ,SkillCategoryViewSet)
router.register('courses' ,CoursesViewSet)
router.register('proj-cap' ,ProjectCapabilitiesViewSet)

urlpatterns = router.urls