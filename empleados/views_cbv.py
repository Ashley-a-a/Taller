from django.urls import reverse_lazy
from django.views.generic import ListView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from .models import Cargo, Empleado
from .forms import CargoForm, EmpleadoForm


# ---------- CARGO ----------

class CargoListView(ListView):
    model = Cargo
    template_name = 'cargo_list_cbv.html'
    context_object_name = 'cargos'


class CargoCreateView(CreateView):
    model = Cargo
    form_class = CargoForm
    template_name = 'cargo_form_cbv.html'
    success_url = reverse_lazy('cargo_list_cbv')


class CargoUpdateView(UpdateView):
    model = Cargo
    form_class = CargoForm
    template_name = 'cargo_form_cbv.html'
    success_url = reverse_lazy('cargo_list_cbv')


class CargoDeleteView(DeleteView):
    model = Cargo
    template_name = 'cargo_confirm_delete.html'
    success_url = reverse_lazy('cargo_list_cbv')


# ---------- EMPLEADO ----------

class EmpleadoListView(ListView):
    model = Empleado
    template_name = 'empleado_list_cbv.html'
    context_object_name = 'empleados'

    def get_queryset(self):
        return Empleado.objects.select_related('cargo').all()


class EmpleadoCreateView(CreateView):
    model = Empleado
    form_class = EmpleadoForm
    template_name = 'empleado_form_cbv.html'
    success_url = reverse_lazy('empleado_list_cbv')


class EmpleadoUpdateView(UpdateView):
    model = Empleado
    form_class = EmpleadoForm
    template_name = 'empleado_form_cbv.html'
    success_url = reverse_lazy('empleado_list_cbv')


class EmpleadoDeleteView(DeleteView):
    model = Empleado
    template_name = 'empleado_confirm_delete.html'
    success_url = reverse_lazy('empleado_list_cbv')