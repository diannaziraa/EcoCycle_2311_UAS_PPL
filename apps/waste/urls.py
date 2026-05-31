from django.urls import path
from . import views

app_name = 'waste'

urlpatterns = [
    path('', views.WasteIndexView.as_view(), name='index'),

    # kategori
    path('kategori/', views.WasteCategoryListView.as_view(), name='categories'),
    path('kategori/tambah/', views.WasteCategoryCreateView.as_view(), name='category_add'),
    path('kategori/<int:pk>/edit/', views.WasteCategoryUpdateView.as_view(), name='category_edit'),
    path('kategori/<int:pk>/hapus/', views.WasteCategoryDeleteView.as_view(), name='category_delete'),

    # transaksi
    path('transaksi/', views.WasteTransactionListView.as_view(), name='transactions'),

    # route lama
    path('transaksi/my/', views.TransactionCreateView.as_view(), name='transaction_add'),

    # route tambahan supaya template tidak error
    path('transaksi/tambah/', views.TransactionCreateView.as_view(), name='transaction_create'),

    path('transaksi/user/', views.WasteTransactionListView.as_view(), name='transactions_user'),
    path('transaksi/partner/', views.PartnerTransactionListView.as_view(), name='transactions_partner'),

    path('transaksi/<int:pk>/', views.WasteTransactionDetailView.as_view(), name='transaction_detail'),
    path('transaksi/<int:pk>/edit/', views.TransactionUpdateView.as_view(), name='transaction_edit'),
    path('transaksi/<int:pk>/hapus/', views.TransactionDeleteView.as_view(), name='transaction_delete'),
    path('transaksi/<int:pk>/status/', views.TransactionStatusUpdateView.as_view(), name='transaction_status'),
]