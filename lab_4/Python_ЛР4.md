<div align="center">

МИНИСТЕРСТВО НАУКИ И ВЫСШЕГО ОБРАЗОВАНИЯ  
РОССИЙСКОЙ ФЕДЕРАЦИИ  
ФЕДЕРАЛЬНОЕ ГОСУДАРСТВЕННОЕ АВТОНОМНОЕ  
ОБРАЗОВАТЕЛЬНОЕ УЧРЕЖДЕНИЕ ВЫСШЕГО ОБРАЗОВАНИЯ  
«Омский государственный технический университет»  

Кафедра «Автоматизация и робототехника»

<br><br><br>

**Отчет**  
По дисциплине «Программирование на языке Python»  
Лабораторная работа №4  

</div>

<br><br><br>

<div align="right">

**Выполнил:**  
Студент группы УТС-251т  
Дмитриева Д.Ю.  

<br>

**Проверил:**  
Доц., К.н. Ситников Д.В.  

</div>

<br><br><br>

<div align="center">

Омск 2026

</div>

## Цель работы

Изучить базовые концепции контроля версий, приобрести практические навыки установки и настройки Git, создания локальных и удаленных репозиториев, а также организации структуры для хранения последующих лабораторных работ по программированию.

## Краткие теоретические сведения

Git — распределённая система контроля версий, которая позволяет фиксировать изменения в файлах, возвращаться к предыдущим версиям кода и безопасно вести разработку.

Локальный репозиторий — скрытая папка `.git` на компьютере пользователя, где хранится вся история изменений проекта.

Удалённый репозиторий — копия проекта, размещённая на удалённом сервере в сети (например, GitHub) для резервного копирования, совместной работы и демонстрации кода.

Коммит (Commit) — сохранённое состояние проекта («снимок») с уникальным идентификатором и осмысленным описанием выполненной работы.

Staging Area (индекс) — область подготовки файлов перед их фиксацией в коммите.

## Ход работы

```text
Windows PowerShell
(C) Корпорация Майкрософт (Microsoft Corporation). Все права защищены.

Попробуйте новую кроссплатформенную оболочку PowerShell (https://aka.ms)

PS C:\Users\adm1n> git --version
git version 2.56.0.windows.2
PS C:\Users\adm1n> git config --global user.name "Дмитриева Дарья"
PS C:\Users\adm1n> git config --global user.email "dmitrievadasha1704@gmail.com"
PS C:\Users\adm1n> mkdir Python-lab


    Каталог: C:\Users\adm1n


Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
d-----        19.10.2026     16:12                Python-lab


PS C:\Users\adm1n> cd Python-lab
PS C:\Users\adm1n\Python-lab> git init
Initialized empty Git repository in C:/Users/adm1n/Python-lab/.git/
PS C:\Users\adm1n\Python-lab> mkdir lab_01


    Каталог: C:\Users\adm1n\Python-lab


Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
d-----        19.10.2026     16:13                lab_01


PS C:\Users\adm1n\Python-lab> echo $null > lab_01\main.py
PS C:\Users\adm1n\Python-lab> git status
On branch master

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        lab_01/

nothing added to commit but untracked files present (use "git add" to track)
PS C:\Users\adm1n\Python-lab> git add .
PS C:\Users\adm1n\Python-lab> git commit -m "Initial commit: create structure and lab_01"
[master (root-commit) 5fe7f76] Initial commit: create structure and lab_01
 1 file changed, 1 insertion(+)
 create mode 100644 lab_01/main.py
PS C:\Users\adm1n\Python-lab> git remote add origin https://github.com
PS C:\Users\adm1n\Python-lab> git branch -M main
PS C:\Users\adm1n\Python-lab> git push -u origin main
info: please complete authentication in your browser...
Enumerating objects: 4, done.
Counting objects: 100% (4/4), done.
Writing objects: 100% (4/4), 309 bytes | 309.00 KiB/s, done.
Total 4 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
To https://github.com
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
PS C:\Users\adm1n\Python-lab>
```

### Проверка установки и глобальная настройка Git

- `git --version` — проверка правильности установки Git на компьютер. В терминале отобразилась установленная версия (`git version 2.56.0.windows.2`).
- `git config --global user.name "Дмитриева Дарья"` — глобальная настройка имени пользователя, которое будет привязываться ко всем создаваемым коммитам.
- `git config --global user.email "dmitrievadasha1704@gmail.com"` — глобальная настройка адреса электронной почты автора коммитов (совпадающего с почтой аккаунта GitHub).

### Создание структуры локального репозитория

- `mkdir Python-lab` — создание новой корневой директории `Python-lab` для хранения лабораторных работ.
- `cd Python-lab` — переход в созданную директорию `Python-lab`.
- `git init` — инициализация нового пустого локального Git-репозитория в текущей папке (создание скрытой служебной папки `.git`).
- `mkdir lab_01` — создание подкаталога `lab_01` для первой лабораторной работы.
- `echo \$null > lab_01\main.py` — создание пустого рабочего файла `main.py` внутри каталога `lab_01` средствами PowerShell.

### Фиксация изменений (первый коммит)

- `git status` — проверка текущего состояния репозитория. Команда показала, что коммитов еще нет, а каталог `lab_01/` не отслеживается (`Untracked`).
- `git add .` — добавление всех созданных файлов и папок в область подготовки (Staging Area) для последующего коммита.
- `git commit -m "Initial commit: create structure and lab_01"` — фиксация подготовленных изменений в локальном репозитории с созданием первого коммита (`5fe7f76`) и добавлением поясняющего сообщения.

### Связывание с удалённым репозиторием GitHub и отправка кода

- `git remote add origin https://github.com` — привязка созданного на GitHub удаленного репозитория под стандартным псевдонимом `origin` к локальному репозиторию.
- `git branch -M main` — переименование текущей основной ветки разработки из `master` в `main`.
- `git push -u origin main` — отправка локальных коммитов из ветки `main` на удаленный сервер `origin` и установление связи между локальной и удаленной ветками для последующей синхронизации (с прохождением авторизации через браузер).

Ссылка на репозиторий: https://github.com

## Вывод

В ходе выполнения лабораторной работы были изучены основы работы с системой контроля версий Git и сервисом GitHub. На компьютере была проверена работа Git и выполнена глобальная настройка данных пользователя, создан и инициализирован локальный репозиторий `Python-lab`, организована структура каталогов с файлом `lab_01/main.py` и выполнен первый коммит. Локальный репозиторий был успешно связан с удалённым репозиторием на GitHub, куда была отправлена актуальная версия проекта.
