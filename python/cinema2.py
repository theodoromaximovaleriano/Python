ingresso: 30;
meia: 15;

nome = input("Digite seu nome:");
idade = int (input ("Digite a sua idade:"));
quantidade = int (input ("Digite a quantidade de ingressos:"));


if idade <= 18:
    valor = meia * quantidade;

elif idade >=65:
     valor = meia * quantidade;

else:
     valor = ingresso * quantidade;


print("----------VALOR TOTAL----------");
print(valor);