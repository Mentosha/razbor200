[← Degen Lab](../publishers/degen-lab.md) · [Все издатели](../README.md)

# Drool Tomb

**Degen Lab** · №2 среди слотов издателя · №232 в общей таблице Engine по обороту.

| Оборот, USD | Ставки | Игроки | Ставка в среднем, USD | RTP, поле facts | maxWin, поле facts |
|---:|---:|---:|---:|---:|---:|
| 2 115 376 | 788 377 | 8 339 | 2.68 | 96.70 % | 75000× |

Окно 11 ноября — 10 декабря 2026 года, UTC. Доля игры в обороте издателя 0,3 %. В предшествующем окне оборот отсутствовал или не указан. [Снимок карточки](../data/games/degen-lab/drool-tomb.json) · [Engine Insights](https://studio.engine.io/insights/games/degen-lab/drool-tomb?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/degen-lab/drool-tomb)

![Обложка издателя](../media/degen-lab/drool-tomb/cover.jpg)

## Цена текущего каскада и следующая ступень

На сетке 6×5 выигрыш считается с текущей ступенью. Затем ступень удваивается, символы взрываются, а на одном выигравшем барабане появляется wild. В бонусе лестница сохраняется между спинами. Hungry временно умножает её ступени на три. Для читаемости критичен порядок чисел: если следующая ступень появится раньше текущей суммы, игрок может мысленно пересчитать уже показанный выигрыш. [Правила и описание](https://degen-lab.com/games/degenlab-drool-tomb)

## Верхняя лестница и подсветка нижнего ряда

*Новый сеанс демо · окно 880×550*

Интро объясняет три разные вещи в горизонтальной полосе: максимальный выигрыш, лестницу множителя и бесплатные вращения. Та же лестница на рабочем экране тянется поперёк верхней балки рамы. Цифры остаются над символами, даже когда персонаж с огромной розовой пастью перекрывает часть правого фона. В 36,70 с виден исходный набор и начало шкалы; в 42,59 с основание нижнего ряда высветлено розовым, кнопка справа стала белым квадратом. К 48,53 с набор сменился, наверху по-прежнему выделена первая ступень, а кнопка вернулась к стрелкам. Это нулевой исход. Правила студии связывают продвижение именно с выигравшим каскадом: на освободившемся месте появляется Wild и следующий шаг лестницы удваивает множитель. В бонусе позиция лестницы сохраняется между вращениями; сравнить её движение на записи можно только в таком исходе.

![Кадр демосеанса · 14.69 с](../media/degen-lab/drool-tomb/capture-opening.jpg)

![Кадр демосеанса · 36.7 с](../media/degen-lab/drool-tomb/capture-field.jpg)

![Кадр демосеанса · 42.59 с](../media/degen-lab/drool-tomb/capture-action-0-0.jpg)

![Кадр демосеанса · 48.53 с](../media/degen-lab/drool-tomb/capture-action-0-1.jpg)

При уменьшении экрана сохраните заметным первый активный делитель лестницы: без цвета подписи на узкой деревянной балке по масштабу заметно уступают символам.

[Видеозапись сеанса](../media/degen-lab/drool-tomb/demo.webm)

Время у снимков отсчитывается от начала сеанса. Видео снято без звуковой дорожки. [Версия демо](https://degen-lab.live.engine.io/drool-tomb/v2/)

## Таймлайны текущей сборки

Длительность измерена в координатах анимации при скорости 1×. Для каждого ресурса показаны первые именованные клипы. [Все названия и SHA-256](../data/timelines/degen-lab--drool-tomb.json)

| Риг | Костей | Клипов | Примеры |
|---|---:|---:|---|
| [background.skel](https://degen-lab.live.engine.io/drool-tomb/v2/assets/spines/background/background.skel) | 3 | 2 | `bg_idle` 10 с, `bg_static` 0 с |
| [bigwin.skel](https://degen-lab.live.engine.io/drool-tomb/v2/assets/spines/bigwin/bigwin.skel) | 67 | 18 | `bigwin_in` 0.63333 с, `bigwin_loop` 1.33333 с, `bigwin_out` 0.63333 с, `degenwin_in` 0.63333 с, `degenwin_loop` 1.33333 с |
| [freespins.skel](https://degen-lab.live.engine.io/drool-tomb/v2/assets/spines/bonus/freespins.skel) | 25 | 5 | `counter_bump` 0.5 с, `freespin_idle` 4 с, `freespin_in` 1.1 с, `freespin_out` 0.5 с, `static` 0 с |
| [FX_OUT_OCEAN.skel](https://degen-lab.live.engine.io/drool-tomb/v2/assets/spines/fxout/FX_OUT_OCEAN.skel) | 1 | 1 | `explosion` 0.73333 с |
| [multiladder.skel](https://degen-lab.live.engine.io/drool-tomb/v2/assets/spines/multiladder/multiladder.skel) | 53 | 50 | `big_step_x16` 1.36667 с, `big_step_x256` 1.36667 с, `big_step_x4096` 1.36667 с, `big_step_x65536` 1.36667 с, `idle_x1` 2.5 с |
| [slotframeanimation.skel](https://degen-lab.live.engine.io/drool-tomb/v2/assets/spines/slotframeanimation/slotframeanimation.skel) | 44 | 9 | `board_col_anticipation_1` 1.25 с, `board_col_anticipation_2` 1.25 с, `board_col_anticipation_3` 1.25 с, `board_col_anticipation_4` 1.25 с, `board_col_anticipation_5` 1.25 с |
| [transition.skel](https://degen-lab.live.engine.io/drool-tomb/v2/assets/spines/transition/transition.skel) | 41 | 2 | `static` 0 с, `transition` 3.3 с |
| [character.skel](https://degen-lab.live.engine.io/drool-tomb/v2/assets/spines/character/character.skel) | 36 | 7 | `action` 2.03333 с, `boost_action` 2.03333 с, `boost_idle` 10 с, `boost_out` 0.9 с, `eat` 3.4 с |
| [logo.skel](https://degen-lab.live.engine.io/drool-tomb/v2/assets/spines/slotlogoanimation/logo.skel) | 30 | 1 | `logo_idle` 3.33333 с |
| [symbols.skel](https://degen-lab.live.engine.io/drool-tomb/v2/assets/spines/symbols/symbols.skel) | 211 | 64 | `fs_idle` 2 с, `fs_land` 0.8 с, `fs_static` 0 с, `fs_win` 1 с, `h1_idle` 2.4 с |

## Статический разбор клиента

[Артефакты, SHA-256 и результаты](../data/rea/degen-lab--drool-tomb.json)

Компонент Spine сначала задаёт основную позу на дорожке 0. Если у состояния есть overlayAnimation, на дорожку 1 кладётся независимый цикл с нулевым смешиванием. При следующем состоянии без overlayAnimation эта дорожка явно очищается. Имена приходят в компонент параметрами, поэтому конкретный вид слоя устанавливается по кадрам раунда.
