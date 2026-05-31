from django.views.generic import TemplateView


class HomeView(TemplateView):
    template_name = 'core/home.html'


class AboutView(TemplateView):
    template_name = 'core/about.html'


class HowItWorksView(TemplateView):
    template_name = 'core/how_it_works.html'


class FAQView(TemplateView):
    template_name = 'core/faq.html'


class ContactView(TemplateView):
    template_name = 'core/contact.html'


class StatisticsView(TemplateView):
    template_name = 'core/statistics.html'
