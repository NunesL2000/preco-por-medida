from app import comparar
assert comparar(10, 500, 18, 1000) == (0.02, 0.018)
assert comparar(0, 1, 0, 2) == (0, 0)
try:
    comparar(1, 0, 1, 1)
    assert False
except ValueError:
    pass
for extremo in [(1e308, 1e-308, 1, 1), (1, 1, 1e-308, 1e308)]:
    try:
        comparar(*extremo)
    except ValueError:
        pass
    else:
        raise AssertionError('Aceitou quociente fora da faixa')
print('OK')
