[← Paperclip Gaming](../publishers/paperclip.md) · [Все издатели](../README.md)

# Kraken Slayer

**Paperclip Gaming** · №4 среди слотов издателя · №24 в общей таблице Engine по обороту.

| Оборот, USD | Ставки | Игроки | Ставка в среднем, USD | RTP, поле facts | maxWin, поле facts |
|---:|---:|---:|---:|---:|---:|
| 18 821 385 | 15 210 922 | 46 129 | 1.24 | 96.70 % | 55555× |

Окно 11 ноября — 10 декабря 2026 года, UTC. Доля игры в обороте издателя 7,3 %. За предшествующее окно оборот составил 1 740 731 USD, изменение 981,2 %. [Снимок карточки](../data/games/paperclip/kraken-slayer.json) · [Engine Insights](https://studio.engine.io/insights/games/paperclip/kraken-slayer?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/paperclip/kraken-slayer)

Разбор сцен опирается на конкретные сборки из предыдущего атласа. Его рыночный срез охватывал 5 ноября — 4 декабря. Версии и типы свидетельств указаны у наблюдений. [Исходное досье razbor200](https://github.com/Mentosha/razbor200/blob/4853f96/catalog/cards/016-kraken-slayer.md)

## Эпизод для просмотра

В центре зелёной рамки плотная раскладка уступает место нескольким заметным меткам на тёмной воде. Силуэт пирата остаётся за правой стойкой. Появление свободного места делает эти метки гораздо заметнее без переноса их в отдельное окно.

[Посмотреть фрагмент](../media/paperclip/kraken-slayer/episode.mp4)

Фрагмент исходной записи с отметки 69,88 с. Видео повторного сеанса без звуковой дорожки. [Полная запись в релизе](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/b210facb4b0f2201bf8b.webm)

## Статический разбор клиента

[Артефакты, SHA-256 и результаты](../data/rea/paperclip--kraken-slayer.json)

Выбранный риг **ks_character.skel** · Spine 4.3.26 · костей 148 · анимаций 2. Приведены длительности файлов при 1×. [Файл сборки](https://paperclip.live.engine.io/kraken-slayer/v1/assets/ks_character.skel)

| Клип | Длительность, с | Каналы | Метки событий |
|---|---:|---|---|
| `win` | 6.46667 | Attachment, RGBA, Translate, Rotate, Scale | — |
| `idle` | 14 | RGBA, Attachment, Scale, Shear, Rotate | — |

## Аудио из архива

Звук спина из этой же версии. Запись можно прослушать отдельно. Для покадровой синхронизации с видео нужен общий отсчёт времени обоих захватов.

[Прослушать аудиофрагмент](../media/paperclip/kraken-slayer/sound.opus)

## Рисовка и читаемость · Контурная иллюстрация, Плоская заливка

*Опубликованный кадр · архив razbor200*

У пирата, рыбьей пасти и извивающегося вокруг рамы щупальца общий чёткий контур. Зелёная палитра фона переходит на поле, зато фиолетовое щупальце и розовый FS заметны на обоих планах. Верх поля заканчивается костяными черепами по углам.

[Источник](https://bonustiime.com/slots/all-slots/kraken-slayer/)

![Игровое поле · опубликованный экран](../media/paperclip/kraken-slayer/8764ea2963.jpg)

Игровое поле · опубликованный экран

## Победа над Кракеном фиксирует достигнутую ступень

*Справка · архив razbor200*

Восемь одинаковых символов запускают выплату и падение. Внутри серии каскадов растёт общий множитель. Во фриспинах у него есть нижний предел, в Epic он начинается с ×8. Специальный спин стартует с ×256, победа над Кракеном даёт респин с достигнутым множителем.

## Режимы и условия

*Справка · архив razbor200*

В архиве меню зафиксированы Ante, Super, Epic, отдельный спин на Кракена и несколько Mystery с раскрытыми шансами.

## Проверка для своего прототипа

*Гипотеза · архив razbor200*

По итогам атаки перенесите достигнутое число в постоянный индикатор минимума. После нового спина зритель должен отличить сохранённый предел от текущей ступени каскада.

## Кнопка и начало вращения разделены одной миллисекундой

*Журнал демо · архив razbor200*

Клиент вызвал p_shared_click через 55 мс после команды. Через 56 мс он уже вызвал p_krsl_reel_start и два запуска p_krsl_reel_spin_loop. Три остановки отмечены на 2,359, 2,948 и 4,124 с. Каждой соответствует свой фрагмент приземления символа в ту же миллисекунду. Через 1,254 с после третьей пары отдельным вызовом идёт p_krsl_char_anim_laugh_2. В этом раунде у кнопки, остановок и персонажа есть собственные метки.

Отметки одного демосеанса отсчитаны от команды спина. Это время вызовов Web Audio в браузере. Для измерения слышимого начала, громкости и наложения дорожек нужен звукозаписанный сигнал.

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/assets/ks_sounds.json)

## Пират отводит гарпун, когда поле заполняется

*Серия кадров · архив razbor200*

На промежуточном кадре заполнены две левые колонки из шести. Пират справа согнул колени и направил гарпун в сторону пустого поля. На позднем кадре стоят все шесть колонок, герой выпрямился и держит гарпун над плечом. Верхняя табличка показывает ×1 в обоих состояниях, поэтому изменение позы можно читать независимо от роста множителя.

![2.33–2.47 с после команды спина](../media/paperclip/kraken-slayer/247257b957.jpg)

2.33–2.47 с после команды спина

![6.47–6.59 с после команды спина](../media/paperclip/kraken-slayer/a31cb0d78a.jpg)

6.47–6.59 с после команды спина

## Вероятности видны непосредственно на карточках

*Серия кадров · архив razbor200*

При выборе NORMAL в меню видны пять положений волатильности и шесть карточек с ценами, молниями и таблицами исходов. В показанном состоянии у Mystery Bonus перечислены 49% No feature, 40% Super, 10% Epic и 1% Kraken Slayer Bonus. При балансе $999 карта Leviathan Spin $1 000 погашена, а Super Bonus $300 доступна. Эти числа привязаны к выбранному пресету.

![32.45–33.03 с от открытия демо](../media/paperclip/kraken-slayer/de5399053b.jpg)

32.45–33.03 с от открытия демо

## Как в бонусе показать новый минимум множителя

*Серия кадров · архив razbor200*

В ноябрьском плейтесте бросок гарпуна оставлял световой след. Вода закрывала сетку, затем появлялся Кракен, а сообщение SLAIN! ×16 фиксировало новый минимум множителя. При крупной выплате цвет и предмет менялись вокруг растущего числа: синий череп, фиолетовый сундук, красный Кракен на золоте.

## Две правые колонки погружаются в воду при двух метках FS

*Серия кадров · архив razbor200*

В повторной записи выбран Ante $3. Крайняя левая кнопка меняется на DISABLE, внизу отображается ANTE $3. На позднем кадре большая часть доски затемнена, два знака FS остаются насыщенно-розовыми, две правые колонки закрыты ярко-голубыми струями. Пират с гарпуном стоит снаружи светлой зоны, а множитель сверху всё ещё ×1. Так выглядит конкретное состояние ожидания следующего символа.

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/)

![Иллюстрация к наблюдению](../media/paperclip/kraken-slayer/196cfef806.jpg)

Иллюстрация к наблюдению

![Иллюстрация к наблюдению](../media/paperclip/kraken-slayer/f306cea799.jpg)

Иллюстрация к наблюдению

## Расчёт спина · события демораунда

*Журнал демо · архив razbor200*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `s` → `reveal` → `finalWin`.

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/)

## После команды спина · кадры по времени

*Кадры демо · архив razbor200*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/)

![После команды спина · последовательность кадров](../media/paperclip/kraken-slayer/a04d3186ff.jpg)

После команды спина · последовательность кадров

## Звук спина · журнал запуска

*Журнал демо · архив razbor200*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.055 с | `ks_sounds.ogg` | p_shared_click |
| 0.056 с | `ks_sounds.ogg` | p_krsl_reel_start |
| 0.056 с | `ks_sounds.ogg` | p_krsl_reel_spin_loop |
| 0.056 с | `ks_sounds.ogg` | p_krsl_reel_spin_loop |
| 2.359 с | `ks_sounds.ogg` | p_krsl_reel_stop_0 |
| 2.359 с | `ks_sounds.ogg` | p_shared_symbols_land_3 |
| 2.948 с | `ks_sounds.ogg` | p_krsl_reel_stop_1 |
| 2.948 с | `ks_sounds.ogg` | p_shared_symbols_land_0 |
| 4.124 с | `ks_sounds.ogg` | p_krsl_reel_stop_2 |
| 4.124 с | `ks_sounds.ogg` | p_shared_symbols_land_6 |
| 5.378 с | `ks_sounds.ogg` | p_krsl_char_anim_laugh_2 |

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/assets/ks_sounds.json)

## Повторный сеанс · меню и сцены режима

*Запись демо · архив razbor200*

Повторный запуск официального демо с отдельным демонстрационным балансом. Материалы относятся к этому сеансу. Большая часть захвата посвящена выбору режима и последующим состояниям.

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/)

![Кадр повторного сеанса · 17.55–17.58 с](../media/paperclip/kraken-slayer/395755891c.jpg)

Кадр повторного сеанса · 17.55–17.58 с

![Кадр повторного сеанса · 81.86–82.42 с](../media/paperclip/kraken-slayer/f306cea799.jpg)

Кадр повторного сеанса · 81.86–82.42 с

[Видео повторного сеанса без звуковой дорожки](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/b210facb4b0f2201bf8b.webm) · [Звук спина из этой же версии](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/0fda8388b07077429d3c.opus)

## Рисовка обложки

*Обложка · архив razbor200*

Моряк и крупные щупальца за его плечом

[Источник](https://studio.engine.io/api/asset/image/01a1514d-21b3-7c6b-90c7-a6a61665cd7e)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента · архив razbor200*

Файлов ригов в этой версии — 8, именованных клипов — 84. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| [ks_screens.skel · epicwin](../data/archived-rigs/paperclip--kraken-slayer.json) | Длительность 7,73333 с | Метки 0,33333 с — `big` / 1,73333 с — `super` / 3,5 с — `mega` / 5,36667 с — `epic`. Кости `all_bubble2`, `all_bubble3`, `big_win2`, `big_win3`. |
| [ks_transition.skel · transition](../data/archived-rigs/paperclip--kraken-slayer.json) | Длительность 7,03333 с | Метки 3,66667 с — `transition`. Кости `Bubble05`, `Bubble08`, `Bubble011`, `Bubble014`. |
| [ks_character.skel · win](../data/archived-rigs/paperclip--kraken-slayer.json) | Длительность 6,46667 с | Кости `body5`, `body5.1`, `character_arrow`, `character_body2`. |
| [ks_reelhouse.skel · 1_splash_intro](../data/archived-rigs/paperclip--kraken-slayer.json) | Длительность 1,83333 с | Кости `Bubble022`, `Bubble023`, `Bubble024`, `Bubble025`. |
| [ks_sub_object.skel · win](../data/archived-rigs/paperclip--kraken-slayer.json) | Длительность 4,56667 с | Кости `Bubble05`, `Bubble06`, `Bubble07`, `Bubble08`. |

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр · архив razbor200*

Розовое X1 закреплено над полем. Два крупных FS вписаны в сетку, а щупальца проходят по краю рамы рядом с пиратом.

Средняя карточка Slay the Kraken показывает рост X2–X4–X8. Отдельная карточка Epic Kraken даёт условие входа через FS.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/kraken-slayer/)

## Игровое поле · опубликованный экран

*Опубликованный кадр · архив razbor200*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/11/paperclip-kraken-slayer-slot-game-preview.webp)

[Источник](https://bonustiime.com/slots/all-slots/kraken-slayer/)

![Kraken Slayer · игровое поле](../media/paperclip/kraken-slayer/8764ea2963.jpg)

Kraken Slayer · игровое поле

## Меню покупки · опубликованный экран

*Опубликованный кадр · архив razbor200*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/11/paperclip-kraken-slayer-bonus-buy.webp)

[Источник](https://bonustiime.com/slots/all-slots/kraken-slayer/)

![Kraken Slayer · меню покупки](../media/paperclip/kraken-slayer/9abca2b86d.jpg)

Kraken Slayer · меню покупки

## Заставка · опубликованный экран

*Опубликованный кадр · архив razbor200*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/11/paperclip-kraken-slayer-intro-screen.webp)

[Источник](https://bonustiime.com/slots/all-slots/kraken-slayer/)

![Kraken Slayer · заставка](../media/paperclip/kraken-slayer/5f7af7255c.jpg)

Kraken Slayer · заставка

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента · архив razbor200*

В перечне ресурсов сборки указаны `ks_transition.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/assets/index-CmQ0EaxC.js)

## Маскот и его реакции · ресурсы сборки

*Настройки клиента · архив razbor200*

В перечне ресурсов сборки указаны `ks_character.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/assets/index-CmQ0EaxC.js)

## Задний план и оформление поля · ресурсы сборки

*Настройки клиента · архив razbor200*

В перечне ресурсов сборки указаны `ks_reelhouse.skel`, `ks_backgrounds.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/assets/index-CmQ0EaxC.js)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента · архив razbor200*

В перечне ресурсов сборки указаны `ks_symbols.skel`, `ks_reel_antic.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/assets/index-CmQ0EaxC.js)

## Звуки и музыка · карта клиента

*Настройки клиента · архив razbor200*

Имена взяты из звуковой карты этой версии. Они позволяют найти дорожки остановки, расчёта или перехода. Синхронность с жестом и слышимая громкость требуют записи.

| Группа | Идентификаторы |
|---|---|
| Посадка и остановки | `p_krsl_reel_stop_0`, `p_krsl_reel_stop_1`, `p_krsl_reel_stop_2`, `p_krsl_reel_stop_3`, `p_krsl_reel_stop_4`, `p_krsl_reel_stop_5`, `p_shared_symbols_land_0`, `p_shared_symbols_land_1` |
| Выигрыш и счёт | `p_shared_cluster_win_0`, `p_shared_cluster_win_1`, `p_shared_cluster_win_2`, `p_shared_cluster_win_3`, `p_shared_cluster_win_4`, `p_shared_fs_win`, `p_shared_totalwin_big`, `p_shared_totalwin_intro` |
| Ожидание | `p_krsl_anticipation_start_0`, `p_krsl_anticipation_start_1`, `p_krsl_anticipation_start_2`, `p_krsl_anticipation_start_3`, `p_krsl_anticipation` |
| Бонус | `p_krsl_amb_god_bonus_loop`, `p_krsl_amb_kraken_bonus_loop`, `p_krsl_bgm_god_bonus_fanfare`, `p_krsl_bgm_god_bonus_l0`, `p_krsl_bgm_god_bonus_l1`, `p_krsl_bgm_god_bonus_l2`, `p_krsl_bgm_kraken_bonus_fanfare`, `p_krsl_bgm_kraken_bonus_l0` |
| scene | `p_krsl_bgm_base_l0`, `p_krsl_bgm_base_l1`, `p_krsl_bgm_base_l2`, `p_krsl_bgm_god_bonus_fanfare`, `p_krsl_bgm_god_bonus_l0`, `p_krsl_bgm_god_bonus_l1`, `p_krsl_bgm_god_bonus_l2`, `p_krsl_bgm_kraken_bonus_fanfare` |

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/assets/ks_sounds.json)

## Маскот и его реакции · длительности клипов

*Настройки клиента · архив razbor200*

Риг `ks_character.skel`, версия формата Spine 4.3.26, костей: 148. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| idle | 14.000 с |
| win | 6.467 с |

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/assets/ks_character.skel)

## Скелетная анимация · длительности клипов

*Настройки клиента · архив razbor200*

Риг `ks_screens.skel`, версия формата Spine 4.3.26, костей: 456. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| bigwin | 2.000 с |
| epicwin | 7.733 с |
| epic_kraken_bonus_intro | 1.067 с |
| epic_kraken_bonus_outro | 0.833 с |
| kraken_bonus_intro | 1.000 с |
| kraken_bonus_outro | 0.833 с |
| kraken_super_intro | 1.000 с |
| kraken_super_outro | 0.833 с |
| maxwin | 10.100 с |
| megawin | 5.667 с |
| smallwin | 2.000 с |
| superwin | 3.733 с |
| total_win_end | 0.967 с |
| total_win_idle | 2.000 с |
| total_win_start | 2.000 с |

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/assets/ks_screens.skel)

## Задний план и оформление поля · длительности клипов

*Настройки клиента · архив razbor200*

Риг `ks_backgrounds.skel`, версия формата Spine 4.3.26, костей: 210. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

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

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/assets/ks_backgrounds.skel)

## Символы, эффекты и движение · длительности клипов

*Настройки клиента · архив razbor200*

Риг `ks_symbols.skel`, версия формата Spine 4.3.26, костей: 180. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| dissolve | 0.967 с |
| fs_land | 0.667 с |
| fs_static | 2.000 с |
| fs_win | 1.333 с |
| fs_win_+1 | 1.333 с |
| h1_land | 0.633 с |
| h1_static | 2.000 с |
| h1_win | 0.833 с |
| h2_land | 0.600 с |
| h2_static | 0.000 с |
| h2_win | 0.833 с |
| h3_land | 0.567 с |
| h3_static | 0.000 с |
| h3_win | 0.833 с |
| h4_land | 0.467 с |
| h4_static | 0.000 с |
| h4_win | 0.833 с |
| l1_land | 0.400 с |
| l1_static | 0.000 с |
| l1_win | 0.833 с |
| l2_land | 0.400 с |
| l2_static | 0.000 с |
| l2_win | 0.833 с |
| l3_land | 0.400 с |
| l3_static | 0.000 с |
| l3_win | 0.833 с |
| l4_land | 0.400 с |
| l4_static | 0.000 с |
| l4_win | 0.833 с |
| l5_land | 0.400 с |
| l5_static | 0.000 с |
| l5_win | 0.833 с |

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/assets/ks_symbols.skel)

## Символы, эффекты и движение · длительности клипов

*Настройки клиента · архив razbor200*

Риг `ks_reel_antic.skel`, версия формата Spine 4.3.26, костей: 102. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| end | 1.000 с |
| idle | 4.000 с |
| start | 2.000 с |

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/assets/ks_reel_antic.skel)

## Вход, выход и бонусная сцена · длительности клипов

*Настройки клиента · архив razbor200*

Риг `ks_transition.skel`, версия формата Spine 4.3.26, костей: 154. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| transition | 7.033 с |

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/assets/ks_transition.skel)
