# GitHub Setup Guide

Инструкция по настройке проекта для работы с вашим личным GitHub репозиторием.

## Быстрый старт

### Автоматическая настройка (рекомендуется)

Запустите интерактивный скрипт:

```bash
./setup_github.sh
```

Скрипт спросит:
- Ваш GitHub username
- Ваш GitHub email
- Название репозитория
- И проведет вас через весь процесс настройки

### Ручная настройка

#### 1. Настройте Git конфигурацию

```bash
git config user.name "YourGitHubUsername"
git config user.email "your.email@example.com"
```

#### 2. Создайте репозиторий на GitHub

1. Перейдите на https://github.com/new
2. Название: `spark-standalone-cluster-on-docker` (или любое другое)
3. Описание: `Apache Spark 3.4.4 Standalone Cluster on Docker with JupyterLab 4.4.10`
4. Выберите Public или Private
5. **НЕ инициализируйте** с README, .gitignore или license
6. Нажмите "Create repository"

#### 3. Измените remote URL

```bash
# Сохраните оригинальный репозиторий как upstream (опционально)
git remote rename origin upstream

# Добавьте ваш репозиторий как origin
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git

# Проверьте
git remote -v
```

Должно показать:
```
origin    https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git (fetch)
origin    https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git (push)
upstream  https://github.com/cluster-apps-on-docker/spark-standalone-cluster-on-docker.git (fetch)
upstream  https://github.com/cluster-apps-on-docker/spark-standalone-cluster-on-docker.git (push)
```

#### 4. Добавьте изменения и сделайте коммит

```bash
# Посмотрите что изменилось
git status

# Добавьте все изменения
git add .

# Создайте коммит
git commit -m "feat: upgrade to Spark 3.4.4 and JupyterLab 4.4.10 with Python client

- Upgraded Apache Spark from 3.0.0 to 3.4.4
- Upgraded JupyterLab from 3.0.0 to 4.4.10
- Updated Hadoop to version 3 (pre-built)
- Updated Scala to 2.12.20
- Updated Almond kernel to 0.14.1
- Updated Java to OpenJDK 11
- Created Python client environment with uv
- Added notebooks directory with examples
- Updated documentation and quick start guides"
```

#### 5. Запушьте на GitHub

```bash
git push -u origin master
```

## Аутентификация

При первом пуше GitHub может запросить аутентификацию.

### Опция 1: Personal Access Token (рекомендуется)

1. Перейдите на https://github.com/settings/tokens
2. Generate new token (classic)
3. Выберите scopes: `repo` (full control)
4. Скопируйте токен
5. При пуше используйте токен вместо пароля

### Опция 2: GitHub CLI

```bash
# Установите GitHub CLI
sudo apt install gh

# Аутентифицируйтесь
gh auth login

# Пушьте
git push -u origin master
```

### Опция 3: SSH

```bash
# Сгенерируйте SSH ключ (если еще нет)
ssh-keygen -t ed25519 -C "your.email@example.com"

# Добавьте ключ в ssh-agent
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# Скопируйте публичный ключ
cat ~/.ssh/id_ed25519.pub

# Добавьте на GitHub: https://github.com/settings/keys

# Измените remote на SSH
git remote set-url origin git@github.com:YOUR_USERNAME/YOUR_REPO_NAME.git

# Пушьте
git push -u origin master
```

## Изменения в проекте

Следующие файлы были изменены/добавлены для обновления кластера:

### Измененные файлы:
- `build/build.yml` - версии Spark и JupyterLab
- `build/build.sh` - логика определения версий Hadoop и Scala
- `build/docker-compose.yml` - теги образов для локальной сборки
- `docker-compose.yml` - теги образов для Docker Hub
- `build/docker/base/Dockerfile` - Java 11
- `build/docker/jupyterlab/Dockerfile` - команда запуска JupyterLab 4.x
- `.gitignore` - добавлены Python и uv записи

### Новые файлы:
- `.python-version` - версия Python для uv
- `pyproject.toml` - Python зависимости
- `notebooks/` - директория с notebooks
  - `README.md` - документация для работы с notebooks
  - `test_spark_connection.ipynb` - тестовый notebook
  - `connect_to_remote_kernel.py` - скрипт проверки подключения
  - `connect_remote_example.py` - примеры подключения
  - `simple_spark_test.py` - простой тест Spark
- `QUICKSTART.md` - быстрый старт
- `UPGRADE_NOTES.md` - информация об обновлениях
- `GITHUB_SETUP.md` - эта инструкция
- `setup_github.sh` - скрипт настройки GitHub

## Работа с двумя remotes

Если вы сохранили оригинальный репозиторий как `upstream`, можете получать обновления:

```bash
# Получить изменения из оригинального репозитория
git fetch upstream

# Посмотреть разницу
git log upstream/master

# Смержить изменения (осторожно! могут быть конфликты)
git merge upstream/master

# Или сделать rebase
git rebase upstream/master
```

## Работа с .gitignore

Проверьте что файл [.gitignore](.gitignore) исключает:
- `.venv/` - Python окружение
- `uv.lock` - lock файл uv
- `.ipynb_checkpoints/` - Jupyter checkpoints
- `__pycache__/` - Python cache
- Spark временные файлы

## Структура коммитов

Рекомендуемый формат коммитов:

```
<type>: <subject>

<optional body>
```

Типы:
- `feat:` - новая функциональность
- `fix:` - исправление бага
- `docs:` - изменения в документации
- `chore:` - рутинные задачи (обновление зависимостей и т.д.)
- `refactor:` - рефакторинг кода
- `test:` - добавление тестов

## Полезные команды

```bash
# Посмотреть историю коммитов
git log --oneline --graph --decorate --all

# Посмотреть изменения в файле
git diff filename

# Отменить изменения в файле (осторожно!)
git restore filename

# Посмотреть кто и когда менял файл
git blame filename

# Создать новую ветку
git checkout -b feature/my-new-feature

# Переключиться на ветку
git checkout master

# Смержить ветку
git merge feature/my-new-feature
```

## Troubleshooting

### Проблема: "Permission denied (publickey)"

**Решение:** Настройте SSH ключи (см. Опция 3 выше)

### Проблема: "remote: Repository not found"

**Решение:**
1. Проверьте что репозиторий создан на GitHub
2. Проверьте правильность URL: `git remote -v`
3. Проверьте права доступа к репозиторию

### Проблема: "failed to push some refs"

**Решение:**
```bash
# Сначала получите изменения с сервера
git pull origin master --rebase

# Затем запушьте
git push origin master
```

### Проблема: Конфликты при merge

**Решение:**
```bash
# Посмотрите конфликтующие файлы
git status

# Откройте файлы и разрешите конфликты вручную
# Затем добавьте разрешенные файлы
git add <resolved-files>

# Завершите merge
git commit
```

## GitHub Pages (опционально)

Можете опубликовать документацию на GitHub Pages:

1. Перейдите в Settings → Pages
2. Source: Deploy from a branch
3. Branch: master / docs
4. Сохраните

Документация будет доступна по адресу:
`https://YOUR_USERNAME.github.io/YOUR_REPO_NAME/`
