# Quick Start Guide

## Запуск за 3 шага

### 1. Запустить Spark кластер

```bash
cd /home/gran/spark-standalone-cluster-on-docker/build
sudo docker compose up -d
```

### 2. Проверить подключение

```bash
cd /home/gran/spark-standalone-cluster-on-docker
uv run python notebooks/connect_to_remote_kernel.py
```

### 3. Открыть notebook в VS Code

**Опция А: Использовать удалённый Jupyter kernel (рекомендуется)**

1. В VS Code откройте Command Palette (`Ctrl+Shift+P`)
2. Выберите: `Jupyter: Specify Jupyter server for connections`
3. Выберите: `Existing`
4. Введите URL: `http://localhost:8888`
5. Откройте файл: `notebooks/test_spark_connection.ipynb`
6. Выберите kernel: `Python 3 (ipykernel)` с удалённого сервера
7. Запустите ячейки!

**Опция B: Использовать локальный kernel**

1. Откройте файл: `notebooks/test_spark_connection.ipynb`
2. Выберите kernel: `.venv` (Python 3.11.13)
3. Запустите ячейки - код подключится к Spark через `spark://localhost:7077`

## Веб-интерфейсы

После запуска доступны:

- 🔬 **JupyterLab**: http://localhost:8888
- ⚡ **Spark Master UI**: http://localhost:8080
- 👷 **Spark Worker 1**: http://localhost:8081
- 👷 **Spark Worker 2**: http://localhost:8082
- 📊 **Spark Driver UI**: http://localhost:4040 (после запуска задачи)

## Полезные команды

```bash
# Посмотреть статус контейнеров
sudo docker ps

# Посмотреть логи
cd build && sudo docker compose logs -f

# Остановить кластер
cd build && sudo docker compose down

# Перезапустить кластер
cd build && sudo docker compose restart
```

## Версии компонентов

- ⚡ **Apache Spark**: 3.4.4
- 📓 **JupyterLab**: 4.4.10
- 🐍 **Python**: 3.11.13
- 📦 **PySpark**: 3.4.4
- 🏗️ **Hadoop**: 3 (pre-built)
- 🔧 **Scala**: 2.12.20

## Что дальше?

- Прочитайте [notebooks/README.md](notebooks/README.md) для детальной документации
- Изучите примеры в [test_spark_connection.ipynb](notebooks/test_spark_connection.ipynb)
- Смотрите [UPGRADE_NOTES.md](UPGRADE_NOTES.md) для информации об обновлении версий
