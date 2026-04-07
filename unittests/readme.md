Тестирование одного файла "unittests/test_sum_function.py":
```ps
python -m unittest unittests/test_sum_function.py -v
```

Тестирование c авто-обнаружением файлов в папке "unittests":
```ps
python -m unittest discover -s unittests
```

Менее подробный вывод - флаг "-q":
```ps
python -m unittest discover -q -s unittests
```

Более подробный вывод - флаг "-v":
```ps
python -m unittest discover -v -s unittests
```

Завершить на первом провальном тесте - флаг"-f":
```ps
python -m unittest discover -f -s unittests
```

Перенаправить весь вывод, включая ошибки в файл - флаг"-f":
```ps
python -m unittest discover -v -s unittests > logs/unittests.log 2>&1
```