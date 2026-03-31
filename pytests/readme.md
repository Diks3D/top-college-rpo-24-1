Установка PyTest
```ps
pip install -U pytest
```

Запуск всех тестов в одном файле
```ps
python -m pytest .\pytests\test_sum_function.py -v
```

Запуск всех тестов в папке
```ps
python -m pytest .\pytests\ -v
```

-v - подробный вывод информации
-q - минимальный вывод информации
-x - Остановиться на первом провальном тесте
--maxfail=2 - Остановка после x ошибок в тестах

Запуск всех тестов в папке по маркеру, где в работу берутся slow и исключаются not_used
```ps
python -m pytest -v -m "slow and not not_used"
```
