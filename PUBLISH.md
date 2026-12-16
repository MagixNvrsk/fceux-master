# FCEUX — публикация исходников в репозиторий fceux-master

## Что уже есть в рабочей папке
- Полное дерево `fceux-master` (2771 файл).
- Изменения задачи Modern HD: `src/drivers/common/vidblit.cpp`, `src/drivers/Qt/ConsoleViewerGL.cpp/.h`,
  `src/drivers/Qt/sdl-video.cpp`, `src/drivers/Qt/ConsoleVideoConf.cpp`, `src/drivers/Qt/fceuWrapper.cpp`.
- Документация AI-спрайтов: `documentation/AISprites.txt`, `documentation/AISprites-Generation.txt`,
  `documentation/AISprites-Loader.txt`.
- Инструмент подготовки пака: `tools/extract_sprites.py`.

## Почему нельзя запушить отсюда
- В среде нет `git` (проверено: команда не найдена).
- В среде нет `gh` (GitHub CLI) и нет токена — авторизация невозможна.
- Публикация выполняется на вашем компьютере в вашем репозитории, не из MultiTool.

## Шаги на вашем компьютере (Windows)
1. Установите Git for Windows: https://git-scm.com/download/win
2. Задайте идентичность (один раз):
   git config --global user.name "Ваше Имя"
   git config --global user.email "you@example.com"
3. Создайте пустой репозиторий на GitHub (без README/.gitignore):
   - через веб: https://github.com/new → имя `fceux-master`, Public/Private по выбору, НЕ галочки
   - или после установки gh: gh repo create fceux-master --public --confirm
4. В папке с исходниками выполните:
   cd C:\Users\Админ\Documents\MultiTool\HomeChats\Chat-3\fceux-master
   git init
   git add .
   git commit -m "FCEUX исходники + Modern HD + AI-спрайты (проект)"
   git remote add origin https://github.com/<ваше-имя>/fceux-master.git
   git branch -M main
   git push -u origin main
5. Если GitHub запросит вход — используйте personal access token (classic) с scope `repo`,
   либо `gh auth login` и повторите push.

## Что не переносится автоматически
- История коммитов TASEmulators/fceux — это новый репозиторий, не fork.
- Сборка не выполняется: в среде нет cmake/cl.exe/Qt/VS. README FCEUX требует
  cmake ≥3.16, Qt ≥5.15, SDL2 ≥2.0; официальный путь — scripts/setup-qt-windows.ps1 -SkipVulkan,
  цель build\qt-vs2022, RelWithDebInfo.

## Проверка после push
- Откройте https://github.com/<ваше-имя>/fceux-master — должны быть видны:
  src/drivers/common/vidblit.cpp
  src/drivers/Qt/ConsoleViewerGL.cpp
  documentation/AISprites.txt
  tools/extract_sprites.py
- Если файлов нет — вы пушили не из той папки; проверьте `git status` до push.