# Hot College · Donut Gaming

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№73 среди слотов, №78 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/donut-gaming/hot-college?range=30d)

## Рисовка и читаемость · Объём и блики, Живописный фон

*Опубликованный кадр*

В Hot College тёмная квадратная доска выделяется на залитом розовым светом коридоре со шкафчиками. Жёлтые помпоны имеют рваный край, скрепки выглядят почти линейными, а мячи занимают плотное овальное пятно. Поэтому похожие по площади ячейки различаются количеством свободного пространства вокруг предмета.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `ab2f2b470f14fffe8beb`

[Источник](https://bonustiime.com/slots/all-slots/hot-college/)

## Будильник и колонка меняют множители позиций

*Справка*

На поле 7×7 пять одинаковых соседних знаков дают кластер с каскадом. Speaker и Alarm добавляют коэффициенты клеткам, а оплаченный кластер удваивает значения в своих позициях. Четыре диско-шара открывают Party Bonus, пять и более — Super Party Bonus.

[Источник](https://stake.com/casino/games/donutgaming-hot-college)

## Режимы и условия

*Справка*

Feature 20× выставляет ×2 и гарантирует Speaker и Alarm. Party 100×, Super Party 200×, Cheat Spin 500× со стартом ×128–×4 096, Cheat Bonus 1 000× даёт десять FS с липкими множителями до ×4 096.

[Источник](https://stake.com/casino/games/donutgaming-hot-college)

## Проверка для своего прототипа

*Гипотеза*

Покажите причину роста прямо на клетке: отдельный отклик от Speaker или Alarm и другой момент изменения после оплаты группы. Иначе игрок может дважды учесть один рост.

## Публичный повтор максимального выигрыша · base

*Источник повтора*

На карточке Hot College кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 3946 в режиме base, клиент v17, версия математики 28. Кнопка вернула для этого исхода максимум 10 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://donut-gaming.live.stake-engine.com/hot-college/v17/?replay=true&game=019bdf72-6d63-716d-91bb-0e81a416473c&version=28&mode=base&event=3946&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/hot-college/)

## Кластеры, факел и самоцвет по-разному изменяют множители клеток

*Данные повтора*

Пять отмеченных позиций дают десять вращений. Выигрышный кластер повышает множители своих клеток. Факел задевает крест из 13 позиций. Самоцвет может изменить одну клетку сразу в восемь раз — с 2 до 16 в начале и с 64 до 512 ближе к концу. На последнем каскаде кластер удваивает одну из клеток с 512 до 1 024, после чего отдельно записан взрыв самоцвета и итоговая карта. Одно и то же новое число на поле может иметь три разных источника.

Итог раунда 3946 — 10 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019bdf72-6d63-716d-91bb-0e81a416473c/28/base/3946)

[Источник](https://donut-gaming.live.stake-engine.com/hot-college/v17/?replay=true&game=019bdf72-6d63-716d-91bb-0e81a416473c&version=28&mode=base&event=3946&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/hot-college/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `base`, версия математики 28, ID исхода 3946. В ответе Engine указан множитель выплаты 10000×. Множитель стоимости режима 1×. В списке состояния 174 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 4 | Завершение расчёта | `setTotalWin` | amount = 260 |
| 7 | Поле и особые события | `tumbleBoard` | — |
| 8 | Запуск или шаг бонуса | `freeSpinTrigger` | назначено FS = 10, позиций в списке 5 |
| 172 | Поле и особые события | `tumbleBoard` | — |
| 174 | Завершение расчёта | `finalWin` | amount = 1000000 |

По порядку первого появления типы событий шли так: `reveal` (10×) → `winInfo` (22×) → `setWin` (21×) → `setTotalWin` (22×) → `clusterBoost` (22×) → `boardState` (26×) → `tumbleBoard` (26×) → `freeSpinTrigger` → `updateFreeSpin` (9×) → `torchFeature` (6×) → `revealGem` (3×) → `gemExplosion` (3×) → `wincap` → `freeSpinEnd` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=073`

[Читать последовательность · 174 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `ee5858f0ef1e9779ba85`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `a8403befa47fcfd13471`

[Открыть этот повтор в официальном клиенте](https://donut-gaming.live.stake-engine.com/hot-college/v17/?replay=true&game=019bdf72-6d63-716d-91bb-0e81a416473c&version=28&mode=base&event=3946&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019bdf72-6d63-716d-91bb-0e81a416473c/28/base/3946)

## Два предмета помогают прочитать пять похожих карточек

*Серия кадров*

В опубликованном меню пара из красного устройства сигнализации и чёрного динамика повторяется у Feature за $20 и Cheat Spin за $500, у второй рядом ×4096. Перламутровый диско-шар объединяет Party Bonus за $100, Super Party Bonus за $200 и Cheat Bonus за $1000. Белым остаётся низ каждой карты, один ряд точек показывает ступень волатильности, а PREVIEW вынесен ниже кнопки активации или покупки. На входной заставке Crazy Features поясняет, что сбор динамиков и сигнализаций повышает клеточные множители. Диско-шар отдельно показывает Party Bonus. Локальный адрес демо вернул 404.

[Источник](https://bonustiime.com/slots/all-slots/hot-college/)

## Рисовка обложки

*Обложка*

Розовый бюстгальтер на жёлтом фоне

[Источник](https://studio.engine.io/api/asset/image/019d6705-8926-7582-83cb-6dbd53d894cb)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v17. Адрес ведёт к фиксированному исходу 3946 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 30 · `references/replay-scenes/078/Кадры.html`

[Окно повтора · 22,89 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `fe3848b506c6d65c8a19`

[Окно повтора · 43,66 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `3edf83cd00faf9a19500`

[Окно повтора · 54,31 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `34af845a38963a3dc79f`

[Окно повтора · 104,78 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `421a372b118b059a42a1`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/33a31a5ab141def8ae5f.webm)

[Источник](https://donut-gaming.live.stake-engine.com/hot-college/v17/?replay=true&game=019bdf72-6d63-716d-91bb-0e81a416473c&version=28&mode=base&event=3946&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Подсказка к просмотру и выигрыш внутри поля

*Кадры публичного повтора*

Белая панель перед стартом показывает режим BASE, ставку $1, множитель 10 000× и сумму $10 000, под ними жёлтая Start Replay. Сумма заранее раскрывает итог опубликованного исхода. Когда открылось поле Hot College, розовые W подсветились слева. Рядом возникли небольшие суммы, включая 0.10 у нижнего ряда скрепок. На следующем кадре часть клеток освободилась, тогда как вокруг остались телефоны, шапочки, мячи и дискошары. На этой стадии нижний WIN ещё показывал $0.00.

[Кадр повтора · 22,89 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `fe3848b506c6d65c8a19`

[Кадр повтора · 43,66 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `3edf83cd00faf9a19500`

[Кадр повтора · 54,31 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `34af845a38963a3dc79f`

[Источник](https://donut-gaming.live.stake-engine.com/hot-college/v17/?replay=true&game=019bdf72-6d63-716d-91bb-0e81a416473c&version=28&mode=base&event=3946&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Что видно на карточке Super Party Bonus до первого бесплатного спина

*Кадры публичного повтора*

Последнее заполненное поле содержит несколько светящихся дискошаров. Затем обычную сетку закрывает поясняющий экран поверх школьного коридора. Надписи SUPER! PARTY BONUS и 10 FREE SPINS окружают наклонённый образец поля. Текст начинается BUY FOR 200X BASE BET и поясняет, что множители остаются на клетках все десять вращений. Нижняя панель плеера уже показывает TOTAL WIN $2.60 и FREE SPINS 10. До конца этого захвата виден тот же экран. Первое вращение бонуса, уменьшение счётчика и итоговую выплату по нему подтвердить нельзя.

[Кадр повтора · 94,67 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `534be07850da89f7d2c0`

[Кадр повтора · 104,78 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `421a372b118b059a42a1`

[Источник](https://donut-gaming.live.stake-engine.com/hot-college/v17/?replay=true&game=019bdf72-6d63-716d-91bb-0e81a416473c&version=28&mode=base&event=3946&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Второй просмотр опубликованного исхода

*Кадры публичного повтора*

Запись окна официального клиента v17. Адрес ведёт к фиксированному исходу 3946 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 34 · `references/replay-scenes/078-b/Кадры.html`

[Окно повтора · 16,30 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `192be99d24f202fe4498`

[Окно повтора · 132,20 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `7807ad8f11f4da278e83`

[Окно повтора · 246,16 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `b55fffe4fd209c00c7b0`

[Окно повтора · 342,28 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `12646dbab3118cdbe021`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/4c52dfa9a9a275061174.webm)

[Источник](https://donut-gaming.live.stake-engine.com/hot-college/v17/?replay=true&game=019bdf72-6d63-716d-91bb-0e81a416473c&version=28&mode=base&event=3946&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## После памятки дискотечный свет переходит в школьный коридор

*Кадры публичного повтора*

На повторном просмотре карточка Super Party Bonus закрылась. Вдоль шкафчиков появились разноцветные пятна света. На поле белым контуром выделились скрепки, мячи и розовые W. После их исчезновения открылся слой розовых ×2, в том числе под бывшими скрепками справа. За эту комбинацию WIN вырос до $1.20, а TOTAL WIN — с $2.60 до $3.80. Когда сверху упали новые предметы, множители ещё видны между ними. Счётчик по-прежнему показывает 10 бесплатных вращений.

[Кадр повтора · 147,03 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `9c6f5a11c0befff4bed5`

[Кадр повтора · 172,55 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `87229c17b5af0a9775c4`

[Кадр повтора · 191,45 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `485d5a410cb0d971bade`

[Кадр повтора · 215,86 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `0648043d6a09563a7dd1`

[Кадр повтора · 299,53 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `3c4a9a98ea80ad373a60`

[Кадр повтора · 342,28 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `12646dbab3118cdbe021`

[Источник](https://donut-gaming.live.stake-engine.com/hot-college/v17/?replay=true&game=019bdf72-6d63-716d-91bb-0e81a416473c&version=28&mode=base&event=3946&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `3c4a9a98ea80ad373a60`

[Источник](https://donut-gaming.live.stake-engine.com/hot-college/v17/?replay=true&game=019bdf72-6d63-716d-91bb-0e81a416473c&version=28&mode=base&event=3946&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Розовый школьный коридор продолжается вокруг прямоугольной доски. Тёмные ячейки отделяют жёлтые помпоны и синие предметы от светлого окружения.

Стартовая карточка Party Bonus использует диско-шар. В центре заставки красный телефон и ×16 связывают числовой акцент с отдельной особенностью игры.

Опубликованные изображения самой игры из галереи BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны. Текущий ранг сверяется отдельно в Engine Insights.

[Источник](https://bonustiime.com/slots/all-slots/hot-college/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/05/donutgaming-hot-college-bonus-buy-1024x576.webp)

[Hot College · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `2fe1c27d347e1778f76f`

[Источник](https://bonustiime.com/slots/all-slots/hot-college/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/05/donutgaming-hot-college-intro-screen-1024x576.webp)

[Hot College · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `7c33d936dd0d823aae9c`

[Источник](https://bonustiime.com/slots/all-slots/hot-college/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/05/donutgaming-hot-college-slot-game-preview-1024x576.webp)

[Hot College · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `ab2f2b470f14fffe8beb`

[Источник](https://bonustiime.com/slots/all-slots/hot-college/)

## Доступность демо

*Проверка ссылки*

При проверке официальный адрес запуска вернул HTTP 404. Источники кадров и сведений о механике указаны рядом с соответствующими сценами.

[Источник](https://studio.engine.io/insights/games/donut-gaming/hot-college?range=30d)

## Показатели Engine Insights

*Справка*

Оборот 7 363 172 USD · игроков 1 438 · ставок 117 163 · RTP 96.00% · дата релиза по данным Engine 2026-02-05.

[Источник](https://studio.engine.io/insights/games/donut-gaming/hot-college?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Опубликованный кадр |
| Символы и их движение | Отдельного разбора пока нет |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора · Кадры публичного повтора |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка · Кадры публичного повтора · Опубликованный кадр |
| Вход в бонус | Отдельного разбора пока нет |
| Бонусная игра | Данные публичного повтора |
| Выход и зачисление | Отдельного разбора пока нет |
| Маскот и взаимодействия | Отдельного разбора пока нет |
| Задний план и эффекты | Опубликованный кадр · Кадры публичного повтора |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Отдельного разбора пока нет |

[Engine Insights](https://studio.engine.io/insights/games/donut-gaming/hot-college)

[Обложка издателя](https://studio.engine.io/api/asset/image/019d6705-8926-7582-83cb-6dbd53d894cb)

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `ab2f2b470f14fffe8beb` | `references/published-scenes/donut-gaming--hot-college-3.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `ee5858f0ef1e9779ba85` | `references/replays/073.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `a8403befa47fcfd13471` | `references/replays/073.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `890260355b2e5052ee8d` | `references/replay-scenes/078/Кадры.html` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `fe3848b506c6d65c8a19` | `references/replay-scenes/078/play-2.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `3edf83cd00faf9a19500` | `references/replay-scenes/078/play-4.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `34af845a38963a3dc79f` | `references/replay-scenes/078/play-5.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `421a372b118b059a42a1` | `references/replay-scenes/078/play-10.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `33a31a5ab141def8ae5f` | `references/replay-scenes/078/replay.webm` | [33a31a5ab141def8ae5f.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/33a31a5ab141def8ae5f.webm) |
| `534be07850da89f7d2c0` | `references/replay-scenes/078/play-9.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `0db564fd63ceb80a2ed6` | `references/replay-scenes/078-b/Кадры.html` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `192be99d24f202fe4498` | `references/replay-scenes/078-b/open-5.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `7807ad8f11f4da278e83` | `references/replay-scenes/078-b/play-12.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `b55fffe4fd209c00c7b0` | `references/replay-scenes/078-b/play-23.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `12646dbab3118cdbe021` | `references/replay-scenes/078-b/play-32.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `4c52dfa9a9a275061174` | `references/replay-scenes/078-b/replay.webm` | [4c52dfa9a9a275061174.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/4c52dfa9a9a275061174.webm) |
| `9c6f5a11c0befff4bed5` | `references/replay-scenes/078-b/play-13.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `87229c17b5af0a9775c4` | `references/replay-scenes/078-b/play-16.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `485d5a410cb0d971bade` | `references/replay-scenes/078-b/play-18.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `0648043d6a09563a7dd1` | `references/replay-scenes/078-b/play-20.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `3c4a9a98ea80ad373a60` | `references/replay-scenes/078-b/play-28.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `2fe1c27d347e1778f76f` | `references/published-scenes/donut-gaming--hot-college-1.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `7c33d936dd0d823aae9c` | `references/published-scenes/donut-gaming--hot-college-2.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
