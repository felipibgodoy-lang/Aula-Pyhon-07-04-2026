titulo = 'Dia da Semana'
print(f'{titulo:^30}')

numero = int(input('Escolha um número de 1 até 7: '))

if numero == 1:
    print('Domingo')
else:
    if numero == 2:
        print('Segunda-feira')
    else:
        if numero == 3:
            print('Terça-feira')
        else:
            if numero == 4:
                print('Quarta-feira')
            else:
                if numero == 5:
                    print('Quinta-feira')
                else:
                    if numero == 6:
                        print('Sexta-feira')
                    else:
                        if numero == 7:
                            print('Sábado')
                        else:
                            print('Número inválido!')