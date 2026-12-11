[← Degen Lab](../publishers/degen-lab.md) · [Все издатели](../README.md)

# Bone Lich

**Degen Lab** · №5 среди слотов издателя · №516 в общей таблице Engine по обороту.

| Оборот, USD | Ставки | Игроки | Ставка в среднем, USD | RTP, поле facts | maxWin, поле facts |
|---:|---:|---:|---:|---:|---:|
| 735 219 | 1 345 059 | 4 311 | 0.55 | 96.70 % | 20000× |

Окно 11 ноября — 10 декабря 2026 года, UTC. Доля игры в обороте издателя 0,1 %. За предшествующее окно оборот составил 329 921 USD, изменение 122,8 %. [Снимок карточки](../data/games/degen-lab/bone-lich.json) · [Engine Insights](https://studio.engine.io/insights/games/degen-lab/bone-lich?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/degen-lab/bone-lich)

![Обложка издателя](../media/degen-lab/bone-lich/cover.jpg)

## Когда заполненный круг получает право сработать

На доске 8×8 оплачиваются группы от пяти. Каждые 25 участвовавших знаков дают одну особенность. Собранные особенности исполняются по очереди после окончания каскадов, и каждая может начать новую цепочку. В бонусе отдельный счётчик уровня требует 75 соединённых знаков. Для интерфейса важна разница между готовым зарядом, срабатыванием заряда и переходом уровня. Сведите эти три состояния в одну раскадровку. [Правила и описание](https://degen-lab.com/games/degenlab-bone-lich)

## Как отделён постоянный счётчик от частого движения сетки

*Новый сеанс демо · окно 880×550*

На поле 8×8 мелкие пиктограммы соседствуют с декоративными костями рамы. Композицию держат три крупных ориентира: круг особенностей отдельно слева, светящийся череп сверху и летающий лич с книгой справа. Вступительный экран связывает иллюстрацию круга с названием Feature Circle. В 19,72 с в верхней правой части доски виден крупный значок ×5, в нижней половине — W; справа от рамы персонаж подсвечен холодным огнём. После нажатия кнопка превращается в квадрат. В кадре 27,95 с ещё видны прежние крупные символы, к 35,08 с уже собрано более однородное поле из обычных мелких знаков. Круг Features не открывает модификатор, итог демоспина — 0×. По правилам, победившие в кластерах клетки заполняют круг; при накоплении 25 клеток игрок получает одну из пяти особенностей. Этот разделённый интерфейс позволяет следить за прогрессом даже пока в центре падают символы.

![Кадр демосеанса · 9.55 с](../media/degen-lab/bone-lich/capture-opening.jpg)

![Кадр демосеанса · 19.72 с](../media/degen-lab/bone-lich/capture-field.jpg)

![Кадр демосеанса · 27.95 с](../media/degen-lab/bone-lich/capture-action-0-0.jpg)

![Кадр демосеанса · 35.08 с](../media/degen-lab/bone-lich/capture-action-0-1.jpg)

При сравнении раскладок смотрите, читается ли порог в боковом круге на телефоне. Слишком яркий постоянно светящийся контур вокруг маскота может стать сильнее счётчика, ради которого игрок смотрит на край поля.

[Видеозапись сеанса](../media/degen-lab/bone-lich/demo.webm)

Время у снимков отсчитывается от начала сеанса. Видео снято без звуковой дорожки. [Версия демо](https://degen-lab.live.engine.io/bone-lich/v4/)

## Таймлайны текущей сборки

Длительность измерена в координатах анимации при скорости 1×. Для каждого ресурса показаны первые именованные клипы. [Все названия и SHA-256](../data/timelines/degen-lab--bone-lich.json)

| Риг | Костей | Клипов | Примеры |
|---|---:|---:|---|
| [background.skel](https://degen-lab.live.engine.io/bone-lich/v4/assets/spines/background/background.skel) | 3 | 2 | `bg_idle` 10 с, `bg_static` 0 с |
| [bigwin.skel](https://degen-lab.live.engine.io/bone-lich/v4/assets/spines/bigwin/bigwin.skel) | 165 | 18 | `bigwin_in` 0.63333 с, `bigwin_loop` 1.33333 с, `bigwin_out` 0.63333 с, `degenwin_in` 0.63333 с, `degenwin_loop` 1.33333 с |
| [freespins.skel](https://degen-lab.live.engine.io/bone-lich/v4/assets/spines/bonus/freespins.skel) | 24 | 5 | `counter_bump` 0.5 с, `freespin_idle` 4 с, `freespin_in` 1.1 с, `freespin_out` 0.5 с, `static` 0 с |
| [featurecircle.skel](https://degen-lab.live.engine.io/bone-lich/v4/assets/spines/featurecircle/featurecircle.skel) | 52 | 31 | `idle` 3 с, `level_color_blue` 0.1 с, `level_color_green` 0.1 с, `level_color_orange` 0.1 с, `level_color_purple` 0.1 с |
| [gmulti.skel](https://degen-lab.live.engine.io/bone-lich/v4/assets/spines/gmulti/gmulti.skel) | 5 | 4 | `bump` 0.5 с, `idle` 4 с, `in` 0.6 с, `static` 0 с |
| [slotframeanimation.skel](https://degen-lab.live.engine.io/bone-lich/v4/assets/spines/slotframeanimation/slotframeanimation.skel) | 34 | 12 | `board_anticipation` 1 с, `board_col_anticipation_1` 1 с, `board_col_anticipation_2` 1 с, `board_col_anticipation_3` 1 с, `board_col_anticipation_4` 1 с |
| [logo.skel](https://degen-lab.live.engine.io/bone-lich/v4/assets/spines/slotlogoanimation/logo.skel) | 33 | 1 | `logo_idle` 3.33333 с |
| [soulflame.skel](https://degen-lab.live.engine.io/bone-lich/v4/assets/spines/soulflame/soulflame.skel) | 17 | 7 | `collect` 1.4 с, `empty_land` 0.33333 с, `empty_static` 0 с, `idle` 2 с, `land` 0.6 с |
| [symbols.skel](https://degen-lab.live.engine.io/bone-lich/v4/assets/spines/symbols/symbols.skel) | 193 | 72 | `fs_disappear` 0.53333 с, `fs_idle` 2 с, `fs_land` 0.66667 с, `fs_land_low` 0.66667 с, `fs_land_max` 0.66667 с |
| [transition.skel](https://degen-lab.live.engine.io/bone-lich/v4/assets/spines/transition/transition.skel) | 14 | 2 | `static` 0 с, `transition` 1.66667 с |
| [wheel.skel](https://degen-lab.live.engine.io/bone-lich/v4/assets/spines/wheel/wheel.skel) | 16 | 12 | `idle` 2 с, `intro` 0.45 с, `outro` 0.35 с, `spin_0` 2.9 с, `spin_1` 2.9 с |

## Статический разбор клиента

[Артефакты, SHA-256 и результаты](../data/rea/degen-lab--bone-lich.json)

У круглого индикатора две независимые дорожки. В момент инициализации level_fill получает timeScale=0, а level_loop запускается циклически. Это позволяет сохранить отметку заполнения и оставить индикатор в движении. Колесо ставит intro, затем в очередь spin_ для выбранного сегмента. При старте вращения отправляется звуковая команда sfx_wheel, после завершения появляется outro на другой дорожке.
