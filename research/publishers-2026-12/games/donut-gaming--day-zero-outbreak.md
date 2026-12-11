[← Donut Gaming](../publishers/donut-gaming.md) · [Все издатели](../README.md)

# Day Zero Outbreak

**Donut Gaming** · №2 среди слотов издателя · №8 в общей таблице Engine по обороту.

| Оборот, USD | Ставки | Игроки | Ставка в среднем, USD | RTP, поле facts | maxWin, поле facts |
|---:|---:|---:|---:|---:|---:|
| 42 146 139 | 4 052 957 | 15 294 | 10.40 | 96.70 % | 25000× |

Окно 11 ноября — 10 декабря 2026 года, UTC. Доля игры в обороте издателя 15,0 %. За предшествующее окно оборот составил 23 625 029 USD, изменение 78,4 %. [Снимок карточки](../data/games/donut-gaming/day-zero-outbreak.json) · [Engine Insights](https://studio.engine.io/insights/games/donut-gaming/day-zero-outbreak?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/donut-gaming/day-zero-outbreak)

Разбор сцен опирается на конкретные сборки из предыдущего атласа. Его рыночный срез охватывал 5 ноября — 4 декабря. Версии и типы свидетельств указаны у наблюдений. [Исходное досье razbor200](https://github.com/Mentosha/razbor200/blob/4853f96/catalog/cards/008-day-zero-outbreak.md)

## Внешняя видеозапись

Фрагмент стрима zenmastereu, 30 с. В начале показана база, затем стример переключается на внешний Bonus Hunt. [Epic Bonus Hunt Reveal on Day Zero Outbreak Slot! · ClipRally](https://cliprally.com/clips/1c3af2d9-b2e6-4a07-85e0-6c0377e74b5c)

## Размытие уходит от левого края к правому

*Новый сеанс демо · окно 880×550*

Интро на одном экране предъявляет три чётких ориентира: жёлтый знак радиации для Hidden Bonus, мозг в банке для Mutant Feature и зелёную голову для максимума. На рабочем поле 6×5 серые карточные знаки уступают по яркости розовым и зелёным множителям, треугольным Scatter и героям с цветными рамками. Вместо отдельного маскота справа расположена крупная белая круговая стрелка: область действия отделена от сетки. В 70,66 с всё поле размыто, кнопка показывает квадрат, но чёрная трубчатая рама и горящий фон остаются резкими. К 82,53 с первые три колонки уже читаются, три правые ещё смазаны. В 95,00 с поле собрано целиком: ×2 внизу — цветное значение на символе, выплата в этом спине 0×. Стрелка возвращается сразу на хорошо заметное место. По журналу это обычное раскрытие и финальный итог без дополнительной фазы.

![Кадр демосеанса · 17.36 с](../media/donut-gaming/day-zero-outbreak/capture-opening.jpg)

![Кадр демосеанса · 57.61 с](../media/donut-gaming/day-zero-outbreak/capture-field.jpg)

![Кадр демосеанса · 82.53 с](../media/donut-gaming/day-zero-outbreak/capture-action-0-1.jpg)

![Кадр демосеанса · 95.0 с](../media/donut-gaming/day-zero-outbreak/capture-action-0-2.jpg)

Оставьте хотя бы один тонко очерченный неподвижный элемент вокруг ускоряющихся символов: на этом примере рельеф трубы и её крепления дают глазу опору во время сильного размытия.

[Видеозапись сеанса](../media/donut-gaming/day-zero-outbreak/demo.webm)

Время у снимков отсчитывается от начала сеанса. Видео снято без звуковой дорожки. [Версия демо](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/)

## Таймлайны текущей сборки

Длительность измерена в координатах анимации при скорости 1×. Для каждого ресурса показаны первые именованные клипы. [Все названия и SHA-256](../data/timelines/donut-gaming--day-zero-outbreak.json)

| Риг | Костей | Клипов | Примеры |
|---|---:|---:|---|
| [b3_symbol_fs.skel](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/assets/components/b3_symbol_fs/b3_symbol_fs.skel) | 22 | 3 | `activate` 1 с, `fall` 0.5 с, `idle` 3.2 с |
| [background.skel](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/assets/components/background/background.skel) | 47 | 7 | `b3_idle` 6 с, `b3_transition_bg` 1 с, `bg_idle` 6 с, `bg_transition_b` 1 с, `bg_transition_b3` 1 с |
| [background_overlay.skel](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/assets/components/background_overlay/background_overlay.skel) | 2 | 2 | `b3_start` 1 с, `start` 1 с |
| [lc_5x4_payline.skel](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/assets/components/lc_5x4_paylines/lc_5x4_payline.skel) | 19 | 1 | `activate` 0.86667 с |
| [lc_5x5_bait.skel](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/assets/components/lc_5x5_bait/lc_5x5_bait.skel) | 2 | 6 | `appear` 0.66667 с, `b3_appear` 0.66667 с, `b3_disappear` 0.66667 с, `b3_idle` 0.66667 с, `disappear` 0.66667 с |
| [lc_5x5_board_border.skel](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/assets/components/lc_5x5_board_border/lc_5x5_board_border.skel) | 1 | 3 | `bg_idle` 0.33333 с, `b_idle` 0.33333 с, `b3_idle` 0.33333 с |
| [lc_5x5_board_container.skel](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/assets/components/lc_5x5_board_container/lc_5x5_board_container.skel) | 1 | 3 | `bg_idle` 0.33333 с, `b_idle` 0.33333 с, `b3_idle` 0.33333 с |
| [lc_5x6_wa_symbol_f1.skel](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/assets/components/lc_5x6_wa_symbol_f1/lc_5x6_wa_symbol_f1.skel) | 13 | 45 | `2_activate` 0.6673 с, `2_appear` 0.66667 с, `2_fall` 0.5 с, `2_idle` 1.33333 с, `2_on` 0.66667 с |
| [lc_5x6_wa_symbol_f2.skel](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/assets/components/lc_5x6_wa_symbol_f2/lc_5x6_wa_symbol_f2.skel) | 13 | 35 | `2_activate` 0.6673 с, `2_appear` 0.66667 с, `2_fall` 0.5 с, `2_idle` 1.33333 с, `2_on` 0.66667 с |
| [lc_5x6_wa_symbol_f3.skel](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/assets/components/lc_5x6_wa_symbol_f3/lc_5x6_wa_symbol_f3.skel) | 13 | 5 | `activate` 0.6673 с, `appear` 0.66667 с, `fall` 0.5 с, `Idle` 1.33333 с, `on` 0.66667 с |
| [lc_5x6_wa_wm_wet_rwa_symbol_f4.skel](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/assets/components/lc_5x6_wa_wm_wet_rwa_symbol_f4/lc_5x6_wa_wm_wet_rwa_symbol_f4.skel) | 10 | 4 | `activate` 0.66667 с, `activate2` 0.83333 с, `fall` 0.5 с, `idle` 1.33333 с |
| [lc_5x6_wa_wm_wet_symbol_f3.skel](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/assets/components/lc_5x6_wa_wm_wet_symbol_f3/lc_5x6_wa_wm_wet_symbol_f3.skel) | 53 | 26 | `1_appear` 0.66667 с, `1_fall` 0.5 с, `1_idle` 0.5 с, `1_on` 0.66734 с, `1_upgrade2` 0.66667 с |
| [lc_5x6_wa_wm_wet_symbol_f3_2.skel](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/assets/components/lc_5x6_wa_wm_wet_symbol_f3_2/lc_5x6_wa_wm_wet_symbol_f3_2.skel) | 53 | 26 | `1_appear` 0.66667 с, `1_fall` 0.5 с, `1_idle` 0.5 с, `1_on` 0.66734 с, `1_upgrade2` 0.66667 с |
| [lc_symbol.skel](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/assets/components/lc_symbol/lc_symbol.skel) | 234 | 22 | `h1_fall` 0.5 с, `h1_idle` 0.33333 с, `h1_on` 0.66667 с, `h2_fall` 0.5 с, `h2_idle` 0.33333 с |
| [logo.skel](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/assets/components/logo/logo.skel) | 20 | 2 | `activate` 1 с, `idle` 0.33333 с |
| [random_symbol.skel](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/assets/components/random_symbol/random_symbol.skel) | 1 | 1 | `idle` 0.33333 с |
| [reel_overlay.skel](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/assets/components/reel_overlay/reel_overlay.skel) | 27 | 1 | `start` 0.5991 с |
| [symbol_fs.skel](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/assets/components/symbol_fs/symbol_fs.skel) | 22 | 3 | `activate` 0.66667 с, `fall` 0.5 с, `idle` 0.33333 с |
| [transition.skel](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/assets/components/transition/transition.skel) | 29 | 18 | `b1_appear` 1.3 с, `b1_disappear` 0.6 с, `b1_idle` 2 с, `b2_appear` 1.3 с, `b2_disappear` 0.6 с |
| [transition_fx.skel](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/assets/components/transition_fx/transition_fx.skel) | 1 | 3 | `b1_start` 1 с, `b2_start` 1 с, `b3_start` 1 с |
| [win.skel](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/assets/components/win/win.skel) | 58 | 9 | `win1_appear` 2.66667 с, `win1_disappear` 0.6 с, `win2_appear` 2.66667 с, `win2_disappear` 0.6 с, `win3_appear` 2.66667 с |

## Статический разбор клиента

[Артефакты, SHA-256 и результаты](../data/rea/donut-gaming--day-zero-outbreak.json)

Выбранный риг **transition.skel** · Spine 4.2.43 · костей 29 · анимаций 18. Приведены длительности файлов при 1×. [Файл сборки](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/assets/components/transition/transition.skel)

| Клип | Длительность, с | Каналы | Метки событий |
|---|---:|---|---|
| `b2_disappear` | 0.6 | RGBA, Attachment, RGBA2, Translate, Scale | — |
| `b3_disappear` | 0.6 | RGBA, Attachment, RGBA2, Translate, Scale | — |
| `b1_disappear` | 0.6 | RGBA, Attachment, RGBA2, Translate, Scale | — |
| `b2_appear` | 1.3 | RGBA, Attachment, RGBA2, Scale, Translate | — |
| `b3_appear` | 1.3 | RGBA, Attachment, RGBA2, Scale, Translate | — |
| `b1_appear` | 1.3 | RGBA, Attachment, RGBA2, Scale, Translate | — |
| `t2_disappear` | 0.6 | Attachment, RGBA, RGBA2, Scale, Translate | — |

## Рисовка и читаемость · Портретная иллюстрация, Неоновый свет

*Серия кадров · архив razbor200*

Розовые портреты и большие кислотно-зелёные бонусные знаки собраны внутри тяжёлой тёмной рамы. Шероховатые серые буквы уступают им по яркости. За полем читается силуэт ограды на бирюзовом свечении, справа плоская белая стрелка хорошо видна на чёрном круге.

[Источник](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/)

![Кадры контрольного сеанса](../media/donut-gaming/day-zero-outbreak/b18ba6a94d.jpg)

Кадры контрольного сеанса

## Мутант и линейная оплата

*Справка · архив razbor200*

Сетка 6×5 оплачивает 19 линий от трёх совпадений от левого края. Wild до ×50 меняет стоимость линии. На интро Hidden Bonus и Mutant Feature названы отдельно, условия двух событий профиль не раскрывает.

[Источник](https://studio.engine.io/insights/games/donut-gaming/day-zero-outbreak?range=30d)

## Режимы и условия

*Справка · архив razbor200*

Bonus Chance Two, Three и Five стоят 1,5×, 2× и 3×. Berserk Spin — 500×.

[Источник](https://studio.engine.io/insights/games/donut-gaming/day-zero-outbreak?range=30d)

## Проверка для своего прототипа

*Гипотеза · архив razbor200*

При тестовом выигрыше сначала проследите линию от левой границы до wild. Для оценки самой мутации запросите отдельный эпизод с началом события.

## Крупный титр уступает место шести множителям и нижней строке WIN

*Опубликованное видео · архив razbor200*

Около 40 с поверх игрового экрана видны выпуклые зелёные буквы MEGA WIN и 9,732,000.00. На 42 с уже вернулись горящая улица и сетка, на которой шесть зомби разной высоты подписаны ×24, ×10, ×7, ×20, ×3 и ×16. Итог повторён под полем, справа вернулась белая стрелка вращения. Те же символы и сумма остаются к 58 с. По этому фрагменту видно возвращение после MEGA WIN, исходный счётчик бонусной серии не показан.

Отметки приблизительны и отсчитаны от начала короткой записи стрима. По кадрам видна последовательность экранов. Момент нажатия и появления доступного ввода по ним не измерен.

[Источник](https://jyixfasstbcxyryq.public.blob.vercel-storage.com/win-clips/web/trainwreckstv_day-zero-outbreak_9-7m-usd_26x_2026-11-03-N6l11hIr0CZWZRJyyORkMwc3moCxOO.mp4)

![≈40 с · MEGA WIN во весь экран](../media/donut-gaming/day-zero-outbreak/0af962bb04.jpg)

≈40 с · MEGA WIN во весь экран

![≈58 с · поле сохраняется в конце фрагмента](../media/donut-gaming/day-zero-outbreak/4fd2786b4b.jpg)

≈58 с · поле сохраняется в конце фрагмента

## Новая доска останавливается слева направо

*Серия кадров · архив razbor200*

Мутно-зелёное ограждение и проволока держат силуэт сцены, а на открывающей карточке в том же жёлто-зелёном цвете выделен знак скрытого бонуса. В спине сначала всё поле в вертикальном смазе. Позднее слева читаются A, J и цветные инструменты, правее ещё остаётся смазанная колонка. Белый квадрат STOP остаётся у правого края.

![12.83–14.08 с от открытия демо](../media/donut-gaming/day-zero-outbreak/75c8978e32.jpg)

12.83–14.08 с от открытия демо

![12.44–14.27 с после команды спина](../media/donut-gaming/day-zero-outbreak/e395da25b3.jpg)

12.44–14.27 с после команды спина

## Расчёт спина · события демораунда

*Журнал демо · архив razbor200*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `reveal` → `finalWin`.

[Источник](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/)

## После команды спина · кадры по времени

*Кадры демо · архив razbor200*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Источник](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/)

![После команды спина · последовательность кадров](../media/donut-gaming/day-zero-outbreak/567bfa970b.jpg)

После команды спина · последовательность кадров

## Рисовка, поле и компоновка · архив

*Архивный разбор · архив razbor200*

Чёрное поле 6×5 в раме из промышленных труб на фоне бирюзового, горящего города. Мутанты, девушка с битой, бензопила и тяжёлые металлические буквы. Радиационный треугольник и желеобразные множители контрастируют с прямоугольными рамками героев. В демо Engine открыты вводный экран и игровое поле.

[Источник](https://studio.engine.io/insights/games/donut-gaming/day-zero-outbreak?range=30d)

![Архивный кадр 1](../media/donut-gaming/day-zero-outbreak/2a7acddbd7.jpg)

Архивный кадр 1

![Архивный кадр 2](../media/donut-gaming/day-zero-outbreak/21626d3eda.jpg)

Архивный кадр 2

## Рисовка обложки

*Обложка · архив razbor200*

Зелёное лицо кричащего зомби

[Источник](https://studio.engine.io/api/asset/image/01a0bac4-1e59-7974-ade6-512011c0403f)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента · архив razbor200*

Файлов ригов в этой версии — 21, именованных клипов — 225. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| [b3_symbol_fs.skel · activate](../data/archived-rigs/donut-gaming--day-zero-outbreak.json) | Длительность 1 с | Кости `bw_glint1`, `danger_sign`, `danger_signdrop`, `FX2`. |
| [background.skel · b3_transition_bg](../data/archived-rigs/donut-gaming--day-zero-outbreak.json) | Длительность 1 с | Кости `bg_fog2`, `smoke2`, `b_fog5`, `bg_fog3`. |
| [logo.skel · activate](../data/archived-rigs/donut-gaming--day-zero-outbreak.json) | Длительность 1 с | Кости `b_fog`, `b_fog2`, `b_fog3`, `main`. |
| [transition.skel · b1_appear](../data/archived-rigs/donut-gaming--day-zero-outbreak.json) | Длительность 1,3 с | Кости `bonus_word`, `brz_a`, `brz_b`, `brz_i`. |
| [lc_5x6_wa_symbol_f1.skel · 2_activate](../data/archived-rigs/donut-gaming--day-zero-outbreak.json) | Длительность 0,6673 с | Кости `f1brain`, `f1brain2`, `f1brain3`, `f1brain4`. |

## Скрытая игровая механика

*Справка · архив razbor200*

Три Secret Scatter в базе или в режиме Bonus Chance. Cheatcode Bonus даёт 12 вращений. На первом уже стоят закреплённые зомби с множителями. описано в действующих правилах демоверсии

[Источник](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/assets/translations/en.json)

## Звуки и музыка · карта клиента

*Настройки клиента · архив razbor200*

Имена взяты из звуковой карты этой версии. Они позволяют найти дорожки остановки, расчёта или перехода. Синхронность с жестом и слышимая громкость требуют записи.

| Группа | Идентификаторы |
|---|---|
| Посадка и остановки | `columnFall` |
| Выигрыш и счёт | `win1_music`, `win2_music`, `win3_music`, `win4_music`, `payline`, `skipWin1`, `skipWin2`, `skipWin3` |
| Ожидание | `glitch` |
| Бонус | `music_bonus`, `music_bonus_highlight`, `fsFall`, `fsActivate`, `transitionBonus`, `bonus_wheel_select`, `wheel_step`, `random_wheel_select` |
| scene | `music_basegame`, `music_bonus`, `music_basegame_highlight`, `music_bonus_highlight`, `win1_music`, `win2_music`, `win3_music`, `win4_music` |
| mechanic | `payline`, `revealWin`, `cowReveal`, `wildReveal`, `f1_reveal_1`, `f1_reveal_2`, `f1_reveal_3`, `f2_reveal_1` |

[Источник](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/assets/audio/soundConfig.json)

## Задний план и оформление поля · длительности клипов

*Настройки клиента · архив razbor200*

Риг `background.skel`, версия формата Spine 4.2.43, костей: 47. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| b3_idle | 6.000 с |
| b3_transition_bg | 1.000 с |
| bg_idle | 6.000 с |
| bg_transition_b | 1.000 с |
| bg_transition_b3 | 1.000 с |
| b_idle | 6.000 с |
| b_transition_bg | 1.000 с |

[Источник](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/assets/components/background/background.skel)

## Вход, выход и бонусная сцена · длительности клипов

*Настройки клиента · архив razbor200*

Риг `transition.skel`, версия формата Spine 4.2.43, костей: 29. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| b1_appear | 1.300 с |
| b1_disappear | 0.600 с |
| b1_idle | 2.000 с |
| b2_appear | 1.300 с |
| b2_disappear | 0.600 с |
| b2_idle | 2.000 с |
| b3_appear | 1.300 с |
| b3_disappear | 0.600 с |
| b3_idle | 2.000 с |
| t1_appear | 1.500 с |
| t1_disappear | 0.600 с |
| t1_idle | 2.000 с |
| t2_appear | 1.500 с |
| t2_disappear | 0.600 с |
| t2_idle | 2.000 с |
| t3_appear | 1.500 с |
| t3_disappear | 0.600 с |
| t3_idle | 2.000 с |

[Источник](https://donut-gaming.live.engine.io/day-zero-outbreak/v8/assets/components/transition/transition.skel)
