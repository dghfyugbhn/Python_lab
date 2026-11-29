# МИНИСТЕРСТВО НАУКИ И ВЫСШЕГО ОБРАЗОВАНИЯ РОССИЙСКОЙ ФЕДЕРАЦИИ 

ФЕДЕРАЛЬНОЕ ГОСУДАРСТВЕННОЕ АВТОНОМНОЕ ОБРАЗОВАТЕЛЬНОЕ УЧРЕЖДЕНИЕ ВЫСШЕГО ОБРАЗОВАНИЯ 

«Омский государственный технический университет» 

Кафедра «Автоматизация и робототехника» 

Отчет 

По дисциплине «Программирование на языке Python» 

Лабораторная работа №4 

Выполнил: 

Студент группы УТС-251т Дмитриева Д.Ю. 

Проверил: 

Доц., К.н. Ситников Д.В. 

Омск 2026 

Цель работы 

Изучить базовые концепции контроля версий, приобрести практические навыки установки и настройки Git, создания локальных и удаленных репозиториев, а также организации структуры для хранения последующих лабораторных работ по программированию. 

Краткие теоретические сведения 

- Git — распределённая система контроля версий, которая позволяет фиксировать изменения в файлах, возвращаться к предыдущим версиям кода и безопасно вести разработку. 

- Локальный репозиторий — скрытая папка .git на компьютере пользователя, где хранится вся история изменений проекта. 

- Удалённый репозиторий — копия проекта, размещённая на удалённом сервере в сети (например, GitHub) для резервного копирования, совместной работы и демонстрации кода. 

- Коммит (Commit) — сохранённое состояние проекта («снимок») с уникальным идентификатором и осмысленным описанием выполненной работы. 

- Staging Area (индекс) — область подготовки файлов перед их фиксацией в коммите. 

Ход работы 



<!-- Start of picture text -->
B® Aauunncrparop: Windows PowerShell - ao x<br>windows Powershel a<br>(C) Kopnopauus Maixpocopr (Microsoft Corporation). 8ce npasa saumwetts<br>Inonpobyitre Hosye xpoccnaardopuennye oGonouKy PowerShell (https://aka.ms/pscores<br>ps c:\users\adman> git<br>leit version 2.56.0.uindows.2<br>Ps c:\Users\admin> git config username<br>ps C:\Users\adman> git config uservemait<br>pS C:\Users\acmin> mkdir Python-1a><br>Karanor: C:\Users\adein<br>rode LastuiriteTime Length Name<br>-- 19.10.2026 16:12 Python-1ab<br>Ps c:\users\admin> ca Python-Lab<br>PS C:\Users\adman\Python-1ab> git init<br>initialized empty Git repository in C:/Users/admin/Python-Lab/ git,<br>pS C:\Users\admin\Python-1ab> mkdir lab 01<br>Karanor: C:\Users\admin\Python-Lab<br>Hose LastiriteTine Length Name<br>Fees 19.10.2026 16:13 1ap_e1<br>Ps c:\Users\acmin\Python-Iab> echo 1ab_01\main.p<br>ps C:\users\admin\Python-leb> git status<br>jon branch master<br>luntracked files<br>(use “git add <file>..." to include in what will be committed)<br>nothing added to commit but untracked files present (use “git add" to track)<br>PS C:\Users\admin\Python-Lab> git add<br>PS C:\Users\acmin\Python-Iab> git commit<br>[master (root-comnit) Ste7#76) Initial commit: create structure and 1ab_01<br>1 file changed, 1 insertion( +<br>create node 100644 1ab_01/main.py y<br><!-- End of picture text -->

Рисунок 1 – Работа в терминале 



<!-- Start of picture text -->
BE Asnannmnerpatop: Windows PowerShell - o x<br>Karanor: C:\Users\admln\Python-1ab<br>rode Lasthritetine Length Name<br>o-— 19.10.2026 16:13 Lebo<br>lps c:\Users\admin\Python-1ab> echo Lab_01\nain.p:<br>ps c:\users\admin\Python-lab> git status<br>Ino commits yet<br>luntracked files<br>(use “git adg <file>..." to include in what will be committed)<br>Inothing added to commit but untracked files present (use “git add” to track)<br>PS C:\Users\admin\Python-1ab> git add<br>ps C:\users\admin\Python-lab> git commit<br>[mastercreate1 file changed,mode(root-comnit)1006441 insertion(+)lab5£¢7#76]@1/main.pyInitial commit: create structure and lab 61<br>pSlps C:\Users\admin\Python-1ab>C:\users\admln\Python-1ab> gitgit branchremote add-! mainorigin https://github.com/dghfyugbhn/Python_lab.cit<br>pSjinfo:C:\Users\admin\Python-1ab>please complete authenticationgit pushin-u youroriginbrowsermain<br>Enumerating objects: 4, done<br>counting objects: 100% (4/4), done.<br>liriting objects: 100% (4/4), 309 bytes | 309.00 Ki8/s, done.<br>Hrotai 4 (delta @), reused @ (celta @), pack-reused @ (From @<br>Hro https: //eithud..com/dghfyugbhn/Python_lab.git<br>branch ‘main’ set up to track ‘origin/main<br>PS. C:\Users\adnin\Python-1ab><br><!-- End of picture text -->

Рисунок 2 – Продолжение работы в терминале 

Проверка установки и глобальная настройка Git 

1. git --version — проверка правильности установки Git на компьютер. В терминале отобразилась установленная версия (git version 2.56.0.windows.2). 

2. git config --global user.name "Дмитриева Дарья" — глобальная настройка имени пользователя, которое будет привязываться ко всем создаваемым коммитам. 

3. git config --global user.email "dmitrievadasha1704@gmail.com" — глобальная настройка адреса электронной почты автора коммитов (совпадающего с почтой аккаунта GitHub). 

Создание структуры локального репозитория 

4. mkdir Python-lab — создание новой корневой директории Python-lab для хранения лабораторных работ. 

5. cd Python-lab — переход в созданную директорию Python-lab. 

6. git init — инициализация нового пустого локального Git-репозитория в текущей папке (создание скрытой служебной папки .git). 

7. mkdir lab_01 — создание подкаталога lab_01 для первой лабораторной работы. 

8. echo $null > lab_01\main.py — создание пустого рабочего файла main.py внутри каталога lab_01 средствами PowerShell. [1] 

Фиксация изменений (первый коммит) 

9. git status — проверка текущего состояния репозитория. Команда показала, что коммитов еще нет, а каталог lab_01/ не отслеживается ( _Untracked_ ). 

- 10.git add . — добавление всех созданных файлов и папок в область подготовки ( _Staging Area_ ) для последующего коммита. 

- 11.git commit -m "Initial commit: create structure and lab_01" — фиксация подготовленных изменений в локальном репозитории с созданием первого коммита (5fe7f76) и добавлением поясняющего сообщения. [1] 

Связывание с удалённым репозиторием GitHub и отправка кода 

- 12.git remote add origin https://github.com — привязка созданного на GitHub удаленного репозитория под стандартным псевдонимом origin к локальному репозиторию. 

- 13.git branch -M main — переименование текущей основной ветки разработки из master в main. 

- 14.git push -u origin main — отправка локальных коммитов из ветки main на удаленный сервер origin и установление связи между локальной и удаленной 

ветками для последующей синхронизации (с прохождением авторизации через браузер). 

Ссылка на репозиторий:  https://github. com/ dghfyugbhn/ Python_  lab 

# Вывод 

В ходе выполнения лабораторной работы были изучены основы работы с системой контроля версий Git и сервисом GitHub. На компьютере была проверена работа Git и выполнена глобальная настройка данных пользователя, создан и инициализирован локальный репозиторий Python-lab, организована структура каталогов с файлом lab_01/main.py и выполнен первый коммит. Локальный репозиторий был успешно связан с удалённым репозиторием на GitHub, куда была отправлена актуальная версия проекта. 

