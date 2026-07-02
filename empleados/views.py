from django.shortcuts import render, redirect, get_object_or_404
from .models import Cargo, Empleado
from .forms import CargoForm, EmpleadoForm


# ---------- CARGO ----------

def cargo_list(request):
    cargos = Cargo.objects.all()
    return render(request, 'cargo_list.html', {'cargos': cargos})


def cargo_create(request):
    if request.method == 'GET':
        return render(request, 'cargo_form.html', {'form': CargoForm})
    else:
        try:
            form = CargoForm(request.POST)
            form.save()
            return redirect('cargo_list')
        except ValueError:
            return render(request, 'cargo_form.html', {
                'form': CargoForm, 'error': 'Datos inválidos'
            })


def cargo_update(request, cargo_id):
    cargo = get_object_or_404(Cargo, pk=cargo_id)
    if request.method == 'GET':
        form = CargoForm(instance=cargo)
        return render(request, 'cargo_form.html', {'form': form, 'cargo': cargo})
    else:
        try:
            form = CargoForm(request.POST, instance=cargo)
            form.save()
            return redirect('cargo_list')
        except ValueError:
            return render(request, 'cargo_form.html', {
                'form': form, 'cargo': cargo, 'error': 'Error al actualizar'
            })


def cargo_delete(request, cargo_id):
    cargo = get_object_or_404(Cargo, pk=cargo_id)
    if request.method == 'POST':
        cargo.delete()
        return redirect('cargo_list')


# ---------- EMPLEADO ----------

def empleado_list(request):
    empleados = Empleado.objects.select_related('cargo').all()
    return render(request, 'empleado_list.html', {'empleados': empleados})


def empleado_create(request):
    if request.method == 'GET':
        return render(request, 'empleado_form.html', {'form': EmpleadoForm})
    else:
        try:
            form = EmpleadoForm(request.POST)
            form.save()
            return redirect('empleado_list')
        except ValueError:
            return render(request, 'empleado_form.html', {
                'form': EmpleadoForm, 'error': 'Datos inválidos'
            })


def empleado_update(request, empleado_id):
    empleado = get_object_or_404(Empleado, pk=empleado_id)
    if request.method == 'GET':
        form = EmpleadoForm(instance=empleado)
        return render(request, 'empleado_form.html', {'form': form, 'empleado': empleado})
    else:
        try:
            form = EmpleadoForm(request.POST, instance=empleado)
            form.save()
            return redirect('empleado_list')
        except ValueError:
            return render(request, 'empleado_form.html', {
                'form': form, 'empleado': empleado, 'error': 'Error al actualizar'
            })


def empleado_delete(request, empleado_id):
    empleado = get_object_or_404(Empleado, pk=empleado_id)
    if request.method == 'POST':
        empleado.delete()
        return redirect('empleado_list')