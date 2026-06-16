from django.shortcuts import render

def pagina_inicial(request):
    return render(request, 'formulario.html')

def corrigir_quiz(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        # Respostas corretas (ajuste o gabarito como quiser)
        respostas_certas = {
            'q1': 'a',
            'q2': 'b',
            'q3': 'c'
        }
        # Pega respostas do usuário
        r1 = request.POST.get('q1')
        r2 = request.POST.get('q2')
        r3 = request.POST.get('q3')
        # Verifica acertos
        resultado = {
            'q1': 'ACERTOU' if r1 == respostas_certas['q1'] else 'ERROU',
            'q2': 'ACERTOU' if r2 == respostas_certas['q2'] else 'ERROU',
            'q3': 'ACERTOU' if r3 == respostas_certas['q3'] else 'ERROU',
        }
        return render(request, 'resultado.html', {'nome': nome, 'res': resultado})