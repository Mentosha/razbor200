# Cursed 100K · Colorful Play

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№135 среди слотов, №141 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/colorful-play/cursed-100k?range=30d)

## Рисовка и читаемость · Геометрическая графика, Неоновый свет

*Опубликованный кадр*

У фиолетовых и красных камней несколько больших граней, и у каждой своё чёткое пятно света. Ярко-зелёный W повторяет цвет зелья и глаз скелета справа, связывая мелкий знак на поле с маскотом на фоне тёмной арки.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `94fd10fc46039446c4cd`

[Источник](https://bonustiime.com/slots/all-slots/cursed-100k/)

## На респинах формируется поле из wild

*Справка*

Пять барабанов и 24 линии, максимум для режимов — 100 000× базовой ставки. Три, четыре и пять скаттеров открывают разные ярусы. Респины строят отдельное поле wild, новый wild обновляет цикл.

[Источник](https://studio.engine.io/insights/games/colorful-play/cursed-100k?range=30d)

## Проверка для своего прототипа

*Гипотеза*

Вынеси обновление остатка респинов ближе к моменту посадки нового wild. На пустом ходе и на ходе с пополнением должны считываться противоположные изменения счётчика.

[Источник](https://studio.engine.io/insights/games/colorful-play/cursed-100k?range=30d)

## Публичный повтор максимального выигрыша · base

*Источник повтора*

На карточке Cursed 100K кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 182912 в режиме base, клиент v6, версия математики 12. Кнопка вернула для этого исхода максимум 100 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://colorful-play.live.stake-engine.com/cursed-100k/v6/?replay=true&game=019f4741-7b40-796d-8e96-0d5b8541a5cd&version=12&mode=base&event=182912&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/cursed-100k/)

## Три назначенных вращения превращаются в цепочку респинов до Wild Win

*Данные повтора*

В начале персонаж отмечает пять позиций, и бонус получает три вращения. Журнал делит раскрытия внутри серии на исходные и повторные. В следующих обновлениях общий счёт растёт сначала до четырёх, затем до пяти, а под конец до 15. Последнее раскрытие отмечено как повторное. Отдельная команда последнего вращения включает Wild Win и сразу после неё фиксируется лимит. По журналу можно проверить причинный порядок финала, но продолжительность удержания этого экрана он не задаёт.

Итог раунда 182912 — 100 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019f4741-7b40-796d-8e96-0d5b8541a5cd/12/base/182912)

[Источник](https://colorful-play.live.stake-engine.com/cursed-100k/v6/?replay=true&game=019f4741-7b40-796d-8e96-0d5b8541a5cd&version=12&mode=base&event=182912&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/cursed-100k/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `base`, версия математики 12, ID исхода 182912. В ответе Engine указан множитель выплаты 100000×. Множитель стоимости режима 1×. В списке состояния 38 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 4 | Завершение расчёта | `setTotalWin` | amount = 0 |
| 5 | Запуск или шаг бонуса | `freeSpinTrigger` | позиций в списке 5 |
| 38 | Завершение расчёта | `finalWin` | amount = 10000000 |

По порядку первого появления типы событий шли так: `resetWilds` → `characterTrigger` → `reveal` (15×) → `setTotalWin` → `freeSpinTrigger` → `updateFreeSpin` (15×) → `lastSpin` → `wincap` → `freeSpinEnd` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=135`

[Читать последовательность · 38 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `d8c38535bbfc090c5f17`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `47fb708bfdd3ee5f905a`

[Открыть этот повтор в официальном клиенте](https://colorful-play.live.stake-engine.com/cursed-100k/v6/?replay=true&game=019f4741-7b40-796d-8e96-0d5b8541a5cd&version=12&mode=base&event=182912&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019f4741-7b40-796d-8e96-0d5b8541a5cd/12/base/182912)

## Череп отделён от капюшона двумя контурами · иллюстрация издателя

*Обложка*

На узком баннере белая маска окружена зелёной и фиолетовой окантовками. Небольшие фигуры с похожими головами повторяются в глубине. Так центральный образ можно повторять в маленьком размере без потери семейного сходства.

[Опубликованная иллюстрация · Engine Insights · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `cdb3553d2ef1eded79be`

[Источник](https://studio.engine.io/api/asset/image/01a17c93-98f6-76eb-9153-f71a445cb326)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v6. Адрес ведёт к фиксированному исходу 182912 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 38 · `references/replay-scenes/141/Кадры.html`

[Окно повтора · 6,74 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `27da9d367c9190880eff`

[Окно повтора · 113,59 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `cbdf6a47d6472f21818f`

[Окно повтора · 186,16 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `4710ed6d815009d1697b`

[Окно повтора · 269,16 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `cd14323c6d8393f6f95f`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/ddff21529e3583def315.webm)

[Источник](https://colorful-play.live.stake-engine.com/cursed-100k/v6/?replay=true&game=019f4741-7b40-796d-8e96-0d5b8541a5cd&version=12&mode=base&event=182912&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Пять BONUS собирают внимание на фоне, а посох меняет цвет

*Кадры публичного повтора*

На пяти клетках появляются розовые BONUS. Пока эти пять знаков остаются яркими, обычные камни приглушены. Справа скелет в капюшоне держит посох: его зелёный шар становится красным, а затем снизу поднимается фиолетовая дымка. В собственном входе проверь, успевает ли взгляд перейти с последнего скаттера к изменению посоха до полноэкранного эффекта.

[Кадр повтора · 51,25 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `03dff22b4d1731bdc225`

[Кадр повтора · 58,97 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `8cb82a50cb8b9857f8f3`

[Кадр повтора · 65,50 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `872fc24f4cd15462b376`

[Кадр повтора · 72,05 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `4e6bb0d3b3bcccdcb810`

[Источник](https://colorful-play.live.stake-engine.com/cursed-100k/v6/?replay=true&game=019f4741-7b40-796d-8e96-0d5b8541a5cd&version=12&mode=base&event=182912&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Череп заполняет экран перед понятной наградой в три вращения

*Кадры публичного повтора*

Дым перекрывает нижний ряд, затем перед полем на весь экран появляется фиолетовый череп с зелёными глазами. Следующий выбранный кадр уже жёлто-зелёный. После вспышки на спокойном синем фоне видны EPIC BONUS, пять символов BONUS, 3 FREE SPINS и нижняя подсказка PRESS TO CONTINUE. Для своего входа проверь читаемость числа после резкой смены яркости.

[Кадр повтора · 72,05 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `4e6bb0d3b3bcccdcb810`

[Кадр повтора · 79,16 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `e0a23ceeaca600e9bf18`

[Кадр повтора · 89,91 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `909d43136857fd530021`

[Кадр повтора · 102,31 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `8c5f5977caec95da9cb1`

[Источник](https://colorful-play.live.stake-engine.com/cursed-100k/v6/?replay=true&game=019f4741-7b40-796d-8e96-0d5b8541a5cd&version=12&mode=base&event=182912&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Зелёные W постепенно отделяются от вращающихся серых клеток

*Кадры публичного повтора*

Сетка 5×4 начинается с небольшого числа ярко-зелёных W, в остальных клетках видны серые предметы и размытие. Позже W занимают почти всю верхнюю строку, а несколько оставшихся клеток выделены фиолетовыми рамками. На последнем сохранённом кадре ещё видны движение, FREE SPINS 1 и TOTAL WIN $0.00. Запись доводит наблюдение до продолжающегося бонуса, итог и возврат в базу в неё не вошли.

[Кадр повтора · 120,72 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `3bd74708fb0c79f85105`

[Кадр повтора · 172,97 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `f335db86c6f0a2693eda`

[Кадр повтора · 226,44 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `bb6ad8c89c9ccd3d2d5c`

[Кадр повтора · 269,16 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `cd14323c6d8393f6f95f`

[Источник](https://colorful-play.live.stake-engine.com/cursed-100k/v6/?replay=true&game=019f4741-7b40-796d-8e96-0d5b8541a5cd&version=12&mode=base&event=182912&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `cd14323c6d8393f6f95f`

[Источник](https://colorful-play.live.stake-engine.com/cursed-100k/v6/?replay=true&game=019f4741-7b40-796d-8e96-0d5b8541a5cd&version=12&mode=base&event=182912&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Справа от поля стоит маленькая фигура в капюшоне с зелёным навершием посоха. В тёмной сетке повторяются кислотно-зелёные W, кристаллы и флаконы.

Меню накладывается на ту же сцену. Фиолетовые кнопки Activate относятся к модификаторам, зелёные Buy — к трём бонусным предложениям.

Опубликованные изображения самой игры из галереи BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны. Текущий ранг сверяется отдельно в Engine Insights.

[Источник](https://bonustiime.com/slots/all-slots/cursed-100k/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/08/colorfulplay-cursed-100k-slot-game-preview.webp)

[Cursed 100K · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `94fd10fc46039446c4cd`

[Источник](https://bonustiime.com/slots/all-slots/cursed-100k/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/08/colorfulplay-cursed-100k-bonus-buy.webp)

[Cursed 100K · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `6b9acdef30490eacca55`

[Источник](https://bonustiime.com/slots/all-slots/cursed-100k/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/08/colorfulplay-cursed-100k-intro-screen.webp)

[Cursed 100K · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `28ba4c9f3b242d7a6fe3`

[Источник](https://bonustiime.com/slots/all-slots/cursed-100k/)

## Доступность демо

*Проверка ссылки*

При проверке официальный адрес запуска вернул HTTP 404. Источники кадров и сведений о механике указаны рядом с соответствующими сценами.

[Источник](https://studio.engine.io/insights/games/colorful-play/cursed-100k?range=30d)

## Показатели Engine Insights

*Справка*

Оборот 3 701 586 USD · игроков 4 029 · ставок 1 117 703 · RTP 96.11% · дата релиза по данным Engine 2026-08-01.

[Источник](https://studio.engine.io/insights/games/colorful-play/cursed-100k?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Опубликованный кадр · Справка |
| Символы и их движение | Справка · Данные повтора · Кадры публичного повтора |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Опубликованный кадр |
| Вход в бонус | Кадры публичного повтора |
| Бонусная игра | Справка · Данные повтора · Данные публичного повтора · Кадры публичного повтора |
| Выход и зачисление | Отдельного разбора пока нет |
| Маскот и взаимодействия | Кадры публичного повтора |
| Задний план и эффекты | Опубликованный кадр · Кадры публичного повтора |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Отдельного разбора пока нет |

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `94fd10fc46039446c4cd` | `references/published-scenes/colorful-play--cursed-100k-1.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `d8c38535bbfc090c5f17` | `references/replays/135.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `47fb708bfdd3ee5f905a` | `references/replays/135.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `cdb3553d2ef1eded79be` | `references/studio-media/141-0.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `9198dc57c63d62e911c7` | `references/replay-scenes/141/Кадры.html` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `27da9d367c9190880eff` | `references/replay-scenes/141/open-1.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `cbdf6a47d6472f21818f` | `references/replay-scenes/141/play-9.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `4710ed6d815009d1697b` | `references/replay-scenes/141/play-20.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `cd14323c6d8393f6f95f` | `references/replay-scenes/141/play-32.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `ddff21529e3583def315` | `references/replay-scenes/141/replay.webm` | [ddff21529e3583def315.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/ddff21529e3583def315.webm) |
| `03dff22b4d1731bdc225` | `references/replay-scenes/141/play-2.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `8cb82a50cb8b9857f8f3` | `references/replay-scenes/141/play-3.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `872fc24f4cd15462b376` | `references/replay-scenes/141/play-4.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `4e6bb0d3b3bcccdcb810` | `references/replay-scenes/141/play-5.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `e0a23ceeaca600e9bf18` | `references/replay-scenes/141/play-6.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `909d43136857fd530021` | `references/replay-scenes/141/play-7.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `8c5f5977caec95da9cb1` | `references/replay-scenes/141/play-8.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `3bd74708fb0c79f85105` | `references/replay-scenes/141/play-10.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `f335db86c6f0a2693eda` | `references/replay-scenes/141/play-18.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `bb6ad8c89c9ccd3d2d5c` | `references/replay-scenes/141/play-26.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `6b9acdef30490eacca55` | `references/published-scenes/colorful-play--cursed-100k-2.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `28ba4c9f3b242d7a6fe3` | `references/published-scenes/colorful-play--cursed-100k-3.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
