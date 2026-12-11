[← Degen Lab](../publishers/degen-lab.md) · [Все издатели](../README.md)

# Kraken Beard

**Degen Lab** · №4 среди слотов издателя · №284 в общей таблице Engine по обороту.

| Оборот, USD | Ставки | Игроки | Ставка в среднем, USD | RTP, поле facts | maxWin, поле facts |
|---:|---:|---:|---:|---:|---:|
| 1 616 015 | 713 791 | 7 282 | 2.26 | 96.70 % | 50000× |

Окно 11 ноября — 10 декабря 2026 года, UTC. Доля игры в обороте издателя 0,2 %. В предшествующем окне оборот отсутствовал или не указан. [Снимок карточки](../data/games/degen-lab/kraken-beard.json) · [Engine Insights](https://studio.engine.io/insights/games/degen-lab/kraken-beard?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/degen-lab/kraken-beard)

![Обложка издателя](../media/degen-lab/kraken-beard/cover.jpg)

## Восемь соседей и общая выплата

На поле 5×5 оплата начинается с восьми одинаковых символов в любых позициях. В бонусе закреплённые wild получают улучшения от Booster на восьми соседних клетках. Их значения затем суммируются для применения к выигрышу. Это две разные области действия — окрестность бустера и всё выигравшее поле. В прототипе полезно остановить кадр между улучшением соседей и общим начислением. [Правила и описание](https://bonustiime.com/slots/all-slots/kraken-beard/)

## Размытие пяти барабанов и короткое ожидание результата

*Новый сеанс демо · окно 880×550*

Круглая верхушка штурвала и золочёные углы объединяют квадратное поле с пиратским берегом. Высокий контраст цифр в тёмных колонках помогает считывать символы, а модификатор Wild, бесплатные вращения и максимальная выплата впервые показаны ещё тремя крупными примерами во вступлении. Главный пират стоит справа с подзорной трубой, вдали — остов корабля; крупная оранжевая борода уравновешивает тёплую раму. В 58,69 с все пять колонок вытянуты в вертикальные цветные полосы, кнопка справа внизу — белый квадрат. К 65,23 с колонка с символом FS уже резкая, часть доски выглядит приглушённой, а квадрат удерживается до завершения показа. В 72,33 с поле снова ярче, доступна круговая стрелка. В итоге есть два FS, но бонус не открыт: подтверждена обычная раздача с нулевой выплатой. Отдельно по правилам Boosters увеличивают множители соседних Wild во время бесплатных вращений.

![Кадр демосеанса · 9.98 с](../media/degen-lab/kraken-beard/capture-opening.jpg)

![Кадр демосеанса · 51.59 с](../media/degen-lab/kraken-beard/capture-field.jpg)

![Кадр демосеанса · 58.69 с](../media/degen-lab/kraken-beard/capture-action-0-0.jpg)

![Кадр демосеанса · 65.23 с](../media/degen-lab/kraken-beard/capture-action-0-1.jpg)

При тесте ожидания FS закройте панель управления и проверьте, достаточно ли одной смены яркости, чтобы игрок понял, что очередность показа ещё не закончилась.

[Видеозапись сеанса](../media/degen-lab/kraken-beard/demo.webm)

Время у снимков отсчитывается от начала сеанса. Видео снято без звуковой дорожки. [Версия демо](https://degen-lab.live.engine.io/kraken-beard/v3/)

## Таймлайны текущей сборки

Длительность измерена в координатах анимации при скорости 1×. Для каждого ресурса показаны первые именованные клипы. [Все названия и SHA-256](../data/timelines/degen-lab--kraken-beard.json)

| Риг | Костей | Клипов | Примеры |
|---|---:|---:|---|
| [FX_OUT_OCEAN.skel](https://degen-lab.live.engine.io/kraken-beard/v3/assets/spine/FX_OUT_OCEAN.skel) | 1 | 1 | `explosion` 0.73333 с |
| [background.skel](https://degen-lab.live.engine.io/kraken-beard/v3/assets/spine/background.skel) | 3 | 2 | `bg_idle` 10 с, `bg_static` 0 с |
| [board.skel](https://degen-lab.live.engine.io/kraken-beard/v3/assets/spine/board.skel) | 23 | 8 | `board_col_anticipation_1` 1 с, `board_col_anticipation_2` 1 с, `board_col_anticipation_3` 1 с, `board_col_anticipation_4` 1 с, `board_col_anticipation_5` 1 с |
| [boardmotion.skel](https://degen-lab.live.engine.io/kraken-beard/v3/assets/spine/boardmotion.skel) | 13 | 27 | `amount_in` 0.48 с, `amount_out` 0.18 с, `amount_punch` 0.26 с, `anticip_shake` 0.22 с, `board_out` 1 с |
| [boost.skel](https://degen-lab.live.engine.io/kraken-beard/v3/assets/spine/boost.skel) | 45 | 15 | `sp2_arm_1` 1.13333 с, `sp2_arm_2` 1.13333 с, `sp2_arm_3` 1.13333 с, `sp2_arm_4` 1.13333 с, `sp2_arm_5` 1.13333 с |
| [chara.skel](https://degen-lab.live.engine.io/kraken-beard/v3/assets/spine/chara.skel) | 58 | 8 | `action` 2.03333 с, `bigwin_loop` 1.06667 с, `idle` 10 с, `idle2` 8 с, `maxwin_in` 1 с |
| [freespins.skel](https://degen-lab.live.engine.io/kraken-beard/v3/assets/spine/freespins.skel) | 27 | 5 | `counter_bump` 0.5 с, `freespin_idle` 4 с, `freespin_in` 1.1 с, `freespin_out` 0.5 с, `static` 0 с |
| [logo.skel](https://degen-lab.live.engine.io/kraken-beard/v3/assets/spine/logo.skel) | 31 | 1 | `logo_idle` 3.33333 с |
| [maxpanel.skel](https://degen-lab.live.engine.io/kraken-beard/v3/assets/spine/maxpanel.skel) | 35 | 3 | `maxwin_in` 4 с, `maxwin_loop` 4 с, `maxwin_out` 1 с |
| [multi.skel](https://degen-lab.live.engine.io/kraken-beard/v3/assets/spine/multi.skel) | 6 | 3 | `multi_drop` 0.4 с, `multi_idle` 2.5 с, `multi_merge` 0.8 с |
| [symbols.skel](https://degen-lab.live.engine.io/kraken-beard/v3/assets/spine/symbols.skel) | 170 | 42 | `fs_idle` 2 с, `fs_land` 0.8 с, `fs_static` 0 с, `fs_win` 1 с, `h1_idle` 2.4 с |
| [transition.skel](https://degen-lab.live.engine.io/kraken-beard/v3/assets/spine/transition.skel) | 25 | 2 | `static` 0 с, `transition` 3.6 с |

## Статический разбор клиента

[Артефакты, SHA-256 и результаты](../data/rea/degen-lab--kraken-beard.json)

Выбранный риг **bigwin.json** · Spine 4.3.26 · костей 75 · анимаций 18. Приведены длительности файлов при 1×. [Файл сборки](https://degen-lab.live.engine.io/kraken-beard/v3/assets/spine/bigwin.json)

| Клип | Длительность, с | Каналы | Метки событий |
|---|---:|---|---|
| `maxwin_loop` | 2.66667 | RGBA, Attachment, Scale, Rotate, Translate | — |
| `maxwin_in` | 1 | RGBA, Attachment, Scale, Rotate, Translate | — |
| `maxwin_out` | 0.7 | RGBA, Attachment, Scale, Rotate, Translate | — |
| `bigwin_in` | 0.63333 | RGBA, Attachment, Scale, Rotate, Translate | — |
| `totalwin_loop` | 1.33333 | RGBA, Attachment, Scale, Translate, Rotate | — |
| `megawin_loop` | 1.33333 | RGBA, Attachment, Scale, Translate | — |
| `totalwin_in` | 0.63333 | RGBA, Attachment, Scale, Rotate, Translate | — |

Множитель различает падение и слияние. При drop он выбирает multi_drop, в другом акценте — multi_merge. Для слияния обработчик завершения возвращает состояние ожидания. В усилении центральная дорожка играет sp2_boost_core и ставит sp2_idle в очередь. Руки запускаются на отдельных дорожках с индивидуальными смещениями armAt, поэтому их акценты могут следовать друг за другом.
