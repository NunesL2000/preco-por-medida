# Preço por Medida

Versão inicial em desenvolvimento.

Compara dois preços por quantidade na mesma unidade.

## Uso

A verificação usou Python 3.13.3 no Windows. Python 3.9 é referência e ficou fora do ensaio. Execute nesta pasta:

```sh
python app.py 10 500 18 1000
```

Use `python app.py --help` para consultar os argumentos.

## Testes

```sh
python teste.py
```

## Limites

As quantidades devem estar na mesma unidade; não inclui frete ou promoções. Precisão de ponto flutuante.

## Evidência de teste

A suíte e os ensaios de terminal rodaram em Windows com Python 3.13.3 e verificaram os dois rankings, empate, preço zero e recusas de quantidades inválidas e resultados fora da faixa.

## Pendências e privacidade

Use a mesma moeda e unidade para os dois produtos. A exibição arredonda para seis casas e o empate usa uma tolerância relativa. O aplicativo usa ponto flutuante e serve para comparações cotidianas, com uma faixa numérica finita. Outras versões e plataformas seguem sem ensaio.

## Contribuição e licença

Informe os quatro argumentos fictícios e o resultado esperado. Consulte a [licença MIT](LICENSE).
