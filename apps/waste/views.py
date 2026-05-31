from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    TemplateView,
    UpdateView,
)

from .forms import WasteCategoryForm, WasteTransactionForm, TransactionStatusForm
from .models import WasteCategory, WasteTransaction


class AdminRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    login_url = '/accounts/login/'
    raise_exception = False

    def test_func(self):
        user = self.request.user
        return user.is_superuser or getattr(user, 'role', None) == 'admin'

    def handle_no_permission(self):
        return super().handle_no_permission()


class WasteIndexView(TemplateView):
    template_name = 'waste/index.html'


class WasteCategoryListView(ListView):
    model = WasteCategory
    template_name = 'waste/categories.html'
    context_object_name = 'categories'


class WasteCategoryCreateView(AdminRequiredMixin, CreateView):
    model = WasteCategory
    form_class = WasteCategoryForm
    template_name = 'waste/category_form.html'
    success_url = reverse_lazy('waste:categories')


class WasteCategoryUpdateView(AdminRequiredMixin, UpdateView):
    model = WasteCategory
    form_class = WasteCategoryForm
    template_name = 'waste/category_form.html'
    success_url = reverse_lazy('waste:categories')


class WasteCategoryDeleteView(AdminRequiredMixin, DeleteView):
    model = WasteCategory
    template_name = 'waste/category_confirm_delete.html'
    success_url = reverse_lazy('waste:categories')


class WasteTransactionListView(ListView):
    model = WasteTransaction
    template_name = 'waste/transactions.html'
    context_object_name = 'transactions'


class WasteTransactionDetailView(DetailView):
    model = WasteTransaction
    template_name = 'waste/transaction_detail.html'
    context_object_name = 'transaction'


class TransactionCreateView(LoginRequiredMixin, CreateView):
    model = WasteTransaction
    form_class = WasteTransactionForm
    template_name = 'waste/transaction_form.html'
    success_url = reverse_lazy('waste:transactions')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class TransactionUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = WasteTransaction
    form_class = WasteTransactionForm
    template_name = 'waste/transaction_form.html'
    success_url = reverse_lazy('waste:transactions')

    def test_func(self):
        obj = self.get_object()
        return self.request.user == obj.user or self.request.user.is_superuser


class TransactionDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = WasteTransaction
    template_name = 'waste/transaction_confirm_delete.html'
    success_url = reverse_lazy('waste:transactions')

    def test_func(self):
        obj = self.get_object()
        return self.request.user == obj.user or self.request.user.is_superuser


class PartnerRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        user = self.request.user
        return user.is_superuser or getattr(user, 'role', None) == 'partner'


class PartnerTransactionListView(PartnerRequiredMixin, ListView):
    model = WasteTransaction
    template_name = 'waste/transactions_partner.html'
    context_object_name = 'transactions'

    def get_queryset(self):
        try:
            profile = self.request.user.partner_profile
            return WasteTransaction.objects.filter(partner=profile)
        except Exception:
            return WasteTransaction.objects.none()


class TransactionStatusUpdateView(PartnerRequiredMixin, UpdateView):
    model = WasteTransaction
    form_class = TransactionStatusForm
    template_name = 'waste/transaction_status_form.html'
    success_url = reverse_lazy('waste:transactions_partner')

    def get_queryset(self):
        qs = super().get_queryset()
        try:
            profile = self.request.user.partner_profile
            return qs.filter(partner=profile)
        except Exception:
            return qs.none()