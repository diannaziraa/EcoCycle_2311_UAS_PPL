from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db import models
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import TemplateView
from django.apps import apps


class RoleRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    required_role = None

    def test_func(self):
        if self.request.user.is_superuser:
            return True
        return self.request.user.role == self.required_role

    def handle_no_permission(self):
        return redirect(reverse_lazy('accounts:login'))


class DashboardRedirectView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/index.html'

    def get(self, request, *args, **kwargs):
        if request.user.is_superuser or request.user.role == request.user.ADMIN:
            return redirect('dashboard:admin')
        if request.user.role == request.user.PARTNER:
            return redirect('dashboard:partner')
        return redirect('dashboard:user')


class UserDashboardView(RoleRequiredMixin, TemplateView):
    required_role = 'user'
    template_name = 'dashboard/user_dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        WasteTransaction = apps.get_model('waste', 'WasteTransaction')
        user_transactions = WasteTransaction.objects.filter(user=self.request.user)

        context['total_transactions'] = user_transactions.count()
        context['pending_transactions'] = user_transactions.filter(status=WasteTransaction.STATUS_PENDING).count()
        context['completed_transactions'] = user_transactions.filter(status=WasteTransaction.STATUS_COMPLETED).count()
        context['total_weight'] = user_transactions.aggregate(total=models.Sum('weight_kg'))['total'] or 0
        context['latest_transactions'] = user_transactions[:3]
        return context


class PartnerDashboardView(RoleRequiredMixin, TemplateView):
    required_role = 'partner'
    template_name = 'dashboard/partner_dashboard.html'


class AdminDashboardView(RoleRequiredMixin, TemplateView):
    required_role = 'admin'
    template_name = 'dashboard/admin_dashboard.html'
