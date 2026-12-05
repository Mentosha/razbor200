# Iron Jaw · Xposed Studios

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№176 среди слотов, №184 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/xposed-studios/iron-jaw?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/xposed-studios/iron-jaw)

## Рисовка и читаемость · Портретная иллюстрация, Объём и блики

*Серия кадров*

Два бойца с перебинтованными кистями по обе стороны доски написаны с заметными прядями волос, царапинами и складками одежды. Эти же лица в золотых вертикальных портретах гораздо теснее кадрированы. Маленькие головы остальных бойцов выделяются на однотонных бордовых и красных фонах.

[Боксёры с краёв улицы повторяются в высоких символах · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `1898a29f2a8233b67571`

[Источник](https://xposed-studios.live.engine.io/iron-jaw/v18/)

## Выбор режима перед боксёрской серией

*Справка*

На уличной арене 5×5 работают 25 линий. Перед фриспинами игрок выбирает режим. У бонусов есть случайные множители и дополнительные вращения, за значения отвечает в том числе колесо.

[Источник](https://studio.engine.io/insights/games/xposed-studios/iron-jaw?range=30d)

## Проверка для своего прототипа

*Гипотеза*

После выбора сохрани в HUD признак выбранного режима. При повторном визите к колесу проверь, различает ли игрок прибавление спинов и изменение множителя.

[Источник](https://studio.engine.io/insights/games/xposed-studios/iron-jaw?range=30d)

## Множитель бойца, общий выигрыш и счётчик вращений не перекрывают друг друга

*Опубликованный кадр*

На втором барабане растянутый до полной высоты боец заканчивается жёлтой стрелкой 6×. Ему не мешают два больших персонажа за пределами сетки. В правой части нижней панели одновременно читаются TOTAL WIN $20.10 и 2 FREE SPINS мелкой строкой под суммой. Центральная часть панели остаётся чёрной, поэтому взгляд легко находит эти две строки.

[Кадр опубликованной трансляции · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `dbcb8ffb06250fb26f1e`

[Источник](https://jyixfasstbcxyryq.public.blob.vercel-storage.com/visual-compliance/336e1e7a-eddb-4ece-877c-bc9c9e1d3c61/4355.webp)

[Источник](https://www.circus.fyi/casinos/studio/xposed-studios)

## Поза бойца читается по бинтам · иллюстрация издателя

*Обложка*

Боец стоит в трёхчетвертном развороте. Белые бинты на руках выглядят ярче красной куртки и алых ламп заднего плана. Сдержанная дистанция между кулаками оставляет читаемой его оборонительную позу.

[Опубликованная иллюстрация · Engine Insights · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `700ad76dee384a40c427`

[Источник](https://studio.engine.io/api/asset/image/01a1509e-b555-7bea-aed1-a36ed4429642)

## Боксёры с краёв улицы повторяются в высоких символах

*Серия кадров*

В Iron Jaw два бойца стоят по сторонам ночной улицы. На показанном экране два вытянутых изображения бойцов занимают целые столбцы, а внизу их жёлтых плиток видна надпись MAX. Отдельная карточка ANTE 2X затемняет поле и показывает цену $2.00 при ставке $1.00. Способ появления столбцов в сыгранном раунде этот дубль не установил. Для своего поля проверь, можно ли связать бокового героя с его столбцом по одежде.

[14.08–17.08 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `1898a29f2a8233b67571`

[91.22–93.73 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `06d19ef32ab85e817955`

[Источник](https://xposed-studios.live.engine.io/iron-jaw/v18/)

## У двух появлений wild разные звуковые варианты

*Журнал демо*

В Iron Jaw вызов ij3_wild_drop_dark совпал по времени с ij4_reel1, а ij3_wild_drop_blonde — с ij4_reel3. Между этими событиями прошло 5,925 с. После них клиент зарегистрировал обычные вызовы четвёртого и пятого барабанов. В своём тесте сначала прослушай два варианта wild с одинаковым уровнем громкости, затем добавь поверх них обычный акцент барабана: слышна ли разница при таком наложении? Журнал отмечает вызовы AudioBufferSourceNode.start по часам страницы. Для измерения слышимого начала и оценки громкости нужен звуковой сигнал.

[Журнал вызовов звуковых файлов с относительным временем · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) · `d8fa24c6f62f5f852a94`

[Источник](https://xposed-studios.live.engine.io/iron-jaw/v18/)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 18. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения.

[Кадр сеанса · 2.98–3.02 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `cb3f00250ce9b00cab3b`

[Кадр сеанса · 12.42–12.44 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `34c0b78d5395a421113a`

[Кадр сеанса · 14.05–17.12 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `7770faba812001ee1fbf`

[Кадр сеанса · 24.16–24.86 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `ffbe3b9753e604ad03a8`

[Кадр сеанса · 26.48–26.55 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `17856cf68dc0a340591e`

[Кадр сеанса · 28.31–30.17 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `275207e5d8e616b28e2b`

[Кадр сеанса · 37.22–39.03 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `12d0233be13bf3dabd96`

[Кадр сеанса · 43.16–44.50 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `f172d5d2f0b8208dd055`

[Кадр сеанса · 46.14–47.86 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `3aaf43bf984c585ae27b`

[Кадр сеанса · 50.38–52.11 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `68aae06f74364b0b477b`

[Кадр сеанса · 57.36–59.73 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `929c71772000af07eb1e`

[После ввода спина · 3.34–4.73 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `229f9f500e0f24d24dd1`

[После ввода спина · 5.72–7.61 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `699ac77e2321350ee661`

[После ввода спина · 9.39–11.11 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `f6d1a9d94ff6fb19e63e`

[После ввода спина · 14.08–17.08 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `1898a29f2a8233b67571`

[Кадр сеанса · 80.52–83.03 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `bcdc9524b135a3bade9c`

[Кадр сеанса · 85.86–88.36 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `010e046f3b1f91b483e7`

[Кадр сеанса · 91.22–93.73 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `06d19ef32ab85e817955`

[Источник](https://xposed-studios.live.engine.io/iron-jaw/v18/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 1.195 с | `ij4_reel1.m4a` | — |
| 1.195 с | `ij3_wild_drop_dark.m4a` | — |
| 4.700 с | `ij4_reel2.m4a` | — |

[Источник](https://xposed-studios.live.engine.io/iron-jaw/v18/)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 15, именованных клипов — 50. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| bigwin4.json · maxwin_in · `Анимации.html#game=176&q=bigwin4.json+maxwin_in` | Последний ключ 0,78 с | Метки 0,35 с — `impact`. Кости `phenomenal`, `phenomenal_word`, `shards`, `flare`. |
| transition3.json · transition · `Анимации.html#game=176&q=transition3.json+transition` | Последний ключ 1,8 с | Метки 0,6 с — `swap`. Кости `smoke`, `wall_churn`, `back_01`, `back_02`. |
| dynamite2.json · land · `Анимации.html#game=176&q=dynamite2.json+land` | Последний ключ 0,5 с | Кости `dynamite`, `line`, `line2`, `line3`. |
| scatter3.json · land · `Анимации.html#game=176&q=scatter3.json+land` | Последний ключ 0,5 с | Кости `bell_all`, `text`, `bell`. |
| highSB2.json · land · `Анимации.html#game=176&q=highSB2.json+land` | Последний ключ 0,5 с | Кости `H1_body`, `H1_body4`, `H1_body5`, `H1_body9`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=176`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Два высоких портрета отделены друг от друга более узкими рядами маленьких лиц. Внизу вытянутых позиций стоят золотые знаки MAX.

В центре вступления колесо помещено между двумя портретами. Подпись поясняет, что оно формирует множитель, который получает каждый wild-барабан.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/iron-jaw/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/12/xposedstudios-iron-jaw-slot-game-preview.webp)

[Iron Jaw · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `4878e8afacb1f1bb4881`

[Источник](https://bonustiime.com/slots/all-slots/iron-jaw/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/12/xposedstudios-iron-jaw-bonus-buy.webp)

[Iron Jaw · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `cff2f6df52e3b9592888`

[Источник](https://bonustiime.com/slots/all-slots/iron-jaw/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/12/xposedstudios-iron-jaw-intro-screen.webp)

[Iron Jaw · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `cf70cedc017eabc78967`

[Источник](https://bonustiime.com/slots/all-slots/iron-jaw/)

## Вход, выход и бонусная сцена · scatter3.json

*Настройки клиента*

В риге `scatter3.json` 6 костей. Клипы в этой сборке: `active`, `land`. Последний ключ в файле: active — 1 с, land — 0.5 с.

[Источник](https://xposed-studios.live.engine.io/iron-jaw/v18/anim/rigs/symbols/scatter3.json)

## Символы, эффекты и движение · wildM2.json

*Настройки клиента*

В риге `wildM2.json` 47 костей. Клипы в этой сборке: `active`, `expanding`, `idle`, `static`. Последний ключ в файле: active — 1 с, expanding — 0.8333 с, idle — 2 с.

[Источник](https://xposed-studios.live.engine.io/iron-jaw/v18/anim/rigs/symbols/wildM2.json)

## Символы, эффекты и движение · wildN2.json

*Настройки клиента*

В риге `wildN2.json` 47 костей. Клипы в этой сборке: `active`, `expanding`, `idle`, `static`. Последний ключ в файле: active — 1 с, expanding — 0.8333 с, idle — 2 с.

[Источник](https://xposed-studios.live.engine.io/iron-jaw/v18/anim/rigs/symbols/wildN2.json)

## Выигрышные экраны и счёт · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `bigwin4.atlas`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://xposed-studios.live.engine.io/iron-jaw/v18/assets/index-CMGWm4w8.js)

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `bonusintro.mp3`, `scatterfly.mp3`, `scatter3.atlas`, `scatter3.json`, `transition3.atlas`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://xposed-studios.live.engine.io/iron-jaw/v18/assets/index-CMGWm4w8.js)

## Маскот и его реакции · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `blonde2.atlas`, `brunet2.atlas`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://xposed-studios.live.engine.io/iron-jaw/v18/assets/index-CMGWm4w8.js)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `dynamite2.atlas`, `highSB2.atlas`, `lowSB4.atlas`, `wheel3.atlas`, `wheelSB3.atlas`, `wildM2.atlas`, `wildM2.json`, `wildN2.atlas`, `wildN2.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://xposed-studios.live.engine.io/iron-jaw/v18/assets/index-CMGWm4w8.js)

## Звуковые сигналы · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `go.mp3`, `count_loop.mp3`, `feature_out.mp3`, `spawn_gold.mp3`, `buy_pick.mp3`, `buy_yes.mp3`, `push_latch1.mp3`, `mute.mp3`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://xposed-studios.live.engine.io/iron-jaw/v18/assets/index-CMGWm4w8.js)

## Показатели Engine Insights

*Справка*

Оборот 2 647 029 USD · игроков 4 178 · ставок 844 138 · RTP 96.70% · дата релиза по данным Engine 2026-10-18.

[Источник](https://studio.engine.io/insights/games/xposed-studios/iron-jaw?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Серия кадров · Опубликованный кадр |
| Символы и их движение | Опубликованный кадр · Серия кадров · Журнал демо · Настройки клиента |
| Выигрыш и крупные суммы | Опубликованный кадр · Журнал демо · Настройки клиента |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка · Серия кадров · Опубликованный кадр |
| Вход в бонус | Настройки клиента |
| Бонусная игра | Настройки клиента |
| Выход и зачисление | Настройки клиента |
| Маскот и взаимодействия | Серия кадров · Настройки клиента |
| Задний план и эффекты | Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Журнал демо · Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `11c80e172bfc890cdaaf`

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `1898a29f2a8233b67571` | `references/observed/184/spin-d.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `dbcb8ffb06250fb26f1e` | `references/published-scenes/study-184-review-clips-bc-184-3.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `700ad76dee384a40c427` | `references/studio-media/184-0.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `06d19ef32ab85e817955` | `references/observed/184/panel-1.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `d8fa24c6f62f5f852a94` | `references/studio-media/audio-calls-184.json` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `cb3f00250ce9b00cab3b` | `references/observed/184/launch-initial.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `34c0b78d5395a421113a` | `references/observed/184/opening.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `7770faba812001ee1fbf` | `references/observed/184/entry-1.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `ffbe3b9753e604ad03a8` | `references/observed/184/entry-2.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `17856cf68dc0a340591e` | `references/observed/184/entry-3.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `275207e5d8e616b28e2b` | `references/observed/184/entry-4.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `12d0233be13bf3dabd96` | `references/observed/184/entry-5.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `f172d5d2f0b8208dd055` | `references/observed/184/entry-6.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `3aaf43bf984c585ae27b` | `references/observed/184/field.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `68aae06f74364b0b477b` | `references/observed/184/idle-b.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `929c71772000af07eb1e` | `references/observed/184/scene-hover.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `229f9f500e0f24d24dd1` | `references/observed/184/spin-a.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `699ac77e2321350ee661` | `references/observed/184/spin-b.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `f6d1a9d94ff6fb19e63e` | `references/observed/184/spin-c.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `bcdc9524b135a3bade9c` | `references/observed/184/action-a.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `010e046f3b1f91b483e7` | `references/observed/184/action-b.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `4878e8afacb1f1bb4881` | `references/published-scenes/xposed-studios--iron-jaw-1.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `cff2f6df52e3b9592888` | `references/published-scenes/xposed-studios--iron-jaw-2.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `cf70cedc017eabc78967` | `references/published-scenes/xposed-studios--iron-jaw-3.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `11c80e172bfc890cdaaf` | `references/production/176-iron-jaw.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
