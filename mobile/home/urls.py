from django import views
from django.contrib import admin
from django.urls import path
from django.urls import include
from . import views

urlpatterns = [
  path('add_phone',views.add_phone ,name='add_phone' ),
  path('add_user',views.add_user ,name='add_user' ),
  path('show_phones',views.show_phones ,name='show_phones' ),
  path('update_phone/<int:phone_id>/',views.update_phone ,name='update_phone' ),
  path('delete_phone/<int:phone_id>/',views.delete_phone ,name='delete_phone' ),
  path('add_brand',views.add_brand ,name='add_brand' ),
  path('show_user',views.show_user ,name='show_user' ),
  path('update_user/<int:user_id>/',views.update_user ,name='update_user' ),
  path('delete_user/<int:user_id>/',views.delete_user ,name='delete_user' ),
  path('add_address',views.add_address ,name='add_address' ),
  path('website',views.website,name='website'),
  path('add_version',views.add_version ,name='add_version' ),
  path('add_color',views.add_color ,name='add_color' ),
  path('in4/<int:phone_id>/', views.in4, name='in4'),
  path('register', views.register_view, name='register'),
  path('login', views.login_view, name='login'),
  path('logout', views.logout_view, name='logout'),
path('order/<int:phone_id>/', views.order_view, name='order_view'),
path('checkout/', views.checkout_page, name='checkout_page'),
path('history/', views.show_history, name='show_history'),
]