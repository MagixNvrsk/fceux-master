# AGENTS.md — рабочий контекст для fceux-master

## Что это
копия исходников FCEUX (TASEmulators/fceux) с проектом улучшения графики:
1) двухэтапный edge-aware 2x CPU-апскейл + GLSL-постобработка OpenGL (режим SDL.SpecialFilter=10 «Modern HD»);
2) проект AI-улучшения спрайтов (подготовка пака по MD5, x4-генерация внешним/локальным ИИ, runtime-подмена без изменения PPU-состояния).

## Факты, подтверждённые чтением файлов (не из summary)
- nes_shm.h: GL_NES_WIDTH=256, GL_NES_HEIGHT=240, NES_VIDEO_BUFLEN=5, pixbuf[NES_VIDEO_BUFLEN][1048576] (1024×1024), поля preScaler/xscale/yscale/ncol/nrow/pitch.
- sdl-video.cpp: два switch (s_sponge) с case 10; оба ставят xscale=2, yscale=2; ncol = iScale*NWIDTH (не NTSC), nrow = iScale*s_tlines, pitch = ncol*4.
- vidblit.cpp: BlitModernHD32 (edge-aware 2x) вызывается при silt==10 && Bpp==4; до specbuf8bpp-логики; удалены диагональные переменные a/c/g/i.
- ConsoleViewerGL.cpp: modernMode = preScaler==10; для режима 10 принудительно GL_TEXTURE_2D (не RECTANGLE); GLSL 120 vertex/fragment; bind/uniforms/release в paintGL; cleanupGL удаляет шейдер.
- fceuWrapper.cpp (фактически src/drivers/Qt/fceuWrapper.cpp): справка --special {0-10}, 10=Modern HD.
- ppu.cpp: SPRAM[0x100], цикл спрайтов 2336–2358, цикл пикселей2268–2311, renderspritenow ~2234; подмена допустима только после FCEUPPU_LineUpdate и до renderspritenow, в отдельном aiSprBuf[256*256], без записи в SPRAM/SPRBUF/PPU[4]/save states/movies.
- cart.cpp: setchr1r 228–237, setchr2r 239–248, setchr4r 250–260, setchr8r 262–274 — единственная привязка CHRptr[r] к VPageR; PPUCHRRAM по битам банка. Не менять CHRptr/CHRsize/CHRmask*.
- fceu.cpp: GameInfo создаётся в 470, filename/archiveFilename 472–476, PowerNES 532, FCEUI_LoadGame 614–617; MD5 — GameInfo->MD5.data (fds.cpp:818, ines.cpp при загрузке).
- ConsoleWindow.cpp: guard «GameInfo && GameInfo->type == GIT_CART» — строка447; openROMFile ~3437, closeROMCB ~3595 — точки жизненного цикла AI-пака.

## Статические проверки (выполнены, не сборка)
- Наличие6 файлов Modern HD; баланс скобок = 0 в каждом.
- GLSL-строки и GL_TEXTURE_2D для режима 10 — на месте.
- Оба case 10 в sdl-video.cpp — на месте.
- Справка --special {0-10} — в src/drivers/Qt/fceuWrapper.cpp:840.
- Вместимость pixbuf для 2x:512×480×4 =983040 байт ≤ 4 MiB — true (верхняя граница, не все NTSC/PAL/overscan-комбинации).

## Не подтверждено (не выдавать за готовое)
- Компиляция и запуск 
- Линковка Qt::OpenGL/OpenGLWidgets для QOpenGLShaderProgram без правок src/CMakeLists.txt.
- Полная сверка pixbuf с s_tlines в каждом видеорежиме.

## Документация (создана)
- documentation/AISprites.txt — формат пака, ключ MD5, fallback, точка подмены.
- documentation/AISprites-Generation.txt — процесс генерации x4 внешним/локальным ИИ.
- documentation/AISprites-Loader.txt — условия загрузки, структуры, fallback, запреты.
- tools/extract_sprites.py — заглушка подготовки каталога ai-sprites/<md5>/ (не запускает ИИ).
- PUBLISH.md — инструкция ручного push в GitHub (git/gh в среде отсутствуют).
- .gitignore — исключает build/, x64/, Win32/, Debug/, Release/, ipch/, *.opendb, CMakeFiles/, Qt moc_/ui_/qrc_, tools/__pycache__/, *.pyc, *.log, Thumbs.db, .DS_Store.

## Что не делать
- Не менять CHRptr/CHRsize/CHRmask* — ломает мапперы и save states.
- Не подменять спрайты до FCEUPPU_LineUpdate — гонка с PPU-циклом.
- Не писать в SPRAM/SPRBUF/PPU[4] — ломает эмуляцию и отладчик (debug.cpp:344).
- Не утверждать, что сборка проверена — она не выполнялась.
- Не создавать README.md без явного запроса — это изменение в репозитории, не в рабочей папке.