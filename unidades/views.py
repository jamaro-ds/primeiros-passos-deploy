from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

from .models import Unidade
from .forms import UnidadeForm


class UnidadeListView(ListView):
    model = Unidade
    template_name = "unidades/list.html"
    context_object_name = "unidades"
    paginate_by = 10


class UnidadeCreateView(CreateView):
    model = Unidade
    form_class = UnidadeForm
    template_name = "unidades/form.html"
    success_url = reverse_lazy("unidades:list")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["titulo"] = "Nova unidade"
        return ctx


class UnidadeUpdateView(UpdateView):
    model = Unidade
    form_class = UnidadeForm
    template_name = "unidades/form.html"
    success_url = reverse_lazy("unidades:list")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["titulo"] = "Editar unidade"
        return ctx


class UnidadeDeleteView(DeleteView):
    model = Unidade
    template_name = "unidades/confirm_delete.html"
    success_url = reverse_lazy("unidades:list")

    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAuthenticated()]
