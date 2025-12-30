from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.models import User

from .forms import UserCreateForm, UserUpdateForm


def is_admin(user):
    return user.is_superuser


@login_required
@user_passes_test(lambda u: u.is_superuser, login_url='acesso_negado')
def user_list(request):
    users = User.objects.all()
    return render(request, 'accounts/user_list.html', {'users': users})


@login_required
@user_passes_test(is_admin)
def user_create(request):
    if request.method == 'POST':
        form = UserCreateForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Usuário criado com sucesso.')
            return redirect('user_list')
    else:
        form = UserCreateForm()
    return render(request, 'accounts/user_form.html', {'form': form, 'title': 'Cadastrar Usuário'})


@login_required
@user_passes_test(is_admin)
def user_update(request, pk):
    user = get_object_or_404(User, pk=pk)

    if request.method == 'POST':
        form = UserUpdateForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Usuário atualizado com sucesso.')
            return redirect('user_list')
    else:
        form = UserUpdateForm(instance=user)

    return render(request, 'accounts/user_form.html', {'form': form, 'title': 'Editar Usuário'})


@login_required
@user_passes_test(is_admin)
def user_delete(request, pk):
    user = get_object_or_404(User, pk=pk)

   
    if user.username.lower() == 'admin':
        messages.error(request, 'O usuário Admin não pode ser excluído.')
        return redirect('user_list')

    if request.method == 'POST':
        user.delete()
        messages.success(request, 'Usuário excluído com sucesso.')
        return redirect('user_list')

    return render(request, 'accounts/user_confirm_delete.html', {'user': user})




def acesso_negado(request):
    return render(request, '403.html', status=403)
