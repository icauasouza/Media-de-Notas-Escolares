#Algoritimo que lê o nome, idade de um aluno, depois lê as 4 notas bimestrais e em seguida, imprime o nome, idade, as 4 notas, a média anual e uma mensagem dizendo se o aluno foi aprovado ou reprovado (considerar média 7.0 para aprovação).

nome=input("Digite o nome do aluno(a): ")
idade=int(input("Digite a idade do aluno(a): "))
nota1=float(input("Digite a primeira nota: "))
nota2=float(input("Digite a segunda nota: "))
nota3=float(input("Digite a terceira nota: "))
nota4=float(input("Digite a quarta nota: "))


media=(nota1+nota2+nota3+nota4)/4
print(f"Nome do aluno(a): {nome}")
print(f"Idade do aluno(a): {idade} anos")
print(f"As notas do aluno(a) são: {nota1}, {nota2}, {nota3}, {nota4}")
print(f"A média anual do aluno(a) é: {media}")
if media>=7.0:
    print("O aluno(a) foi aprovado.")
else:
    print("O aluno(a) foi reprovado.")
print("Fim do algoritmo")