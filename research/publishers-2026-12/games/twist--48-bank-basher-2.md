[← Twist Gaming](../publishers/twist.md) · [Все издатели](../README.md)

# Bank Basher 2 Vegas

**Twist Gaming** · №1 среди слотов издателя · №7 в общей таблице Engine по обороту.

| Оборот, USD | Ставки | Игроки | Ставка в среднем, USD | RTP, поле facts | maxWin, поле facts |
|---:|---:|---:|---:|---:|---:|
| 48 099 949 | 12 219 089 | 18 626 | 3.94 | 96.61 % | 20000× |

Окно 11 ноября — 10 декабря 2026 года, UTC. Доля игры в обороте издателя 31,3 %. За предшествующее окно оборот составил 51 457 135 USD, изменение -6,5 %. [Снимок карточки](../data/games/twist/48-bank-basher-2.json) · [Engine Insights](https://studio.engine.io/insights/games/twist/48-bank-basher-2?range=30d) · [Демо](https://launcher.juiceplay.com/?engine=1&game=48-bank-basher-2&provider=twist)

Разбор сцен опирается на конкретные сборки из предыдущего атласа. Его рыночный срез охватывал 5 ноября — 4 декабря. Версии и типы свидетельств указаны у наблюдений. [Исходное досье razbor200](https://github.com/Mentosha/razbor200/blob/4853f96/catalog/cards/006-48-bank-basher-2.md)

## Внешняя видеозапись

Раздел Recent wins на странице Twist. Выберите Bank Basher 2 Vegas от leonie (1:07) или jay (1:00). [Twist Gaming · CircusFYI, Recent wins](https://www.circus.fyi/casinos/studio/twist)

## Переход через сцену казино и ожидание удара

*Новый сеанс демо · окно 880×550*

На заставке три рамки показывают максимальный выигрыш, боксёра Tike Myson и эффект Punch Up Multiplier. В 43,53–45,91 с плашки уходят по очереди, открывая зал казино с разбросанными предметами и лежащим человеком. В 48,28 и 50,66 с точка обзора смещается от пола к стене с автоматами. К 53,64 с поверх этой же сцены уже собрана золотая рамка и поле с боксёром в синих перчатках. Исходная композиция объединяет цену приза и персонажа в одну область действия. В 58,38 с поле перерисовывается, кнопку занимает чёрный квадрат; к 64,33 с видны призы 0.50, 2, 1 и 0.20, кнопка снова со стрелкой. Появление ценностей в этом нулевом раунде не зачисляет их игроку. По правилам, чтобы собрать приз, боксёр должен ударить предмет перед собой; в других исходах удар убирает символ и запускает падение.

![Кадр демосеанса · 39.97 с](../media/twist/48-bank-basher-2/capture-opening.jpg)

![Кадр демосеанса · 45.91 с](../media/twist/48-bank-basher-2/capture-entry-2.jpg)

![Кадр демосеанса · 50.66 с](../media/twist/48-bank-basher-2/capture-entry-4.jpg)

![Кадр демосеанса · 64.33 с](../media/twist/48-bank-basher-2/capture-action-0-2.jpg)

Отведите достаточно времени на различение трёх действий: разворот боксёра, контакт с целью и сбор суммы. В малой раскладке можно проверить, способен ли зритель до удара указать клетку, которая исчезнет.

[Видеозапись сеанса](../media/twist/48-bank-basher-2/demo.webm)

Время у снимков отсчитывается от начала сеанса. Видео снято без звуковой дорожки. [Версия демо](https://twist.live.engine.io/48-bank-basher-2/v14/)

## Таймлайны текущей сборки

Длительность измерена в координатах анимации при скорости 1×. Для каждого ресурса показаны первые именованные клипы. [Все названия и SHA-256](../data/timelines/twist--48-bank-basher-2.json)

| Риг | Костей | Клипов | Примеры |
|---|---:|---:|---|
| [boxer.skel](https://twist.live.engine.io/48-bank-basher-2/v14/assets/spines/boxer/boxer.skel) | 17 | 5 | `idle` 2 с, `land` 0.5 с, `punch` 0.33333 с, `punch2` 0.33333 с, `punch_miss` 0.5 с |
| [symbols.skel](https://twist.live.engine.io/48-bank-basher-2/v14/assets/spines/symbolsNew/symbols.skel) | 149 | 48 | `dissolve` 0 с, `dynamite_active` 1.6 с, `h1_punched` 0.33333 с, `h1_static` 0 с, `h1_win` 2 с |

## Статический разбор клиента

[Артефакты, SHA-256 и результаты](../data/rea/twist--48-bank-basher-2.json)

Выбранный риг **Big_Wins.json** · Spine 4.2.43 · костей 71 · анимаций 13. Приведены длительности файлов при 1×. [Файл сборки](https://twist.live.engine.io/48-bank-basher-2/v14/assets/spines/bigWins/Big_Wins.json)

| Клип | Длительность, с | Каналы | Метки событий |
|---|---:|---|---|
| `e_max_intro` | 1 | Attachment, RGBA, Alpha, Rotate, Scale | — |
| `d_epic_intro` | 1 | Attachment, RGBA, Rotate, Scale, Translate | — |
| `c_mega_intro` | 1 | Attachment, RGBA, Rotate, Translate, Scale | — |
| `b_super_intro` | 1 | Attachment, Rotate, Shear, Translate, Scale | — |
| `f_bigwins_outro` | 0.5 | RGBA, Scale, Translate | — |
| `a_big_intro` | 1 | RGBA, Attachment, Rotate, Translate, Scale | — |
| `f_bigwins_loop` | 1 | Attachment, Scale, Translate, Sequence | — |

## Рисовка и читаемость · Контурная иллюстрация, Плоская заливка

*Архивный разбор · архив razbor200*

Карты, монеты и персонажи выглядят как небольшие вырезанные рисунки на общей оливковой подложке. Тонкие тёмные линии обозначают лицо и жест, а край поля выделяют отдельные лампочки. Ряды автоматов вдоль стены заметно бледнее символов.

[Источник](https://bonustiime.com/slots/all-slots/bank-basher-2-vegas/)

![Рисовка, поле и компоновка · архив](../media/twist/48-bank-basher-2/84935e6f65.jpg)

Рисовка, поле и компоновка · архив

## Удар боксёра продолжает цепочку

*Справка · архив razbor200*

На поле 5×4 действуют 24 фиксированные линии, от трёх символов слева направо. Боксёр бьёт предмет прямо перед собой. Шесть фиолетовых автоматов открывают Hold and Re-Spin, в котором Тайк накапливает множители, а серия ударов встречается чаще.

[Источник](https://studio.engine.io/insights/games/twist/48-bank-basher-2?range=30d)

## Режимы и условия

*Справка · архив razbor200*

Шесть режимов от 1× до 500× — Base, Super Ante, Ante, Mike Ante, Bonus и Super Bonus.

[Источник](https://studio.engine.io/insights/games/twist/48-bank-basher-2?range=30d)

## Значки меняют следующую цель боксёра

*Справка · архив razbor200*

После удара занятый символ исчезает и свободное место заполняется. Магнит подтягивает приз, Switch разворачивает боксёра, Dynamite забирает остальные призы. В Hold and Re-Spin стартуют с трёх оставшихся ходов. Новый приз или боксёр восстанавливает счётчик до трёх, а на позиции боксёра может остаться множитель до 50×.

[Источник](https://juiceplay.com/games/bank-basher-2-vegas)

## Проверка для своего прототипа

*Гипотеза · архив razbor200*

Для длинной цепочки ведите акцент от кулака к соседней клетке. Если очередной замах начинается раньше контакта, зритель теряет порядок расчёта.

## Два попадания и промах отмечают удар в один момент клипа

*События Spine · архив razbor200*

У боксёра последний ключ punch и punch2 расположен на 0,333 с, а у punch_miss — на 0,500 с. Во всех трёх дорожках одно и то же именное событие punch_on стоит на 0,133 с. Подготовка сигнала оставляет больше времени после него именно в варианте промаха. У отдельного символа приза в клипе prize_punched событие prize_collect стоит на 0,200 с от начала этого клипа. Отсчёты принадлежат разным ригам. Время между ударом и сбором на экране этим файлом не задано.

[Источник](https://twist.live.engine.io/48-bank-basher-2/v14/assets/spines/boxer/boxer.skel)

## У пяти уровней выигрыша одинаковая длина вступительного клипа

*Клипы Spine · архив razbor200*

В Big_Wins v14 у каждой ступени от big до max есть отдельная пара intro и idle. У всех пяти intro последний ключ стоит на 1,000 с. Вариант mega анимирует в том числе кость mega_mayhem_shake. Общий выход f_bigwins_outro имеет последний ключ на 0,500 с. Для итога бесплатных вращений используется другой файл. Его tw_intro и tw_outro анимируют slot_value и slot_totalwin, их последние ключи стоят на 1,000 и 0,500 с. Время удержания суммы игроком по ригам не определяется.

[Источник](https://twist.live.engine.io/48-bank-basher-2/v14/assets/spines/bigWins/Big_Wins.json)

## Деньги напечатаны на маленьких автоматах

*Серия кадров · архив razbor200*

На ноябрьском опубликованном кадре зал казино и большие автоматы уходят в глубину справа. Внутри поля эти же автоматы уменьшены до символов с монетами и суммами $10, $100 и $200. Боксёр занимает собственную клетку. На трёх вводных картах отдельно показаны предел выплаты, Тайк и удар с множителем.

[Источник](https://bonustiime.com/slots/all-slots/bank-basher-2-vegas/)

![Иллюстрация к наблюдению](../media/twist/48-bank-basher-2/84935e6f65.jpg)

Иллюстрация к наблюдению

![Иллюстрация к наблюдению](../media/twist/48-bank-basher-2/ca3327c870.jpg)

Иллюстрация к наблюдению

## Пять действий различаются ещё до подтверждения

*Серия кадров · архив razbor200*

В записи экрана BUY FEATURE три зелёные кнопки ACTIVATE относятся к Boost $5, Tike Myson Takeover $20 и Boxer on All Spins $50. У двух Hold and Re-Spin за $200 и $500 кнопки жёлтые, с надписью BUY. После выбора Boost остаётся одна карта с тремя маленькими автоматами, суммой списания $5 и двумя действиями BACK и CONFIRM. Оба изображения сняты в меню при ставке $1.

[Источник](https://twist.live.engine.io/48-bank-basher-2/v14/)

![Иллюстрация к наблюдению](../media/twist/48-bank-basher-2/aac32613df.jpg)

Иллюстрация к наблюдению

![Иллюстрация к наблюдению](../media/twist/48-bank-basher-2/d6e6e4f349.jpg)

Иллюстрация к наблюдению

## Рисовка, поле и компоновка · архив

*Архивный разбор · архив razbor200*

В центре — узкий автомат с пятью зелёными полосами, с обеих сторон зал казино. У колеса рулетки, карт, бокала, портрета полицейского и боксёра разные силуэты. Маленькие автоматы на поле несут сумму или значок действия. Просмотрены опубликованные снимки игры. Механики проверены по описанию игры или вводному экрану.

[Источник](https://bonustiime.com/slots/all-slots/bank-basher-2-vegas/)

![Архивный кадр 1](../media/twist/48-bank-basher-2/84935e6f65.jpg)

Архивный кадр 1

![Архивный кадр 2](../media/twist/48-bank-basher-2/ca3327c870.jpg)

Архивный кадр 2

## Рисовка обложки

*Обложка · архив razbor200*

Лысый боксёр в синих перчатках на красном фоне

[Источник](https://studio.engine.io/api/asset/image/01a144dc-4fe5-7b26-867b-997566805d39)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента · архив razbor200*

Файлов ригов в этой версии — 14, именованных клипов — 153. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| [boxer.skel · punch](../data/archived-rigs/twist--48-bank-basher-2.json) | Длительность 0,33333 с | Метки 0,13333 с — `punch_on`. Кости `head`, `arm_a`, `upperarm_a_punch`, `boxer`. |
| [symbols.skel · prize_collection](../data/archived-rigs/twist--48-bank-basher-2.json) | Длительность 0,86667 с | Метки 0,4 с — `prize_collect`. Кости `prize`, `prize_icon_a`, `prize_icon_b`, `prize_icon_c`. |
| [Big_Wins.json · a_big_intro](../data/archived-rigs/twist--48-bank-basher-2.json) | Последний ключ 1 с | Кости `boxer_a_big`, `big_b_upperarm`, `big_a_upperarm`, `bws_a_big_MID`. |
| [fs_outro.json · tw_intro](../data/archived-rigs/twist--48-bank-basher-2.json) | Последний ключ 1 с | Кости `boxer_a_big`, `slot_value`, `slot_totalwin`, `big_a_upperarm`. |
| [loader.json · loader_outro](../data/archived-rigs/twist--48-bank-basher-2.json) | Последний ключ 2 с | Кости `loader_dial`, `loader_floorflash`, `loader`, `vignette`. |

## Звуки и музыка · карта клиента

*Настройки клиента · архив razbor200*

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
