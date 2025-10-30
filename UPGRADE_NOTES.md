# Обновление до Spark 3.4.4 и JupyterLab 4.4.10

## Выполненные изменения

Проект обновлен до следующих версий:

### Основные компоненты
- **Apache Spark**: 3.0.0 → **3.4.4**
- **JupyterLab**: 3.0.0 → **4.4.10**
- **Hadoop**: 3.2 → **3** (pre-built for Apache Hadoop 3.x)
- **Scala**: 2.12.10 → **2.12.20**
- **Almond Scala Kernel**: 0.10.9 → **0.14.1**
- **Java OpenJDK**: 8 → **11**

**Важно**: Spark 3.4+ использует упрощенное именование пакетов `hadoop3` вместо `hadoop3.x`.

### Совместимость
- **Python**: 3.8+ (требование Spark 3.4.4)
- **Java**: 11 (поддерживается Spark 3.4.4)
- **Scala**: 2.12.20 (совместима со Spark 3.4.4)
- **R**: 3.5+ (без изменений)

## Измененные файлы

1. **[build/build.yml](build/build.yml)** - обновлены версии приложений
2. **[docker-compose.yml](docker-compose.yml)** - обновлены теги Docker образов
3. **[build/build.sh](build/build.sh)** - добавлена логика для Spark 3.4+ с Hadoop 3
4. **[build/docker/base/Dockerfile](build/docker/base/Dockerfile)** - обновлен Java с 8 до 11
5. **[build/docker/jupyterlab/Dockerfile](build/docker/jupyterlab/Dockerfile)** - обновлен параметр запуска JupyterLab 4.x

## Как собрать и запустить

### Вариант 1: Локальная сборка (рекомендуется для кастомизации)

```bash
cd /home/gran/spark-standalone-cluster-on-docker/build
chmod +x build.sh
./build.sh
```

После успешной сборки:

```bash
docker-compose up
```

### Вариант 2: Использование готовых образов из Docker Hub

**Важно**: Образы с версиями 3.4.4 и 4.4.10 могут отсутствовать в Docker Hub репозитории `andreper/*`.
В этом случае необходимо использовать локальную сборку (Вариант 1).

Если образы доступны:

```bash
cd /home/gran/spark-standalone-cluster-on-docker
docker-compose up
```

## Доступ к сервисам

После запуска кластера доступны следующие интерфейсы:

| Сервис          | URL                                      | Описание                        |
|-----------------|------------------------------------------|---------------------------------|
| JupyterLab      | http://localhost:8888                    | Интерфейс с Jupyter notebooks   |
| Spark Driver    | http://localhost:4040                    | Web UI драйвера Spark           |
| Spark Master    | http://localhost:8080                    | Мастер-нода кластера            |
| Spark Worker 1  | http://localhost:8081                    | Первый воркер                   |
| Spark Worker 2  | http://localhost:8082                    | Второй воркер                   |

## Проверка работоспособности

### 1. Проверка статуса контейнеров

```bash
docker ps
```

Должны быть запущены 4 контейнера:
- `jupyterlab`
- `spark-master`
- `spark-worker-1`
- `spark-worker-2`

### 2. Проверка версии Spark

Откройте JupyterLab (http://localhost:8888) и создайте новый Python notebook:

```python
import pyspark
print(f"PySpark version: {pyspark.__version__}")

from pyspark.sql import SparkSession
spark = SparkSession.builder \
    .appName("VersionCheck") \
    .master("spark://spark-master:7077") \
    .getOrCreate()

print(f"Spark version: {spark.version}")
```

Должна отобразиться версия **3.4.4**.

### 3. Проверка Scala kernel

В JupyterLab создайте новый Scala notebook и выполните:

```scala
println(s"Scala version: ${scala.util.Properties.versionString}")
import org.apache.spark.sql.SparkSession

val spark = SparkSession.builder()
  .appName("VersionCheck")
  .master("spark://spark-master:7077")
  .getOrCreate()

println(s"Spark version: ${spark.version}")
```

## Возможные проблемы

### 1. Ошибка при сборке Scala kernel

Если возникает ошибка при установке Almond kernel, проверьте доступность coursier:

```bash
curl -Lo coursier https://github.com/coursier/launchers/raw/master/coursier
```

### 2. Проблемы с Python версией

Убедитесь, что базовый образ использует Python 3.8+. В Dockerfile базового образа должна быть установка `python3`.

### 3. Недостаточно памяти для воркеров

По умолчанию каждый воркер использует 512MB RAM. Для увеличения отредактируйте `docker-compose.yml`:

```yaml
environment:
  - SPARK_WORKER_CORES=2
  - SPARK_WORKER_MEMORY=2g  # увеличено с 512m до 2g
```

## Откат к предыдущей версии

Если необходимо вернуться к Spark 3.0.0:

```bash
git checkout HEAD -- build/build.yml docker-compose.yml build/build.sh build/docker/
```

Или вручную измените версии в файлах:
- `build/build.yml`: spark: "3.0.0", jupyterlab: "3.0.0"
- `docker-compose.yml`: используйте теги `3.0.0` и `3.0.0-spark-3.0.0`

## Дополнительная информация

- [Spark 3.4.4 Documentation](https://spark.apache.org/docs/3.4.4/)
- [JupyterLab 4.4 Documentation](https://jupyterlab.readthedocs.io/en/stable/)
- [Almond Scala Kernel](https://almond.sh/)
