[← Terminal Games](../publishers/terminal-games.md) · [Все издатели](../README.md)

# Bearclaw

**Terminal Games** · №1 среди слотов издателя · №22 в общей таблице Engine по обороту.

| Оборот, USD | Ставки | Игроки | Ставка в среднем, USD | RTP, поле facts | maxWin, поле facts |
|---:|---:|---:|---:|---:|---:|
| 20 000 221 | 9 068 995 | 53 176 | 2.21 | 96.70 % | 40000× |

Окно 11 ноября — 10 декабря 2026 года, UTC. Доля игры в обороте издателя 23,3 %. В предшествующем окне оборот отсутствовал или не указан. [Снимок карточки](../data/games/terminal-games/bearclaw.json) · [Engine Insights](https://studio.engine.io/insights/games/terminal-games/bearclaw?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/terminal-games/bearclaw)

Разбор сцен опирается на конкретные сборки из предыдущего атласа. Его рыночный срез охватывал 5 ноября — 4 декабря. Версии и типы свидетельств указаны у наблюдений. [Исходное досье razbor200](https://github.com/Mentosha/razbor200/blob/4853f96/catalog/cards/019-bearclaw.md)

## Внешняя видеозапись

Фрагмент стрима vgosquad, 36 с. Открывается со страницы игры в разделе Watch wins. [vgosquad wins $1,379.5 on Bearclaw · StakeOnline](https://stakeonline.com/big-wins-videos/games/bearclaw/)

## Два уровня движения на одной холодной сцене

*Новый сеанс демо · окно 880×550*

На чёрной заставке белая эмблема Terminal и тонкая полоса. В 18,31 с уже видны зимний пейзаж, поле и медведь справа; круглые кнопки, баланс и ставка появляются к 21,88 с. У серебристых букв высокая яркость, предметы различаются небольшими цветными пятнами внутри тёмных плиток. В 26,08 с круговая кнопка сменяется двойной стрелкой, а на передней лапе героя заметно голубое свечение. В 28,41 с символы смещены и размыты в вертикальных полосах, в 31,38 с часть столбцов уже резкая, часть ещё в движении. К 35,63 с сетка собрана и круговая стрелка снова доступна. Демораунд закончился без выигрыша: баланс снизился с 1 000 до 999. Мелкий световой акцент на медведе помогает оживить спокойную периферию, пока крупное основное движение остаётся на барабанах.

![Кадр демосеанса · 18.31 с](../media/terminal-games/bearclaw/capture-entry-3.jpg)

![Кадр демосеанса · 23.67 с](../media/terminal-games/bearclaw/capture-field.jpg)

![Кадр демосеанса · 26.08 с](../media/terminal-games/bearclaw/capture-action-0-0.jpg)

![Кадр демосеанса · 31.38 с](../media/terminal-games/bearclaw/capture-action-0-2.jpg)

Проверьте относительную заметность голубого свечения лапы и остановки крайнего правого барабана: оба события находятся на одной стороне экрана.

[Видеозапись сеанса](../media/terminal-games/bearclaw/demo.webm)

Время у снимков отсчитывается от начала сеанса. Видео снято без звуковой дорожки. [Версия демо](https://terminal-games.live.engine.io/bearclaw/v2/)

## Таймлайны текущей сборки

Длительность измерена в координатах анимации при скорости 1×. Для каждого ресурса показаны первые именованные клипы. [Все названия и SHA-256](../data/timelines/terminal-games--bearclaw.json)

| Риг | Костей | Клипов | Примеры |
|---|---:|---:|---|
| [bc_background.skel](https://terminal-games.live.engine.io/bearclaw/v2/assets/bc_background.skel) | 32 | 3 | `base` 3.2 с, `bonus` 3.2 с, `shake` 0.23333 с |
| [bc_character.skel](https://terminal-games.live.engine.io/bearclaw/v2/assets/bc_character.skel) | 63 | 2 | `active` 4 с, `animation` 13 с |
| [bc_reelhouse.skel](https://terminal-games.live.engine.io/bearclaw/v2/assets/bc_reelhouse.skel) | 23 | 9 | `0_mobile` 0 с, `0_mobile_bonus` 0 с, `1_idle` 4.9 с, `2_flash` 0.16667 с, `2_shake1` 0.43333 с |
| [bc_screens.skel](https://terminal-games.live.engine.io/bearclaw/v2/assets/bc_screens.skel) | 300 | 22 | `bigwin_lvl1` 0.56667 с, `bigwin_lvl2` 0.66667 с, `bigwin_lvl3` 0.66667 с, `bigwin_lvl4` 0.8 с, `bigwin_lvl5` 0.83333 с |
| [bc_symbols.skel](https://terminal-games.live.engine.io/bearclaw/v2/assets/bc_symbols.skel) | 137 | 74 | `bonus_land` 0.5 с, `bonus_spin` 0 с, `bonus_static` 2.66667 с, `bonus_win` 1.33333 с, `bonus_win_bonus` 1.33333 с |
| [bc_transition.skel](https://terminal-games.live.engine.io/bearclaw/v2/assets/bc_transition.skel) | 10 | 1 | `transition` 1.4 с |

## Статический разбор клиента

[Артефакты, SHA-256 и результаты](../data/rea/terminal-games--bearclaw.json)

Выбранный риг **bc_character.skel** · Spine 4.3.26 · костей 63 · анимаций 2. Приведены длительности файлов при 1×. [Файл сборки](https://terminal-games.live.engine.io/bearclaw/v2/assets/bc_character.skel)

| Клип | Длительность, с | Каналы | Метки событий |
|---|---:|---|---|
| `animation` | 13 | Attachment, RGBA2, Rotate, Translate, Scale | — |
| `active` | 4 | Attachment, RGBA2, Rotate, Translate, Scale | — |

## Рисовка и читаемость · Живописный фон, Объём и блики

*Серия кадров · архив razbor200*

Серый медведь справа, лес и металлический логотип выдержаны в холодной палитре. У букв на тёмно-синих барабанах светлые ребристые грани, у животных — цветные морды в отдельных рамках. Белые когти нависают прямо над полем.

[Источник](https://terminal-games.live.engine.io/bearclaw/v2/)

![Две серебряные монеты и зелёный коготь видны одновременно](../media/terminal-games/bearclaw/ea25ed743f.jpg)

Две серебряные монеты и зелёный коготь видны одновременно

## Какие когти переживают остановку

*Справка · архив razbor200*

Три и более бонусных символа открывают фичу. В Super и Epic когти остаются между вращениями, в первом вращении Epic гарантированы минимум два. В архивном разборе Super начинается с восьми вращений.

## Режимы и условия

*Справка · архив razbor200*

Ante, Super Ante с пятикратным шансом относительно Ante. Для Mystery в архиве приведены исходы 10% Epic, 25% Super, 25% Bonus и 40% пустого результата.

## Проверка для своего прототипа

*Гипотеза · архив razbor200*

На границе двух FS покажите прежние когти на опустевшем поле. Для двух гарантированных когтей в Epic оставьте отдельный акцент только на действительно новом приземлении.

## У остановки и упавшего предмета разные звуковые слои

*Журнал демо · архив razbor200*

На 0,027 с вызывается brcl_reel_start, на 1,764 с — brcl_reel_spin_loop. Промежуток между остановками с номерами 0–4 составляет от 503 до 599 мс. У второй остановки в ту же миллисекунду отмечен brcl_special_land_green, у третьей и четвёртой — brcl_coin_land_silver. В этих трёх точках номер барабана меняется, а имя дополнительного звука определяется типом предмета.

Отметки одного демосеанса отсчитаны от команды спина. Это время вызовов Web Audio в браузере. Для измерения слышимого начала, громкости и наложения дорожек нужен звукозаписанный сигнал.

[Источник](https://terminal-games.live.engine.io/bearclaw/v2/)

## Становится видно, какие режимы доступны при выбранной ставке

*Серия кадров · архив razbor200*

На опубликованном снимке меню шесть предложений выстроены в одну линию. При ставке $1,20 Ante и Super Ante остались насыщенно-синими с живыми кнопками Activate, более дорогие карты почти серые. На поле белый медведь в доспехе частично перекрывает правую опору, а белая круговая стрелка вынесена на тёмный квадрат у его локтя.

[Источник](https://terminalgames-stake.com/games/bearclaw/)

![Иллюстрация к наблюдению](../media/terminal-games/bearclaw/22b8723bc5.jpg)

Иллюстрация к наблюдению

![Иллюстрация к наблюдению](../media/terminal-games/bearclaw/952ec279b0.jpg)

Иллюстрация к наблюдению

## Две серебряные монеты и зелёный коготь видны одновременно

*Серия кадров · архив razbor200*

При заполнении поля появляются серебряные диски 50 и 25 в соседних ячейках, над ними зелёный объект с ×3. Бронированный медведь стоит справа от рамы, знак студии и баланс занимают нижний левый угол. В меню ряд цветных когтей иллюстрирует Super за $300 с восемью вращениями и удержанием когтей. У двух недоступных дорогих карт сереют и иллюстрации, и кнопки.

![15.36–15.89 с от открытия демо](../media/terminal-games/bearclaw/ea25ed743f.jpg)

15.36–15.89 с от открытия демо

![29.58–30.12 с от открытия демо](../media/terminal-games/bearclaw/c2b6e157bd.jpg)

29.58–30.12 с от открытия демо

## Расчёт спина · события демораунда

*Журнал демо · архив razbor200*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `reveal` → `finalWin`.

[Источник](https://terminal-games.live.engine.io/bearclaw/v2/)

## После команды спина · кадры по времени

*Кадры демо · архив razbor200*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Источник](https://terminal-games.live.engine.io/bearclaw/v2/)

![После команды спина · последовательность кадров](../media/terminal-games/bearclaw/77aa11cdad.jpg)

После команды спина · последовательность кадров

## Звук спина · журнал запуска

*Журнал демо · архив razbor200*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.027 с | `brcl_reel_start.m4a` | — |
| 1.764 с | `brcl_reel_spin_loop.m4a` | — |
| 3.041 с | `brcl_reel_stop_0.m4a` | — |
| 3.544 с | `brcl_reel_stop_1.m4a` | — |
| 3.544 с | `brcl_special_land_green.m4a` | — |
| 4.120 с | `brcl_reel_stop_2.m4a` | — |
| 4.120 с | `brcl_coin_land_silver.m4a` | — |
| 4.719 с | `brcl_reel_stop_3.m4a` | — |
| 4.719 с | `brcl_coin_land_silver.m4a` | — |
| 5.317 с | `brcl_reel_stop_4.m4a` | — |

[Источник](https://terminal-games.live.engine.io/bearclaw/v2/)

## Рисовка, поле и компоновка · архив

*Архивный разбор · архив razbor200*

В ледяных руинах стоит поле 5×5 с молотами, коронами и рогатыми черепами. Справа медведь в доспехах поднимает светящуюся лапу. В меню шесть карточек с иконками, ценой и кнопкой действия. Сверены опубликованные кадры поля и меню режимов. Правила проверены у оператора.

[Источник](https://terminalgames-stake.com/games/bearclaw/)

![Архивный кадр 1](../media/terminal-games/bearclaw/22b8723bc5.jpg)

Архивный кадр 1

![Архивный кадр 2](../media/terminal-games/bearclaw/952ec279b0.jpg)

Архивный кадр 2

## Рисовка обложки

*Обложка · архив razbor200*

Ревущий бронированный медведь с голубым глазом

[Источник](https://stake.com/casino/games/terminal-bearclaw)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента · архив razbor200*

Файлов ригов в этой версии — 6, именованных клипов — 111. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| [bc_transition.skel · transition](../data/archived-rigs/terminal-games--bearclaw.json) | Длительность 1,4 с | Кости `a_0`, `a_1`, `a_2`, `a_3`. |
| [bc_screens.skel · bigwin_lvl1](../data/archived-rigs/terminal-games--bearclaw.json) | Длительность 0,56667 с | Кости `ip`, `ip2`, `lvl1_savage`, `radial2FX2`. |
| [bc_symbols.skel · bonus_land](../data/archived-rigs/terminal-games--bearclaw.json) | Длительность 0,5 с | Кости `a_1`, `a_2`, `a_3`, `a_11`. |
| [bc_character.skel · active](../data/archived-rigs/terminal-games--bearclaw.json) | Длительность 4 с | Кости `a0`, `a1`, `a2`, `a3`. |
| [bc_background.skel · base](../data/archived-rigs/terminal-games--bearclaw.json) | Длительность 3,2 с | Кости `BGFX16`, `BGFX17`, `exhaustsmoke_6`, `radial4`. |

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента · архив razbor200*

В перечне ресурсов сборки указаны `bc_transition.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://terminal-games.live.engine.io/bearclaw/v2/assets/index-D80zWtIj.js)

## Маскот и его реакции · ресурсы сборки

*Настройки клиента · архив razbor200*

В перечне ресурсов сборки указаны `bc_character.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://terminal-games.live.engine.io/bearclaw/v2/assets/index-D80zWtIj.js)

## Задний план и оформление поля · ресурсы сборки

*Настройки клиента · архив razbor200*

В перечне ресурсов сборки указаны `bc_background.skel`, `bc_reelhouse.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://terminal-games.live.engine.io/bearclaw/v2/assets/index-D80zWtIj.js)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента · архив razbor200*

В перечне ресурсов сборки указаны `bc_symbols.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://terminal-games.live.engine.io/bearclaw/v2/assets/index-D80zWtIj.js)

## Маскот и его реакции · длительности клипов

*Настройки клиента · архив razbor200*

Риг `bc_character.skel`, версия формата Spine 4.3.26, костей: 63. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| active | 4.000 с |
| animation | 13.000 с |

[Источник](https://terminal-games.live.engine.io/bearclaw/v2/assets/bc_character.skel)

## Задний план и оформление поля · длительности клипов

*Настройки клиента · архив razbor200*

Риг `bc_background.skel`, версия формата Spine 4.3.26, костей: 32. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| base | 3.200 с |
| bonus | 3.200 с |
| shake | 0.233 с |

[Источник](https://terminal-games.live.engine.io/bearclaw/v2/assets/bc_background.skel)

## Скелетная анимация · длительности клипов

*Настройки клиента · архив razbor200*

Риг `bc_screens.skel`, версия формата Spine 4.3.26, костей: 300. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| bigwin_lvl1 | 0.567 с |
| bigwin_lvl2 | 0.667 с |
| bigwin_lvl3 | 0.667 с |
| bigwin_lvl4 | 0.800 с |
| bigwin_lvl5 | 0.833 с |
| bigwin_out_lvl1 | 0.333 с |
| bigwin_out_lvl2 | 0.333 с |
| bigwin_out_lvl3 | 0.333 с |
| bigwin_out_lvl4 | 0.333 с |
| bigwin_out_lvl5 | 0.333 с |
| bigwin_static_lvl1 | 2.000 с |
| bigwin_static_lvl2 | 2.000 с |
| bigwin_static_lvl3 | 4.000 с |
| bigwin_static_lvl4 | 4.000 с |
| bigwin_static_lvl5 | 4.000 с |
| fs_epic | 0.000 с |
| fs_idle | 2.667 с |
| fs_intro | 0.600 с |
| fs_outro | 0.433 с |
| fs_super | 0.000 с |
| fs_totalwin | 1.133 с |
| fs_totalwin_static | 5.800 с |

[Источник](https://terminal-games.live.engine.io/bearclaw/v2/assets/bc_screens.skel)

## Символы, эффекты и движение · длительности клипов

*Настройки клиента · архив razbor200*

Риг `bc_symbols.skel`, версия формата Spine 4.3.26, костей: 137. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| bonus_land | 0.500 с |
| bonus_spin | 0.000 с |
| bonus_static | 2.667 с |
| bonus_win | 1.333 с |
| bonus_win_bonus | 1.333 с |
| claw_impact | 0.667 с |
| claw_land | 0.500 с |
| claw_spin | 0.000 с |
| claw_static | 1.333 с |
| claw_win | 1.333 с |
| claw_win2 | 1.333 с |
| claw_win_down | 1.333 с |
| claw_win_down_left | 1.333 с |
| claw_win_down_right | 1.333 с |
| claw_win_left | 1.333 с |
| claw_win_right | 1.333 с |
| claw_win_top_l | 1.333 с |
| claw_win_top_r | 1.333 с |
| claw_win_top_up | 1.333 с |
| coin1_land | 0.500 с |
| coin1_static | 1.333 с |
| coin1_win | 0.967 с |
| coin2_land | 0.500 с |
| coin2_static | 1.333 с |
| coin2_win | 0.967 с |
| coin3_land | 0.500 с |
| coin3_static | 1.333 с |
| coin3_win | 0.967 с |
| coin4_land | 0.500 с |
| coin4_static | 1.333 с |
| coin4_win | 0.967 с |
| empty1_spin | 0.000 с |
| empty1_static | 0.000 с |
| h1_spin | 0.000 с |
| h1_static | 0.000 с |
| h2_spin | 0.000 с |
| h2_static | 0.000 с |
| h3_spin | 0.000 с |
| h3_static | 0.000 с |
| h4_spin | 0.000 с |
| h4_static | 0.000 с |
| h5_spin | 0.000 с |
| h5_static | 0.000 с |
| l1_spin | 0.000 с |
| l1_static | 0.000 с |
| l2_spin | 0.000 с |
| l2_static | 0.000 с |
| l3_spin | 0.000 с |
| l3_static | 0.000 с |
| l4_spin | 0.000 с |
| l4_static | 0.000 с |
| l5_spin | 0.000 с |
| l5_static | 0.000 с |
| max_land | 0.500 с |
| max_spin | 0.000 с |
| max_static | 1.333 с |
| max_win | 1.333 с |
| wild1_land | 0.500 с |
| wild1_spin | 0.000 с |
| wild1_static | 2.000 с |
| wild1_win | 1.333 с |
| wild2_land | 0.500 с |
| wild2_spin | 0.000 с |
| wild2_static | 2.000 с |
| wild2_win | 1.333 с |
| wild3_land | 0.500 с |
| wild3_spin | 0.000 с |
| wild3_static | 2.000 с |
| wild3_win | 1.333 с |
| wild_land | 0.500 с |
| wild_spin | 0.000 с |
| wild_static | 1.333 с |
| wild_win | 1.333 с |
| win | 0.700 с |

[Источник](https://terminal-games.live.engine.io/bearclaw/v2/assets/bc_symbols.skel)

## Вход, выход и бонусная сцена · длительности клипов

*Настройки клиента · архив razbor200*

Риг `bc_transition.skel`, версия формата Spine 4.3.26, костей: 10. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| transition | 1.400 с |

[Источник](https://terminal-games.live.engine.io/bearclaw/v2/assets/bc_transition.skel)
