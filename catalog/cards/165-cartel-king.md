# Cartel King · Xposed Studios

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№165 среди слотов, №172 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/xposed-studios/cartel-king?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/xposed-studios/cartel-king)

## Рисовка и читаемость · Контурная иллюстрация, Портретная иллюстрация

*Архивный разбор*

Портрет героя на маленьком символе почти дословно повторяет усы, причёску и цвет жилета большой фигуры слева. Предметы имеют простые внешние контуры и яркие одноцветные участки на тёмно-зелёном поле, за которым мягко видна солнечная усадьба.

[Рисовка, поле и компоновка · архив · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `0d7a4b586a2abcf4c802`

[Источник](https://bonustiime.com/slots/all-slots/cartel-king/)

## Усиления ставки и разовые покупки

*Справка*

Extra Chance 2× и 6× изменяют цену следующего вращения. Epic Juicer стоит 15×, Bonus 100×, Super Bonus 250×, Super Spins 1000×. У этих условий указан общий максимум 20 000×.

[Источник](https://studio.engine.io/insights/games/xposed-studios/cartel-king?range=30d)

## Проверка для своего прототипа

*Гипотеза*

Сравни внешне похожие активации 6× и 15×. После закрытия меню на панели должно быть понятно, установилась ли очередная ставка или уже запущено купленное действие.

[Источник](https://studio.engine.io/insights/games/xposed-studios/cartel-king?range=30d)

## Усы и жёлтый жилет работают в двух масштабах · иллюстрация издателя

*Обложка*

У персонажа тёмная шевелюра, крупные усы, белая рубашка и жёлтый жилет. Зелёные пальмы и светлая вилла обозначают место действия, сохраняя светлую область вокруг головы.

[Опубликованная иллюстрация · Engine Insights · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `2c58fa6fa99ffebf2aff`

[Источник](https://studio.engine.io/api/asset/image/01a0bd81-3dd6-7bf3-8c6d-82dce4197eb6)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 1. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Запись завершилась при техническом препятствии (TimeoutError). Последующие экраны в этой серии не проверены.

[Кадр сеанса · 2.95–3.00 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `160fa36c0456fd568d50`

[Источник](https://xposed-studios.live.engine.io/cartel-king/v6/)

## Рисовка, поле и компоновка · архив

*Архивный разбор*

Сетка 6×5 с простой белой рамой и зелёным полем. Персонаж в горчичном жилете стоит слева, вилла и пальмы отведены вправо. Усатый хозяин, бутылка, пачки денег, мотоцикл, бегемот и круги ×20, ×100 и ×500. Просмотр опубликованных снимков поля и внутриигровых экранов с пояснениями.

[Архивный кадр 1 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `0d7a4b586a2abcf4c802`

[Архивный кадр 2 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `731cd79ba6762ed76ae8`

[Источник](https://bonustiime.com/slots/all-slots/cartel-king/)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 8, именованных клипов — 28. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| pablo.json · active · `Анимации.html#game=165&q=pablo.json+active` | Последний ключ 2,5333 с | Метки 0,6667 с — `toss`. Кости `body`, `body2`, `face`, `R_forearm`. |
| scatter.json · land · `Анимации.html#game=165&q=scatter.json+land` | Последний ключ 0,5 с | Кости `scatter`, `Scatter2`, `Scatter3`, `Scatter4b`. |
| winfx.json · intro · `Анимации.html#game=165&q=winfx.json+intro` | Последний ключ 10,6667 с | Кости `txt_win`, `partA_1`, `partA_2`, `partA_3`. |
| orb.json · land · `Анимации.html#game=165&q=orb.json+land` | Последний ключ 0,5 с | Кости `orb`. |
| symbols.json · land · `Анимации.html#game=165&q=symbols.json+land` | Последний ключ 0,4333 с | Кости `highs`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=165`

## Вход, выход и бонусная сцена · scatter.json

*Настройки клиента*

В риге `scatter.json` 28 костей. Клипы в этой сборке: `active`, `land`. Последний ключ в файле: active — 1.5 с, land — 0.5 с.

[Источник](https://xposed-studios.live.engine.io/cartel-king/v6/anim/rigs/symbols/scatter.json)

## Символы, эффекты и движение · symbols.json

*Настройки клиента*

В риге `symbols.json` 62 костей. Клипы в этой сборке: `static`, `land`, `active`, `burst`, `H1_burst`, `H2_burst`, `H3_burst`, `H4_burst`, `spin`. Последний ключ в файле: land — 0.4333 с, active — 1.3333 с, burst — 0.7667 с, H1_burst — 1.8667 с, H2_burst — 1.8667 с, H3_burst — 1.8667 с, H4_burst — 1.8667 с.

[Источник](https://xposed-studios.live.engine.io/cartel-king/v6/anim/rigs/symbols/symbols.json)

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `scatter.atlas`, `scatter.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://xposed-studios.live.engine.io/cartel-king/v6/assets/index-Cb8ZL9xw.js)

## Маскот и его реакции · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `pablo.atlas`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://xposed-studios.live.engine.io/cartel-king/v6/assets/index-Cb8ZL9xw.js)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `wild_in.mp3`, `orb.atlas`, `symbols.atlas`, `symbols.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://xposed-studios.live.engine.io/cartel-king/v6/assets/index-Cb8ZL9xw.js)

## Звуковые сигналы · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `go.mp3`, `col1.mp3`, `col2.mp3`, `col3.mp3`, `col4.mp3`, `col5.mp3`, `col6.mp3`, `link1.mp3`, `link2.mp3`, `link3.mp3`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://xposed-studios.live.engine.io/cartel-king/v6/assets/index-Cb8ZL9xw.js)

## Показатели Engine Insights

*Справка*

Оборот 2 832 571 USD · игроков 4 768 · ставок 818 791 · RTP 96.70% · дата релиза по данным Engine 2026-09-20.

[Источник](https://studio.engine.io/insights/games/xposed-studios/cartel-king?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Отдельного разбора пока нет |
| Поле, рисовка и нижняя панель | Архивный разбор |
| Символы и их движение | Настройки клиента |
| Выигрыш и крупные суммы | Отдельного разбора пока нет |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка |
| Вход в бонус | Настройки клиента |
| Бонусная игра | Настройки клиента |
| Выход и зачисление | Настройки клиента |
| Маскот и взаимодействия | Настройки клиента |
| Задний план и эффекты | Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `8c3382473488d99b5934`

[Карточка Engine Insights](https://studio.engine.io/insights/games/xposed-studios/cartel-king)

[Игровая галерея BonusTiime](https://bonustiime.com/slots/all-slots/cartel-king/)

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `0d7a4b586a2abcf4c802` | `references/gallery/xposed-studios--cartel-king-1.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `2c58fa6fa99ffebf2aff` | `references/studio-media/172-0.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `160fa36c0456fd568d50` | `references/observed/172/launch-initial.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `731cd79ba6762ed76ae8` | `references/gallery/xposed-studios--cartel-king-2.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `8c3382473488d99b5934` | `references/production/165-cartel-king.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
