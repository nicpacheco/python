n1 = int(input('Digite o primeiro número: '))
n2= int(input('Digite outro número '))
print('A soma entre o {} e {} é {}, a subtração é {}, a divisão é {} \na multiplicação é {}'.format(n1, n2, n1 + n2, n1 - n2, n1/n2, n1 * n2), end='')
print(' A divisão inteira é {} e o resto da divisão é {} \npor último, sua exponenciação é {}'.format(n1//n2, n1%n2, n1**n2))