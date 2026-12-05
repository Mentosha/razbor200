# Pudding Bonanza · Colorful Play

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№99 среди слотов, №105 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/colorful-play/pudding-bonanza?range=30d)

## Рисовка и читаемость · Объём и блики, Контурная иллюстрация

*Опубликованный кадр*

В Pudding Bonanza десерты лежат на бумажно-светлых клетках внутри ярко-розовой рамки. На желе видны вертикальные рёбра, на эклере вытянутый слой шоколада, у ягодного десерта — тёмные ягоды над кремом. Большие размытые пирожные в глубине повторяют тему, а тонкая обводка сохраняет читаемость маленьких сладостей.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `8fa81f8b24839e015e47`

[Источник](https://bonustiime.com/slots/all-slots/pudding-bonanza/)

## Коэффициент принадлежит виду десерта

*Справка*

На 5×5 кластер от четырёх соседних символов запускает падение. Свой множитель есть у каждого типа символа и показан над сеткой. Он начинается с ×1, удваивается после выигрышного участия этого вида и достигает ×1 024. В FS значения сохраняются.

[Источник](https://studio.engine.io/insights/games/colorful-play/pudding-bonanza?range=30d)

## Режимы и условия

*Справка*

Три, четыре и пять scatter дают Bonus, Super и Hidden по 10 FS, лишние scatter добавляют вращения. Super начинается со случайных ×4–×1 024, Hidden с ×16–×1 024 и доступен только в естественной игре. Extra Chance 3× повышает шанс впятеро, Regular 100×, Feature Spin 250×, Super и Random по 500×.

[Источник](https://studio.engine.io/insights/games/colorful-play/pudding-bonanza?range=30d)

## Проверка для своего прототипа

*Гипотеза*

При выигрыше оставьте видимым значок того же десерта над полем и обновите его число там. Проверьте на следующем кластере этого вида в совершенно другой части доски.

## Публичный повтор максимального выигрыша · base

*Источник повтора*

На карточке Pudding Bonanza кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 121664 в режиме base, клиент v12, версия математики 3. Кнопка вернула для этого исхода максимум 30 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://colorful-play.live.stake-engine.com/pudding-bonanza/v12/?replay=true&game=019de82f-9b23-73bf-a5a3-6239344d715e&version=3&mode=base&event=121664&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/pudding-bonanza/)

## Финальный кластер использует стартовый ×1 024 своего символа

*Данные повтора*

Раунд начинается с таблицы множителей по видам символов. Шесть L4 получают ×256 и повышают значение L4 до 512 для следующих каскадов. На следующем каскаде платят в том числе четыре L3 по ×128. Завершает серию кластер из 11 H2. Его ×1 024 уже стоял в исходной таблице, и этого кластера хватает для лимита. Ни перехода в бесплатные вращения, ни необходимости повысить H2 предыдущими победами в данном исходе нет.

Итог раунда 121664 — 30 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019de82f-9b23-73bf-a5a3-6239344d715e/3/base/121664)

[Источник](https://colorful-play.live.stake-engine.com/pudding-bonanza/v12/?replay=true&game=019de82f-9b23-73bf-a5a3-6239344d715e&version=3&mode=base&event=121664&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/pudding-bonanza/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `base`, версия математики 3, ID исхода 121664. В ответе Engine указан множитель выплаты 30000×. Множитель стоимости режима 1×. В списке состояния 17 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 1 | Поле и особые события | `resetSymbolMultipliers` | — |
| 14 | Завершение расчёта | `wincap` | amount = 3000000 |
| 15 | Поле и особые события | `updateSymbolMultipliers` | — |
| 17 | Завершение расчёта | `finalWin` | amount = 3000000 |

По порядку первого появления типы событий шли так: `resetSymbolMultipliers` → `startSymbolMultipliers` → `reveal` → `winInfo` (3×) → `updateTumbleWin` (3×) → `updateSymbolMultipliers` (3×) → `tumbleBoard` (2×) → `wincap` → `setTotalWin` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=099`

[Читать последовательность · 17 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `a6886a544dba18463c0e`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `bfe8ffb02b7f97f8ee89`

[Открыть этот повтор в официальном клиенте](https://colorful-play.live.stake-engine.com/pudding-bonanza/v12/?replay=true&game=019de82f-9b23-73bf-a5a3-6239344d715e&version=3&mode=base&event=121664&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019de82f-9b23-73bf-a5a3-6239344d715e/3/base/121664)

## Как меню объясняет Super и Random при равной цене

*Серия кадров*

В опубликованном меню при ставке $1 Super Bonus и Random Bonus стоят $500 и оба используют зелёную BUY. На первом изображении поверх золотых FS стоит кремовый пудинг с ягодами, на втором — большой вопросительный знак с HIDDEN. Обычная серия за $100 оставляет только золотые FS. Два режима слева, напротив, используют жёлтую ACTIVATE — Extra Chance за $3 и Pudding Spin за $250. Игрок видит связь трёх серий через повторяющийся рисунок букв.

[Источник](https://bonustiime.com/slots/all-slots/pudding-bonanza/)

## Второй просмотр опубликованного исхода

*Кадры публичного повтора*

Запись окна официального клиента v12. Адрес ведёт к фиксированному исходу 121664 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 40 · `references/replay-scenes/105-b/Кадры.html`

[Окно повтора · 6,97 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `f4e583356e9a3ec9cb8f`

[Окно повтора · 105,41 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `706ddffa86a54b47aa15`

[Окно повтора · 185,67 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `217d8bbdf12e4f10dfbb`

[Окно повтора · 259,23 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `80df9f763f085caabbe3`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/5fb2755d547058a96c4e.webm)

[Источник](https://colorful-play.live.stake-engine.com/pudding-bonanza/v12/?replay=true&game=019de82f-9b23-73bf-a5a3-6239344d715e&version=3&mode=base&event=121664&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## У каждого десерта свой множитель на общей линейке

*Кадры публичного повтора*

Над сеткой подряд стоят маленькие образцы десертов с числами 256×, 1024×, 512× и другими значениями. При расчёте одни фигурки бледнеют, другие остаются яркими, а прямо на их группе появляется формула. Для розового желе видно 0.10 × 128, для группы карамельных пудингов — 100.00 × 1024. Видно и основание выплаты, и применённый множитель.

[Кадр повтора · 48,98 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `9ffa99a90c3172d90b91`

[Кадр повтора · 61,45 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `181dfdbc67cae22a4b62`

[Кадр повтора · 80,45 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `8aad4836d6ab554983ef`

[Источник](https://colorful-play.live.stake-engine.com/pudding-bonanza/v12/?replay=true&game=019de82f-9b23-73bf-a5a3-6239344d715e&version=3&mode=base&event=121664&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Окончательный чек исправляет впечатление от большого счётчика

*Кадры публичного повтора*

На поле во время расчёта уже читается WIN $30,115.20. После отдельного счётчика появляется радужный MAX WIN и монеты. Точную выплату показывает следующий экран GAME REPLAY COMPLETE — $30,000.00 при ставке $1 и множителе 30,000×. На этом же кадре в нижней панели уже $30,000.00. Для проверки лимита это более надёжная граница, чем промежуточный WIN под группой символов.

[Кадр повтора · 80,45 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `8aad4836d6ab554983ef`

[Кадр повтора · 92,39 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `f8c1ecfd084ab0e67c7e`

[Кадр повтора · 98,92 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `061e73d891fe5a0be1ec`

[Кадр повтора · 105,41 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `706ddffa86a54b47aa15`

[Источник](https://colorful-play.live.stake-engine.com/pudding-bonanza/v12/?replay=true&game=019de82f-9b23-73bf-a5a3-6239344d715e&version=3&mode=base&event=121664&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден итог опубликованного раунда

*Проверка воспроизведения*

На записи появился экран завершения либо полный итог опубликованного исхода. Выбранный кадр позволяет проверить, что именно увидел игрок.

[Виден итог опубликованного раунда · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `706ddffa86a54b47aa15`

[Источник](https://colorful-play.live.stake-engine.com/pudding-bonanza/v12/?replay=true&game=019de82f-9b23-73bf-a5a3-6239344d715e&version=3&mode=base&event=121664&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Розовая сетка с пудингами и пирожными стоит на светлом фоне. В верхней полосе есть отдельная последовательность мелких отметок, а надпись FS появляется внутри ячейки.

Пять режимов собраны в линию поверх затемнённого поля. Режим Pudding Spin использует иллюстрацию конфет, у Random Bonus явно виден заголовок Hidden.

Опубликованные изображения самой игры из галереи BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны. Текущий ранг сверяется отдельно в Engine Insights.

[Источник](https://bonustiime.com/slots/all-slots/pudding-bonanza/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/05/colorfulplay-pudding-bonanza-slot-game-preview.webp)

[Pudding Bonanza · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `8fa81f8b24839e015e47`

[Источник](https://bonustiime.com/slots/all-slots/pudding-bonanza/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/05/colorfulplay-pudding-bonanza-bonus-buy.webp)

[Pudding Bonanza · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `8005cd0a7ab8071ae869`

[Источник](https://bonustiime.com/slots/all-slots/pudding-bonanza/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/05/colorfulplay-pudding-bonanza-intro-screen.webp)

[Pudding Bonanza · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `f9a1861a27613c37c972`

[Источник](https://bonustiime.com/slots/all-slots/pudding-bonanza/)

## Доступность демо

*Проверка ссылки*

При проверке официальный адрес запуска вернул HTTP 404. Источники кадров и сведений о механике указаны рядом с соответствующими сценами.

[Источник](https://studio.engine.io/insights/games/colorful-play/pudding-bonanza?range=30d)

## Скрытая игровая механика

*Справка*

Пять скаттеров при естественном выпадении. Десять бесплатных вращений со стартовыми множителями видов символов от ×16 до ×1024. описано в официальной карточке Engine Insights

[Источник](https://studio.engine.io/insights/games/colorful-play/pudding-bonanza?range=30d)

## Показатели Engine Insights

*Справка*

Оборот 4 981 103 USD · игроков 1 850 · ставок 546 699 · RTP 96.11% · дата релиза по данным Engine 2026-05-09.

[Источник](https://studio.engine.io/insights/games/colorful-play/pudding-bonanza?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Опубликованный кадр |
| Символы и их движение | Данные повтора |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка · Серия кадров · Опубликованный кадр |
| Вход в бонус | Отдельного разбора пока нет |
| Бонусная игра | Отдельного разбора пока нет |
| Выход и зачисление | Отдельного разбора пока нет |
| Маскот и взаимодействия | Отдельного разбора пока нет |
| Задний план и эффекты | Отдельного разбора пока нет |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Отдельного разбора пока нет |

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `8fa81f8b24839e015e47` | `references/published-scenes/colorful-play--pudding-bonanza-1.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `a6886a544dba18463c0e` | `references/replays/099.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `bfe8ffb02b7f97f8ee89` | `references/replays/099.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `8aec3332610541e0793a` | `references/replay-scenes/105-b/Кадры.html` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `f4e583356e9a3ec9cb8f` | `references/replay-scenes/105-b/open-1.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `706ddffa86a54b47aa15` | `references/replay-scenes/105-b/play-11.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `217d8bbdf12e4f10dfbb` | `references/replay-scenes/105-b/play-23.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `80df9f763f085caabbe3` | `references/replay-scenes/105-b/play-34.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `5fb2755d547058a96c4e` | `references/replay-scenes/105-b/replay.webm` | [5fb2755d547058a96c4e.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/5fb2755d547058a96c4e.webm) |
| `9ffa99a90c3172d90b91` | `references/replay-scenes/105-b/play-2.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `181dfdbc67cae22a4b62` | `references/replay-scenes/105-b/play-4.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `8aad4836d6ab554983ef` | `references/replay-scenes/105-b/play-7.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `f8c1ecfd084ab0e67c7e` | `references/replay-scenes/105-b/play-9.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `061e73d891fe5a0be1ec` | `references/replay-scenes/105-b/play-10.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `8005cd0a7ab8071ae869` | `references/published-scenes/colorful-play--pudding-bonanza-2.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `f9a1861a27613c37c972` | `references/published-scenes/colorful-play--pudding-bonanza-3.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
