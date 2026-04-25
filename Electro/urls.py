"""
URL configuration for Electro project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.contrib import admin
from django.urls import path
from myapp import views
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.index),
    path('seller_register/', views.seller_register, name='seller_register'),
    path('user_register/', views.user_reg, name='user_register'),
    path('login_view/', views.login_view, name='login_view'),
    

    ##############ADMIN##############
    path('admin_home/', views.admin_home, name='admin_home'),
    path('admin_view_users/', views.admin_view_users, name='admin_view_users'),
    path('admin_view_sellers/', views.admin_view_sellers, name='admin_view_sellers'),
    path('admin_view_products/', views.admin_view_products, name='admin_view_products'),
    path('admin_view_orders/', views.admin_view_orders, name='admin_view_orders'),

    ######SELLER##########
    path('seller_home/', views.seller_home, name='seller_home'),
    path('add_product/', views.add_product, name='add_product'),
    path('predict_price/', views.predict_price, name='predict_price'),
    path('seller_products/', views.seller_products, name='seller_products'),



    ##############USER###########
    path('user_home/', views.user_home, name='user_home'),
    path('user_view_products/', views.user_view_products, name='user_view_products'),
    path('product_detail/<int:product_id>/', views.product_detail, name='product_detail'),
    path('wishlist/', views.view_wishlist, name='view_wishlist'),
    path('add_to_wishlist/<int:product_id>/', views.add_to_wishlist, name='add_to_wishlist'),
    path('remove_from_wishlist/<int:product_id>/', views.remove_from_wishlist, name='remove_from_wishlist'),
    path('is_in_wishlist/<int:product_id>/', views.is_in_wishlist, name='is_in_wishlist'),
    path('send_purchase_request/<int:product_id>/', views.send_purchase_request, name='send_purchase_request'),
    path('my_purchase_requests/', views.view_purchase_requests, name='view_purchase_requests'),
    path('cancel_purchase_request/<int:request_id>/', views.cancel_purchase_request, name='cancel_purchase_request'),

    path('approved_requests/', views.customer_approved_requests, name='approved_requests'),
    path('payment_page/<int:request_id>/', views.payment_page, name='payment_page'),
    path('seller_orders/', views.seller_orders, name='seller_orders'),
    path('mark-delivered/<int:order_id>/', views.mark_as_delivered, name='mark_delivered'),
    # path('mark-delivered/<int:order_id>/', views.mark_as_delivered, name='mark_delivered'),
    
    ##############SELLER PURCHASE REQUESTS###########
    path('seller_purchase_requests/', views.seller_purchase_requests, name='seller_purchase_requests'),
    path('update_purchase_request/<int:request_id>/', views.update_purchase_request, name='update_purchase_request'),
    path('delete_product/<int:product_id>/', views.delete_product, name='delete_product'),
    # path("chat/<int:product_id>/<int:user_id>/", views.chat_page, name="chat_page"),

    # path("send-message/", views.send_message, name="send_message"),

    # path("get-messages/<int:product_id>/<int:user_id>/", views.get_messages, name="get_messages"),

    path('chat/<int:product_id>/', views.customer_chat, name='customer_chat'),
    path('seller/chat/', views.seller_chat_list, name='seller_chat_list'),
    # path('seller/chat/<int:room_id>/', views.seller_chat, name='seller_chat'),
    path('send_message/<int:room_id>/', views.send_message, name='send_message'),
    path('seller_chat/<int:product_id>/<int:customer_id>/', views.seller_chat, name='seller_chat'),
    path('toggle_seller_status/<int:user_id>/', views.toggle_seller_status, name='toggle_seller_status'),
    # path('get-mobile-dropdown/', views.get_mobile_dropdown, name='get_mobile_dropdown'),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

    # Seller delete product
    
