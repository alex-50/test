# temp_converter

Утилита для конвертации температур между Celsius, Fahrenheit и Kelvin.

## Запуск

```bash
python -m temp_converter <value> <from_unit> <to_unit>
```

Единицы: `C` (Celsius), `F` (Fahrenheit), `K` (Kelvin).

## Примеры

```bash
$ python -m temp_converter 100 C F
100 C = 212.00 F

$ python -m temp_converter 32 F C
32 F = 0.00 C

$ python -m temp_converter 0 C K
0 C = 273.15 K

$ python -m temp_converter 300 K C
300 K = 26.85 C

$ python -m temp_converter 98.6 F C
98.6 F = 37.00 C
```

## Поведение при ошибке

- Нечисловое значение → сообщение в `stderr`, код возврата `1`.
- Неизвестная единица → сообщение в `stderr`, код возврата `1`.

```bash
$ python -m temp_converter abc C F
Ошибка: Значение должно быть числом, получено: 'abc'

$ python -m temp_converter 100 X F
Ошибка: Неизвестная единица: 'X'
```