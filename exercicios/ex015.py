d = float(input('Quantos KM você percorreu?: '))
t = int(input('Por quantos dias você ficou com ele?: '))
p = (t*60) + (0.15 * d)
print('O total a pagar é {}' .format(p))