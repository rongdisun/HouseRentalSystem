from django.urls import path
from . import views
app_name = "rental"

urlpatterns = [
    path('', views.index, name='index'),
    path('my_favorites/', views.UserFavoriteListView.as_view(), name='favorite_list'),
    path('search/', views.SearchPropertyListView.as_view(), name='property_search'),
    path('property/<int:pk>/', views.PropertyDetailView.as_view(), name='property_detail'),
    path('communities/', views.CommunityListView.as_view(), name='community_list'),
    path('community/<community_id>/', views.CommunityPropertyListView.as_view(), name='community_detail'),
    path('all_property_list/', views.AllPropertyListView.as_view(), name='all_property_list'),
    path('review/<int:property_id>/', views.submit_review, name='submit_review'),
    path('toggle_favorite/<property_id>', views.toggle_favorite, name='toggle_favorite'),
    path('book_property/<property_id>', views.book_property, name='book_property'),
    path('landlord_contract_list/', views.LandlordContractListView.as_view(), name='landlord_contract_list'),
    path('landlord_contract_action/<contract_id>', views.landlord_contract_action, name='landlord_contract_action'),
    path('tenant_contract_list/', views.TenantContractListView.as_view(), name='tenant_contract_list'),
    path('create_property/', views.create_property, name='create_property'),
    path('update_property/<pk>', views.update_property, name='update_property'),
    path('my_property/', views.MyPropertyListView.as_view(), name='my_property'),
    path('landlord_contract_detail/<int:contract_id>/', views.landlord_contract_detail, name='landlord_contract_detail'),
    path('tenant_contract_detail/<int:contract_id>/', views.tenant_contract_detail, name='tenant_contract_detail'),
    path('contracts/upload/<int:contract_id>/', views.upload_contract_file, name='upload_contract_file'),


]
