nota1 = float (input ("Digite a nota:"));
nota2 = float (input ("Digite a nota:"));
nota3 = float (input ("Digite a nota:"));
total = nota1+nota2+nota3;

print(nota1 + nota2 + nota3);

if total >=60:
    print("aprovado");


elif total >=40:
    print("recuperação")

else:
    print("reprovado");