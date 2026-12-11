[← Terminal Games](../publishers/terminal-games.md) · [Все издатели](../README.md)

# The Regent

**Terminal Games** · №4 среди слотов издателя · №91 в общей таблице Engine по обороту.

| Оборот, USD | Ставки | Игроки | Ставка в среднем, USD | RTP, поле facts | maxWin, поле facts |
|---:|---:|---:|---:|---:|---:|
| 6 315 876 | 3 152 049 | 26 271 | 2.00 | 96.70 % | 50000× |

Окно 11 ноября — 10 декабря 2026 года, UTC. Доля игры в обороте издателя 7,3 %. В предшествующем окне оборот отсутствовал или не указан. [Снимок карточки](../data/games/terminal-games/the-regent.json) · [Engine Insights](https://studio.engine.io/insights/games/terminal-games/the-regent?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/terminal-games/the-regent)

![Обложка издателя](../media/terminal-games/the-regent/cover.jpg)

## Закреплённая точка среди падающих знаков

Void Wild остаётся на месте, пока остальные знаки падают мимо него. Если он участвует в оплате группы, сумма считается с прежним значением, а затем множитель удваивается. До расчёта Black Hole может убрать младшие символы, после каскада превратившись в wild. В Super Spins закрепление длится весь бонус. Сохраняйте в раскадровке один и тот же центр клетки до и после падения: по нему можно отличить усиление старого wild от появления нового. [Правила и описание](https://roshtein.com/slots/terminal-games/the-regent)

## Пустое поле и повторное заполнение

*Новый сеанс демо · окно 880×550*

В сплэше белая эмблема Terminal и тонкая полоса на чёрном. На входном слайде мелкий текст правила о трёх BONUS занимает тёмную плашку, ниже стоит отдельная кнопка Continue. Сама сцена холодная, в золотистой раме пять строк и шесть столбцов, справа от поля персонаж держит фиолетовый свет. В нижнем правом углу круговая стрелка на время спина превращается в двойную стрелку. В 28,97 с рама пуста; в 31,94 с на тёмном фоне видны только две плитки. К 34,89 с слева столбцы почти собраны, справа ещё есть просветы, а к 39,05 с заполнена вся решётка. Круговая стрелка вернулась к 43,22 с. Свет в руках героя продолжает меняться после остановки. Ответ демо зафиксировал нулевой выигрыш. В этом эпизоде движение героя и остановка барабанов читаются как независимые события.

![Кадр демосеанса · 18.86 с](../media/terminal-games/the-regent/capture-opening.jpg)

![Кадр демосеанса · 28.97 с](../media/terminal-games/the-regent/capture-action-0-0.jpg)

![Кадр демосеанса · 34.89 с](../media/terminal-games/the-regent/capture-action-0-2.jpg)

![Кадр демосеанса · 43.22 с](../media/terminal-games/the-regent/capture-settled.jpg)

При переносе проверьте читаемость последней остановки без кнопки: рука героя достаточно ярка, чтобы соперничать с последним синим BONUS.

[Видеозапись сеанса](../media/terminal-games/the-regent/demo.webm)

Время у снимков отсчитывается от начала сеанса. Видео снято без звуковой дорожки. [Версия демо](https://terminal-games.live.engine.io/the-regent/v1/)

## Таймлайны текущей сборки

Длительность измерена в координатах анимации при скорости 1×. Для каждого ресурса показаны первые именованные клипы. [Все названия и SHA-256](../data/timelines/terminal-games--the-regent.json)

| Риг | Костей | Клипов | Примеры |
|---|---:|---:|---|
| [tr_background.skel](https://terminal-games.live.engine.io/the-regent/v1/assets/tr_background.skel) | 34 | 3 | `base` 8 с, `bonus` 8 с, `shake` 0.23333 с |
| [tr_reelhouse.skel](https://terminal-games.live.engine.io/the-regent/v1/assets/tr_reelhouse.skel) | 25 | 9 | `0_mobile` 0 с, `0_mobile_bonus` 0 с, `1_idle` 4.9 с, `2_flash` 0.16667 с, `2_shake1` 0.43333 с |
| [tr_character.skel](https://terminal-games.live.engine.io/the-regent/v1/assets/tr_character.skel) | 81 | 5 | `active` 5 с, `idle` 8 с, `wake_3` 1 с, `wake_4` 2 с, `wake_5` 2 с |
| [tr_feature.skel](https://terminal-games.live.engine.io/the-regent/v1/assets/tr_feature.skel) | 33 | 16 | `bh_collapse` 1.2 с, `bh_idle` 8 с, `bh_punch` 0.35 с, `bh_show` 0.45 с, `double` 0.6 с |
| [tr_screens.skel](https://terminal-games.live.engine.io/the-regent/v1/assets/tr_screens.skel) | 1009 | 23 | `bigwin_lvl1` 0.6 с, `bigwin_lvl2` 0.6 с, `bigwin_lvl3` 0.6 с, `bigwin_lvl4` 0.7 с, `bigwin_lvl5` 0.8 с |
| [tr_symbols.skel](https://terminal-games.live.engine.io/the-regent/v1/assets/tr_symbols.skel) | 79 | 50 | `bonus_land` 0.5 с, `bonus_spin` 0 с, `bonus_static` 2.66667 с, `bonus_win` 1.33333 с, `bonus_win_bonus` 1.33333 с |

## Статический разбор клиента

[Артефакты, SHA-256 и результаты](../data/rea/terminal-games--the-regent.json)

Выбранный риг **tr_character.skel** · Spine 4.3.26 · костей 81 · анимаций 5. Приведены длительности файлов при 1×. [Файл сборки](https://terminal-games.live.engine.io/the-regent/v1/assets/tr_character.skel)

| Клип | Длительность, с | Каналы | Метки событий |
|---|---:|---|---|
| `active` | 5 | RGBA2, Attachment, RGBA, Scale, Rotate | 0 с · `flare`, 4 с · `settle` |
| `idle` | 8 | RGBA2, Attachment, RGBA, Scale, Rotate | 4 с · `stir` |
| `wake_5` | 2 | RGBA2, Attachment, RGBA, Scale, Sequence | — |
| `wake_3` | 1 | RGBA2, Attachment, RGBA, Scale, Sequence | — |
| `wake_4` | 2 | RGBA2, Attachment, RGBA, Scale, Sequence | — |

В highlightBonusSymbols дорожка 0 запускает bonus_win один раз и допускает постановку повторов того же клипа в очередь. resetHighlightBonusSymbols возвращает bonus_static в цикл. Это две разные операции: подчеркнуть уже распознанный бонусный символ и восстановить постоянную подсветку.

REA разобрал синтаксическое дерево выбранных методов игровой презентации. Диапазоны исходных байтов, имена методов и границы выборки сохранены в JSON. [Результат по игре](../data/rea/terminal-games--the-regent.json)
