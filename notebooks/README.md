# Spark Jupyter Client Setup

Это Python окружение для подключения к Spark кластеру через удалённый Jupyter сервер.

## Архитектура

```
┌─────────────────────────────────────────────────────┐
│  VS Code / Local IDE                                │
│  ┌────────────────────────────────────────────┐    │
│  │  notebooks/test_spark_connection.ipynb     │    │
│  │  (использует удалённый Python kernel)       │    │
│  └────────────────┬───────────────────────────┘    │
└───────────────────┼────────────────────────────────┘
                    │ HTTP (localhost:8888)
                    ▼
┌─────────────────────────────────────────────────────┐
│  Docker: JupyterLab Container                       │
│  ┌────────────────────────────────────────────┐    │
│  │  Python Kernel (PySpark 3.4.4)             │    │
│  └────────────────┬───────────────────────────┘    │
└───────────────────┼────────────────────────────────┘
                    │ Spark Protocol (spark://localhost:7077)
                    ▼
┌─────────────────────────────────────────────────────┐
│  Docker: Spark Cluster                              │
│  ┌──────────────┐  ┌──────────┐  ┌──────────┐     │
│  │ Spark Master │  │ Worker 1 │  │ Worker 2 │     │
│  └──────────────┘  └──────────┘  └──────────┘     │
└─────────────────────────────────────────────────────┘
```

## Установка и настройка

### 1. Запуск Spark кластера

```bash
cd /home/gran/spark-standalone-cluster-on-docker/build
sudo docker compose up -d
```

### 2. Проверка подключения

```bash
# Активируйте окружение (автоматически через uv)
cd /home/gran/spark-standalone-cluster-on-docker
uv run python notebooks/connect_to_remote_kernel.py
```

### 3. Настройка VS Code

#### Вариант А: Использование удалённого Jupyter kernel (рекомендуется)

1. Откройте Command Palette (`Ctrl+Shift+P`)
2. Выберите: `Jupyter: Specify Jupyter server for connections`
3. Выберите: `Existing`
4. Введите URL: `http://localhost:8888`
5. Откройте `notebooks/test_spark_connection.ipynb`
6. Выберите kernel: `Python 3 (ipykernel)` с удалённого сервера

#### Вариант B: Локальный kernel с подключением к Spark

⚠️ **Требует установленной Java 11+** на локальной машине

1. Установите Java: `sudo apt install openjdk-11-jdk`
2. Откройте `notebooks/test_spark_connection.ipynb`
3. Выберите локальный Python interpreter: `.venv/bin/python`
4. Код подключится к Spark через `spark://localhost:7077`

**Разница:**
- **Вариант А (рекомендуется)**: Код выполняется в Docker контейнере (ближе к кластеру, меньше сетевых задержек, Java уже установлена)
- **Вариант B**: Код выполняется локально (удобнее для отладки, полный доступ к файловой системе, **требует Java**)

## Доступные kernel'ы

На удалённом Jupyter сервере доступны:

- **Python 3 (ipykernel)** - PySpark 3.4.4
- **Scala 2.12.20** - Scala Spark API
- **R 3.5** - SparkR

## Примеры использования

### Пример 1: Базовое подключение к Spark

```python
from pyspark.sql import SparkSession

spark = SparkSession.builder \\
    .appName("MyApp") \\
    .master("spark://localhost:7077") \\
    .getOrCreate()

# Создание DataFrame
data = [("Alice", 25), ("Bob", 30)]
df = spark.createDataFrame(data, ["Name", "Age"])
df.show()
```

### Пример 2: Чтение данных из файла

```python
# Файлы в shared workspace доступны во всех контейнерах
df = spark.read.csv("/opt/workspace/data/your_file.csv", header=True)
df.show()
```

### Пример 3: Работа с Pandas и Spark

```python
import pandas as pd

# Создать Spark DataFrame из Pandas
pandas_df = pd.DataFrame({"x": [1, 2, 3], "y": [4, 5, 6]})
spark_df = spark.createDataFrame(pandas_df)

# Преобразовать обратно в Pandas
result = spark_df.toPandas()
```

## Web интерфейсы

- **JupyterLab**: http://localhost:8888 (без пароля)
- **Spark Master UI**: http://localhost:8080
- **Spark Worker 1**: http://localhost:8081
- **Spark Worker 2**: http://localhost:8082
- **Spark Driver UI**: http://localhost:4040 (появляется после запуска задачи)

## Структура проекта

```
spark-standalone-cluster-on-docker/
├── .venv/                     # Python окружение (создано uv)
├── pyproject.toml             # Конфигурация зависимостей
├── notebooks/                 # Ваши Jupyter notebooks
│   ├── README.md             # Эта инструкция
│   ├── test_spark_connection.ipynb
│   └── connect_to_remote_kernel.py
├── build/                     # Docker build конфигурация
│   ├── docker-compose.yml    # Docker Compose для локальных образов
│   └── build.sh              # Скрипт сборки
└── docker-compose.yml         # Docker Compose для Docker Hub образов
```

## Команды для работы

### Управление кластером

```bash
# Запустить кластер
cd build && sudo docker compose up -d

# Посмотреть логи
sudo docker compose logs -f

# Остановить кластер
sudo docker compose down

# Перезапустить конкретный сервис
sudo docker compose restart spark-worker-1
```

### Управление Python окружением

```bash
# Добавить зависимость
uv add package-name

# Синхронизировать зависимости
uv sync

# Запустить скрипт в окружении
uv run python script.py

# Активировать окружение вручную
source .venv/bin/activate
```

## Troubleshooting

### Проблема: Cannot connect to Spark master

**Решение:**
```bash
# Проверьте, что кластер запущен
sudo docker ps

# Проверьте доступность Spark Master
curl http://localhost:8080
```

### Проблема: Jupyter kernel не подключается

**Решение:**
```bash
# Проверьте доступность Jupyter
curl http://localhost:8888/api

# Перезапустите JupyterLab контейнер
cd build && sudo docker compose restart jupyterlab
```

### Проблема: "Permission denied" при работе с файлами

**Решение:**
Убедитесь, что файлы в `build/workspace/` имеют правильные права доступа.

## Полезные ссылки

- [Apache Spark Documentation](https://spark.apache.org/docs/3.4.4/)
- [PySpark API Reference](https://spark.apache.org/docs/3.4.4/api/python/)
- [JupyterLab Documentation](https://jupyterlab.readthedocs.io/)
