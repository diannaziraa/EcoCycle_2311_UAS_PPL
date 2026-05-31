from django.views.generic import DetailView, ListView
from .models import PartnerProfile


class PartnerListView(ListView):
    model = PartnerProfile
    template_name = 'partners/index.html'
    context_object_name = 'partners'


class PartnerDetailView(DetailView):
    model = PartnerProfile
    template_name = 'partners/detail.html'
    context_object_name = 'partner'
