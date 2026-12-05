# Fat Fruits · Pocket Play

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№83 среди слотов, №89 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/pocket-play/fat-fruits?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/pocket-play/fat-fruits)

## Рисовка и читаемость · Геометрическая графика, Контурная иллюстрация

*Кадры публичного повтора*

В исходной Fat Fruits красные и фиолетовые камни узнаются по плоским контрастным граням, а у розовых фруктов видны глаза-точки и белый изогнутый блик. Корзины FS выше обычных значков и перекрывают границы строк. Чёрная обводка удерживает яркие силуэты на тёмной сетке, пока за побегами с трилистниками виден размытый лес.

[Корзины FS остаются на поле, пока начисляются каскады · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `5f139a3eded6547960b5`

[Источник](https://pocket-play.live.stake-engine.com/fat-fruits/v13/?replay=true&game=019d14e0-0471-7514-b50d-775ba4975779&version=1&mode=BASE&event=222966&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Повторное участие wild изменяет следующий кластер

*Справка*

Кластеры от четырёх запускают падение. Множители нескольких wild в общей группе складываются. В архиве экрана описано удвоение множителя wild, когда он входит в следующую выигрышную группу. Такие цепи могут продолжиться в том же спине.

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `c08a37a578a53220b650`

[Источник](https://studio.engine.io/insights/games/pocket-play/fat-fruits)

[Источник](https://bonustiime.com/slots/all-slots/fat-fruits/)

## Режимы и условия

*Справка*

Bonus Chance и вход с гарантированным стартовым wild-множителем в диапазоне ×4–×1 024.

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `c08a37a578a53220b650`

[Источник](https://studio.engine.io/insights/games/pocket-play/fat-fruits)

[Источник](https://bonustiime.com/slots/all-slots/fat-fruits/)

## Проверка для своего прототипа

*Гипотеза*

В цепочке из двух групп держите яркой одну и ту же позицию wild. Перед вторым начислением покажите его новое число и коэффициенты остальных wild в группе.

## Публичный повтор максимального выигрыша · BASE

*Источник повтора*

На карточке Fat Fruits кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 222966 в режиме BASE, клиент v13, версия математики 1. Кнопка вернула для этого исхода максимум 10 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://pocket-play.live.stake-engine.com/fat-fruits/v13/?replay=true&game=019d14e0-0471-7514-b50d-775ba4975779&version=1&mode=BASE&event=222966&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/fat-fruits/)

## Два продления оставляют семь вращений в момент досрочного выхода

*Данные повтора*

После базовых каскадов на счету 48,8×. Три отмеченные позиции дают десять вращений, а два повтора по три позиции прибавляют по пять. В последнем из тринадцати разыгранных бонусных вращений счётчик ещё показывает семь оставшихся. Среди его каскадов есть комбинация с базой 1× и множителем 1 024. Общий результат достигает 10 000× и режим закрывается. Для передачи причины выхода особенно важен ещё положительный остаток вращений.

Итог раунда 222966 — 10 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019d14e0-0471-7514-b50d-775ba4975779/1/BASE/222966)

[Источник](https://pocket-play.live.stake-engine.com/fat-fruits/v13/?replay=true&game=019d14e0-0471-7514-b50d-775ba4975779&version=1&mode=BASE&event=222966&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/fat-fruits/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `BASE`, версия математики 1, ID исхода 222966. В ответе Engine указан множитель выплаты 10000×. Множитель стоимости режима 1×. В списке состояния 80 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 3 | Поле и особые события | `tumbleWin` | — |
| 14 | Завершение расчёта | `totalWin` | — |
| 15 | Запуск или шаг бонуса | `bonusEnter` | тип бонуса = bonus, позиций в списке 3 |
| 17 | Продление | `bonusRetrigger` | позиций в списке 3 |
| 60 | Продление | `bonusRetrigger` | позиций в списке 3 |
| 77 | Поле и особые события | `cumulativeTumbleWin` | — |
| 80 | Завершение расчёта | `finalWin` | — |

По порядку первого появления типы событий шли так: `s` → `reveal` → `tumbleWin` (16×) → `tumbleBoard` (16×) → `cumulativeTumbleWin` (14×) → `totalWin` (14×) → `bonusEnter` → `bonusReveal` (13×) → `bonusRetrigger` (2×) → `bonusExit` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=083`

[Читать последовательность · 80 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `ae84d7f5676e291bbf3f`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `fc334c145fcbc6a06637`

[Открыть этот повтор в официальном клиенте](https://pocket-play.live.stake-engine.com/fat-fruits/v13/?replay=true&game=019d14e0-0471-7514-b50d-775ba4975779&version=1&mode=BASE&event=222966&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019d14e0-0471-7514-b50d-775ba4975779/1/BASE/222966)

## Один и тот же кристалл служит знаком множителя

*Серия кадров*

На архивном поле слева от сетки плашка с синим кристаллом и ×2. Внутри сетки такой же кристалл несёт ×1024. В меню узнаваемый кристалл повторяется на картах Special, Bonus и Super; в верхнем ряду карты разного цвета отличают активацию от прямой покупки. Цветная рамка лозы объединяет меню с полем.

[Иллюстрация к наблюдению · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-005.zip) · `2ac0a44c9ac05af397e1`

[Иллюстрация к наблюдению · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-005.zip) · `f8fa5b358b55db24963f`

[Источник](https://bonustiime.com/slots/all-slots/fat-fruits/)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 20. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения.

[Кадр сеанса · 7.97–7.98 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `c7081645d16b01bcccf7`

[Кадр сеанса · 17.41–17.45 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `b3699243d168201de52f`

[Кадр сеанса · 18.98–19.03 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `dc0a5d6dedf0502300f1`

[Кадр сеанса · 20.56–20.59 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `7cdcb29e550e63befa95`

[Кадр сеанса · 22.14–22.19 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `69872925a3e7015f537c`

[Кадр сеанса · 23.73–23.77 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `7cc7bb3ed440f3083c64`

[Кадр сеанса · 25.31–25.34 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `19dbc39a4b474b879edd`

[Кадр сеанса · 26.89–26.94 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `35ecc2ea34ad3935554a`

[Кадр сеанса · 26.97–27.00 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `ecda63ed773f8e1fc2e1`

[Кадр сеанса · 27.72–27.75 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `223b5250eca93e92583f`

[После ввода спина · 0.30–0.33 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `8414c9add273da9aa2fd`

[После ввода спина · 1.06–1.09 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `28bd3d490c984a51b327`

[После ввода спина · 2.34–2.39 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `8b648e577e3a37eefb02`

[После ввода спина · 4.00–4.03 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `ad37230d002dc63c9ebe`

[Кадр сеанса · 32.72–32.75 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `5c9de53e2f29d3f0b862`

[Кадр сеанса · 35.16–35.20 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `00e926e8aa80e659df35`

[Кадр сеанса · 35.77–35.80 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `7752feb22f80f04de9c9`

[Кадр сеанса · 36.53–36.56 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `7800b1c0d10f212879a3`

[Кадр сеанса · 37.25–37.28 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `1457c1bf10b642155d6d`

[Кадр сеанса · 37.95–37.98 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `26044668ed307efb8689`

[Источник](https://pocket-play.live.engine.io/fat-fruits/v13/)

## Рисовка, поле и компоновка · архив

*Архивный разбор*

У деревянной рамы 5×5 вьются зелёные листья. Рядом стоят округлые фрукты и гранёные самоцветы, слева вынесен счётчик с кристаллом ×2. На отдельном меню поверх приглушённого поля видны четыре карточки. Сверены опубликованные кадры поля и меню. Механика описана в разборе игры.

[Архивный кадр 1 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-005.zip) · `2ac0a44c9ac05af397e1`

[Архивный кадр 2 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-005.zip) · `f8fa5b358b55db24963f`

[Источник](https://bonustiime.com/slots/all-slots/fat-fruits/)

## Рисовка обложки

*Обложка*

Ломтик арбуза с лицом на зелёном фоне

[Источник](https://studio.engine.io/api/asset/image/019d14e0-5582-7987-a5bf-ed011ab7f58b)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v13. Адрес ведёт к фиксированному исходу 222966 в режиме BASE. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 45 · `references/replay-scenes/089/Кадры.html`

[Окно повтора · 4,06 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `accd3b7bc92faf208238`

[Окно повтора · 79,33 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `1f9e8d870b0255e00869`

[Окно повтора · 174,83 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `40151c5481242ef8b28f`

[Окно повтора · 256,17 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `e9d904252d46a7899997`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/e7f06537516e6a3dc970.webm)

[Источник](https://pocket-play.live.stake-engine.com/fat-fruits/v13/?replay=true&game=019d14e0-0471-7514-b50d-775ba4975779&version=1&mode=BASE&event=222966&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Корзины FS остаются на поле, пока начисляются каскады

*Кадры публичного повтора*

Три корзины крупнее обычных рисунков. После подсветки на первой тройке появляется 1.00, поле продолжает меняться. В левом образце голубой камень уже 4×, но справа на одном поле одновременно видны отдельные бриллианты 2× и 4×. При следующем выделении остальная сетка затемняется, а три корзины и два камня 4× остаются яркими. Это позволяет отличить текущий образец множителя от значений уже появившихся камней.

[Кадр повтора · 21,66 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `5f139a3eded6547960b5`

[Кадр повтора · 40,64 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `effa0de75ad9a7972eee`

[Кадр повтора · 73,30 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `cf60b3a4669d3d24e1e4`

[Кадр повтора · 95,86 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `7fe550452efd63ad5046`

[Источник](https://pocket-play.live.stake-engine.com/fat-fruits/v13/?replay=true&game=019d14e0-0471-7514-b50d-775ba4975779&version=1&mode=BASE&event=222966&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Образец слева предвосхищает новый камень

*Кадры публичного повтора*

На плашке 8×, а очередная группа розовых фруктов подсвечена и получает 32.00. Затем слева вспыхивает образец 16×, и виден такой же бриллиант в раскладке. Позднее слева и на поле уже 32×. Когда начинается BIG WIN, сетка со всеми тремя корзинами просто уходит из фокуса, а счётчик растёт на её фоне. До отдельной бонусной сцены эта запись не дошла.

[Кадр повтора · 164,14 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `7e25e09b1a37a8ef316e`

[Кадр повтора · 170,08 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `9a0623c803df4a4b2066`

[Кадр повтора · 227,67 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `6296a77ee8367e74be3c`

[Кадр повтора · 256,17 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `e9d904252d46a7899997`

[Источник](https://pocket-play.live.stake-engine.com/fat-fruits/v13/?replay=true&game=019d14e0-0471-7514-b50d-775ba4975779&version=1&mode=BASE&event=222966&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `e9d904252d46a7899997`

[Источник](https://pocket-play.live.stake-engine.com/fat-fruits/v13/?replay=true&game=019d14e0-0471-7514-b50d-775ba4975779&version=1&mode=BASE&event=222966&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 5, именованных клипов — 62. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| ff_screens.skel · epicwin · `Анимации.html#game=083&q=ff_screens.skel+epicwin` | Длительность 7,13333 с | Метки 0,93333 с — `big` / 0,93333 с — `shake` / 2,33333 с — `shake` / … / 5,56667 с — `shake`. Кости `bigwin`, `slot_num2`, `bottom_glow`, `slot_win`. |
| ff_symbols.skel · bonus_land · `Анимации.html#game=083&q=ff_symbols.skel+bonus_land` | Длительность 0,6 с | Кости `bonus`, `fs_text`, `fs_fs`, `bonus2`. |
| ff_background.skel · 1_zoom_in · `Анимации.html#game=083&q=ff_background.skel+1_zoom_in` | Длительность 1,5 с | Кости `bg_cont`. |
| ff_reelhouse.skel · 0_particles · `Анимации.html#game=083&q=ff_reelhouse.skel+0_particles` | Длительность 6,12707 с | Кости `p1`, `p2`, `p3`, `p4`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=083`

## Задний план и оформление поля · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `ff_background.skel`, `ff_reelhouse.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://pocket-play.live.engine.io/fat-fruits/v13/assets/index-MgW9eTdZ.js)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `ff_symbols.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://pocket-play.live.engine.io/fat-fruits/v13/assets/index-MgW9eTdZ.js)

## Скелетная анимация · длительности клипов

*Настройки клиента*

Риг `ff_screens.skel`, версия формата Spine 4.2.43, костей: 85. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| addfs | 1.633 с |
| bigwin | 2.267 с |
| bonus_intro | 1.167 с |
| bonus_outro | 1.633 с |
| epicwin | 7.133 с |
| maxwin | 8.633 с |
| megawin | 5.167 с |
| smallwin | 2.267 с |
| superwin | 3.700 с |
| super_intro | 1.167 с |
| super_outro | 1.633 с |
| totalwin_idle | 2.233 с |
| totalwin_intro | 1.100 с |
| totalwin_outro | 1.633 с |
| transition | 1.633 с |

[Источник](https://pocket-play.live.engine.io/fat-fruits/v13/assets/ff_screens.skel)

## Задний план и оформление поля · длительности клипов

*Настройки клиента*

Риг `ff_background.skel`, версия формата Spine 4.2.43, костей: 2. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| 1_zoom_in | 1.500 с |
| 1_zoom_out | 0.967 с |
| 2_base_enter | 0.667 с |
| 2_bonus_enter | 0.667 с |
| 3_shake | 0.267 с |

[Источник](https://pocket-play.live.engine.io/fat-fruits/v13/assets/ff_background.skel)

## Символы, эффекты и движение · длительности клипов

*Настройки клиента*

Риг `ff_symbols.skel`, версия формата Spine 4.2.43, костей: 43. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| bonus_land | 0.600 с |
| bonus_static | 2.000 с |
| bonus_win | 1.167 с |
| dissolve | 0.867 с |
| h1_land | 0.433 с |
| h1_static | 0.000 с |
| h1_win | 0.967 с |
| h2_land | 0.433 с |
| h2_static | 0.000 с |
| h2_win | 0.967 с |
| h3_land | 0.433 с |
| h3_static | 0.000 с |
| h3_win | 0.967 с |
| h4_land | 0.433 с |
| h4_static | 0.000 с |
| h4_win | 0.967 с |
| l1_static | 0.000 с |
| l1_win | 0.967 с |
| l2_static | 0.000 с |
| l2_win | 0.967 с |
| l3_static | 0.000 с |
| l3_win | 0.967 с |
| l4_static | 0.000 с |
| l4_win | 0.967 с |
| l5_static | 0.000 с |
| l5_win | 0.967 с |
| wild_land | 0.967 с |
| wild_static | 2.400 с |
| wild_win | 0.967 с |

[Источник](https://pocket-play.live.engine.io/fat-fruits/v13/assets/ff_symbols.skel)

## Показатели Engine Insights

*Справка*

Оборот 6 294 045 USD · игроков 2 258 · ставок 387 491 · RTP 96.00% · дата релиза по данным Engine 2026-04-16.

[Источник](https://studio.engine.io/insights/games/pocket-play/fat-fruits?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Отдельного разбора пока нет |
| Поле, рисовка и нижняя панель | Кадры публичного повтора · Архивный разбор · Настройки клиента |
| Символы и их движение | Справка · Данные повтора · Кадры публичного повтора · Настройки клиента |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка |
| Вход в бонус | Отдельного разбора пока нет |
| Бонусная игра | Данные публичного повтора |
| Выход и зачисление | Данные повтора |
| Маскот и взаимодействия | Отдельного разбора пока нет |
| Задний план и эффекты | Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Отдельного разбора пока нет |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `1b1bf03055b871c678f4`

[Карточка Engine Insights](https://studio.engine.io/insights/games/pocket-play/fat-fruits)

[Игровая галерея BonusTiime](https://bonustiime.com/slots/all-slots/fat-fruits/)

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `5f139a3eded6547960b5` | `references/replay-scenes/089/open-4.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `c08a37a578a53220b650` | `references/sources/catalog-2026-11.csv` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `ae84d7f5676e291bbf3f` | `references/replays/083.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `fc334c145fcbc6a06637` | `references/replays/083.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `2ac0a44c9ac05af397e1` | `references/gallery/pocket-play--fat-fruits-1.jpg` | [atlas-files-005.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-005.zip) |
| `f8fa5b358b55db24963f` | `references/gallery/pocket-play--fat-fruits-2.jpg` | [atlas-files-005.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-005.zip) |
| `c7081645d16b01bcccf7` | `references/observed/089/launch-initial.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `b3699243d168201de52f` | `references/observed/089/opening.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `dc0a5d6dedf0502300f1` | `references/observed/089/entry-1.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `7cdcb29e550e63befa95` | `references/observed/089/entry-2.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `69872925a3e7015f537c` | `references/observed/089/entry-3.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `7cc7bb3ed440f3083c64` | `references/observed/089/entry-4.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `19dbc39a4b474b879edd` | `references/observed/089/entry-5.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `35ecc2ea34ad3935554a` | `references/observed/089/entry-6.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `ecda63ed773f8e1fc2e1` | `references/observed/089/field.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `223b5250eca93e92583f` | `references/observed/089/idle-b.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `8414c9add273da9aa2fd` | `references/observed/089/spin-a.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `28bd3d490c984a51b327` | `references/observed/089/spin-b.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `8b648e577e3a37eefb02` | `references/observed/089/spin-c.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `ad37230d002dc63c9ebe` | `references/observed/089/spin-d.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `5c9de53e2f29d3f0b862` | `references/observed/089/action-a.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `00e926e8aa80e659df35` | `references/observed/089/action-b.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `7752feb22f80f04de9c9` | `references/observed/089/panel-1.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `7800b1c0d10f212879a3` | `references/observed/089/panel-2.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `1457c1bf10b642155d6d` | `references/observed/089/panel-3.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `26044668ed307efb8689` | `references/observed/089/panel-4.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `b1eef76acffc87db4afc` | `references/replay-scenes/089/Кадры.html` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `accd3b7bc92faf208238` | `references/replay-scenes/089/open-0.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `1f9e8d870b0255e00869` | `references/replay-scenes/089/play-8.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `40151c5481242ef8b28f` | `references/replay-scenes/089/play-24.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `e9d904252d46a7899997` | `references/replay-scenes/089/play-38.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `e7f06537516e6a3dc970` | `references/replay-scenes/089/replay.webm` | [e7f06537516e6a3dc970.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/e7f06537516e6a3dc970.webm) |
| `effa0de75ad9a7972eee` | `references/replay-scenes/089/play-1.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `cf60b3a4669d3d24e1e4` | `references/replay-scenes/089/play-7.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `7fe550452efd63ad5046` | `references/replay-scenes/089/play-11.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `7e25e09b1a37a8ef316e` | `references/replay-scenes/089/play-22.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `9a0623c803df4a4b2066` | `references/replay-scenes/089/play-23.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `6296a77ee8367e74be3c` | `references/replay-scenes/089/play-33.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `1b1bf03055b871c678f4` | `references/production/083-fat-fruits.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
