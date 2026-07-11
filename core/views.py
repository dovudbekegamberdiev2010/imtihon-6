from django.shortcuts import render
from django.views.generic import ListView , UpdateView , DeleteView , DetailView ,  CreateView
from .models import Uy 
from .forms import UyForm
from django.urls import reverse_lazy
from django.db.models import Q
# Create your views here.


class UyListView(ListView):
    model = Uy
    template_name = "index.html"
    context_object_name = 'uylar'

    def get_queryset(self):
        queryset =  super().get_queryset()
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(nomi__icontains = query) | Q(manzili__icontains = query)
            )
        return queryset
    

class UyDetailView(DetailView):
    model = Uy
    template_name = "uy_detail.html"
    context_object_name = 'uy'


class UyCreateView(CreateView):
    model = Uy
    form_class = UyForm
    success_url = reverse_lazy('home')
    template_name = "uy_create.html"


class UyUpdateView(UpdateView):
    model = Uy
    form_class = UyForm
    success_url = reverse_lazy('home')
    template_name = "uy_update.html"

class UyDeleteView(DeleteView):
    model = Uy
    success_url = reverse_lazy('home')
    template_name = "uy_delete.html"
