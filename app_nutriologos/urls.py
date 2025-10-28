from django.urls import path
from . import views

app_name = 'app_nutriologos'

urlpatterns = [
    # --- NUTRIÓLOGOS ---
    path('', views.listar_nutriologos, name='listar_nutriologos'),
    path('nutriologo/<int:nutriologo_id>/', views.detalle_nutriologo, name='detalle_nutriologo'),
    path('crear/', views.crear_nutriologo, name='crear_nutriologo'),
    path('editar/<int:nutriologo_id>/', views.editar_nutriologo, name='editar_nutriologo'),
    path('borrar/<int:nutriologo_id>/', views.borrar_nutriologo, name='borrar_nutriologo'),

    # --- RECETAS ---
    path('nutriologo/<int:nutriologo_id>/crear-receta/', views.crear_receta, name='crear_receta'),
    path('nutriologo/<int:nutriologo_id>/receta/<int:receta_id>/editar/', views.editar_receta, name='editar_receta'),
    path('nutriologo/<int:nutriologo_id>/receta/<int:receta_id>/borrar/', views.borrar_receta, name='borrar_receta'),
]
