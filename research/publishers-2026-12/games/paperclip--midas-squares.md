[← Paperclip Gaming](../publishers/paperclip.md) · [Все издатели](../README.md)

# Midas Squares

**Paperclip Gaming** · №5 среди слотов издателя · №27 в общей таблице Engine по обороту.

| Оборот, USD | Ставки | Игроки | Ставка в среднем, USD | RTP, поле facts | maxWin, поле facts |
|---:|---:|---:|---:|---:|---:|
| 18 156 328 | 5 923 363 | 36 227 | 3.07 | 96.70 % | 25000× |

Окно 11 ноября — 10 декабря 2026 года, UTC. Доля игры в обороте издателя 7,0 %. За предшествующее окно оборот составил 9 696 415 USD, изменение 87,2 %. [Снимок карточки](../data/games/paperclip/midas-squares.json) · [Engine Insights](https://studio.engine.io/insights/games/paperclip/midas-squares?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/paperclip/midas-squares)

Разбор сцен опирается на конкретные сборки из предыдущего атласа. Его рыночный срез охватывал 5 ноября — 4 декабря. Версии и типы свидетельств указаны у наблюдений. [Исходное досье razbor200](https://github.com/Mentosha/razbor200/blob/4853f96/catalog/cards/022-midas-squares.md)

## Внешняя видеозапись

Фрагмент стрима havengambles, 30 с. В описании отмечен рост множителя на поле. [Epic x16,384 Multiplier in Midas Squares Live Stream! · ClipRally](https://cliprally.com/clips/aea695f0-6c80-4fa2-b5ca-5e9bc868e336)

## Несколько сумм за одно раскрытие

*Новый сеанс демо · окно 880×550*

Поле окружает цветочная рама; справа Мидас поднимает руку, слева видна светлая ротонда. В 25,98 с на доске есть выделенный квадрат ×16. В 30,67 с старые символы уходят горизонтальными рядами, в 33,64 с новые образуют ступени слева. К 37,20 с неподвижная часть поля затемнена: у нижней группы появляется 0.06, а активные яблоки и свитки сохраняют цвет. В 42,55 с одновременно читаются 0.50 справа и 0.15 у нижнего центра. В 46,70 с под продолжающимся каскадом панель показывает 0.65. Ответ демо также зафиксировал каскад и общую выплату 0.65×. Сохранение позиции каждой суммы помогает связать её с конкретной группой, даже когда персонаж ещё двигается сбоку.

![Кадр демосеанса · 25.98 с](../media/paperclip/midas-squares/capture-field.jpg)

![Кадр демосеанса · 30.67 с](../media/paperclip/midas-squares/capture-action-0-0.jpg)

![Кадр демосеанса · 37.2 с](../media/paperclip/midas-squares/capture-action-0-2.jpg)

![Кадр демосеанса · 42.55 с](../media/paperclip/midas-squares/capture-action-0-3.jpg)

При тесте нескольких побед сравните, успевают ли зрители найти обе группы до появления общего итога. Яркость персонажа на правом краю можно менять независимо от яркости активной группы.

[Видеозапись сеанса](../media/paperclip/midas-squares/demo.webm)

Время у снимков отсчитывается от начала сеанса. Видео снято без звуковой дорожки. [Версия демо](https://paperclip.live.engine.io/midas-squares/v4/)

## Таймлайны текущей сборки

Длительность измерена в координатах анимации при скорости 1×. Для каждого ресурса показаны первые именованные клипы. [Все названия и SHA-256](../data/timelines/paperclip--midas-squares.json)

| Риг | Костей | Клипов | Примеры |
|---|---:|---:|---|
| [ms_transition.skel](https://paperclip.live.engine.io/midas-squares/v4/assets/ms_transition.skel) | 80 | 1 | `transition` 2.9 с |
| [ms_backgrounds.skel](https://paperclip.live.engine.io/midas-squares/v4/assets/ms_backgrounds.skel) | 422 | 12 | `0_base_idle` 20 с, `0_bonus_idle` 20 с, `0_epic_idle` 20 с, `1_zoom_in` 1.66667 с, `1_zoom_out` 1.66667 с |
| [ms_character.skel](https://paperclip.live.engine.io/midas-squares/v4/assets/ms_character.skel) | 217 | 3 | `idle` 13.7 с, `upgrade` 3 с, `win` 8.1 с |
| [ms_reel_antic.skel](https://paperclip.live.engine.io/midas-squares/v4/assets/ms_reel_antic.skel) | 156 | 3 | `intro` 2 с, `loop` 2 с, `outro` 1 с |
| [ms_reelhouse.skel](https://paperclip.live.engine.io/midas-squares/v4/assets/ms_reelhouse.skel) | 562 | 12 | `0_mobile` 0 с, `1_idle` 4.66667 с, `1_reel_antic` 4.66667 с, `1_splash_intro` 1.66667 с, `1_splash_outro` 1.06667 с |
| [ms_screens.skel](https://paperclip.live.engine.io/midas-squares/v4/assets/ms_screens.skel) | 1119 | 17 | `bigwin` 2 с, `epicwin` 7.06667 с, `epic_golden_bonus_intro` 1.7 с, `epic_golden_bonus_outro` 1.3 с, `god_golden_bonus_intro` 1.7 с |
| [ms_symbols.skel](https://paperclip.live.engine.io/midas-squares/v4/assets/ms_symbols.skel) | 240 | 32 | `backer_square_end` 0.4 с, `backer_square_start` 1 с, `backer_squeare_static` 1.33333 с, `backer_squeare_upgrade` 1.33333 с, `bonus_land` 0.66667 с |

## Статический разбор клиента

[Артефакты, SHA-256 и результаты](../data/rea/paperclip--midas-squares.json)

Выбранный риг **ms_character.skel** · Spine 4.3.26 · костей 217 · анимаций 3. Приведены длительности файлов при 1×. [Файл сборки](https://paperclip.live.engine.io/midas-squares/v4/assets/ms_character.skel)

| Клип | Длительность, с | Каналы | Метки событий |
|---|---:|---|---|
| `win` | 8.1 | RGBA, Attachment, Alpha, Rotate, Translate | 3.06667 с · `transition_trigger` |
| `upgrade` | 3 | RGBA, Attachment, Alpha, Rotate, TranslateX | — |
| `idle` | 13.7 | RGBA, Attachment, Alpha, TranslateX, TranslateY | — |

## Рисовка и читаемость · Геометрическая графика, Объём и блики

*Опубликованный кадр · архив razbor200*

Рубины, сердца и ромбы отделяются собственной геометрией и яркими гранями от почти чёрного игрового поля. Вокруг него цветущие колонны, кусты и король выполнены намного крупнее. У короля и оправы поля повторяются жёлтые акценты.

[Источник](https://bonustiime.com/slots/all-slots/midas-squares/)

![Игровое поле · опубликованный экран](../media/paperclip/midas-squares/1678db6c3d.jpg)

Игровое поле · опубликованный экран

## Золотой квадрат растёт вслед за группами

*Справка · архив razbor200*

Кластер от пяти запускает каскад. Golden Square начинает с области 3×3 и собственного коэффициента. С каждым каскадом значение удваивается, зона добавляет ряд или колонку в направлении наибольшего числа кластеров. В Epic Golden Bonus достигнутый размер сохраняется.

## Режимы и условия

*Справка · архив razbor200*

В архивном меню отмечены Ante, Super, Epic, King Midas и Mystery с опубликованными раскладами. Для конкретной покупки сверяйте её собственные вероятности.

## Проверка для своего прототипа

*Гипотеза · архив razbor200*

Сначала обозначьте сторону следующего расширения, затем выдвиньте только новую границу. Цифру множителя оставьте на старом месте до завершения роста.

## У множителя отдельная метка между четвёртой и пятой остановками

*Журнал демо · архив razbor200*

На 4,089 с клиент одновременно вызвал p_mdsq_reel_stop_3 и p_shared_symbols_land_0. На 4,163 с появился отдельный p_mdsq_mult_land, спустя 74 мс после этой пары. До следующей остановки p_mdsq_reel_stop_4 осталось 1,120 с. У множителя есть собственное место в последовательности, даже когда остановка и обычное приземление символа зарегистрированы вместе.

Отметки одного демосеанса отсчитаны от команды спина. Это время вызовов Web Audio в браузере. Для измерения слышимого начала, громкости и наложения дорожек нужен звукозаписанный сигнал.

[Источник](https://paperclip.live.engine.io/midas-squares/v4/assets/ms_sounds.json)

## Множитель подписан внутри группы клеток

*Серия кадров · архив razbor200*

В первой раскладке фиолетовая рамка объединяет сразу шесть символов в центре, поверх них стоит ×16. Выше и ниже отдельно видны золотые фигуры. Во время спина остаются две узкие полосы символов слева и пустое тёмное поле справа, а король с яблоком и фонтан остаются видны. В следующей раскладке помечен уже другой участок.

![21.00–21.56 с от открытия демо](../media/paperclip/midas-squares/f53054dcf8.jpg)

21.00–21.56 с от открытия демо

![6.44–6.56 с после команды спина](../media/paperclip/midas-squares/2b9bcaa1a4.jpg)

6.44–6.56 с после команды спина

## Выбранная волатильность находится над шестью исходами

*Серия кадров · архив razbor200*

На пресете Normal над картами указаны 6,3% Profit chance и Any bonus 1 in 222 для базы. У Mystery за $500 отдельно перечислены No feature 49%, Super 40%, Epic 10%, King Midas Bonus 1%. С балансом $999 карта Midas Spin за $1 000 показана полупрозрачной. Это данные конкретного пресета при ставке $1.

![33.41–33.56 с от открытия демо](../media/paperclip/midas-squares/d948a72804.jpg)

33.41–33.56 с от открытия демо

## Расчёт спина · события демораунда

*Журнал демо · архив razbor200*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `s` → `reveal` → `totalWin` → `finalWin`.

[Источник](https://paperclip.live.engine.io/midas-squares/v4/)

## Движение до ввода · сравнение кадров

*Серия кадров · архив razbor200*

От окончания первого захвата до начала второго прошло 1,17 с. При делении экрана на девять зон больше всего изменившихся пикселей оказалось в центре. Изменения выше порога затронули около 22,0% уменьшенного кадра. Слева и посередине показаны исходные состояния, справа изменения выделены тёплым цветом. Между захватами не подавалась команда спина, наведения или нажатия. Причину движения можно уточнить по видео.

[Источник](https://paperclip.live.engine.io/midas-squares/v4/)

![Два состояния до спина и карта различий](../media/paperclip/midas-squares/09af250505.jpg)

Два состояния до спина и карта различий

## После команды спина · кадры по времени

*Кадры демо · архив razbor200*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Источник](https://paperclip.live.engine.io/midas-squares/v4/)

![После команды спина · последовательность кадров](../media/paperclip/midas-squares/e8493ad30a.jpg)

После команды спина · последовательность кадров

## Звук спина · журнал запуска

*Журнал демо · архив razbor200*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.062 с | `ms_sounds.ogg` | p_shared_click |
| 0.063 с | `ms_sounds.ogg` | p_mdsq_reel_start |
| 0.063 с | `ms_sounds.ogg` | p_shared_reel_spin |
| 0.063 с | `ms_sounds.ogg` | p_shared_reel_spin |
| 1.722 с | `ms_sounds.ogg` | p_mdsq_reel_stop_0 |
| 1.723 с | `ms_sounds.ogg` | p_shared_symbols_land_3 |
| 2.424 с | `ms_sounds.ogg` | p_mdsq_reel_stop_1 |
| 2.424 с | `ms_sounds.ogg` | p_shared_symbols_land_1 |
| 2.901 с | `ms_sounds.ogg` | p_shared_symbols_land_4 |
| 2.902 с | `ms_sounds.ogg` | p_mdsq_reel_stop_2 |
| 4.089 с | `ms_sounds.ogg` | p_mdsq_reel_stop_3 |
| 4.089 с | `ms_sounds.ogg` | p_shared_symbols_land_0 |
| 4.163 с | `ms_sounds.ogg` | p_mdsq_mult_land |
| 5.283 с | `ms_sounds.ogg` | p_mdsq_reel_stop_4 |
| 5.284 с | `ms_sounds.ogg` | p_shared_symbols_land_1 |

[Источник](https://paperclip.live.engine.io/midas-squares/v4/assets/ms_sounds.json)

## Рисовка обложки

*Обложка · архив razbor200*

Золотая женская фигура в окружении монет

[Источник](https://studio.engine.io/api/asset/image/01a15158-af8b-79b6-b85e-24476a2c98df)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента · архив razbor200*

Файлов ригов в этой версии — 7, именованных клипов — 80. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| [ms_screens.skel · epicwin](../data/archived-rigs/paperclip--midas-squares.json) | Длительность 7,06667 с | Метки 0,4 с — `big` / 1,76667 с — `super` / 3,2 с — `mega` / 4,9 с — `epic`. Кости `big_win_leaf`, `big_win_rose`, `big_win_rose2`, `big_win_text`. |
| [ms_character.skel · win](../data/archived-rigs/paperclip--midas-squares.json) | Длительность 8,1 с | Метки 3,06667 с — `transition_trigger`. Кости `character_apple`, `character_apple14`, `character_body`, `character_body2`. |
| [ms_transition.skel · transition](../data/archived-rigs/paperclip--midas-squares.json) | Длительность 2,9 с | Метки 0,76667 с — `transition`. Кости `all2`, `all4`, `bone`, `rose_nocolor`. |
| [ms_reel_antic.skel · intro](../data/archived-rigs/paperclip--midas-squares.json) | Длительность 2 с | Кости `all4`, `all5`, `all6`, `all7`. |
| [ms_backgrounds.skel · 0_base_idle](../data/archived-rigs/paperclip--midas-squares.json) | Длительность 20 с | Кости `base_background_cloud_1`, `base_background_cloud_2`, `base_background_cloud_3`, `base_background_cloud_4`. |

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр · архив razbor200*

Выделенная зона рамкой окружает центр сетки камней. Значение ×16 написано поверх центрального совпадения. Мидас стоит справа вне поля.

Карта Doubling Multis показывает несколько состояний квадратных клеток рядом. Gold Spins вынесены на собственную карточку.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/midas-squares/)

## Игровое поле · опубликованный экран

*Опубликованный кадр · архив razbor200*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/12/paperclip-midas-squares-slot-game-preview.webp)

[Источник](https://bonustiime.com/slots/all-slots/midas-squares/)

![Midas Squares · игровое поле](../media/paperclip/midas-squares/1678db6c3d.jpg)

Midas Squares · игровое поле

## Меню покупки · опубликованный экран

*Опубликованный кадр · архив razbor200*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/12/paperclip-midas-squares-bonus-buy.webp)

[Источник](https://bonustiime.com/slots/all-slots/midas-squares/)

![Midas Squares · меню покупки](../media/paperclip/midas-squares/00fc3c550f.jpg)

Midas Squares · меню покупки

## Заставка · опубликованный экран

*Опубликованный кадр · архив razbor200*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/12/paperclip-midas-squares-intro-screen.webp)

[Источник](https://bonustiime.com/slots/all-slots/midas-squares/)

![Midas Squares · заставка](../media/paperclip/midas-squares/71a7587a23.jpg)

Midas Squares · заставка

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента · архив razbor200*

В перечне ресурсов сборки указаны `ms_transition.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/midas-squares/v4/assets/index-CsKgQmVS.js)

## Маскот и его реакции · ресурсы сборки

*Настройки клиента · архив razbor200*

В перечне ресурсов сборки указаны `ms_character.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/midas-squares/v4/assets/index-CsKgQmVS.js)

## Задний план и оформление поля · ресурсы сборки

*Настройки клиента · архив razbor200*

В перечне ресурсов сборки указаны `ms_reelhouse.skel`, `ms_backgrounds.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/midas-squares/v4/assets/index-CsKgQmVS.js)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента · архив razbor200*

В перечне ресурсов сборки указаны `ms_symbols.skel`, `ms_reel_antic.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/midas-squares/v4/assets/index-CsKgQmVS.js)

## Звуки и музыка · карта клиента

*Настройки клиента · архив razbor200*

Имена взяты из звуковой карты этой версии. Они позволяют найти дорожки остановки, расчёта или перехода. Синхронность с жестом и слышимая громкость требуют записи.

| Группа | Идентификаторы |
|---|---|
| Посадка и остановки | `p_mdsq_reel_stop_0`, `p_mdsq_reel_stop_1`, `p_mdsq_reel_stop_2`, `p_mdsq_reel_stop_3`, `p_mdsq_reel_stop_4`, `p_mdsq_reel_stop_5`, `p_mdsq_reel_stop_6`, `p_shared_symbols_land_0` |
| Выигрыш и счёт | `p_mdsq_fs_win`, `p_shared_totalwin_big`, `p_shared_totalwin_intro`, `p_shared_totalwin_outro`, `p_shared_totalwin_small`, `p_shared_cluster_win_0`, `p_shared_cluster_win_1`, `p_shared_cluster_win_2` |
| Ожидание | `p_mdsq_anticipation_loop` |
| Бонус | `p_mdsq_amb_golden_bonus_loop`, `p_mdsq_amb_king_midas_bonus_loop`, `p_mdsq_bgm_golden_bonus_fanfare`, `p_mdsq_bgm_golden_bonus_l0`, `p_mdsq_bgm_golden_bonus_l1`, `p_mdsq_bgm_golden_bonus_l2`, `p_mdsq_bgm_king_midas_bonus_fanfare`, `p_mdsq_bgm_king_midas_bonus_l0` |
| scene | `p_mdsq_bgm_base_l0`, `p_mdsq_bgm_base_l1`, `p_mdsq_bgm_base_l2`, `p_mdsq_bgm_golden_bonus_fanfare`, `p_mdsq_bgm_golden_bonus_l0`, `p_mdsq_bgm_golden_bonus_l1`, `p_mdsq_bgm_golden_bonus_l2`, `p_mdsq_bgm_king_midas_bonus_fanfare` |

[Источник](https://paperclip.live.engine.io/midas-squares/v4/assets/ms_sounds.json)

## Маскот и его реакции · длительности клипов

*Настройки клиента · архив razbor200*

Риг `ms_character.skel`, версия формата Spine 4.3.26, костей: 217. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| idle | 13.700 с |
| upgrade | 3.000 с |
| win | 8.100 с |

[Источник](https://paperclip.live.engine.io/midas-squares/v4/assets/ms_character.skel)

## Задний план и оформление поля · длительности клипов

*Настройки клиента · архив razbor200*

Риг `ms_backgrounds.skel`, версия формата Spine 4.3.26, костей: 422. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| 0_base_idle | 20.000 с |
| 0_bonus_idle | 20.000 с |
| 0_epic_idle | 20.000 с |
| 1_zoom_in | 1.667 с |
| 1_zoom_out | 1.667 с |
| 2_from_base_bonus_enter | 0.667 с |
| 2_from_base_epic_enter | 0.667 с |
| 2_from_bonus_base_enter | 0.667 с |
| 2_from_bonus_epic_enter | 0.667 с |
| 2_from_epic_base_enter | 0.667 с |
| 2_from_epic_bonus_enter | 0.667 с |
| 3_shake | 0.333 с |

[Источник](https://paperclip.live.engine.io/midas-squares/v4/assets/ms_backgrounds.skel)

## Символы, эффекты и движение · длительности клипов

*Настройки клиента · архив razbor200*

Риг `ms_symbols.skel`, версия формата Spine 4.3.26, костей: 240. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| backer_square_end | 0.400 с |
| backer_square_start | 1.000 с |
| backer_squeare_static | 1.333 с |
| backer_squeare_upgrade | 1.333 с |
| bonus_land | 0.667 с |
| bonus_static | 2.000 с |
| bonus_win | 1.333 с |
| dissolve | 0.433 с |
| h1_land | 0.500 с |
| h1_spawn | 0.650 с |
| h1_static | 2.000 с |
| h1_win | 0.800 с |
| h2_land | 0.500 с |
| h2_spawn | 0.650 с |
| h2_static | 0.000 с |
| h2_win | 0.800 с |
| h3_land | 0.500 с |
| h3_spawn | 0.650 с |
| h3_static | 0.000 с |
| h3_win | 0.800 с |
| l1_spawn | 0.650 с |
| l1_static | 0.000 с |
| l1_win | 0.800 с |
| l2_spawn | 0.650 с |
| l2_static | 0.000 с |
| l2_win | 0.800 с |
| l3_spawn | 0.650 с |
| l3_static | 0.000 с |
| l3_win | 0.800 с |
| l4_spawn | 0.650 с |
| l4_static | 0.000 с |
| l4_win | 0.800 с |

[Источник](https://paperclip.live.engine.io/midas-squares/v4/assets/ms_symbols.skel)

## Символы, эффекты и движение · длительности клипов

*Настройки клиента · архив razbor200*

Риг `ms_reel_antic.skel`, версия формата Spine 4.3.26, костей: 156. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| intro | 2.000 с |
| loop | 2.000 с |
| outro | 1.000 с |

[Источник](https://paperclip.live.engine.io/midas-squares/v4/assets/ms_reel_antic.skel)

## Вход, выход и бонусная сцена · длительности клипов

*Настройки клиента · архив razbor200*

Риг `ms_transition.skel`, версия формата Spine 4.3.26, костей: 80. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| transition | 2.900 с |

[Источник](https://paperclip.live.engine.io/midas-squares/v4/assets/ms_transition.skel)
