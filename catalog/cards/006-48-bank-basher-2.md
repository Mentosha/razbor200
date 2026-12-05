# Bank Basher 2 Vegas · Twist Gaming

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№6 среди слотов, №7 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/twist/48-bank-basher-2?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/twist/48-bank-basher-2)

## Рисовка и читаемость · Контурная иллюстрация, Плоская заливка

*Архивный разбор*

Карты, монеты и персонажи выглядят как небольшие вырезанные рисунки на общей оливковой подложке. Тонкие тёмные линии обозначают лицо и жест, а край поля выделяют отдельные лампочки. Ряды автоматов вдоль стены заметно бледнее символов.

[Рисовка, поле и компоновка · архив · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `84935e6f651bd816e32b`

[Источник](https://bonustiime.com/slots/all-slots/bank-basher-2-vegas/)

## Удар боксёра продолжает цепочку

*Справка*

На поле 5×4 действуют 24 фиксированные линии, от трёх символов слева направо. Боксёр бьёт предмет прямо перед собой. Шесть фиолетовых автоматов открывают Hold and Re-Spin, в котором Тайк накапливает множители, а серия ударов встречается чаще.

[Источник](https://studio.engine.io/insights/games/twist/48-bank-basher-2?range=30d)

## Режимы и условия

*Справка*

Шесть режимов от 1× до 500× — Base, Super Ante, Ante, Mike Ante, Bonus и Super Bonus.

[Источник](https://studio.engine.io/insights/games/twist/48-bank-basher-2?range=30d)

## Значки меняют следующую цель боксёра

*Справка*

После удара занятый символ исчезает и свободное место заполняется. Магнит подтягивает приз, Switch разворачивает боксёра, Dynamite забирает остальные призы. В Hold and Re-Spin стартуют с трёх оставшихся ходов. Новый приз или боксёр восстанавливает счётчик до трёх, а на позиции боксёра может остаться множитель до 50×.

[Источник](https://juiceplay.com/games/bank-basher-2-vegas)

## Проверка для своего прототипа

*Гипотеза*

Для длинной цепочки ведите акцент от кулака к соседней клетке. Если очередной замах начинается раньше контакта, зритель теряет порядок расчёта.

## Два попадания и промах отмечают удар в один момент клипа

*События Spine*

У боксёра последний ключ punch и punch2 расположен на 0,333 с, а у punch_miss — на 0,500 с. Во всех трёх дорожках одно и то же именное событие punch_on стоит на 0,133 с. Подготовка сигнала оставляет больше времени после него именно в варианте промаха. У отдельного символа приза в клипе prize_punched событие prize_collect стоит на 0,200 с от начала этого клипа. Отсчёты принадлежат разным ригам. Время между ударом и сбором на экране этим файлом не задано.

[Источник](https://twist.live.engine.io/48-bank-basher-2/v14/assets/spines/boxer/boxer.skel)

[Источник](https://twist.live.engine.io/48-bank-basher-2/v14/assets/spines/symbolsNew/symbols.skel)

## У пяти уровней выигрыша одинаковая длина вступительного клипа

*Клипы Spine*

В Big_Wins v14 у каждой ступени от big до max есть отдельная пара intro и idle. У всех пяти intro последний ключ стоит на 1,000 с. Вариант mega анимирует в том числе кость mega_mayhem_shake. Общий выход f_bigwins_outro имеет последний ключ на 0,500 с. Для итога бесплатных вращений используется другой файл. Его tw_intro и tw_outro анимируют slot_value и slot_totalwin, их последние ключи стоят на 1,000 и 0,500 с. Время удержания суммы игроком по ригам не определяется.

[Источник](https://twist.live.engine.io/48-bank-basher-2/v14/assets/spines/bigWins/Big_Wins.json)

[Источник](https://twist.live.engine.io/48-bank-basher-2/v14/assets/spines/fsOutro/fs_outro.json)

## Деньги напечатаны на маленьких автоматах

*Серия кадров*

На ноябрьском опубликованном кадре зал казино и большие автоматы уходят в глубину справа. Внутри поля эти же автоматы уменьшены до символов с монетами и суммами $10, $100 и $200. Боксёр занимает собственную клетку. На трёх вводных картах отдельно показаны предел выплаты, Тайк и удар с множителем.

[Иллюстрация к наблюдению · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `84935e6f651bd816e32b`

[Иллюстрация к наблюдению · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `ca3327c870e35591145d`

[Источник](https://bonustiime.com/slots/all-slots/bank-basher-2-vegas/)

## Пять действий различаются ещё до подтверждения

*Серия кадров*

В записи экрана BUY FEATURE три зелёные кнопки ACTIVATE относятся к Boost $5, Tike Myson Takeover $20 и Boxer on All Spins $50. У двух Hold and Re-Spin за $200 и $500 кнопки жёлтые, с надписью BUY. После выбора Boost остаётся одна карта с тремя маленькими автоматами, суммой списания $5 и двумя действиями BACK и CONFIRM. Оба изображения сняты в меню при ставке $1.

[Иллюстрация к наблюдению · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-005.zip) · `aac32613dfac2e579df7`

[Иллюстрация к наблюдению · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-005.zip) · `d6e6e4f3498af1f23afa`

[Источник](https://twist.live.engine.io/48-bank-basher-2/v14/)

## Рисовка, поле и компоновка · архив

*Архивный разбор*

В центре — узкий автомат с пятью зелёными полосами, с обеих сторон зал казино. У колеса рулетки, карт, бокала, портрета полицейского и боксёра разные силуэты. Маленькие автоматы на поле несут сумму или значок действия. Просмотрены опубликованные снимки игры. Механики проверены по описанию игры или вводному экрану.

[Архивный кадр 1 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `84935e6f651bd816e32b`

[Архивный кадр 2 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `ca3327c870e35591145d`

[Источник](https://bonustiime.com/slots/all-slots/bank-basher-2-vegas/)

## Рисовка обложки

*Обложка*

Лысый боксёр в синих перчатках на красном фоне

[Источник](https://studio.engine.io/api/asset/image/01a144dc-4fe5-7b26-867b-997566805d39)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 14, именованных клипов — 153. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| boxer.skel · punch · `Анимации.html#game=006&q=boxer.skel+punch` | Длительность 0,33333 с | Метки 0,13333 с — `punch_on`. Кости `head`, `arm_a`, `upperarm_a_punch`, `boxer`. |
| symbols.skel · prize_collection · `Анимации.html#game=006&q=symbols.skel+prize_collection` | Длительность 0,86667 с | Метки 0,4 с — `prize_collect`. Кости `prize`, `prize_icon_a`, `prize_icon_b`, `prize_icon_c`. |
| Big_Wins.json · a_big_intro · `Анимации.html#game=006&q=Big_Wins.json+a_big_intro` | Последний ключ 1 с | Кости `boxer_a_big`, `big_b_upperarm`, `big_a_upperarm`, `bws_a_big_MID`. |
| fs_outro.json · tw_intro · `Анимации.html#game=006&q=fs_outro.json+tw_intro` | Последний ключ 1 с | Кости `boxer_a_big`, `slot_value`, `slot_totalwin`, `big_a_upperarm`. |
| loader.json · loader_outro · `Анимации.html#game=006&q=loader.json+loader_outro` | Последний ключ 2 с | Кости `loader_dial`, `loader_floorflash`, `loader`, `vignette`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=006`

## Звуки и музыка · карта клиента

*Настройки клиента*

Имена взяты из звуковой карты этой версии. Они позволяют найти дорожки остановки, расчёта или перехода. Синхронность с жестом и слышимая громкость требуют записи.

| Группа | Идентификаторы |
|---|---|
| Посадка и остановки | `sfx_prizesymbol_land`, `sfx_prizesymbol_special_land`, `sfx_reel_stop_1`, `sfx_reel_stop_2`, `sfx_reel_stop_3`, `sfx_reel_stop_4`, `sfx_reel_stop_5` |
| Выигрыш и счёт | `bb2_bgm_winlevel_loop`, `bb2_sfx_dynamite_win`, `bb2_sfx_fs_win`, `bb2_sfx_magnet_win`, `bb2_sfx_switch_win`, `sfx_bigwin_coinloop_loop`, `sfx_bigwin_coinloop_start`, `sfx_highsymbol_win` |
| Ожидание | `sfx_anticipation` |
| Бонус | `bb2_vo_announcer_fs_start_1`, `bb2_vo_announcer_fs_start_2`, `bgm_bonus`, `jng_fs_intro_end`, `jng_fs_intro_start`, `jng_fs_outro_end`, `jng_fs_outro_start` |
| scene | `bb2_bgm_winlevel_loop`, `bgm_base`, `bgm_bonus` |
| mechanic | `bb2_sfx_magnet_collect`, `sfx_boxer_collect`, `sfx_collector_intro`, `sfx_prize_multiply`, `sfx_prizecollect_1`, `sfx_prizecollect_10`, `sfx_prizecollect_11`, `sfx_prizecollect_12` |

[Источник](https://twist.live.engine.io/48-bank-basher-2/v14/assets/audio/sounds.json)

## Показатели Engine Insights

*Справка*

Оборот 44 724 704 USD · игроков 19 206 · ставок 13 000 390 · RTP 96.61% · дата релиза по данным Engine 2026-10-14.

[Источник](https://studio.engine.io/insights/games/twist/48-bank-basher-2?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Клипы Spine |
| Поле, рисовка и нижняя панель | Архивный разбор |
| Символы и их движение | События Spine |
| Выигрыш и крупные суммы | Клипы Spine |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка |
| Вход в бонус | Серия кадров |
| Бонусная игра | Отдельного разбора пока нет |
| Выход и зачисление | Клипы Spine |
| Маскот и взаимодействия | События Spine |
| Задний план и эффекты | Отдельного разбора пока нет |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `0ade57f66ec57e0abd75`

[Карточка Engine Insights](https://studio.engine.io/insights/games/twist/48-bank-basher-2)

[Игровая галерея BonusTiime](https://bonustiime.com/slots/all-slots/bank-basher-2-vegas/)

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `84935e6f651bd816e32b` | `references/gallery/twist--48-bank-basher-2-1.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `ca3327c870e35591145d` | `references/gallery/twist--48-bank-basher-2-2.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `aac32613dfac2e579df7` | `references/gallery/repeat-007-feature-3.jpg` | [atlas-files-005.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-005.zip) |
| `d6e6e4f3498af1f23afa` | `references/gallery/repeat-007-buy-choice.jpg` | [atlas-files-005.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-005.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `0ade57f66ec57e0abd75` | `references/production/006-48-bank-basher-2.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
