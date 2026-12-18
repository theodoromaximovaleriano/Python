print ("INGRESSOS PARA O BOSQUE SELVAGEM");
print ("Valor do Ingresso: 30R$");
print ("Meia entrada: 50% de desconto");


nome = input("Digite seu nome:");
idade = int (input ("Digite a sua idade:"));
quantidade = int (input ("Digite a quantidade de ingressos:"));

ingresso = 30


if idade < 18 or idade > 65:
    print("Meia entrada");
    valor = ingresso * 0.5

else:
    print("INTEIRA");
    valor = ingresso


total = valor * quantidade

print("----------VALOR TOTAL----------");
print("Cliente:", nome)
print("Quantidade de ingressos:", quantidade)
print("Valor por ingresso: R$", valor)
print("Valor total: R$", total)