# Egg Drop · Hyper Play

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№134 среди слотов, №140 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/hyper-play/egg-drop?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/hyper-play/egg-drop)

## Рисовка и читаемость · Контурная иллюстрация, Объём и блики

*Опубликованный кадр*

Широкая жёлтая крыша и сидящие рядами цыплята превращают рамку в курятник. Яркие буквы и круглые головы птиц на тёмной сетке окрашены крупными участками, с белыми пятнами света на скорлупе и клювах.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `407d6346d6e27aa158ea`

[Источник](https://bonustiime.com/slots/all-slots/egg-drop/)

## Пять клеток раскалывают яйцо своего барабана

*Справка*

Под каждым барабаном поля 5×5 лежит яйцо. Чтобы его расколоть, нужно зажечь все пять клеток соответствующего барабана. Значения расколотых яиц перемножаются и применяются к сумме спина. Источник — ноябрьский срез до 26.11.2026.

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `c08a37a578a53220b650`

## Проверка для своего прототипа

*Гипотеза*

Для двух расколотых яиц покажи оба числа и знак умножения у общей суммы. Если внимание всё ещё на клетках, отложи очистку поля до появления этой формулы.

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `c08a37a578a53220b650`

## Облако яиц освобождает центр раньше, чем края · рендер рига

*Рендер рига*

На 0,389 с кадр закрывает плотная группа яиц. По краям видны две маленькие курицы; к 1,290 с центр ещё заполнен. На 1,801 с там уже просвет, но яйца по контуру почти целы, на 2,433 с осталась только маленькая фигурка. При таком переходе проверь первую надпись следующего экрана именно в центре, который раньше возвращается в поле зрения.

Публичная сборка v3, экспорт Spine 4.3.21, клип transition. Шесть поз рассчитаны официальным spine-pixi-v8 4.3.13 при постоянном масштабе. Метки относятся к локальному времени клипа. Фактический запуск в игре проверяется по записи. [Атлас рига](https://hyper-play.live.engine.io/egg-drop/v3/assets/ed_master.atlas)

[Шесть поз · transition · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `b54ef69971b801f67517`

[Источник](https://hyper-play.live.engine.io/egg-drop/v3/assets/ed_transition.skel)

## Голова курицы заменяет предметный знак · иллюстрация издателя

*Обложка*

Портретная плитка показывает рыжую курицу с крупными глазами, красным гребнем и тёплой оранжевой грудью. Белое имя расположено на груди; голубое небо оставляет за гребнем чистый силуэт.

[Опубликованная иллюстрация · Engine Insights · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `9138bd288333c47a8c5f`

[Источник](https://studio.engine.io/api/asset/image/01a177cc-cbc5-75cc-b38d-4138349bb7fc)

## Пять жёлтых цыплят отмечают нижний край пяти барабанов

*Серия кадров*

В Egg Drop у основания каждой колонки сидит отдельный цыплёнок. Во время спина в правой части доски видны пустые клетки, а жёлтая нижняя линия из пяти фигур остаётся на месте. После спина снова заполнены все столбцы. Если в своём слоте использовать повторяющиеся декоративные элементы под барабанами, проверь, сохраняется ли разделение колонок во время их заполнения.

[18.41–19.16 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `f6bfd89193b55e1a3299`

[8.72–9.91 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `8c1847e8b149298a1ee7`

[51.67–52.30 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `243b35a28198d9f523d3`

[Источник](https://hyper-play.live.engine.io/egg-drop/v3/)

## Три карточки показывают собственные переключатели Regular и Super

*Серия кадров*

В меню Egg Drop у ANTE, BONUS BUY и FEATURE SPIN показана пара REGULAR / SUPER. На снимке у бонуса выбран SUPER за $300, у OMELETTE тоже SUPER, но весь вариант за $1,000 затемнён при балансе $999. За ту же цену $300 доступна фиолетовая MYSTERY с ACTIVATE, тогда как у SUPER BONUS действие BUY. При проверке своего меню посмотри, следует ли цена за локальным переключателем и видно ли, что соседняя карточка сохранила собственный выбор.

[61.80–62.95 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `0dc938fbc30fb70966bd`

[Источник](https://hyper-play.live.engine.io/egg-drop/v3/)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 17. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 1 демораунда(ов).

[Кадр сеанса · 3.27–3.28 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `800292bd4f0db420ade9`

[Кадр сеанса · 7.72–8.36 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `24c0775275de050f0148`

[Кадр сеанса · 11.88–13.11 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `49d16b946f53423d4b3e`

[Кадр сеанса · 16.62–17.81 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `1993ef0eb00fc7c03082`

[Кадр сеанса · 18.41–19.16 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `f6bfd89193b55e1a3299`

[Кадр сеанса · 21.41–22.59 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `a5cce1a1a49cbaa739bf`

[После ввода спина · 1.64–2.30 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `c823f30aae1ca929f2b6`

[После ввода спина · 3.38–4.00 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `d5225dfeda843e7b2404`

[После ввода спина · 5.27–6.41 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `97591df08f7362ded97c`

[После ввода спина · 8.72–9.91 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `8c1847e8b149298a1ee7`

[Кадр сеанса · 40.38–41.58 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `68a38792dd0f1848c478`

[Кадр сеанса · 42.77–43.42 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `62d017d8c993cd6ea270`

[Кадр сеанса · 45.12–45.77 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `c1989e090b2b83f12b4a`

[Кадр сеанса · 48.70–49.36 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `e3c71672b6a748c57414`

[Кадр сеанса · 51.67–52.30 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `243b35a28198d9f523d3`

[Кадр сеанса · 57.00–57.62 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `41f50aaf234e81d694f3`

[Кадр сеанса · 61.80–62.95 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `0dc938fbc30fb70966bd`

[Источник](https://hyper-play.live.engine.io/egg-drop/v3/)

## Компоновка интерфейса при смене ориентации

*Серия кадров*

В завершение того же демосеанса окно браузера последовательно изменено до 390×844 и 844×390. Кадры позволяют сравнить область поля, размер кнопок и положение панели в состоянии, в котором находилась игра. Ввод с сенсорного экрана в этом сеансе не проверялся.

[Портретное окно · 390×844 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `20efafc35cf2950129cf`

[Альбомное окно · 844×390 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `9769fcd12f441ef22465`

[Источник](https://hyper-play.live.engine.io/egg-drop/v3/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `s` → `reveal` → `finalWin`.

[Источник](https://hyper-play.live.engine.io/egg-drop/v3/)

## Движение до ввода · сравнение кадров

*Серия кадров*

От окончания первого захвата до начала второго прошло 2,25 с. При делении экрана на девять зон больше всего изменившихся пикселей оказалось в центре. Изменения выше порога затронули около 2,0% уменьшенного кадра. Слева и посередине показаны исходные состояния, справа изменения выделены тёплым цветом. Между захватами не подавалась команда спина, наведения или нажатия. Причину движения можно уточнить по видео.

[Два состояния до спина и карта различий · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `44e9367422bc7db6777e`

[Источник](https://hyper-play.live.engine.io/egg-drop/v3/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `b060266095d1de7ae953`

[Источник](https://hyper-play.live.engine.io/egg-drop/v3/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 29 с от открытия.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/6b6237ce7da9066ec369.webm)

[Источник](https://hyper-play.live.engine.io/egg-drop/v3/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 6,1 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 3,9 с от начала аудиозаписи (-15,1 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 250–1200 Гц (90% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/4b0738c111d44c885c7f.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `60b1fb48d641fbcc7457`

[Источник](https://hyper-play.live.engine.io/egg-drop/v3/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.545 с | `ed_sounds.ogg` | ed_reel_start |
| 0.546 с | `ed_sounds.ogg` | ed_ui_click_general |
| 5.247 с | `ed_sounds.ogg` | ed_reel_stop_0 |

[Источник](https://hyper-play.live.engine.io/egg-drop/v3/assets/ed_sounds.json)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 6, именованных клипов — 51. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| hp_screens.skel · hyper_win · `Анимации.html#game=134&q=hp_screens.skel+hyper_win` | Длительность 7,26667 с | Метки 0,13333 с — `nice` / 1,63333 с — `big` / 3,36667 с — `legendary` / 5,2 с — `hyper`. Кости `big2`, `big4`, `big5`, `Glow12`. |
| ed_transition.skel · transition · `Анимации.html#game=134&q=ed_transition.skel+transition` | Длительность 2,43333 с | Метки 0,8 с — `transition`. Кости `ALL3`, `fx_feather26`, `fx_feather41`, `fx_feather46`. |
| anticipation.skel · intro · `Анимации.html#game=134&q=anticipation.skel+intro` | Длительность 0,4 с | Кости `star_hard`, `star_hard2`, `star_hard3`, `star_hard4`. |
| ed_symbols.skel · fs_land · `Анимации.html#game=134&q=ed_symbols.skel+fs_land` | Длительность 0,5 с | Кости `highsymbol_dragon_fruit_holder20`, `highsymbol_dragon_fruit_holder23`, `highsymbol_dragon_fruit_holder24`, `highsymbol_dragon_fruit_holder25`. |
| ed_egg.skel · crack · `Анимации.html#game=134&q=ed_egg.skel+crack` | Длительность 1,16 с | Кости `burst`, `cap`, `egg`, `shard_1`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=134`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Под каждым барабаном лежит яйцо, тёплая нижняя полоска отделяет их от клеток с птицами. FS находится внутри сетки обычным знаком.

Первый экран правил показывает одно большое яйцо и поясняет связь заполненного барабана, треснувшего яйца и множителя. Карта FS отведена отдельному условию.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/egg-drop/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/11/hyper-egg-drop-slot-game-preview.webp)

[Egg Drop · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `407d6346d6e27aa158ea`

[Источник](https://bonustiime.com/slots/all-slots/egg-drop/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/11/hyper-egg-drop-bonus-buy.webp)

[Egg Drop · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `fdbcd7a5b9be0eb38fab`

[Источник](https://bonustiime.com/slots/all-slots/egg-drop/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/11/hyper-egg-drop-intro-screen.webp)

[Egg Drop · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `8c646133ec1a07f7f025`

[Источник](https://bonustiime.com/slots/all-slots/egg-drop/)

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `ed_transition.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://hyper-play.live.engine.io/egg-drop/v3/assets/index-Cwef63th.js)

## Задний план и оформление поля · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `reelhouse.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://hyper-play.live.engine.io/egg-drop/v3/assets/index-Cwef63th.js)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `ed_symbols.skel`, `anticipation.skel`, `anticipation.atlas`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://hyper-play.live.engine.io/egg-drop/v3/assets/index-Cwef63th.js)

## Звуки и музыка · карта клиента

*Настройки клиента*

Имена взяты из звуковой карты этой версии. Они позволяют найти дорожки остановки, расчёта или перехода. Синхронность с жестом и слышимая громкость требуют записи.

| Группа | Идентификаторы |
|---|---|
| Посадка и остановки | `ed_reel_stop_0`, `ed_reel_stop_1`, `ed_reel_stop_2`, `ed_reel_stop_3`, `ed_reel_stop_4` |
| Выигрыш и счёт | `ed_fs_win`, `ed_win_small`, `ed_win_big`, `ed_wintext_single`, `ed_wintext_mult`, `ed_totalwin_start`, `ed_totalwin_small`, `ed_totalwin_big` |
| Ожидание | `ed_anticipation` |
| Бонус | `ed_bgm_bonus_l0`, `ed_bgm_bonus_l1`, `ed_bgm_bonus_l2`, `ed_amb_bonus`, `ed_fs_intro_start`, `ed_fs_intro_end`, `ed_fs_retrigger` |
| scene | `ed_bgm_base_l0`, `ed_bgm_base_l1`, `ed_bgm_base_l2`, `ed_bgm_bonus_l0`, `ed_bgm_bonus_l1`, `ed_bgm_bonus_l2`, `ed_bgm_fanfare` |

[Источник](https://hyper-play.live.engine.io/egg-drop/v3/assets/ed_sounds.json)

## Символы, эффекты и движение · длительности клипов

*Настройки клиента*

Риг `anticipation.skel`, версия формата Spine 4.3.23, костей: 7. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| intro | 0.400 с |
| loop | 1.000 с |
| outro | 0.333 с |

[Источник](https://hyper-play.live.engine.io/egg-drop/v3/assets/anticipation.skel)

## Символы, эффекты и движение · длительности клипов

*Настройки клиента*

Риг `ed_symbols.skel`, версия формата Spine 4.3.21, костей: 394. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| dissolve | 0.667 с |
| fs_land | 0.500 с |
| fs_static | 2.000 с |
| fs_win | 0.667 с |
| fs_win_+1 | 0.667 с |
| h1_land | 0.400 с |
| h1_static | 0.000 с |
| h1_win | 0.667 с |
| h2_land | 0.400 с |
| h2_static | 0.000 с |
| h2_win | 0.667 с |
| h3_land | 0.400 с |
| h3_static | 0.000 с |
| h3_win | 0.667 с |
| h4_land | 0.400 с |
| h4_static | 0.000 с |
| h4_win | 0.667 с |
| l1_static | 0.000 с |
| l1_win | 0.400 с |
| l2_static | 0.000 с |
| l2_win | 0.400 с |
| l3_static | 0.000 с |
| l3_win | 0.400 с |
| l4_static | 0.000 с |
| l4_win | 0.400 с |
| l5_static | 0.000 с |
| l5_win | 0.400 с |
| wild_land | 0.667 с |
| wild_static | 2.000 с |
| wild_win | 0.833 с |

[Источник](https://hyper-play.live.engine.io/egg-drop/v3/assets/ed_symbols.skel)

## Вход, выход и бонусная сцена · длительности клипов

*Настройки клиента*

Риг `ed_transition.skel`, версия формата Spine 4.3.21, костей: 110. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| transition | 2.433 с |

[Источник](https://hyper-play.live.engine.io/egg-drop/v3/assets/ed_transition.skel)

## Скелетная анимация · длительности клипов

*Настройки клиента*

Риг `hp_screens.skel`, версия формата Spine 4.3.23, костей: 142. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| big_win | 3.367 с |
| hyper_win | 7.267 с |
| legendary_win | 5.233 с |
| max_win | 9.467 с |
| nice_win | 1.667 с |
| total_end | 0.733 с |
| total_start | 1.333 с |
| total_static | 1.333 с |

[Источник](https://hyper-play.live.engine.io/egg-drop/v3/assets/hp_screens.skel)

## Показатели Engine Insights

*Справка*

Оборот 3 717 105 USD · игроков 23 313 · ставок 1 526 648 · RTP 96.70% · дата релиза по данным Engine 2026-11-05.

[Источник](https://studio.engine.io/insights/games/hyper-play/egg-drop?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Опубликованный кадр · Справка · Серия кадров · Настройки клиента |
| Символы и их движение | Справка · Рендер рига · Серия кадров · Настройки клиента |
| Выигрыш и крупные суммы | Журнал демо |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Серия кадров · Опубликованный кадр |
| Вход в бонус | Настройки клиента |
| Бонусная игра | Настройки клиента |
| Выход и зачисление | Настройки клиента |
| Маскот и взаимодействия | Отдельного разбора пока нет |
| Задний план и эффекты | Рендер рига · Серия кадров · Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Запись демо · Журнал демо · Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `87c15d08332fc04307c0`

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `407d6346d6e27aa158ea` | `references/published-scenes/hyper-play--egg-drop-1.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `c08a37a578a53220b650` | `references/sources/catalog-2026-11.csv` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `b54ef69971b801f67517` | `references/rig-previews/hyper-play--egg-drop.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `9138bd288333c47a8c5f` | `references/studio-media/140-0.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `f6bfd89193b55e1a3299` | `references/observed/140/field.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `8c1847e8b149298a1ee7` | `references/observed/140/spin-d.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `243b35a28198d9f523d3` | `references/observed/140/panel-1.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `0dc938fbc30fb70966bd` | `references/observed/140/panel-3.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `800292bd4f0db420ade9` | `references/observed/140/launch-initial.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `24c0775275de050f0148` | `references/observed/140/opening.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `49d16b946f53423d4b3e` | `references/observed/140/entry-1.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `1993ef0eb00fc7c03082` | `references/observed/140/entry-2.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `a5cce1a1a49cbaa739bf` | `references/observed/140/idle-b.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `c823f30aae1ca929f2b6` | `references/observed/140/spin-a.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `d5225dfeda843e7b2404` | `references/observed/140/spin-b.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `97591df08f7362ded97c` | `references/observed/140/spin-c.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `68a38792dd0f1848c478` | `references/observed/140/base-repeat-2-1.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `62d017d8c993cd6ea270` | `references/observed/140/base-repeat-2-2.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `c1989e090b2b83f12b4a` | `references/observed/140/base-repeat-2-3.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `e3c71672b6a748c57414` | `references/observed/140/base-repeat-2-4.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `41f50aaf234e81d694f3` | `references/observed/140/panel-2.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `20efafc35cf2950129cf` | `references/observed/140/layout-portrait.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `9769fcd12f441ef22465` | `references/observed/140/layout-landscape.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `44e9367422bc7db6777e` | `references/observed/140/idle-motion.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `b060266095d1de7ae953` | `references/observed/140/spin-sequence.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `6b6237ce7da9066ec369` | `references/observed/140/demo.webm` | [6b6237ce7da9066ec369.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/6b6237ce7da9066ec369.webm) |
| `4b0738c111d44c885c7f` | `references/observed/140/spin.opus` | [4b0738c111d44c885c7f.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/4b0738c111d44c885c7f.opus) |
| `60b1fb48d641fbcc7457` | `references/observed/140/audio-levels.png` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `fdbcd7a5b9be0eb38fab` | `references/published-scenes/hyper-play--egg-drop-2.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `8c646133ec1a07f7f025` | `references/published-scenes/hyper-play--egg-drop-3.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `87c15d08332fc04307c0` | `references/production/134-egg-drop.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
