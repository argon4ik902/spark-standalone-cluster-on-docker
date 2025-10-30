# Apache Spark 3.4.4 Standalone Cluster on Docker

> Форк оригинального проекта с обновлением до Spark 3.4.4, JupyterLab 4.4.10 и добавлением Python клиента

## 🎯 Что нового в этом форке

### Обновленные версии

| Компонент | Оригинал | Обновлено |
|-----------|----------|-----------|
| Apache Spark | 3.0.0 | **3.4.4** |
| JupyterLab | 3.0.0 | **4.4.10** |
| Hadoop | 3.2 | **3** (pre-built) |
| Scala | 2.12.10 | **2.12.20** |
| Almond Kernel | 0.10.9 | **0.14.1** |
| Java OpenJDK | 8 | **11** |

### Новые возможности

✨ **Python клиентское окружение**
- Управление зависимостями через `uv`
- Готовые примеры notebooks
- Подключение к удалённому Jupyter kernel

📚 **Улучшенная документация**
- [QUICKSTART.md](QUICKSTART.md) - быстрый старт
- [notebooks/README.md](notebooks/README.md) - работа с notebooks
- [UPGRADE_NOTES.md](UPGRADE_NOTES.md) - детали обновления
- [GITHUB_SETUP.md](GITHUB_SETUP.md) - настройка GitHub

🛠️ **Удобные скрипты**
- `setup_github.sh` - настройка GitHub репозитория
- `notebooks/connect_to_remote_kernel.py` - проверка подключения
- `notebooks/simple_spark_test.py` - быстрый тест

## 🚀 Быстрый старт

### 1. Запустите кластер

```bash
cd build
sudo docker compose up -d
```

### 2. Проверьте подключение

```bash
uv run python notebooks/connect_to_remote_kernel.py
```

### 3. Откройте VS Code и подключитесь

1. Command Palette (`Ctrl+Shift+P`)
2. `Jupyter: Specify Jupyter server for connections` → `Existing`
3. URL: `http://localhost:8888`
4. Откройте `notebooks/test_spark_connection.ipynb`
5. Выберите удалённый Python kernel
6. Готово! 🎉

## 🌐 Веб-интерфейсы

- **JupyterLab**: http://localhost:8888
- **Spark Master**: http://localhost:8080
- **Spark Workers**: http://localhost:8081, http://localhost:8082
- **Spark Driver UI**: http://localhost:4040 (после запуска задачи)

## 📦 Структура проекта

```
spark-standalone-cluster-on-docker/
├── build/                          # Docker образы и сборка
│   ├── docker/                    # Dockerfile'ы
│   ├── workspace/                 # Shared workspace
│   ├── build.sh                   # Скрипт сборки
│   ├── build.yml                  # Конфигурация версий
│   └── docker-compose.yml         # Compose для локальных образов
├── notebooks/                      # Python notebooks
│   ├── test_spark_connection.ipynb
│   ├── connect_to_remote_kernel.py
│   └── README.md                  # Подробная документация
├── .venv/                         # Python окружение (создается uv)
├── pyproject.toml                 # Python зависимости
├── docker-compose.yml             # Compose для Docker Hub образов
├── QUICKSTART.md                  # Быстрый старт
├── UPGRADE_NOTES.md               # Детали обновления
└── GITHUB_SETUP.md                # Настройка GitHub
```

## 🔧 Технологии

**Backend:**
- Apache Spark 3.4.4
- Hadoop 3 (pre-built)
- Java OpenJDK 11

**Frontend:**
- JupyterLab 4.4.10
- Python 3.11.13
- PySpark 3.4.4

**Kernels:**
- Python 3 (ipykernel)
- Scala 2.12.20 (Almond)
- R 3.5 (IRkernel)

**Infrastructure:**
- Docker & Docker Compose
- uv (Python package manager)

## 📖 Документация

- **[QUICKSTART.md](QUICKSTART.md)** - начните отсюда!
- **[notebooks/README.md](notebooks/README.md)** - работа с notebooks и примеры
- **[UPGRADE_NOTES.md](UPGRADE_NOTES.md)** - что было изменено и почему
- **[GITHUB_SETUP.md](GITHUB_SETUP.md)** - настройка вашего репозитория
- **[Оригинальный README](README_ORIGINAL.md)** - документация исходного проекта

## 🤝 Вклад

Это форк оригинального проекта: [cluster-apps-on-docker/spark-standalone-cluster-on-docker](https://github.com/cluster-apps-on-docker/spark-standalone-cluster-on-docker)

Благодарность автору оригинального проекта:
- **André Perez** - [@dekoperez](https://twitter.com/dekoperez)

## 📝 Лицензия

Лицензия оригинального проекта сохранена. См. [LICENSE](LICENSE)

## ⭐ Полезные ссылки

- [Apache Spark Documentation](https://spark.apache.org/docs/3.4.4/)
- [PySpark API Reference](https://spark.apache.org/docs/3.4.4/api/python/)
- [JupyterLab Documentation](https://jupyterlab.readthedocs.io/)
- [uv Documentation](https://github.com/astral-sh/uv)

---

**Сделано с ❤️ используя Apache Spark и JupyterLab**
