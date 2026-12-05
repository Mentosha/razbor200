# Polish Grandmas Kitchen · Black Coffee Studios

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№199 среди слотов, №207 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/black-coffee-studios/polish-grandmas-kitchen?range=30d)

## Рисовка и читаемость · Контурная иллюстрация, Плоская заливка

*Кадры публичного повтора*

У бабушки со скалкой и мужчины в кепке одна и та же двойная обводка — чёрная по форме и белая снаружи. На дальних шкафах и на занавеске контраст заметно ниже. Справа на поле готовую еду отличают от букв маленькие детали начинки и тёмные ободки тарелок.

[Запись экрана официального повтора · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `c663d722828355185779`

[Источник](https://black-coffee-studios.live.stake-engine.com/polish-grandmas-kitchen/v2/?replay=true&game=019fd218-4f6d-7462-b1e5-22088ce91c60&version=2&mode=base&event=544&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## У одной цены два разных обещания

*Серия кадров*

На опубликованном экране Activate Free Spins при базе $1 обычный бонус за $100 обещает десять FS без фиксации множителей wild. Super за $250 начинает десять FS с одним wild. Mystery за те же $250 показывает 55% пустого исхода, 40% Super и 5% Hidden. Это данные конкретного кадра меню.

[Источник](https://bonustiime.com/slots/all-slots/polish-grandmas-kitchen/)

## Проверка для своего прототипа

*Гипотеза*

Поставь рядом гарантированный Super и случайный выбор по одной цене, затем закрой числа ставок. Тестер должен назвать и гарантированное начальное состояние, и риск пустого исхода у второй покупки.

[Источник](https://bonustiime.com/slots/all-slots/polish-grandmas-kitchen/)

## Публичный повтор максимального выигрыша · base

*Источник повтора*

На карточке Polish Grandmas Kitchen кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 544 в режиме base, клиент v2, версия математики 2. Кнопка вернула для этого исхода максимум 50 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://black-coffee-studios.live.stake-engine.com/polish-grandmas-kitchen/v2/?replay=true&game=019fd218-4f6d-7462-b1e5-22088ce91c60&version=2&mode=base&event=544&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/polish-grandmas-kitchen/)

## Четвёртый барабан VS повышает множитель линии со 150 до 750

*Данные повтора*

Во вложенной записи базового раунда четыре скаттера открывают десять вращений Super. В первом вращении активны два барабана VS, одна из линий получает ×30. В следующем добавляется третий, и комбинация Q получает ×150. Эти барабаны сохраняются несколько вращений. На девятом к ним присоединяется четвёртый. У линии K базовые 200 внутренних единиц умножаются на 750. Внутренний итог функции 6 678 000 превышает лимит, а финальная выплата зафиксирована в 5 000 000 внутренних единиц. Ссылочные шаги вложенного журнала — 2, 3, 5, 6, 8, 9 и 29–33.

Итог раунда 544 — 50 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019fd218-4f6d-7462-b1e5-22088ce91c60/2/base/544)

[Источник](https://black-coffee-studios.live.stake-engine.com/polish-grandmas-kitchen/v2/?replay=true&game=019fd218-4f6d-7462-b1e5-22088ce91c60&version=2&mode=base&event=544&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/polish-grandmas-kitchen/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `base`, версия математики 2, ID исхода 544. В ответе Engine указан множитель выплаты 50000×. Множитель стоимости режима 1×. В списке состояния 2 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 2 | Завершение расчёта | `finalWin` | amount = 5000000 |

По порядку первого появления типы событий шли так: `round` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=199`

[Читать последовательность · 2 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `e49d595378822204a3fa`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `03917eab39402b253a6d`

[Открыть этот повтор в официальном клиенте](https://black-coffee-studios.live.stake-engine.com/polish-grandmas-kitchen/v2/?replay=true&game=019fd218-4f6d-7462-b1e5-22088ce91c60&version=2&mode=base&event=544&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019fd218-4f6d-7462-b1e5-22088ce91c60/2/base/544)

## Бабушку узнают по косынке и скалке · иллюстрация издателя

*Обложка*

На коричневой плитке показаны очки, улыбающийся профиль, красная косынка и рука со скалкой. Белое название находится чуть ниже. В опубликованном игровом кадре скалка возвращается в гораздо большем масштабе, уже как знак на барабане.

[Опубликованная иллюстрация · Engine Insights · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) · `ef81f8c871d1fe5a5879`

[Источник](https://studio.engine.io/api/asset/image/019fd963-af5b-7cd8-ae20-8403cd0571c7)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v2. Адрес ведёт к фиксированному исходу 544 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 42 · `references/replay-scenes/207/Кадры.html`

[Окно повтора · 3,72 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `a3c7cbe0de1ac5146ac0`

[Окно повтора · 14,11 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `c663d722828355185779`

[Окно повтора · 19,30 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `72e189d71fce585da459`

[Окно повтора · 33,00 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `eee5b361d1f23fbb90a5`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/2c58f64f832391fcbfcc.webm)

[Источник](https://black-coffee-studios.live.stake-engine.com/polish-grandmas-kitchen/v2/?replay=true&game=019fd218-4f6d-7462-b1e5-22088ce91c60&version=2&mode=base&event=544&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Четыре зелёные банки открывают табличку с десятью суперспинами

*Кадры публичного повтора*

Старт публичного повтора показывает поле 5×4. На следующем выбранном кадре четыре зелёные банки SCATTER лежат в разных рядах. Затем яйца и хлеб обрамляют надпись YOU HAVE WON 10 SUPER SPINS, а левый указатель меняется на FREE SPINS LEFT 10. Последний play-35 показывает ту же табличку, поэтому по этому отрывку нельзя описать ход серии и итоговую выплату.

[Кадр повтора · 14,11 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `c663d722828355185779`

[Кадр повтора · 19,30 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `72e189d71fce585da459`

[Кадр повтора · 39,48 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `595bbbf8612cae9e719c`

[Кадр повтора · 256,20 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `8fc6f508130c518361e6`

[Источник](https://black-coffee-studios.live.stake-engine.com/polish-grandmas-kitchen/v2/?replay=true&game=019fd218-4f6d-7462-b1e5-22088ce91c60&version=2&mode=base&event=544&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Скалка слева и струйка дыма справа обрамляют поле

*Кадры публичного повтора*

У бабушки со скалкой на столе стоят миска и яйца, у мужчины справа видны сигарета, кружка и тарелка. Предметы и персонажи очерчены широким белым контуром. Даже на затемнённом фоне под бонусной плашкой различимы обе фигуры и дым у правой руки. Такой край сцены можно проверить с открытой плашкой: остаются ли персонажи узнаваемыми, когда яркость окружения понижена?

[Кадр повтора · 14,11 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `c663d722828355185779`

[Кадр повтора · 19,30 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `72e189d71fce585da459`

[Кадр повтора · 256,20 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `8fc6f508130c518361e6`

[Источник](https://black-coffee-studios.live.stake-engine.com/polish-grandmas-kitchen/v2/?replay=true&game=019fd218-4f6d-7462-b1e5-22088ce91c60&version=2&mode=base&event=544&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `c663d722828355185779`

[Источник](https://black-coffee-studios.live.stake-engine.com/polish-grandmas-kitchen/v2/?replay=true&game=019fd218-4f6d-7462-b1e5-22088ce91c60&version=2&mode=base&event=544&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Две фигуры стоят по бокам кухонной сцены, перед ними ряд высоких скалок с надписями 1000×. На зафиксированном кадре суммы привязаны к отдельным колонкам.

Окно Activate Free Spins оформлено как доска со скалками по краям. Три покупки Bonus, Super Bonus и Mystery Bonus показывают цены в отдельных колонках над ставкой.

Опубликованные изображения самой игры из галереи BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны. Текущий ранг сверяется отдельно в Engine Insights.

[Источник](https://bonustiime.com/slots/all-slots/polish-grandmas-kitchen/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/08/blackcoffeestudios-polish-grandmas-kitchen-bonus-buy-1024x576.webp)

[Polish Grandmas Kitchen · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `3cf5276fd8c78cf6f5a2`

[Источник](https://bonustiime.com/slots/all-slots/polish-grandmas-kitchen/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/08/blackcoffeestudios-polish-grandmas-kitchen-intro-screen-1024x576.webp)

[Polish Grandmas Kitchen · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `a0b8c760aae1eecb9d1e`

[Источник](https://bonustiime.com/slots/all-slots/polish-grandmas-kitchen/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/08/blackcoffeestudios-polish-grandmas-kitchen-slot-game-preview-1024x576.webp)

[Polish Grandmas Kitchen · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `621edc86209dc3138fe9`

[Источник](https://bonustiime.com/slots/all-slots/polish-grandmas-kitchen/)

## Доступность демо

*Проверка ссылки*

При проверке официальный адрес запуска вернул HTTP 404. Источники кадров и сведений о механике указаны рядом с соответствующими сценами.

[Источник](https://studio.engine.io/insights/games/black-coffee-studios/polish-grandmas-kitchen?range=30d)

## Показатели Engine Insights

*Справка*

Оборот 2 238 576 USD · игроков 1 065 · ставок 135 134 · RTP 96.50% · дата релиза по данным Engine 2026-08-06.

[Источник](https://studio.engine.io/insights/games/black-coffee-studios/polish-grandmas-kitchen?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Кадры публичного повтора · Данные повтора · Опубликованный кадр |
| Символы и их движение | Данные повтора · Кадры публичного повтора |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Серия кадров · Опубликованный кадр |
| Вход в бонус | Кадры публичного повтора |
| Бонусная игра | Кадры публичного повтора |
| Выход и зачисление | Отдельного разбора пока нет |
| Маскот и взаимодействия | Кадры публичного повтора |
| Задний план и эффекты | Кадры публичного повтора |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Отдельного разбора пока нет |

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `c663d722828355185779` | `references/replay-scenes/207/open-3.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `e49d595378822204a3fa` | `references/replays/199.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `03917eab39402b253a6d` | `references/replays/199.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `ef81f8c871d1fe5a5879` | `references/studio-media/207-0.jpg` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `c34e404fb94d616cde01` | `references/replay-scenes/207/Кадры.html` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `a3c7cbe0de1ac5146ac0` | `references/replay-scenes/207/open-0.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `72e189d71fce585da459` | `references/replay-scenes/207/open-4.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `eee5b361d1f23fbb90a5` | `references/replay-scenes/207/play-0.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `2c58f64f832391fcbfcc` | `references/replay-scenes/207/replay.webm` | [2c58f64f832391fcbfcc.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/2c58f64f832391fcbfcc.webm) |
| `595bbbf8612cae9e719c` | `references/replay-scenes/207/play-1.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `8fc6f508130c518361e6` | `references/replay-scenes/207/play-35.jpg` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `3cf5276fd8c78cf6f5a2` | `references/published-scenes/black-coffee-studios--polish-grandmas-kitchen-1.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `a0b8c760aae1eecb9d1e` | `references/published-scenes/black-coffee-studios--polish-grandmas-kitchen-2.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `621edc86209dc3138fe9` | `references/published-scenes/black-coffee-studios--polish-grandmas-kitchen-3.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
