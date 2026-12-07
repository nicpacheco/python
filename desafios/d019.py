from math import sin, cos, radians

a = int(input('Qual o valor do ângulo?: '))

print('O valor do seno é {:.2f} e do cosseno é {:.2f}'.format(sin(radians(a)), cos(radians(a))))