# Wild Voltage · Donut Gaming

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№185 среди слотов, №193 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/donut-gaming/wild-voltage?range=30d)

## Рисовка и читаемость · Объём и блики, Неоновый свет

*Кадры публичного повтора*

Усы и волосы учёного собраны в крупные белые пряди, а глаза скрыты за двумя круглыми голубыми стёклами. Между ладонью и боковой стойкой виден электрический шар. Тем же резким голубым светом обведены клетки с вопросами на тёмно-коричневой доске.

[Когда левая шкала обнуляется, учёный держит разряд у края доски · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `048a2a86d2a5bb1f056b`

[Источник](https://donut-gaming.live.stake-engine.com/wild-voltage/v15/?replay=true&game=019dd957-da65-7c25-b3fe-9d12810c9d06&version=1&mode=base&event=7193&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Хранилище и глобальный множитель сбрасываются в разных режимах

*Справка*

На поле 6×4 с 14 линиями выигрыши запускают каскады и пополняют индикатор слева. За три скаттера даются десять FS с сохранением индикатора, а глобальный множитель сбрасывается к новому спину. При четырёх скаттерах сохраняется глобальный множитель, а индикатор начинает спин заново.

[Источник](https://stake.com/casino/games/donutgaming-wild-voltage)

## Проверка для своего прототипа

*Гипотеза*

На последнем кадре FS и первом кадре следующего сравни два числа. Для этой пары режимов анимация сброса должна указывать, какой именно счётчик вернулся к старту.

[Источник](https://stake.com/casino/games/donutgaming-wild-voltage)

## Публичный повтор максимального выигрыша · base

*Источник повтора*

На карточке Wild Voltage кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 7193 в режиме base, клиент v15, версия математики 1. Кнопка вернула для этого исхода максимум 10 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://donut-gaming.live.stake-engine.com/wild-voltage/v15/?replay=true&game=019dd957-da65-7c25-b3fe-9d12810c9d06&version=1&mode=base&event=7193&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/wild-voltage/)

## Полный накопитель дважды обменивается на добавку к общему множителю

*Данные повтора*

Пять позиций открывают десять вращений. F1 размещает Wild, а выигрыши наполняют накопитель ёмкостью 20. При первом расходовании четыре символа дают суммарную добавку 107 и опустошают накопитель. Новый набор из пяти символов позднее даёт 27. После второго расходования накопитель снова нулевой, а общий множитель уже 134. Снова набранные восемь единиц относятся к следующему циклу. Игроку важно видеть, какой из двух счётчиков обнуляется при обмене.

Итог раунда 7193 — 10 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019dd957-da65-7c25-b3fe-9d12810c9d06/1/base/7193)

[Источник](https://donut-gaming.live.stake-engine.com/wild-voltage/v15/?replay=true&game=019dd957-da65-7c25-b3fe-9d12810c9d06&version=1&mode=base&event=7193&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/wild-voltage/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `base`, версия математики 1, ID исхода 7193. В ответе Engine указан множитель выплаты 10000×. Множитель стоимости режима 1×. В списке состояния 62 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 2 | Запуск или шаг бонуса | `freeSpinTrigger` | назначено FS = 10, позиций в списке 5 |
| 18 | Поле и особые события | `tumbleBoard` | — |
| 50 | Поле и особые события | `tumbleBoard` | — |
| 52 | Завершение расчёта | `setTotalWin` | amount = 1000000 |
| 62 | Завершение расчёта | `finalWin` | amount = 1000000 |

По порядку первого появления типы событий шли так: `reveal` (11×) → `freeSpinTrigger` → `updateFreeSpin` (10×) → `f1` (4×) → `winInfo` (10×) → `storageUpdate` (10×) → `tumbleBoard` (10×) → `feature` (2×) → `setWin` → `setTotalWin` → `freeSpinEnd` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=185`

[Читать последовательность · 62 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `ee4102ab56d01f00063b`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `03adc90bb79d292ba299`

[Открыть этот повтор в официальном клиенте](https://donut-gaming.live.stake-engine.com/wild-voltage/v15/?replay=true&game=019dd957-da65-7c25-b3fe-9d12810c9d06&version=1&mode=base&event=7193&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019dd957-da65-7c25-b3fe-9d12810c9d06/1/base/7193)

## Белые волосы видны на электрическом фоне · иллюстрация издателя

*Обложка*

Голову учёного выделяют белая причёска и круглые голубые очки. Контуры за ним переходят в фиолетовые электрические всполохи. Повтор цвета стёкол в разрядах объединяет героя и лабораторию.

[Опубликованная иллюстрация · Engine Insights · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `e396699ef1693a081742`

[Источник](https://studio.engine.io/api/asset/image/019e8ce3-99b6-7290-a5ba-9603e515a042)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v15. Адрес ведёт к фиксированному исходу 7193 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. В этом сеансе были технические паузы из-за нагрузки компьютера. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 39 · `references/replay-scenes/193/Кадры.html`

[Окно повтора · 3,69 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `882eb4b2629479137d40`

[Окно повтора · 211,64 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `3f348f1b32ed20afd255`

[Окно повтора · 323,27 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `3fac3f595f373cbbd0ca`

[Окно повтора · 477,64 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `0d7fb818b1e5ce405d34`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/7f2a3363e685c11b61d9.webm)

[Источник](https://donut-gaming.live.stake-engine.com/wild-voltage/v15/?replay=true&game=019dd957-da65-7c25-b3fe-9d12810c9d06&version=1&mode=base&event=7193&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Профиль учёного повторяется в пяти скаттерах до смены фона

*Кадры публичного повтора*

На лабораторном поле у пяти золотых голов BONUS те же очки и белый силуэт волос, что у учёного справа. В следующем состоянии лабораторный фон сменяется фиолетовыми облаками, в центре написано HIGH VOLTAGE SUPER и 10 FREE SPINS. После перехода учёный снова стоит справа от доски. Для своего входа проверь, узнаваем ли персонаж в размере клетки и после смены палитры окружения.

[Кадр повтора · 29,39 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `a12312866842cdbe3247`

[Кадр повтора · 78,66 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `38c32f84b1fb22f3e794`

[Кадр повтора · 241,33 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `bbee6a182e7eb5392ca7`

[Источник](https://donut-gaming.live.stake-engine.com/wild-voltage/v15/?replay=true&game=019dd957-da65-7c25-b3fe-9d12810c9d06&version=1&mode=base&event=7193&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Крест из W и разные счётчики в шестом вращении

*Кадры публичного повтора*

На поле из шести столбцов золотые W образуют крест с подсвеченными голубым краями. На одном кадре на клетках написано 1.00, выше поля — 5.10, справа — 6/10 FREESPINS. Позднее видны 8.00 внутри следующего креста и 16.70 наверху. Правый индикатор всё ещё 6/10, а в левом — 13/20. В своём каскаде с таким количеством чисел проверь, различает ли игрок сумму группы, накопленный выигрыш и ход серии по положению и единицам.

[Кадр повтора · 241,33 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `bbee6a182e7eb5392ca7`

[Кадр повтора · 282,31 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `73e8ab103ace4b5eaa7c`

[Кадр повтора · 296,66 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `da945afe28eed7e33959`

[Источник](https://donut-gaming.live.stake-engine.com/wild-voltage/v15/?replay=true&game=019dd957-da65-7c25-b3fe-9d12810c9d06&version=1&mode=base&event=7193&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Когда левая шкала обнуляется, учёный держит разряд у края доски

*Кадры публичного повтора*

При 19/20 четыре клетки залиты электрическим светом, а руки учёного скрыты за спиной или ниже торса. На кадре с 0/20 он протянул ладонь к правой границе доски, на ней светится голубой шар. Обводка клеток с вопросительными знаками совпадает по цвету с шаром. На последнем кадре видны ×107 над рамой и 73.40 ниже, правый счётчик всё ещё 6/10. Запись обрывается до выхода. Если герой сопровождает замену символов, проверь, видны ли одновременно предмет в его руке, клетки и отдельный множитель над ними.

[Кадр повтора · 337,64 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `f0a3c672bc726bc1747d`

[Кадр повтора · 383,38 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `048a2a86d2a5bb1f056b`

[Кадр повтора · 494,27 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `cefe7b098155c4f9ba97`

[Источник](https://donut-gaming.live.stake-engine.com/wild-voltage/v15/?replay=true&game=019dd957-da65-7c25-b3fe-9d12810c9d06&version=1&mode=base&event=7193&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `048a2a86d2a5bb1f056b`

[Источник](https://donut-gaming.live.stake-engine.com/wild-voltage/v15/?replay=true&game=019dd957-da65-7c25-b3fe-9d12810c9d06&version=1&mode=base&event=7193&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Круглый внешний счётчик слева показывает 0/20, над сеткой отдельное значение 0.00. На поле круглые электрические сферы соседствуют с буквами и пистолетами. Учёный наблюдает справа.

Во вводной тройке Voltage Bonus отделён от Secret Multi. На карточке Secret Multi напечатано сразу несколько номиналов.

Опубликованные изображения самой игры из галереи BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны. Текущий ранг сверяется отдельно в Engine Insights.

[Источник](https://bonustiime.com/slots/all-slots/wild-voltage/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/05/donutgaming-wild-voltage-slot-game-preview.webp)

[Wild Voltage · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `3b93cbaf09b2d4745b33`

[Источник](https://bonustiime.com/slots/all-slots/wild-voltage/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/05/donutgaming-wild-voltage-bonus-buy.webp)

[Wild Voltage · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `ad2d48d290e9964c87e7`

[Источник](https://bonustiime.com/slots/all-slots/wild-voltage/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/05/donutgaming-wild-voltage-intro-screen.webp)

[Wild Voltage · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `6ccd019f3117fb9d1327`

[Источник](https://bonustiime.com/slots/all-slots/wild-voltage/)

## Доступность демо

*Проверка ссылки*

При проверке официальный адрес запуска вернул HTTP 404. Источники кадров и сведений о механике указаны рядом с соответствующими сценами.

[Источник](https://studio.engine.io/insights/games/donut-gaming/wild-voltage?range=30d)

## Показатели Engine Insights

*Справка*

Оборот 2 488 365 USD · игроков 1 522 · ставок 291 960 · RTP 97.70% · дата релиза по данным Engine 2026-05-05.

[Источник](https://studio.engine.io/insights/games/donut-gaming/wild-voltage?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Кадры публичного повтора · Опубликованный кадр |
| Символы и их движение | Кадры публичного повтора |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора · Кадры публичного повтора |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка · Опубликованный кадр |
| Вход в бонус | Кадры публичного повтора |
| Бонусная игра | Данные публичного повтора · Кадры публичного повтора |
| Выход и зачисление | Отдельного разбора пока нет |
| Маскот и взаимодействия | Кадры публичного повтора |
| Задний план и эффекты | Кадры публичного повтора |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Отдельного разбора пока нет |

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `048a2a86d2a5bb1f056b` | `references/replay-scenes/193/play-25.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `ee4102ab56d01f00063b` | `references/replays/185.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `03adc90bb79d292ba299` | `references/replays/185.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `e396699ef1693a081742` | `references/studio-media/193-0.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `8f51b3d0975d3b350cf0` | `references/replay-scenes/193/Кадры.html` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `882eb4b2629479137d40` | `references/replay-scenes/193/open-0.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `3f348f1b32ed20afd255` | `references/replay-scenes/193/play-13.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `3fac3f595f373cbbd0ca` | `references/replay-scenes/193/play-21.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `0d7fb818b1e5ce405d34` | `references/replay-scenes/193/play-31.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `7f2a3363e685c11b61d9` | `references/replay-scenes/193/replay.webm` | [7f2a3363e685c11b61d9.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/7f2a3363e685c11b61d9.webm) |
| `a12312866842cdbe3247` | `references/replay-scenes/193/open-4.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `38c32f84b1fb22f3e794` | `references/replay-scenes/193/play-2.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `bbee6a182e7eb5392ca7` | `references/replay-scenes/193/play-15.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `73e8ab103ace4b5eaa7c` | `references/replay-scenes/193/play-18.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `da945afe28eed7e33959` | `references/replay-scenes/193/play-19.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `f0a3c672bc726bc1747d` | `references/replay-scenes/193/play-22.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `cefe7b098155c4f9ba97` | `references/replay-scenes/193/play-32.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `3b93cbaf09b2d4745b33` | `references/published-scenes/donut-gaming--wild-voltage-1.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `ad2d48d290e9964c87e7` | `references/published-scenes/donut-gaming--wild-voltage-2.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `6ccd019f3117fb9d1327` | `references/published-scenes/donut-gaming--wild-voltage-3.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
