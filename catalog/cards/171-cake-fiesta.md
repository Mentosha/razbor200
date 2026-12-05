# Cake Fiesta · Colorful Play

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№171 среди слотов, №178 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/colorful-play/cake-fiesta?range=30d)

## Рисовка и читаемость · Объём и блики, Контурная иллюстрация

*Кадры публичного повтора*

Витки крема на кексах светлеют к левому краю, на более широких тортах объём задают слои начинки и выступающие ягоды. Знаки над доской повторяют ровно те же виды пирожных в уменьшенном виде. Голубая лента и розовая рамка собирают поле в одну большую подарочную коробку.

[Освещение помогает отличить оплаченную группу от следующего заполнения · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `da4c64cf01e59b97ccd8`

[Источник](https://colorful-play.live.stake-engine.com/cake-fiesta/v4/?replay=true&game=019f50d0-e085-7c28-b1f8-3c756e4e8bbe&version=6&mode=base&event=12558&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Место множителя переживает падение символов

*Справка*

На праздничной доске 6×6 платящие кластеры исчезают, новые символы падают в их клетки. В ходе каскадов накапливаются липкие множители.

[Источник](https://studio.engine.io/insights/games/colorful-play/cake-fiesta?range=30d)

## Проверка для своего прототипа

*Гипотеза*

Медленно прокрути момент удаления группы поверх множителя. Число должно остаться привязанным к клетке, пока падающий символ меняет положение.

[Источник](https://studio.engine.io/insights/games/colorful-play/cake-fiesta?range=30d)

## Публичный повтор максимального выигрыша · base

*Источник повтора*

На карточке Cake Fiesta кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 12558 в режиме base, клиент v4, версия математики 6. Кнопка вернула для этого исхода максимум 50 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://colorful-play.live.stake-engine.com/cake-fiesta/v4/?replay=true&game=019f50d0-e085-7c28-b1f8-3c756e4e8bbe&version=6&mode=base&event=12558&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/cake-fiesta/)

## У каждого вида символа своя накопленная цена

*Данные повтора*

Шесть скаттеров дают десять вращений. При переходе в бонус у H1 и H3 уже ×2 048, а у L4 всего ×64. Счётчик назначенных вращений постепенно растёт с десяти до 14. Работающая таблица после каскадов меняется по типам. К концу H2 по-прежнему стоит ×64, L4 вырос до ×1 024, а остальные шесть видов достигают ×2 048. По одному общему числу невозможно объяснить, какую следующую комбинацию усилит такое поле.

Итог раунда 12558 — 50 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019f50d0-e085-7c28-b1f8-3c756e4e8bbe/6/base/12558)

[Источник](https://colorful-play.live.stake-engine.com/cake-fiesta/v4/?replay=true&game=019f50d0-e085-7c28-b1f8-3c756e4e8bbe&version=6&mode=base&event=12558&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/cake-fiesta/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `base`, версия математики 6, ID исхода 12558. В ответе Engine указан множитель выплаты 50000×. Множитель стоимости режима 1×. В списке состояния 137 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 1 | Поле и особые события | `resetSymbolMultipliers` | — |
| 8 | Завершение расчёта | `setTotalWin` | amount = 400 |
| 9 | Запуск или шаг бонуса | `freeSpinTrigger` | позиций в списке 6 |
| 134 | Поле и особые события | `updateSymbolMultipliers` | — |
| 137 | Завершение расчёта | `finalWin` | amount = 5000000 |

По порядку первого появления типы событий шли так: `resetSymbolMultipliers` → `reveal` (15×) → `winInfo` (20×) → `updateTumbleWin` (20×) → `updateSymbolMultipliers` (20×) → `tumbleBoard` (17×) → `setWin` (9×) → `setTotalWin` (15×) → `freeSpinTrigger` → `updateFreeSpin` (15×) → `startSymbolMultipliers` → `wincap` → `freeSpinEnd` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=171`

[Читать последовательность · 137 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `bc59dfcdbcbffec131ab`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `98deb54391d2a70f5ee0`

[Открыть этот повтор в официальном клиенте](https://colorful-play.live.stake-engine.com/cake-fiesta/v4/?replay=true&game=019f50d0-e085-7c28-b1f8-3c756e4e8bbe&version=6&mode=base&event=12558&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019f50d0-e085-7c28-b1f8-3c756e4e8bbe/6/base/12558)

## Угощения становятся персонажами · иллюстрация издателя

*Обложка*

В узком промо вокруг центрального торта собраны улыбающиеся капля и кусок выпечки. Фиолетовая глазурь отделяется от оранжевых коржей, а позади повторяются коробки и подарочные ленты. Так символы с разными силуэтами остаются одной группой.

[Опубликованная иллюстрация · Engine Insights · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `28a75ca8b402bd38d8b6`

[Источник](https://studio.engine.io/api/asset/image/01a17c9b-cb9d-742c-8afd-a0478375c3d3)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v4. Адрес ведёт к фиксированному исходу 12558 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 38 · `references/replay-scenes/178/Кадры.html`

[Окно повтора · 6,30 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `478725f0acf729684288`

[Окно повтора · 105,42 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `1a5273a62c5cd18a0da6`

[Окно повтора · 192,12 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `92407aa107669bcb2396`

[Окно повтора · 263,98 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `bc983239f3a1328ac9af`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/17862ed306d8c561c4e0.webm)

[Источник](https://colorful-play.live.stake-engine.com/cake-fiesta/v4/?replay=true&game=019f50d0-e085-7c28-b1f8-3c756e4e8bbe&version=6&mode=base&event=12558&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Шапки повара и подарки вводят в Secret Bonus

*Кадры публичного повтора*

Розовые BONUS на белых поварских колпаках остаются на поле, затем крупные кексы и подарки перекрывают весь экран. На синем фоне возникает SECRET BONUS и 10 FREE SPINS. Здесь же написаны обе гарантии — два множителя 2048× и минимум 64×. При возвращении доски колпаки снова стоят в клетках, а ряд кексов с множителями уже виден над полем. Это позволяет проверить, как текстовое обещание превращается в видимый элемент серии.

[Кадр повтора · 56,14 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `38fd2ea4965a2c59e771`

[Кадр повтора · 69,20 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `0288654af0f43e4e3d25`

[Кадр повтора · 78,14 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `3bb4e68b39965f71225a`

[Кадр повтора · 92,95 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `8a79b92307ed8f16a2ea`

[Источник](https://colorful-play.live.stake-engine.com/cake-fiesta/v4/?replay=true&game=019f50d0-e085-7c28-b1f8-3c756e4e8bbe&version=6&mode=base&event=12558&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Цвет ленты продолжает меняться после остановки суммы

*Кадры публичного повтора*

На зелёной диагональной ленте NICE WIN видны 100.00. На синей GREAT WIN появляется 211.20. Красная MEGA WIN и розовая EPIC WIN сохраняют те же 211.20, продолжая смену ранга. Затем лента исчезает и открывает поле. Для своей выплаты сравни время, когда итог впервые уже читается, с моментом возврата к доске.

[Кадр повтора · 132,16 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `768629a0c795543472b3`

[Кадр повтора · 141,66 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `896e908530900e309da7`

[Кадр повтора · 158,28 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `7a415cca73992b299290`

[Кадр повтора · 176,67 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `5b1bf9a83c11edb53adc`

[Кадр повтора · 184,98 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `36f33aef27eb05b5c7de`

[Источник](https://colorful-play.live.stake-engine.com/cake-fiesta/v4/?replay=true&game=019f50d0-e085-7c28-b1f8-3c756e4e8bbe&version=6&mode=base&event=12558&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Освещение помогает отличить оплаченную группу от следующего заполнения

*Кадры публичного повтора*

В бонусе Cake Fiesta рядом с яркими пирожными остальные клетки становятся тёмными. Когда группа убрана, на светлом поле заметны пустые клетки, а сверху остаётся шкала с рисунками тортов и множителями. На последнем сохранённом кадре вновь открыта промежуточная зелёная лента NICE WIN. Итог всей серии и возврат в обычную игру в этот фрагмент не вошли.

[Кадр повтора · 192,12 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `92407aa107669bcb2396`

[Кадр повтора · 198,05 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `747a1ec1781f6537aec2`

[Кадр повтора · 232,64 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `da4c64cf01e59b97ccd8`

[Кадр повтора · 263,98 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `bc983239f3a1328ac9af`

[Источник](https://colorful-play.live.stake-engine.com/cake-fiesta/v4/?replay=true&game=019f50d0-e085-7c28-b1f8-3c756e4e8bbe&version=6&mode=base&event=12558&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `da4c64cf01e59b97ccd8`

[Источник](https://colorful-play.live.stake-engine.com/cake-fiesta/v4/?replay=true&game=019f50d0-e085-7c28-b1f8-3c756e4e8bbe&version=6&mode=base&event=12558&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Поле упаковано как подарочная коробка с бантом. Тайлы тортиков различаются формой и цветом. Внизу видны подарки и отдельная метка 3×.

Меню раскрывается в одну строку перед приглушённым полем, карточки обычного и усиленного бонусов визуально отделены от скрытого случайного входа.

Опубликованные изображения самой игры из галереи BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны. Текущий ранг сверяется отдельно в Engine Insights.

[Источник](https://bonustiime.com/slots/all-slots/cake-fiesta/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/08/colorfulplay-cake-fiesta-slot-game-preview.webp)

[Cake Fiesta · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `cc569b2d224e8f62b2cb`

[Источник](https://bonustiime.com/slots/all-slots/cake-fiesta/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/08/colorfulplay-cake-fiesta-bonus-buy.webp)

[Cake Fiesta · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `1202651764a80f04b41d`

[Источник](https://bonustiime.com/slots/all-slots/cake-fiesta/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/08/colorfulplay-cake-fiesta-intro-screen.webp)

[Cake Fiesta · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `0f37e1f36202fe578244`

[Источник](https://bonustiime.com/slots/all-slots/cake-fiesta/)

## Доступность демо

*Проверка ссылки*

При проверке официальный адрес запуска вернул HTTP 404. Источники кадров и сведений о механике указаны рядом с соответствующими сценами.

[Источник](https://studio.engine.io/insights/games/colorful-play/cake-fiesta?range=30d)

## Показатели Engine Insights

*Справка*

Оборот 2 755 888 USD · игроков 1 880 · ставок 529 326 · RTP 96.10% · дата релиза по данным Engine 2026-08-08.

[Источник](https://studio.engine.io/insights/games/colorful-play/cake-fiesta?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Кадры публичного повтора · Опубликованный кадр |
| Символы и их движение | Справка · Данные повтора · Кадры публичного повтора |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора · Кадры публичного повтора |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Опубликованный кадр |
| Вход в бонус | Кадры публичного повтора |
| Бонусная игра | Данные публичного повтора · Кадры публичного повтора |
| Выход и зачисление | Отдельного разбора пока нет |
| Маскот и взаимодействия | Отдельного разбора пока нет |
| Задний план и эффекты | Кадры публичного повтора |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Отдельного разбора пока нет |

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `da4c64cf01e59b97ccd8` | `references/replay-scenes/178/play-27.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `bc59dfcdbcbffec131ab` | `references/replays/171.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `98deb54391d2a70f5ee0` | `references/replays/171.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `28a75ca8b402bd38d8b6` | `references/studio-media/178-0.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `1737e8802e5bee39e439` | `references/replay-scenes/178/Кадры.html` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `478725f0acf729684288` | `references/replay-scenes/178/open-1.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `1a5273a62c5cd18a0da6` | `references/replay-scenes/178/play-10.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `92407aa107669bcb2396` | `references/replay-scenes/178/play-21.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `bc983239f3a1328ac9af` | `references/replay-scenes/178/play-32.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `17862ed306d8c561c4e0` | `references/replay-scenes/178/replay.webm` | [17862ed306d8c561c4e0.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/17862ed306d8c561c4e0.webm) |
| `38fd2ea4965a2c59e771` | `references/replay-scenes/178/play-3.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `0288654af0f43e4e3d25` | `references/replay-scenes/178/play-5.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `3bb4e68b39965f71225a` | `references/replay-scenes/178/play-6.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `8a79b92307ed8f16a2ea` | `references/replay-scenes/178/play-8.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `768629a0c795543472b3` | `references/replay-scenes/178/play-14.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `896e908530900e309da7` | `references/replay-scenes/178/play-15.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `7a415cca73992b299290` | `references/replay-scenes/178/play-17.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `5b1bf9a83c11edb53adc` | `references/replay-scenes/178/play-19.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `36f33aef27eb05b5c7de` | `references/replay-scenes/178/play-20.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `747a1ec1781f6537aec2` | `references/replay-scenes/178/play-22.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `cc569b2d224e8f62b2cb` | `references/published-scenes/colorful-play--cake-fiesta-1.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `1202651764a80f04b41d` | `references/published-scenes/colorful-play--cake-fiesta-2.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `0f37e1f36202fe578244` | `references/published-scenes/colorful-play--cake-fiesta-3.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
