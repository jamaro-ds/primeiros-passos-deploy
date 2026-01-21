from django.shortcuts import render

from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

from .models import Sala
from .forms import SalaForm


class SalaListView(ListView):
    model = Sala
    template_name = "salas/list.html"
    context_object_name = "salas"
    paginate_by = 10


class SalaCreateView(CreateView):
    model = Sala
    form_class = SalaForm
    template_name = "salas/form.html"
    success_url = reverse_lazy("salas:list")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["titulo"] = "Nova sala"
        return ctx


class SalaUpdateView(UpdateView):
    model = Sala
    form_class = SalaForm
    template_name = "salas/form.html"
    success_url = reverse_lazy("salas:list")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["titulo"] = "Editar sala"
        return ctx


class SalaDeleteView(DeleteView):
    model = Sala
    template_name = "salas/confirm_delete.html"
    success_url = reverse_lazy("salas:list")

