[← Pocket Play](../publishers/pocket-play.md) · [Все издатели](../README.md)

# Eggs Cubed

**Pocket Play** · №4 среди слотов издателя · №203 в общей таблице Engine по обороту.

| Оборот, USD | Ставки | Игроки | Ставка в среднем, USD | RTP, поле facts | maxWin, поле facts |
|---:|---:|---:|---:|---:|---:|
| 2 433 578 | 1 136 124 | 15 908 | 2.14 | 96.70 % | 25000× |

Окно 11 ноября — 10 декабря 2026 года, UTC. Доля игры в обороте издателя 5,4 %. В предшествующем окне оборот отсутствовал или не указан. [Снимок карточки](../data/games/pocket-play/eggs-cubed.json) · [Engine Insights](https://studio.engine.io/insights/games/pocket-play/eggs-cubed?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/pocket-play/eggs-cubed)

![Обложка издателя](../media/pocket-play/eggs-cubed/cover.jpg)

## Яйцо меняет клетку, гнездо ждёт конца падений

Кластеры от пяти одинаковых знаков оплачиваются на сетке 5×5. Собранное яйцо создаёт wild на своей позиции. Каждое третье яйцо наполняет гнездо, которое добавляет wild после остановки каскадов. Три яруса бонуса дают по десять вращений с переносом яиц. Это объясняет, почему короткий момент покоя на полной доске может предшествовать ещё одной операции. [Правила и описание](https://slotcatalog.com/en/slots/eggs-cubed)

## Каскадная сетка и локальная вспышка малой выплаты

*Новый сеанс демо · окно 880×550*

На входном экране логотип из округлых букв и шкала волатильности лежат поверх размытой фермы. После входа та же цветовая иерархия продолжается: светлый пейзаж с голубым небом, тёмное поле в деревянной раме, насыщенные значки с толстой обводкой и компактная белая панель на нижнем крае. В 17,83 с остаются две верхние строки прежних символов, в 19,02 с виден горизонтальный ряд в середине, а в 20,80 с новая раскладка заполняется слева ступеньками. К 23,77 с диагональ сменяется полным полем. В 26,14 с фон поля и проигравшие символы темнеют, слева яркие жёлтые вспышки соединяют победителей, а число 0.10 находится в самой группе. Демо зафиксировало каскад tumbleWin → tumbleBoard → cumulativeTumbleWin; счётчик снизу также показывает 0.10.

![Кадр демосеанса · 16.11 с](../media/pocket-play/eggs-cubed/capture-field.jpg)

![Кадр демосеанса · 19.02 с](../media/pocket-play/eggs-cubed/capture-action-0-1.jpg)

![Кадр демосеанса · 20.8 с](../media/pocket-play/eggs-cubed/capture-action-0-2.jpg)

![Кадр демосеанса · 26.14 с](../media/pocket-play/eggs-cubed/capture-settled.jpg)

На малой выплате число читается дважды: локально как следствие кластера, в панели как итог. Для мобильного теста проверьте, помещается ли число внутри узкого крайнего столбца.

[Видеозапись сеанса](../media/pocket-play/eggs-cubed/demo.webm)

Время у снимков отсчитывается от начала сеанса. Видео снято без звуковой дорожки. [Версия демо](https://pocket-play.live.engine.io/eggs-cubed/v3/)

## Таймлайны текущей сборки

Длительность измерена в координатах анимации при скорости 1×. Для каждого ресурса показаны первые именованные клипы. [Все названия и SHA-256](../data/timelines/pocket-play--eggs-cubed.json)

| Риг | Костей | Клипов | Примеры |
|---|---:|---:|---|
| [ec_background.skel](https://pocket-play.live.engine.io/eggs-cubed/v3/assets/ec_background.skel) | 2 | 5 | `1_zoom_in` 1.5 с, `1_zoom_out` 0.96667 с, `2_base_enter` 0.66667 с, `2_bonus_enter` 0.66667 с, `3_shake` 0.26667 с |
| [ec_reelhouse.skel](https://pocket-play.live.engine.io/eggs-cubed/v3/assets/ec_reelhouse.skel) | 48 | 11 | `0_particles` 6.12707 с, `1_mobile` 0 с, `2_base` 0 с, `2_bonus` 0 с, `2_game_enter` 1.63333 с |
| [ec_symbols.skel](https://pocket-play.live.engine.io/eggs-cubed/v3/assets/ec_symbols.skel) | 75 | 44 | `bonus_idle` 2 с, `bonus_land` 0.5 с, `bonus_static` 0 с, `bonus_win` 1.33333 с, `bonus_win_bonus` 1.33333 с |
| [pp_coin.skel](https://pocket-play.live.engine.io/eggs-cubed/v3/assets/pp_coin.skel) | 1 | 1 | `idle` 0.8 с |
| [ec_screens.skel](https://pocket-play.live.engine.io/eggs-cubed/v3/assets/ec_screens.skel) | 84 | 16 | `bigwin` 2.26667 с, `bonus_intro` 1.16667 с, `bonus_outro` 1.63333 с, `epicwin` 7.13333 с, `epic_intro` 1.16667 с |

## Статический разбор клиента

[Артефакты, SHA-256 и результаты](../data/rea/pocket-play--eggs-cubed.json)

Выбранный риг **ec_screens.skel** · Spine 4.3.26 · костей 84 · анимаций 16. Приведены длительности файлов при 1×. [Файл сборки](https://pocket-play.live.engine.io/eggs-cubed/v3/assets/ec_screens.skel)

| Клип | Длительность, с | Каналы | Метки событий |
|---|---:|---|---|
| `maxwin` | 8.63333 | RGBA, Attachment, RGB, Alpha, Translate | 0.93333 с · `big`, 0.93333 с · `shake`, 2.33333 с · `shake` |
| `epicwin` | 7.13333 | RGBA, Attachment, RGB, Alpha, Translate | 0.93333 с · `big`, 0.93333 с · `shake`, 2.33333 с · `shake` |
| `megawin` | 5.16667 | RGBA, Attachment, RGB, Alpha, Translate | 0.93333 с · `big`, 0.93333 с · `shake`, 2.33333 с · `shake` |
| `superwin` | 3.7 | RGBA, Attachment, RGB, Alpha, Translate | 0.93333 с · `big`, 0.93333 с · `shake`, 2.33333 с · `shake` |
| `bigwin` | 2.26667 | RGBA, Attachment, RGB, Alpha, Translate | 0.93333 с · `big`, 0.93333 с · `shake` |
| `smallwin` | 2.26667 | RGBA, Attachment, RGB, Alpha, Translate | 0.93333 с · `shake` |
| `totalwin_outro` | 1.63333 | RGBA, Attachment, Translate, Scale, Rotate | — |

В playBonusExit символические команды камеры названы 1_zoom_in и 1_zoom_out. Между ними табличка ставит totalwin_intro, затем циклический totalwin_idle, завершает totalwin_outro и возвращает сцену через 2_base_enter. Отдельная animateWildSpawn запускает spawn у wild. Длительность удержания таблички из одного тела метода не следует.

REA разобрал синтаксическое дерево выбранных методов игровой презентации. Диапазоны исходных байтов, имена методов и границы выборки сохранены в JSON. [Результат по игре](../data/rea/pocket-play--eggs-cubed.json)
