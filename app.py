import argparse, math
from decimal import Decimal, InvalidOperation

def numero(s):
    try:
        v = float(s)
    except ValueError:
        raise argparse.ArgumentTypeError('Número inválido')
    if not math.isfinite(v):
        raise argparse.ArgumentTypeError('Número deve ser finito')
    if v == 0:
        try:
            if Decimal(s) != 0:
                raise argparse.ArgumentTypeError('Número fora da faixa de entrada')
        except InvalidOperation:
            raise argparse.ArgumentTypeError('Número inválido')
    return v

def comparar(p1, q1, p2, q2):
    if min(p1, p2) < 0 or min(q1, q2) <= 0:
        raise ValueError('Preços não negativos e quantidades positivas')
    valores = (p1 / q1, p2 / q2)
    for preco, unitario in zip((p1, p2), valores):
        if not math.isfinite(unitario) or (preco > 0 and unitario == 0):
            raise ValueError('Preço por unidade fora da faixa numérica')
    return valores

def main():
    p = argparse.ArgumentParser()
    [p.add_argument(k, type=numero) for k in ['preco1', 'quantidade1', 'preco2', 'quantidade2']]
    a = p.parse_args()
    try:
        x, y = comparar(a.preco1, a.quantidade1, a.preco2, a.quantidade2)
        print(f'Preço por unidade: {x:.6f} / {y:.6f}; ' + ('empate' if math.isclose(x,y,rel_tol=1e-12) else 'primeiro mais barato' if x < y else 'segundo mais barato'))
    except ValueError as e:
        p.error(str(e))
if __name__ == '__main__':
    main()
