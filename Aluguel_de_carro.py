PRECO_POR_DIA = 60
PRECO_POR_KM = 0.15

km_percorridos = float(input('Quantos km foi percorridos ? '))
dias_alugado = int(input('Quantos dias o carro foi alugado ? '))

valor_total = (dias_alugado * PRECO_POR_DIA) + (km_percorridos * PRECO_POR_KM)

print('\nResumo do aluguel:')
print(f'Dias alugado: {dias_alugado}')
print(f'km percorridos: {km_percorridos}')
print(f'Total a pagar: R$ {valor_total:.2f}')





