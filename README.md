# Minecraft Java Edition

Сборка для LANMinecraft на Minecraft 26.4.1, Fabric Loader 0.20.1 и Java 25. Лаунчер загружает официальный клиент Mojang по версии из [дескриптора](portable-pack.json). В поставку не входят миры и личные настройки игроков.

| Активные моды | Версия |
| --- | --- |
| [Fabric API](https://modrinth.com/mod/P7dR8mSH/version/PBs6hru1) | 0.170.1+26.4.1 |
| [Iris](https://modrinth.com/mod/YL57xq9U/version/nBF8yX1c) | 1.12.5 |
| [Sodium](https://modrinth.com/mod/AANobbMI/version/Q5eO2uNw) | 0.9.4 |
| [Pause Menu Actions](tools/pause-actions/README.md) | 1.1.0 |

Четыре файла содержат 52 загружаемых идентификатора с учётом встроенных библиотек. [Точный состав](tools/distribution-lock.json) включает контрольные суммы файлов. e4steam устанавливается отдельно из проверенного каталога лаунчера.

## Игра с друзьями

В меню паузы хост нажимает «Открыть для сети». После успешного открытия эта кнопка показывает «Жалобы». Гость сразу видит «Жалобы». Игра сохраняет режим и правила мира, а доступ гостей к командам зависит от настроек мира. Для поиска миров друзей на этой версии игры требуются лаунчер с поддержкой e4steam 0.3.10 и совместимый каталог общих компонентов.

## Обновление и управление

Стабильный ID библиотеки остался `minecraft-26-2`. Имя карточки и папки — Minecraft Java Edition. Исторический `packId` манифеста остаётся `Minecraft 26.3`. [Список снятых с поставки файлов](tools/legacy-files.json) включает прежние JAR NeoForge и обе версии EMI. Сборка не меняет миры ради совместимости. Перед открытием старого мира в новой версии игры сохраните резервную копию.

Обновление [пресета](tools/keybinds/design.md) не заменяет личные назначения. При применении пресета J открывает выбор шейдеров, K переключает шейдеры, R перезагружает их. U повторяет рецепт или сделку. На P открывается список других игроков.

## Шейдеры

В папке `shaderpacks` остаются три набора. Игрок может добавлять собственные ZIP.

- [Bliss 2.1.2](https://modrinth.com/shader/bliss-shader/version/kC2Y8q1P) от X0nk на основе шейдеров Chocapic13.
- [Complementary Reimagined r5.9.3](https://modrinth.com/shader/complementary-reimagined/version/Bqen1mJX) от Complementary Development.
- [MakeUp — Ultra Fast 9.6](https://modrinth.com/shader/makeup-ultra-fast-shaders/version/t4YRxQug) от Javier G. C. (XavierFST) и участников проекта.

## Проверки и публикация

Смотрите [протокол 26.4.1](tools/QA.md), [инструкцию обновления](AGENTS.md) и [проверки меню](tools/pause-actions/README.md). Workflow запускается при отправке в `main`. До публикации он проверяет сборку JAR, управление, сетевой журнал, библиотеку, архивы и политику списка серверов. Манифест `pack-latest` переключается после загрузки файлов.
