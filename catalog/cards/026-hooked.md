# Hooked · Valkyrie

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№26 среди слотов, №27 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/valkyrie/hooked?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/valkyrie/hooked)

## Рисовка и читаемость · Живописный фон, Объём и блики

*Опубликованный кадр*

Сетка растворяется в воде пруда. Лягушки и цветы образуют плотные цветовые ряды без тяжёлых рамок между клетками, а листья кувшинок за пределами поля нарисованы значительно крупнее. Белые лепестки внизу особенно контрастны на тёмно-зелёной воде.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `bd8d674cd84340f08f00`

[Источник](https://bonustiime.com/slots/all-slots/hooked-valkyrie/)

## Поплавки перемножаются внутри кластера

*Справка*

Обычный поплавок с наибольшим множителем сохраняется при падении и между бонусными спинами. Золотые поплавки участвуют в совпадениях как wild и уходят при оплате. Если несколько поплавков стоят в общей группе, их коэффициенты перемножаются. Один поплавок может войти в несколько комбинаций.

[Источник](https://stake.com/casino/games/valkyrie-hooked)

## Режимы и условия

*Справка*

Сбор одного, двух, трёх и четырёх scatter даёт 8, 10, 12 и 15 FS. Ante 3×, Trickster Spin 75×, Fu Spin 1 000×, Bonus 150×, Super 400×.

[Источник](https://stake.com/casino/games/valkyrie-hooked)

## Проверка для своего прототипа

*Гипотеза*

На одном кластере с золотым и обычным поплавками задержите исходные множители до применения произведения. При следующем падении отдельно подчеркните, какой из них остался.

## Взмах удочки виден по отставанию лески · рендер рига

*Рендер рига*

В начале клипа удилище и леска почти незаметны на изолированном фоне. На 0,795 с удилище уже заметно изгибается по диагонали, а конец лески по дуге тянется влево. На 1,110 с дуга распрямилась, к 1,500 с удилище ближе к вертикали. У такого жеста стоит проверить две точки раздельно — изгиб удилища и положение крючка в момент контакта с игровой целью.

Публичная сборка v12, экспорт Spine 4.2.43, клип hook. Шесть поз рассчитаны официальным spine-pixi-v8 4.2.74 при постоянном масштабе. Метки относятся к локальному времени клипа. Фактический запуск в игре проверяется по записи. [Атлас рига](https://valkyrie.live.engine.io/hooked/v12/assets/spines/symbols/specials/fishing_rod.atlas)

[Шесть поз · hook · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `f74b1d13fbec1ba3c368`

[Источник](https://valkyrie.live.engine.io/hooked/v12/assets/spines/symbols/specials/fishing_rod.skel)

## Пруд остаётся на экране, даже когда исчезают все кувшинки

*Серия кадров*

Стартовая доска 7 × 7 наглядно показывает аж три разных знака: колбу +20, рыбу MAX и рыбу 100×. Цветы одного цвета уложены горизонтальными рядами. Затем между четырьмя угловыми камнями остаётся пустая вода, а на заполненной заново доске среди разноцветных цветов видны только бирюзовые круги ряби. Смена состояния обходится без непрозрачного задника.

[13.98–14.50 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `be54ba1d29e42ecb9757`

[2.92–3.03 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `ca3c6d0f62bb23d463d3`

[7.67–7.78 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `4bd61a4c8e3869743ca1`

## Одна и та же рыба связывает выбор с подтверждением

*Серия кадров*

При ставке $1 пять карт показывают Ante $3, Trickster Spin $75, Fu Spin $1 000, Bonus Buy $150 и Super Bonus Buy $400. После выбора обычного бонуса сетка карт сменяется одной чёрной карточкой: та же иллюстрация рыбы, подпись NORMAL Bonus, $150 и золотая ACTIVATE. Размытый пруд остаётся на втором плане.

[28.75–29.34 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `c81e5dce956819f44beb`

[30.55–30.66 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `7b3e0ca91780d9f011e3`

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 10. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 1 демораунда(ов).

[Кадр сеанса · 11.48–11.55 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `bc5e9e9756f9fa469883`

[Кадр сеанса · 13.27–13.39 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `c8134bfdb6b8b68509c4`

[Кадр сеанса · 13.98–14.50 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `be54ba1d29e42ecb9757`

[Кадр сеанса · 15.73–16.30 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `5bd50de4e80a4992bd46`

[После ввода спина · 1.14–1.73 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `1499e287ae04489acb66`

[После ввода спина · 2.92–3.03 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `ca3c6d0f62bb23d463d3`

[После ввода спина · 4.72–4.86 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `82e3873539183d4db808`

[После ввода спина · 7.67–7.78 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `4bd61a4c8e3869743ca1`

[Кадр сеанса · 28.75–29.34 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `c81e5dce956819f44beb`

[Кадр сеанса · 30.55–30.66 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `7b3e0ca91780d9f011e3`

[Источник](https://valkyrie.live.engine.io/hooked/v12/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `reveal` → `setTotalWin` → `finalWin`.

[Источник](https://valkyrie.live.engine.io/hooked/v12/)

## Движение до ввода · сравнение кадров

*Серия кадров*

От окончания первого захвата до начала второго прошло 1,23 с. При делении экрана на девять зон больше всего изменившихся пикселей оказалось внизу справа. Изменения выше порога затронули около 2,2% уменьшенного кадра. Слева и посередине показаны исходные состояния, справа изменения выделены тёплым цветом. Между захватами не подавалась команда спина, наведения или нажатия. Причину движения можно уточнить по видео.

[Два состояния до спина и карта различий · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `53fc8ae639f9e80c9f7f`

[Источник](https://valkyrie.live.engine.io/hooked/v12/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `debf7e47148665a7dc0c`

[Источник](https://valkyrie.live.engine.io/hooked/v12/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 19 с от открытия.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/d49999ad5b4177e35894.webm)

[Источник](https://valkyrie.live.engine.io/hooked/v12/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.059 с | `sounds.ogg` | sfx_btn_general |
| 1.771 с | `sounds.ogg` | sfx_reelstart |
| 3.533 с | `sounds.ogg` | sfx_reelstop |
| 3.533 с | `sounds.ogg` | sfx_pond |

[Источник](https://valkyrie.live.engine.io/hooked/v12/assets/audio/sounds.json)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 25, именованных клипов — 81. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| fishing_rod.skel · hook · `Анимации.html#game=026&q=fishing_rod.skel+hook` | Длительность 1,5 с | Метки 0,93333 с — `attach`. Кости `fishing_rod_nice_dup2`, `fishing_rod_nice_dup3`, `fishing_rod_nice_dup4`, `fishing_rod_nice_dup5`. |
| transition.skel · transition · `Анимации.html#game=026&q=transition.skel+transition` | Длительность 5 с | Кости `green_wing_01`, `green_wing_03`, `green_wing_05`, `green_wing_07`. |
| scatter.skel · land · `Анимации.html#game=026&q=scatter.skel+land` | Длительность 0,5 с | Кости `center`, `center22`, `center23`, `center24`. |
| background.skel · transition · `Анимации.html#game=026&q=background.skel+transition` | Длительность 5 с | Кости `1_dup3`, `2_dup3`, `2_dup4`, `2_dup5`. |
| frame_back.skel · transition · `Анимации.html#game=026&q=frame_back.skel+transition` | Длительность 5 с | Кости `1_corner_left_central_highlight2`, `1_corner_left_central_highlight3`, `1_corner_left_top_highlight1`, `1_corner_left_top_highlight2`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=026`

## Записи игровых трансляций

*Ссылка на запись*

Отдельные ролики в подборке Valkyrie Studio. У каждого есть собственная страница просмотра. Время в подписи относится ко всему фрагменту трансляции.

[Эпизод 1 · zenmastereu · 30 с](https://cliprally.com/clips/75049b9b-a173-4356-b842-c6b2c8dfbcb7)

[Эпизод 2 · havengambles · 30 с](https://cliprally.com/clips/4fab37d6-0d25-46d3-a0f9-937a82b3271d)

[Источник](https://cliprally.com/games/hooked)

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Лилии окружают пруд, кувшинки идут рядами прямо по полю. На раскладке заметны золотая рыба и небольшой поплавок с красно-белой верхушкой.

Две вводные таблички отделяют максимальную сумму 60 000× с золотой рыбой от обещания четырёх бонусов с мотком снасти.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/hooked-valkyrie/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/12/valkyrie-hooked-slot-game-preview.webp)

[Hooked · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `bd8d674cd84340f08f00`

[Источник](https://bonustiime.com/slots/all-slots/hooked-valkyrie/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/12/valkyrie-hooked-bonus-buy.webp)

[Hooked · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `cf0ef6fb975413847a70`

[Источник](https://bonustiime.com/slots/all-slots/hooked-valkyrie/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/12/valkyrie-hooked-intro-screen.webp)

[Hooked · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `0216bd37799b5c29b9fb`

[Источник](https://bonustiime.com/slots/all-slots/hooked-valkyrie/)

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `scatter.atlas`, `scatter.skel`, `transition.skel`, `intro_super.skel`, `intro_legendary.skel`, `intro_mythic.skel`, `outro.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/hooked/v12/)

## Задний план и оформление поля · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `background.atlas`, `background.skel`, `frame.skel`, `frame_back.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/hooked/v12/)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `symbols.json`, `symbols.atlas`, `high_01.skel`, `high_02.skel`, `high_03.skel`, `low_01.skel`, `low_02.skel`, `low_03.skel`, `fish.atlas`, `fish.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/hooked/v12/)

## Звуки и музыка · карта клиента

*Настройки клиента*

Имена взяты из звуковой карты этой версии. Они позволяют найти дорожки остановки, расчёта или перехода. Синхронность с жестом и слышимая громкость требуют записи.

| Группа | Идентификаторы |
|---|---|
| Посадка и остановки | `sfx_reelstop`, `sfx_scatter_land` |
| Выигрыш и счёт | `sfx_bobber_win`, `sfx_countup_loop`, `sfx_fish_win`, `sfx_popup_bigwin_in`, `sfx_popup_bigwin_out`, `sfx_popup_insanewin_in`, `sfx_popup_insanewin_out`, `sfx_popup_maxwin_in` |
| scene | `ambient_basegame`, `ambient_freegame`, `bgm_basegame`, `bgm_freegame`, `sfx_transition` |
| mechanic | `sfx_explode` |

[Источник](https://valkyrie.live.engine.io/hooked/v12/assets/audio/sounds.json)

## Вход, выход и бонусная сцена · длительности клипов

*Настройки клиента*

Риг `scatter.skel`, версия формата Spine 4.2.43, костей: 70. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| idle | 2.000 с |
| land | 0.500 с |
| win | 1.000 с |
| win_disappear | 1.500 с |

[Источник](https://valkyrie.live.engine.io/hooked/v12/assets/spines/symbols/specials/scatter.skel)

## Вход, выход и бонусная сцена · длительности клипов

*Настройки клиента*

Риг `transition.skel`, версия формата Spine 4.2.43, костей: 105. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| transition | 5.000 с |
| transition2 | 2.500 с |

[Источник](https://valkyrie.live.engine.io/hooked/v12/assets/spines/background/transition.skel)

## Показатели Engine Insights

*Справка*

Оборот 17 458 997 USD · игроков 27 726 · ставок 74 974 053 · RTP 96.70% · дата релиза по данным Engine 2026-11-26.

[Источник](https://studio.engine.io/insights/games/valkyrie/hooked?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Опубликованный кадр · Настройки клиента |
| Символы и их движение | Рендер рига · Настройки клиента |
| Выигрыш и крупные суммы | Журнал демо |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка · Опубликованный кадр |
| Вход в бонус | Серия кадров · Настройки клиента |
| Бонусная игра | Настройки клиента |
| Выход и зачисление | Настройки клиента |
| Маскот и взаимодействия | Отдельного разбора пока нет |
| Задний план и эффекты | Опубликованный кадр · Рендер рига · Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Журнал демо · Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `daa4ed7646c8726fc81c`

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `bd8d674cd84340f08f00` | `references/published-scenes/valkyrie--hooked-1.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `f74b1d13fbec1ba3c368` | `references/rig-previews/valkyrie--hooked.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `be54ba1d29e42ecb9757` | `references/observed/027/field.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `ca3c6d0f62bb23d463d3` | `references/observed/027/spin-b.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `4bd61a4c8e3869743ca1` | `references/observed/027/spin-d.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `c81e5dce956819f44beb` | `references/observed/027/panel-1.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `7b3e0ca91780d9f011e3` | `references/observed/027/buy-choice.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `bc5e9e9756f9fa469883` | `references/observed/027/opening.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `c8134bfdb6b8b68509c4` | `references/observed/027/entry-1.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `5bd50de4e80a4992bd46` | `references/observed/027/idle-b.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `1499e287ae04489acb66` | `references/observed/027/spin-a.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `82e3873539183d4db808` | `references/observed/027/spin-c.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `53fc8ae639f9e80c9f7f` | `references/observed/027/idle-motion.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `debf7e47148665a7dc0c` | `references/observed/027/spin-sequence.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `d49999ad5b4177e35894` | `references/observed/027/demo.webm` | [d49999ad5b4177e35894.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/d49999ad5b4177e35894.webm) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `cf0ef6fb975413847a70` | `references/published-scenes/valkyrie--hooked-2.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `0216bd37799b5c29b9fb` | `references/published-scenes/valkyrie--hooked-3.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `daa4ed7646c8726fc81c` | `references/production/026-hooked.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
