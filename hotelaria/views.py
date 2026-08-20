from django.shortcuts import render

FILIAL_ATUAL = 5

FILIAIS = {
    1: "São Paulo",
    2: "Rio de Janeiro",
    3: "Fernando de Noronha",
    4: "Porto Alegre",
    5: "Florianópolis",
}

FUNCIONARIOS = {
    1: [
        "João Pedro da Silva",
        "Maria Eduarda dos Santos",
        "Lucas Gabriel de Oliveira",
        "Ana Beatriz Rodrigues",
        "Carlos Eduardo Pereira",
    ],
    2: [
        "Gabriel Henrique Martins",
        "Juliana Vitória da Costa",
        "Rafael Augusto Fernandes",
        "Larissa Gabriela Almeida",
        "Felipe André Barbosa",
    ],
    3: [
        "Bruno Henrique Machado",
        "Camila Fernanda Souza",
        "Matheus Gabriel Moreira",
        "Isabela Vitória Cardoso",
        "Gustavo Henrique Ribeiro",
    ],
    4: [
        "Mariana Luísa Ferreira",
        "Leonardo Augusto Gomes",
        "Beatriz Helena Carvalho",
        "Thiago Vinícius Teixeira",
        "Amanda Letícia Mendes",
    ],
    5: [
        "Eduardo Lucas Nogueira",
        "Fernanda Cristina Lopes",
        "André Luiz Barbosa",
        "Patrícia Renata Monteiro",
        "Vinícius Rafael Duarte",
    ],
}


def index(request):
    contexto = {"cidade": FILIAIS[FILIAL_ATUAL]}
    return render(request, "hotelaria/index.html", contexto)


def funcionarios(request):
    contexto = {"funcionarios": FUNCIONARIOS[FILIAL_ATUAL]}
    return render(request, "hotelaria/funcionarios.html", contexto)


def hoteis(request):
    contexto = {"fotos": [f"hotelaria/img/{numero}.jpg" for numero in range(1, 7)]}
    return render(request, "hotelaria/hoteis.html", contexto)
