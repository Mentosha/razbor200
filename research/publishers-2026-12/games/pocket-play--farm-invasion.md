[← Pocket Play](../publishers/pocket-play.md) · [Все издатели](../README.md)

# Farm Invasion

**Pocket Play** · №5 среди слотов издателя · №263 в общей таблице Engine по обороту.

| Оборот, USD | Ставки | Игроки | Ставка в среднем, USD | RTP, поле facts | maxWin, поле facts |
|---:|---:|---:|---:|---:|---:|
| 1 821 327 | 1 737 898 | 16 986 | 1.05 | 96.70 % | 25000× |

Окно 11 ноября — 10 декабря 2026 года, UTC. Доля игры в обороте издателя 4,0 %. В предшествующем окне оборот отсутствовал или не указан. [Снимок карточки](../data/games/pocket-play/farm-invasion.json) · [Engine Insights](https://studio.engine.io/insights/games/pocket-play/farm-invasion?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/pocket-play/farm-invasion)

![Обложка издателя](../media/pocket-play/farm-invasion/cover.jpg)

## НЛО собирает монеты при завершении цепочки

НЛО ожидает, пока закончатся выигрышные группы. Затем превращает от двух до десяти знаков в монеты и собирает монеты с поля. Во фриспинах НЛО сохраняет координаты, а новые знаки пролетают мимо. Три, четыре и пять бонусных знаков открывают разные серии по десять вращений. Важный для моушна момент — превращение знака в потенциальную стоимость раньше фактического сбора. [Правила и описание](https://stake.bz/fi/casino/games/pocket-farm-invasion)

## Удержание взгляда на летающих тарелках

*Новый сеанс демо · окно 880×550*

Поле 7×7 в деревянной рамке отделено от намеренно размытой фермы. На нём перемешаны камни, животные и монеты. Белая обводка животных и купол НЛО сохраняют читаемость в маленькой клетке. В 19,62 с после очистки две клетки уже собраны снизу слева; в 21,41 с символы образуют лестницу слева направо, справа ещё пусто. К 24,97 с доска заполнена, но поверх затемнённых клеток светится НЛО вверху справа. В 27,38 с выделены две тарелки, одна в левой части поля, другая вверху. Они остаются яркими, пока вторая половина сцены собирает результат. Ответ демо в этой раздаче содержит abduct → collect → tumbleBoard → cumulativeTumbleWin; для экрана этого раунда подтверждены фокус на коллекторах и смена композиции. По правилам, НЛО дожидается конца кластеров и собирает монеты; в бесплатных вращениях он закрепляется на своей клетке.

![Кадр демосеанса · 8.34 с](../media/pocket-play/farm-invasion/capture-opening.jpg)

![Кадр демосеанса · 19.62 с](../media/pocket-play/farm-invasion/capture-action-0-1.jpg)

![Кадр демосеанса · 24.97 с](../media/pocket-play/farm-invasion/capture-action-0-3.jpg)

![Кадр демосеанса · 27.38 с](../media/pocket-play/farm-invasion/capture-settled.jpg)

Сделайте в прототипе два уровня контраста: обычный для каскада и усиленный для коллектора, который ещё должен сработать. Проверьте, может ли зритель указать обоих коллекторов до подсчёта.

[Видеозапись сеанса](../media/pocket-play/farm-invasion/demo.webm)

Время у снимков отсчитывается от начала сеанса. Видео снято без звуковой дорожки. [Версия демо](https://pocket-play.live.engine.io/farm-invasion/v1/)

## Таймлайны текущей сборки

Длительность измерена в координатах анимации при скорости 1×. Для каждого ресурса показаны первые именованные клипы. [Все названия и SHA-256](../data/timelines/pocket-play--farm-invasion.json)

| Риг | Костей | Клипов | Примеры |
|---|---:|---:|---|
| [fi_background.skel](https://pocket-play.live.engine.io/farm-invasion/v1/assets/fi_background.skel) | 2 | 5 | `1_zoom_in` 1.5 с, `1_zoom_out` 0.96667 с, `2_base_enter` 0.66667 с, `2_bonus_enter` 0.66667 с, `3_shake` 0.26667 с |
| [fi_beam.skel](https://pocket-play.live.engine.io/farm-invasion/v1/assets/fi_beam.skel) | 4 | 4 | `beam_abduct` 1 с, `beam_in` 0.25 с, `beam_loop` 0.8 с, `beam_out` 0.3 с |
| [fi_reelhouse.skel](https://pocket-play.live.engine.io/farm-invasion/v1/assets/fi_reelhouse.skel) | 50 | 11 | `0_particles` 6.12707 с, `1_mobile` 0 с, `2_base` 0 с, `2_bonus` 0 с, `2_game_enter` 1.63333 с |
| [fi_screens.skel](https://pocket-play.live.engine.io/farm-invasion/v1/assets/fi_screens.skel) | 84 | 16 | `bigwin` 2.26667 с, `bonus_intro` 1.16667 с, `bonus_outro` 1.63333 с, `epicwin` 7.13333 с, `epic_intro` 1.16667 с |
| [pp_coin.skel](https://pocket-play.live.engine.io/farm-invasion/v1/assets/pp_coin.skel) | 1 | 1 | `idle` 0.8 с |
| [fi_symbols.skel](https://pocket-play.live.engine.io/farm-invasion/v1/assets/fi_symbols.skel) | 75 | 54 | `bonus_idle` 2 с, `bonus_land` 0.6 с, `bonus_static` 0 с, `bonus_win` 1.33333 с, `bonus_win_bonus` 1.33333 с |

## Статический разбор клиента

[Артефакты, SHA-256 и результаты](../data/rea/pocket-play--farm-invasion.json)

Выбранный риг **fi_beam.skel** · Spine 4.3.26 · костей 4 · анимаций 4. Приведены длительности файлов при 1×. [Файл сборки](https://pocket-play.live.engine.io/farm-invasion/v1/assets/fi_beam.skel)

| Клип | Длительность, с | Каналы | Метки событий |
|---|---:|---|---|
| `beam_abduct` | 1 | RGBA, Scale, Translate, Event | 0.5 с · `swap` |
| `beam_in` | 0.25 | RGBA, Scale, Translate | — |
| `beam_loop` | 0.8 | RGBA, Scale, Translate | — |
| `beam_out` | 0.3 | RGBA, Scale, Translate | — |

В playBonusEnter камера получает zoomIn, экран получает intro и outro, а поле и задник переводятся в bonusEnter и циклический bonus. В playBonusExit табличка итогового выигрыша имеет собственные totalwinIntro, totalwinIdle и totalwinOutro. После выхода поле получает baseEnter, задник — циклический base. Код разделяет движение камеры, табличку и режим задника по разным дорожкам.

REA разобрал синтаксическое дерево выбранных методов игровой презентации. Диапазоны исходных байтов, имена методов и границы выборки сохранены в JSON. [Результат по игре](../data/rea/pocket-play--farm-invasion.json)
