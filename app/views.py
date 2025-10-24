from django.shortcuts import render, get_object_or_404, redirect
from .models import Aluno
from .forms import AlunoForm
from django.contrib import messages

def lista_alunos(request):
    alunos = Aluno.objects.all()
    return render(request, 'lista.html', {'alunos': alunos})

def criar_aluno(request):
    form = AlunoForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Aluno criado com sucesso!')
        return redirect('lista_alunos')
    return render(request, 'aluno_form.html', {'form': form})

def detalhe_aluno(request, pk):
    aluno = get_object_or_404(Aluno, pk=pk)
    return render(request, 'aluno_detalhe.html', {'aluno': aluno})

def editar_aluno(request, pk):
    aluno = get_object_or_404(Aluno, pk=pk)
    form = AlunoForm(request.POST or None, instance=aluno)
    if form.is_valid():
        form.save()
        messages.success(request, 'Aluno atualizado com sucesso!')
        return redirect('lista_alunos')
    return render(request, 'aluno_form.html', {'form': form})

def excluir_aluno(request, pk):
    aluno = get_object_or_404(Aluno, pk=pk)
    if request.method == 'POST':
        aluno.delete()
        messages.success(request, 'Aluno excluído com sucesso!')
        return redirect('lista_alunos')
    return render(request, 'aluno_confirm_delete.html', {'aluno': aluno})
