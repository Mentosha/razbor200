[← Paperclip Gaming](../publishers/paperclip.md) · [Все издатели](../README.md)

# Zeus Dash

**Paperclip Gaming** · №3 среди слотов издателя · №23 в общей таблице Engine по обороту.

| Оборот, USD | Ставки | Игроки | Ставка в среднем, USD | RTP, поле facts | maxWin, поле facts |
|---:|---:|---:|---:|---:|---:|
| 19 290 063 | 24 755 277 | 56 266 | 0.78 | 96.70 % | 100000× |

Окно 11 ноября — 10 декабря 2026 года, UTC. Доля игры в обороте издателя 7,5 %. В предшествующем окне оборот отсутствовал или не указан. [Снимок карточки](../data/games/paperclip/zeus-dash.json) · [Engine Insights](https://studio.engine.io/insights/games/paperclip/zeus-dash?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/paperclip/zeus-dash)

Разбор сцен опирается на конкретные сборки из предыдущего атласа. Его рыночный срез охватывал 5 ноября — 4 декабря. Версии и типы свидетельств указаны у наблюдений. [Исходное досье razbor200](https://github.com/Mentosha/razbor200/blob/4853f96/catalog/cards/035-zeus-dash.md)

## Эпизод для просмотра

Когда правые колонки опустели, две слева ещё читаются. Узкие вертикальные разряды проходят внутри проёма, между постоянными колоннами храма. Масштаб эффекта совпадает с полосой поля, на которой ожидается изменение.

[Посмотреть фрагмент](../media/paperclip/zeus-dash/episode.mp4)

Фрагмент исходной записи с отметки 21,82 с. Воспроизвести демосеанс. [Полная запись в релизе](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/7d96d3b72b6eda7794f1.webm)

## Статический разбор клиента

[Артефакты, SHA-256 и результаты](../data/rea/paperclip--zeus-dash.json)

Выбранный риг **zd_character.skel** · Spine 4.3.26 · костей 166 · анимаций 2. Приведены длительности файлов при 1×. [Файл сборки](https://paperclip.live.engine.io/zeus-dash/v1/assets/zd_character.skel)

| Клип | Длительность, с | Каналы | Метки событий |
|---|---:|---|---|
| `win` | 4.36667 | RGBA, Attachment, TranslateX, TranslateY, Rotate | — |
| `idle` | 16 | RGBA, Attachment, TranslateX, TranslateY, Rotate | — |

## Аудио из архива

Прослушать фрагмент. Запись можно прослушать отдельно. Для покадровой синхронизации с видео нужен общий отсчёт времени обоих захватов.

[Прослушать аудиофрагмент](../media/paperclip/zeus-dash/sound.opus)

## Рисовка и читаемость · Контурная иллюстрация, Геометрическая графика

*Опубликованный кадр · архив razbor200*

Маленькие круглые жетоны в красном, зелёном, голубом и фиолетовом цвете отличаются простыми знаками. Оружие Зевса и золотые крылья имеют более сложный контур. Белая молния в руке героя справа пересекает колоннаду, но остаётся за пределами сетки.

[Источник](https://bonustiime.com/slots/all-slots/zeus-dash/)

![Игровое поле · опубликованный экран](../media/paperclip/zeus-dash/a1c37b6476.jpg)

Игровое поле · опубликованный экран

## Молнии складываются после кластера

*Справка · архив razbor200*

На поле 7×7 множители оплаченных клеток удваиваются до ×4 096. Отдельно молнии несут ×2–×1 000. После кластера Zeus Strikes складывает значения молний и применяет результат к выигрышу. Три scatter дают десять FS без стартовых множителей, четыре — с ×2, пять — со стартом ×2–×16 и молниями от ×5. При шести старт ×16–×128, на каждом FS гарантирована молния от ×25.

[Источник](https://stake.com/casino/games/paperclip-zeus-dash)

## Режимы и условия

*Справка · архив razbor200*

Ante 3×, Super Ante 6×, Epic Ante 20×, Lightning Dash 1 000×, Wrath of Zeus 2 500×, Bonus 100×, Super Bonus 300×, Mystery 500×.

[Источник](https://stake.com/casino/games/paperclip-zeus-dash)

## Проверка для своего прототипа

*Гипотеза · архив razbor200*

На эпизоде с двумя молниями покажите сумму обоих коэффициентов над выигрышной группой. Рост подложек обозначьте следующим тактом, чтобы игрок не прибавил новые значения к уже состоявшейся выплате.

## Петля ожидания запускается через 15 мс после приземления FS

*Журнал демо · архив razbor200*

На 2,889 с совпали p_zeus_reel_stop_0 и p_zeus_fs_land_0. На 2,904 с клиент вызвал kiog_electr_staff_6 и p_zeus_anticipation_loop, а на 3,468 с — отдельный kiog_electr_logo_0. Следующая остановка появилась только на 4,653 с. Внутри интервала 1,764 с между двумя остановками замечены три разных акцента, связанных по названиям с ожиданием, посохом и логотипом.

Отметки одного демосеанса отсчитаны от команды спина. Это время вызовов Web Audio в браузере. Для измерения слышимого начала, громкости и наложения дорожек нужен звукозаписанный сигнал.

[Источник](https://paperclip.live.engine.io/zeus-dash/v1/assets/zd_sounds.json)

## Портреты остаются яркими, пока молния раскрывает соседние колонки

*Серия кадров · архив razbor200*

В базе в клетках лежат круглые ×10 и ×3, за правой стойкой Зевс держит голубую молнию. На промежуточном кадре два портрета в левой части подсвечены, обычные символы затемнены, правая половина пока пуста. Затем рядом с портретами видна группа золотых молний, тучки и число ×15 у нижней планки. Герой снаружи поля остаётся источником второго, голубого акцента.

![18.14–18.23 с от открытия демо](../media/paperclip/zeus-dash/4f9c1e6d9c.jpg)

18.14–18.23 с от открытия демо

![31.78–31.94 с от открытия демо](../media/paperclip/zeus-dash/e1e0cb186d.jpg)

31.78–31.94 с от открытия демо

## Расчёт спина · события демораунда

*Журнал демо · архив razbor200*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `s` → `reveal` → `finalWin`.

[Источник](https://paperclip.live.engine.io/zeus-dash/v1/)

## Движение до ввода · сравнение кадров

*Серия кадров · архив razbor200*

От окончания первого захвата до начала второго прошло 1,22 с. При делении экрана на девять зон больше всего изменившихся пикселей оказалось справа посередине. Изменения выше порога затронули около 12,6% уменьшенного кадра. Слева и посередине показаны исходные состояния, справа изменения выделены тёплым цветом. Между захватами не подавалась команда спина, наведения или нажатия. Причину движения можно уточнить по видео.

[Источник](https://paperclip.live.engine.io/zeus-dash/v1/)

![Два состояния до спина и карта различий](../media/paperclip/zeus-dash/22c0f35653.jpg)

Два состояния до спина и карта различий

## После команды спина · кадры по времени

*Кадры демо · архив razbor200*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Источник](https://paperclip.live.engine.io/zeus-dash/v1/)

![После команды спина · последовательность кадров](../media/paperclip/zeus-dash/d121a16f36.jpg)

После команды спина · последовательность кадров

## Видео демосеанса

*Запись демо · архив razbor200*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 23 с от открытия.

[Источник](https://paperclip.live.engine.io/zeus-dash/v1/)

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/7d96d3b72b6eda7794f1.webm)

## Звук контрольного спина

*Запись демо · архив razbor200*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 6,0 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 2,3 с от начала аудиозаписи (-15,1 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 250–1200 Гц (53% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Источник](https://paperclip.live.engine.io/zeus-dash/v1/)

![Громкость по времени](../media/paperclip/zeus-dash/4b9fe51914.jpg)

Громкость по времени

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/563e69d181e3db2ac447.opus)

## Звук спина · журнал запуска

*Журнал демо · архив razbor200*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.511 с | `zd_sounds.ogg` | p_zeus_click |
| 0.512 с | `zd_sounds.ogg` | p_zeus_reel_start |
| 0.512 с | `zd_sounds.ogg` | p_zeus_reel_spin |
| 0.512 с | `zd_sounds.ogg` | p_zeus_reel_spin |
| 0.513 с | `zd_sounds.ogg` | p_zeus_backer_clear |
| 2.889 с | `zd_sounds.ogg` | p_zeus_reel_stop_0 |
| 2.889 с | `zd_sounds.ogg` | p_zeus_fs_land_0 |
| 2.890 с | `zd_sounds.ogg` | p_zeus_symbols_land_6 |
| 2.904 с | `zd_sounds.ogg` | kiog_electr_staff_6 |
| 2.904 с | `zd_sounds.ogg` | p_zeus_anticipation_loop |
| 2.905 с | `zd_sounds.ogg` | p_zeus_anticipation_loop |
| 3.468 с | `zd_sounds.ogg` | kiog_electr_logo_0 |
| 4.653 с | `zd_sounds.ogg` | p_zeus_reel_stop_1 |
| 5.253 с | `zd_sounds.ogg` | p_zeus_symbols_land_0 |
| 5.841 с | `zd_sounds.ogg` | p_zeus_symbols_land_5 |

[Источник](https://paperclip.live.engine.io/zeus-dash/v1/assets/zd_sounds.json)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента · архив razbor200*

Файлов ригов в этой версии — 8, именованных клипов — 107. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| [zd_screens.skel · epicwin](../data/archived-rigs/paperclip--zeus-dash.json) | Длительность 8,83333 с | Метки 0,53333 с — `big` / 2,33333 с — `super` / 4,33333 с — `mega` / 6,56667 с — `epic`. Кости `big_win2`, `big_win10`, `big_win_building5`, `big_win_b_finger_1`. |
| [zd_transition.skel · transition](../data/archived-rigs/paperclip--zeus-dash.json) | Длительность 4,26667 с | Метки 3,2 с — `transition`. Кости `bone4`, `Electricity_02`, `Electricity_03`, `Electricity_04`. |
| [zd_character.skel · win](../data/archived-rigs/paperclip--zeus-dash.json) | Длительность 4,36667 с | Кости `ALL`, `ALL2`, `ALL3`, `ALL4`. |
| [zd_reelhouse.skel · 1_splash_intro](../data/archived-rigs/paperclip--zeus-dash.json) | Длительность 1,56667 с | Кости `fx_Electricity _01`, `impact_smoke_02`, `impact_smoke_03`, `impact_smoke_04`. |
| [zd_backgrounds.skel · 0_base_idle](../data/archived-rigs/paperclip--zeus-dash.json) | Длительность 20 с | Кости `base_background_far_cloud_1`, `base_background_far_cloud_2`, `base_background_far_cloud_3`, `base_background_far_cloud_4`. |

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр · архив razbor200*

Колонки из круглых самоцветов стоят между светлыми колоннами храма. Зевс справа, молния проходит рядом с ним за границей поля.

На заставке слева стоят 2×, 4× и 8× с заголовком Doubling Multis, в центре отдельная карточка Royal God Bonus, справа предел выигрыша. Каждому числу отведена отдельная зона.

Опубликованные изображения самой игры из галереи BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны. Текущий ранг сверяется отдельно в Engine Insights.

[Источник](https://bonustiime.com/slots/all-slots/zeus-dash/)

## Игровое поле · опубликованный экран

*Опубликованный кадр · архив razbor200*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/11/paperclip-zeus-dash-slot-game-preview.webp)

[Источник](https://bonustiime.com/slots/all-slots/zeus-dash/)

![Zeus Dash · игровое поле](../media/paperclip/zeus-dash/a1c37b6476.jpg)

Zeus Dash · игровое поле

## Меню покупки · опубликованный экран

*Опубликованный кадр · архив razbor200*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/11/paperclip-zeus-dash-bonus-buy.webp)

[Источник](https://bonustiime.com/slots/all-slots/zeus-dash/)

![Zeus Dash · меню покупки](../media/paperclip/zeus-dash/542397548c.jpg)

Zeus Dash · меню покупки

## Заставка · опубликованный экран

*Опубликованный кадр · архив razbor200*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/11/paperclip-zeus-dash-intro-screen.webp)

[Источник](https://bonustiime.com/slots/all-slots/zeus-dash/)

![Zeus Dash · заставка](../media/paperclip/zeus-dash/16f66aaa4a.jpg)

Zeus Dash · заставка

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента · архив razbor200*

В перечне ресурсов сборки указаны `zd_transition.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/zeus-dash/v1/assets/index-BKQfHYPy.js)

## Маскот и его реакции · ресурсы сборки

*Настройки клиента · архив razbor200*

В перечне ресурсов сборки указаны `zd_character.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/zeus-dash/v1/assets/index-BKQfHYPy.js)

## Задний план и оформление поля · ресурсы сборки

*Настройки клиента · архив razbor200*

В перечне ресурсов сборки указаны `zd_reelhouse.skel`, `zd_backgrounds.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/zeus-dash/v1/assets/index-BKQfHYPy.js)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента · архив razbor200*

В перечне ресурсов сборки указаны `zd_symbols.skel`, `zd_reel_antic.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/zeus-dash/v1/assets/index-BKQfHYPy.js)

## Звуки и музыка · карта клиента

*Настройки клиента · архив razbor200*

Имена взяты из звуковой карты этой версии. Они позволяют найти дорожки остановки, расчёта или перехода. Синхронность с жестом и слышимая громкость требуют записи.

| Группа | Идентификаторы |
|---|---|
| Посадка и остановки | `p_zeus_reel_stop_0`, `p_zeus_symbols_land_0`, `p_zeus_reel_stop_1`, `p_zeus_symbols_land_1`, `p_zeus_reel_stop_2`, `p_zeus_symbols_land_2`, `p_zeus_reel_stop_3`, `p_zeus_symbols_land_3` |
| Выигрыш и счёт | `p_zeus_cluster_win_0`, `p_zeus_cluster_win_1`, `p_zeus_cluster_win_2`, `p_zeus_cluster_win_3`, `p_zeus_cluster_win_4`, `p_zeus_wintext_small`, `p_zeus_wintext_big`, `p_zeus_wintext_count` |
| Ожидание | `p_zeus_anticipation_loop` |
| Бонус | `zeud_bgm_bonus_l0`, `zeud_bgm_bonus_l1`, `zeud_bgm_bonus_l2`, `zeud_amb_bonus_loop`, `zeud_bgm_bonus_fanfare`, `p_zeus_amb_bonus_loop`, `p_zeus_fs_retrigger`, `p_zeus_fs_intro_start` |
| scene | `zeud_bgm_base_l0`, `zeud_bgm_base_l1`, `zeud_bgm_base_l2`, `zeud_bgm_bonus_l0`, `zeud_bgm_bonus_l1`, `zeud_bgm_bonus_l2`, `zeud_bgm_max_epic_l0`, `zeud_bgm_max_epic_l1` |

[Источник](https://paperclip.live.engine.io/zeus-dash/v1/assets/zd_sounds.json)

## Маскот и его реакции · длительности клипов

*Настройки клиента · архив razbor200*

Риг `zd_character.skel`, версия формата Spine 4.3.26, костей: 166. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| idle | 16.000 с |
| win | 4.367 с |

[Источник](https://paperclip.live.engine.io/zeus-dash/v1/assets/zd_character.skel)

## Скелетная анимация · длительности клипов

*Настройки клиента · архив razbor200*

Риг `zd_screens.skel`, версия формата Spine 4.3.26, костей: 607. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| bigwin | 2.000 с |
| epicwin | 8.833 с |
| epic_zeus_bonus_intro | 0.767 с |
| epic_zeus_bonus_outro | 0.433 с |
| maxwin | 11.700 с |
| megawin | 6.267 с |
| royal_god_bonus_intro | 0.767 с |
| royal_god_bonus_outro | 0.433 с |
| smallwin | 2.000 с |
| superwin | 4.000 с |
| total_win_end | 0.700 с |
| total_win_idle | 2.667 с |
| total_win_start | 1.500 с |
| zeus_bonus_intro | 0.400 с |
| zeus_bonus_outro | 0.433 с |
| zeus_super_intro | 0.400 с |
| zeus_super_outro | 0.433 с |

[Источник](https://paperclip.live.engine.io/zeus-dash/v1/assets/zd_screens.skel)

## Задний план и оформление поля · длительности клипов

*Настройки клиента · архив razbor200*

Риг `zd_backgrounds.skel`, версия формата Spine 4.3.26, костей: 184. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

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

[Источник](https://paperclip.live.engine.io/zeus-dash/v1/assets/zd_backgrounds.skel)

## Символы, эффекты и движение · длительности клипов

*Настройки клиента · архив razbor200*

Риг `zd_symbols.skel`, версия формата Spine 4.3.26, костей: 235. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| backer_2x_spawn | 0.567 с |
| backer_2x_static | 0.000 с |
| backer_4x_spawn | 0.667 с |
| backer_4x_static | 0.000 с |
| backer_8x_spawn | 0.667 с |
| backer_8x_static | 0.000 с |
| backer_16x_spawn | 0.667 с |
| backer_16x_static | 0.000 с |
| backer_32x_spawn | 0.667 с |
| backer_32x_static | 0.000 с |
| backer_64x_spawn | 0.667 с |
| backer_64x_static | 0.000 с |
| backer_128x_spawn | 0.667 с |
| backer_128x_static | 0.000 с |
| backer_256x_spawn | 0.667 с |
| backer_256x_static | 0.000 с |
| backer_512x_spawn | 0.667 с |
| backer_512x_static | 0.000 с |
| backer_1024x_spawn | 0.667 с |
| backer_1024x_static | 0.000 с |
| backer_2048x_spawn | 0.667 с |
| backer_2048x_static | 0.000 с |
| backer_4096x_spawn | 0.667 с |
| backer_4096x_static | 0.000 с |
| backer_max_spawn | 0.667 с |
| backer_max_static | 0.000 с |
| dissolve | 0.567 с |
| dissolve_demo | 0.567 с |
| h1_land | 0.667 с |
| h1_static | 2.000 с |
| h1_win | 0.667 с |
| h2_land | 0.667 с |
| h2_static | 0.000 с |
| h2_win | 0.667 с |
| h3_land | 0.667 с |
| h3_static | 0.000 с |
| h3_win | 0.667 с |
| l1_land | 0.400 с |
| l1_static | 0.000 с |
| l1_win | 0.667 с |
| l2_land | 0.400 с |
| l2_static | 0.000 с |
| l2_win | 0.667 с |
| l3_land | 0.400 с |
| l3_static | 0.000 с |
| l3_win | 0.667 с |
| l4_land | 0.400 с |
| l4_static | 0.000 с |
| l4_win | 0.667 с |
| special_multiplier_land | 0.667 с |
| special_multiplier_static | 2.000 с |
| special_multiplier_win | 1.333 с |
| special_symbol_bonus_land | 0.667 с |
| special_symbol_bonus_static | 2.000 с |
| special_symbol_bonus_win | 1.333 с |

[Источник](https://paperclip.live.engine.io/zeus-dash/v1/assets/zd_symbols.skel)

## Символы, эффекты и движение · длительности клипов

*Настройки клиента · архив razbor200*

Риг `zd_reel_antic.skel`, версия формата Spine 4.3.26, костей: 38. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| end | 0.667 с |
| loop | 2.000 с |
| start | 1.000 с |

[Источник](https://paperclip.live.engine.io/zeus-dash/v1/assets/zd_reel_antic.skel)

## Вход, выход и бонусная сцена · длительности клипов

*Настройки клиента · архив razbor200*

Риг `zd_transition.skel`, версия формата Spine 4.3.26, костей: 25. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| transition | 4.267 с |

[Источник](https://paperclip.live.engine.io/zeus-dash/v1/assets/zd_transition.skel)
