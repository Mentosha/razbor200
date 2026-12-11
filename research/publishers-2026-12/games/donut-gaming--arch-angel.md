[← Donut Gaming](../publishers/donut-gaming.md) · [Все издатели](../README.md)

# Arch Angel

**Donut Gaming** · №3 среди слотов издателя · №11 в общей таблице Engine по обороту.

| Оборот, USD | Ставки | Игроки | Ставка в среднем, USD | RTP, поле facts | maxWin, поле facts |
|---:|---:|---:|---:|---:|---:|
| 27 366 241 | 2 611 947 | 11 423 | 10.48 | 96.70 % | 25000× |

Окно 11 ноября — 10 декабря 2026 года, UTC. Доля игры в обороте издателя 9,8 %. За предшествующее окно оборот составил 7 282 051 USD, изменение 275,8 %. [Снимок карточки](../data/games/donut-gaming/arch-angel.json) · [Engine Insights](https://studio.engine.io/insights/games/donut-gaming/arch-angel?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/donut-gaming/arch-angel)

Разбор сцен опирается на конкретные сборки из предыдущего атласа. Его рыночный срез охватывал 5 ноября — 4 декабря. Версии и типы свидетельств указаны у наблюдений. [Исходное досье razbor200](https://github.com/Mentosha/razbor200/blob/4853f96/catalog/cards/012-arch-angel.md)

## Внешняя видеозапись

Игровая сессия Foss на YouTube; подборка крупных выигрышей. [SO MANY MAX WINS ON *NEW* ARCH ANGEL · Foss](https://www.youtube.com/watch?v=KBuFhYpU3L8)

## При остановке резкими становятся отдельные колонки

*Новый сеанс демо · окно 880×550*

Интро показывает три панели Divine Bonus, Wild Extend и Max Win. В 17,03 с внизу оранжевый прогресс-бар, а в 24,16 с на его месте появилась просьба нажать для продолжения: сами панели не перескакивают. На рабочем поле внешняя красно-золотая сцена остаётся резкой; логотип и рыцарь стоят по разные стороны решётки. В 61,58 с весь внутренний квадрат размыт, в 69,89 с слева уже различимы кольца и весы, а правая колонка всё ещё смазана. В 76,45 с резкими стали почти все колонки, на правом краю остаётся видимое размытие, кнопка показывает квадрат. К 82,94 с резкая вся раскладка и возвращается белая круговая стрелка. В демораунде выплата 0×. Окончание спина считывается из трёх согласованных признаков: локальное уменьшение размытия, остановка последней колонки и смена знака кнопки.

![Кадр демосеанса · 17.03 с](../media/donut-gaming/arch-angel/capture-opening.jpg)

![Кадр демосеанса · 61.58 с](../media/donut-gaming/arch-angel/capture-action-0-0.jpg)

![Кадр демосеанса · 76.45 с](../media/donut-gaming/arch-angel/capture-action-0-2.jpg)

![Кадр демосеанса · 82.94 с](../media/donut-gaming/arch-angel/capture-action-0-3.jpg)

Сохраните резкость персонажа на полной скорости барабанов и проверьте состояние последней колонки при снижённом контрасте. Тогда боковой герой остаётся ориентиром во время спина.

[Видеозапись сеанса](../media/donut-gaming/arch-angel/demo.webm)

Время у снимков отсчитывается от начала сеанса. Видео снято без звуковой дорожки. [Версия демо](https://donut-gaming.live.engine.io/arch-angel/v16/)

## Таймлайны текущей сборки

Длительность измерена в координатах анимации при скорости 1×. Для каждого ресурса показаны первые именованные клипы. [Все названия и SHA-256](../data/timelines/donut-gaming--arch-angel.json)

| Риг | Костей | Клипов | Примеры |
|---|---:|---:|---|
| [b3_character2.skel](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/b3_character2/b3_character2.skel) | 95 | 2 | `activate` 1.5 с, `idle` 4 с |
| [b3_symbol_fs.skel](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/b3_symbol_fs/b3_symbol_fs.skel) | 36 | 3 | `activate` 1.33333 с, `fall` 0.667 с, `idle` 0.33333 с |
| [background.skel](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/background/background.skel) | 28 | 7 | `b3_idle` 10 с, `b3_transition_bg` 1 с, `bg_idle` 10 с, `bg_transition_b` 1 с, `bg_transition_b3` 1 с |
| [background_overlay.skel](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/background_overlay/background_overlay.skel) | 2 | 2 | `b3_start` 1 с, `start` 1 с |
| [character1.skel](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/character1/character1.skel) | 94 | 2 | `activate` 1.5 с, `idle` 4 с |
| [character2.skel](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/character2/character2.skel) | 95 | 2 | `activate` 1.5 с, `idle` 4 с |
| [lc_5x4_payline.skel](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/lc_5x4_paylines/lc_5x4_payline.skel) | 19 | 1 | `activate` 0.86667 с |
| [lc_5x5_bait.skel](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/lc_5x5_bait/lc_5x5_bait.skel) | 2 | 6 | `appear` 0.66667 с, `b3_appear` 0.66667 с, `b3_disappear` 0.66667 с, `b3_idle` 0.66667 с, `disappear` 0.66667 с |
| [lc_5x5_board_border.skel](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/lc_5x5_board_border/lc_5x5_board_border.skel) | 2 | 3 | `b3_idle` 0.33333 с, `bg_idle` 0.33333 с, `b_idle` 0.33333 с |
| [lc_5x5_board_container.skel](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/lc_5x5_board_container/lc_5x5_board_container.skel) | 2 | 3 | `b3_idle` 0.33333 с, `bg_idle` 0.33333 с, `b_idle` 0.33333 с |
| [lc_5x5_we_symbol_random.skel](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/lc_5x5_we_symbol_random/lc_5x5_we_symbol_random.skel) | 5 | 3 | `1_idle` 0.66667 с, `2_idle` 0.66667 с, `3_idle` 0.66667 с |
| [lc_5x5_we_wild_extend.skel](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/lc_5x5_we_wild_extend/lc_5x5_we_wild_extend.skel) | 204 | 7 | `activate1` 3.46667 с, `activate2` 2.36667 с, `appear` 1.01249 с, `idle1` 4 с, `idle2` 4 с |
| [lc_5x5_we_symbol_f1.skel](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/lc_5x5_wu_web_symbol_f1/lc_5x5_we_symbol_f1.skel) | 8 | 4 | `activate` 0.83333 с, `fall` 0.5 с, `idle` 2 с, `static` 0.33333 с |
| [lc_symbol.skel](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/lc_symbol/lc_symbol.skel) | 66 | 22 | `h1_fall` 0.667 с, `h1_idle` 0.333 с, `h1_on` 0.7 с, `h2_fall` 0.667 с, `h2_idle` 0.333 с |
| [logo.skel](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/logo/logo.skel) | 5 | 6 | `b3_activate` 1.167 с, `b3_idle` 0.333 с, `bg_activate` 1.167 с, `bg_idle` 0.333 с, `b_activate` 1.167 с |
| [randombonus_border.skel](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/randombonus_border/randombonus_border.skel) | 8 | 3 | `appear` 0.9 с, `disappear` 0.63333 с, `idle` 0.33333 с |
| [randombonus_container.skel](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/randombonus_container/randombonus_container.skel) | 3 | 1 | `idle` 1.33333 с |
| [randombonus_symbol.skel](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/randombonus_symbol/randombonus_symbol.skel) | 3 | 6 | `1_activate` 0.66667 с, `1_idle` 0 с, `2_activate` 0.66667 с, `2_idle` 0 с, `3_activate` 0.66667 с |
| [reel_overlay.skel](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/reel_overlay/reel_overlay.skel) | 23 | 2 | `start` 0.59906 с, `start2` 0.8 с |
| [symbol_fs.skel](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/symbol_fs/symbol_fs.skel) | 36 | 3 | `activate` 1.33333 с, `fall` 0.667 с, `idle` 0.333 с |
| [symbol_wild.skel](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/symbol_wild/symbol_wild.skel) | 21 | 3 | `fall` 0.667 с, `idle` 1.33333 с, `on` 0.667 с |
| [transition.skel](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/transition/transition.skel) | 80 | 18 | `b1_appear` 1.3 с, `b1_disappear` 0.6 с, `b1_idle` 2 с, `b2_appear` 1.5 с, `b2_disappear` 0.6 с |
| [transition_fx.skel](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/transition_fx/transition_fx.skel) | 1 | 3 | `b1_start` 1 с, `b2_start` 1 с, `b3_start` 1 с |
| [ui_bonus.skel](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/ui_bonus/ui_bonus.skel) | 11 | 2 | `appear` 1.607 с, `disappear` 0.4 с |
| [win.skel](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/win/win.skel) | 49 | 12 | `win1_appear` 1.3 с, `win1_disappear` 0.6 с, `win1_idle` 2 с, `win2_appear` 1.5 с, `win2_disappear` 0.6 с |

## Статический разбор клиента

[Артефакты, SHA-256 и результаты](../data/rea/donut-gaming--arch-angel.json)

Выбранный риг **b3_character2.skel** · Spine 4.2.43 · костей 95 · анимаций 2. Приведены длительности файлов при 1×. [Файл сборки](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/b3_character2/b3_character2.skel)

| Клип | Длительность, с | Каналы | Метки событий |
|---|---:|---|---|
| `activate` | 1.5 | RGBA, Rotate, Translate, Scale, PhysicsConstraintMix | — |
| `idle` | 4 | RGBA, Translate, Rotate, Scale, Sequence | — |

## Рисовка и читаемость · Живописный фон, Объём и блики

*Опубликованный кадр · архив razbor200*

В поле и на броне ангела повторяется тёплый золотой блик. Разряд в красном небе и светлые волосы выводят лицо из тёмно-красного фона, а голубые чаши визуально отделяются от золотистых символов. Буквы низкой ценности намного темнее фигур.

[Источник](https://bonustiime.com/slots/all-slots/arch-angel/)

![Игровое поле · опубликованный экран](../media/donut-gaming/arch-angel/9f28de7a95.jpg)

Игровое поле · опубликованный экран

## Три разных порога для крылатого wild

*Справка · архив razbor200*

На 5×5 и 15 линиях Wild Extend закрывает колонку целиком и несёт до ×250. Три обычных scatter дают 10 FS, четыре дают Super с закреплёнными колонками. Три Secret Scatter открывают Cheatcode с липкими wild, стартующими с ×10.

[Источник](https://studio.engine.io/insights/games/donut-gaming/arch-angel?range=30d)

## Режимы и условия

*Справка · архив razbor200*

Bonus Chance 3×, Bonus 100×, Super 300×, Berserk Spin и Random Bonus по 500×, Max Or Nothing 1 000×.

[Источник](https://studio.engine.io/insights/games/donut-gaming/arch-angel?range=30d)

## Проверка для своего прототипа

*Гипотеза · архив razbor200*

Сравните рядом два эпизода с тремя посадками. По форме или позе Secret Scatter зритель должен узнать ветку Cheatcode ещё до заставки.

## Остановка читается по пробуждению букв

*Серия кадров · архив razbor200*

Три карты интро подсвечены по-разному: Divine Bonus фиолетовая, Wild Extend малиновая, Max Win красная. Во время игры героиня в золотом доспехе стоит справа перед кнопкой. В промежуточном кадре неподвижные J и 10 на левой части уже читаются, а на правой ещё видны вытянутые полосы. Круглый знак VS и треугольный BONUS на исходной доске имеют разные силуэты.

![10.62–11.52 с от открытия демо](../media/donut-gaming/arch-angel/603d066dd1.jpg)

10.62–11.52 с от открытия демо

![9.42–10.08 с после команды спина](../media/donut-gaming/arch-angel/934f5acaf9.jpg)

9.42–10.08 с после команды спина

## Расчёт спина · события демораунда

*Журнал демо · архив razbor200*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `reveal` → `finalWin`.

[Источник](https://donut-gaming.live.engine.io/arch-angel/v16/)

## После команды спина · кадры по времени

*Кадры демо · архив razbor200*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Источник](https://donut-gaming.live.engine.io/arch-angel/v16/)

![После команды спина · последовательность кадров](../media/donut-gaming/arch-angel/03239a572c.jpg)

После команды спина · последовательность кадров

## Рисовка обложки

*Обложка · архив razbor200*

Синелицый герой в короне, красно-розовый контровой свет

[Источник](https://studio.engine.io/api/asset/image/019fe1e6-5689-777e-84e9-6a304950c849)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента · архив razbor200*

Файлов ригов в этой версии — 25, именованных клипов — 126. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| [b3_character2.skel · activate](../data/archived-rigs/donut-gaming--arch-angel.json) | Длительность 1,5 с | Кости `bone3`, `bras droit1`, `bras droit2`, `bras droit3`. |
| [b3_symbol_fs.skel · activate](../data/archived-rigs/donut-gaming--arch-angel.json) | Длительность 1,33333 с | Кости `gate`, `bonus_b`, `bonus_u`, `bonus_o`. |
| [win.skel · win1_appear](../data/archived-rigs/donut-gaming--arch-angel.json) | Длительность 1,3 с | Кости `big_fx`, `big_border`, `win1`, `big_b`. |
| [transition.skel · b1_appear](../data/archived-rigs/donut-gaming--arch-angel.json) | Длительность 1,3 с | Кости `divine_gate`, `divine_light`, `divine_number`, `divine_frame`. |
| [background.skel · b3_idle](../data/archived-rigs/donut-gaming--arch-angel.json) | Длительность 10 с | Кости `dot_light_for_particle_effects_gray1`, `dot_light_for_particle_effects_gray2`, `dot_light_for_particle_effects_gray3`, `dot_light_for_particle_effects_gray4`. |

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр · архив razbor200*

На огненном поле круги VS визуально отличаются от красных золотистых W. Персонаж с крыльями стоит справа, вне клеток.

Центральная карточка Wild Extend показывает VS, соседняя Divine Bonus — пурпурный портал. Два знака можно сопоставить с объектами сцены.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/arch-angel/)

## Игровое поле · опубликованный экран

*Опубликованный кадр · архив razbor200*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/09/donutgaming-arch-angel-slot-game-preview.webp)

[Источник](https://bonustiime.com/slots/all-slots/arch-angel/)

![Arch Angel · игровое поле](../media/donut-gaming/arch-angel/9f28de7a95.jpg)

Arch Angel · игровое поле

## Меню покупки · опубликованный экран

*Опубликованный кадр · архив razbor200*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/09/donutgaming-arch-angel-bonus-buy.webp)

[Источник](https://bonustiime.com/slots/all-slots/arch-angel/)

![Arch Angel · меню покупки](../media/donut-gaming/arch-angel/e7183d8692.jpg)

Arch Angel · меню покупки

## Заставка · опубликованный экран

*Опубликованный кадр · архив razbor200*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/09/donutgaming-arch-angel-intro-screen.webp)

[Источник](https://bonustiime.com/slots/all-slots/arch-angel/)

![Arch Angel · заставка](../media/donut-gaming/arch-angel/ac0e709d89.jpg)

Arch Angel · заставка

## Скрытая игровая механика

*Справка · архив razbor200*

Три Secret Scatter в базе или Bonus Chance. Другой путь — выпадение этой разновидности в Random Bonus. 10 вращений с закрепляющимися Wild Extends. Множитель каждого начинается с ×10. описано в действующих правилах демоверсии

[Источник](https://donut-gaming.live.engine.io/arch-angel/v16/assets/translations/en.json)

## Звуки и музыка · карта клиента

*Настройки клиента · архив razbor200*

Имена взяты из звуковой карты этой версии. Они позволяют найти дорожки остановки, расчёта или перехода. Синхронность с жестом и слышимая громкость требуют записи.

| Группа | Идентификаторы |
|---|---|
| Посадка и остановки | `columnFall` |
| Выигрыш и счёт | `win1_music`, `win2_music`, `win3_music`, `win4_music`, `payline`, `skipWin1`, `skipWin2`, `skipWin3` |
| Ожидание | `glitch` |
| Бонус | `music_bonus`, `music_bonus_highlight`, `fsFall`, `fsActivate`, `transitionBonus`, `random_wheel_select`, `random_wheel_select_bonus2`, `character2_activate` |
| scene | `music_basegame`, `music_bonus`, `music_basegame_highlight`, `music_bonus_highlight`, `win1_music`, `win2_music`, `win3_music`, `win4_music` |
| mechanic | `payline`, `revealWin`, `f1Activate`, `b_f`, `bg_f`, `feature_fall` |

[Источник](https://donut-gaming.live.engine.io/arch-angel/v16/assets/audio/soundConfig.json)

## Маскот и его реакции · длительности клипов

*Настройки клиента · архив razbor200*

Риг `b3_character2.skel`, версия формата Spine 4.2.43, костей: 95. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| activate | 1.500 с |
| idle | 4.000 с |

[Источник](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/b3_character2/b3_character2.skel)

## Задний план и оформление поля · длительности клипов

*Настройки клиента · архив razbor200*

Риг `background.skel`, версия формата Spine 4.2.43, костей: 28. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| b3_idle | 10.000 с |
| b3_transition_bg | 1.000 с |
| bg_idle | 10.000 с |
| bg_transition_b | 1.000 с |
| bg_transition_b3 | 1.000 с |
| b_idle | 10.000 с |
| b_transition_bg | 1.000 с |

[Источник](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/background/background.skel)

## Символы, эффекты и движение · длительности клипов

*Настройки клиента · архив razbor200*

Риг `lc_5x5_we_wild_extend.skel`, версия формата Spine 4.2.43, костей: 204. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| activate1 | 3.467 с |
| activate2 | 2.367 с |
| appear | 1.012 с |
| idle1 | 4.000 с |
| idle2 | 4.000 с |
| on1 | 2.000 с |
| on2 | 2.000 с |

[Источник](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/lc_5x5_we_wild_extend/lc_5x5_we_wild_extend.skel)

## Вход, выход и бонусная сцена · длительности клипов

*Настройки клиента · архив razbor200*

Риг `transition.skel`, версия формата Spine 4.2.43, костей: 80. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| b1_appear | 1.300 с |
| b1_disappear | 0.600 с |
| b1_idle | 2.000 с |
| b2_appear | 1.500 с |
| b2_disappear | 0.600 с |
| b2_idle | 2.000 с |
| b3_appear | 1.600 с |
| b3_disappear | 0.600 с |
| b3_idle | 2.000 с |
| t1_appear | 1.200 с |
| t1_disappear | 0.600 с |
| t1_idle | 2.000 с |
| t2_appear | 1.200 с |
| t2_disappear | 0.600 с |
| t2_idle | 2.000 с |
| t3_appear | 1.200 с |
| t3_disappear | 0.600 с |
| t3_idle | 2.000 с |

[Источник](https://donut-gaming.live.engine.io/arch-angel/v16/assets/components/transition/transition.skel)
