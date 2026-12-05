# Mushroom Madness · Meta Gaming

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№175 среди слотов, №183 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/meta-gaming/mushroom-madness?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/meta-gaming/mushroom-madness)

## Рисовка и читаемость · Контурная иллюстрация, Объём и блики

*Серия кадров*

Красный гриб с огромным глазом нависает над зелёным лицом персонажа и у правого края, и в высоком WILD внутри сетки. У склянок и монет крупные белые блики, у леса за ними мягкие пастельные пятна. Темнота под грибной шляпкой подчёркивает фиолетовое свечение котла.

[Грибной герой повторяется по краю и внутри поля · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `e7b6aad2ce951d9d0f8d`

[Источник](https://meta-gaming.live.engine.io/mushroom-madness/v24/)

## Монета начисляется раскрытым wild-барабанам

*Справка*

Поле 5×4. Грибной wild раскрывается во всю колонну. Монеты с ×2–×100 заряжают такие барабаны, встречается и MAX. Событие Madness может копировать либо усиливать wild-барабаны.

[Источник](https://studio.engine.io/insights/games/meta-gaming/mushroom-madness?range=30d)

## Проверка для своего прототипа

*Гипотеза*

При двух раскрытых барабанах проследи одну монету до обоих адресатов. Если траектории накладываются, покажи изменение чисел в местах назначения в заданном порядке.

[Источник](https://studio.engine.io/insights/games/meta-gaming/mushroom-madness?range=30d)

## Свечение у рук маскота сохраняет действие за пределами барабанов

*Серия кадров*

Во время вращения справа от сетки персонаж в грибной шляпе держит руки над небольшим фиолетовым светом. На барабане в это время мелькает 700×, а справа внизу виден квадрат остановки. На последующем кадре 700× исчезло, кнопка вновь показывает круговую стрелку. Зато у рук и лица маскота уже разлилось яркое зелёное сияние. В показанном кадре число 700× было надписью на движущемся символе.

[свет у рук, движущийся 700× и STOP · окно съёмки 61,3–62,1 с от начала этого сеанса · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `d730d52645bf2ee69138`

[зелёная вспышка у маскота и стрелка SPIN · окно съёмки 69,7–70,9 с от начала этого сеанса · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `cb4885e9c7466a0a2b2e`

[Источник](https://meta-gaming.live.engine.io/mushroom-madness/v24/)

## Публичный повтор максимального выигрыша · base

*Источник повтора*

На карточке Mushroom Madness кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 77038 в режиме base, клиент v24, версия математики 27. Кнопка вернула для этого исхода максимум 50 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://meta-gaming.live.stake-engine.com/mushroom-madness/v24/?replay=true&game=019f7741-e53b-7eeb-b56c-d1862253dfe6&version=27&mode=base&event=77038&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/mushroom-madness/)

## Одна сборка доводит грибной барабан до ×9 999

*Данные повтора*

Пять скаттеров дают десять вращений. В первом два барабана становятся Wild и получают по ×12. После третьего у обоих уже ×14. В четвёртом появляется ещё один Wild-барабан, приземляются две монеты и функция Madness Boost обновляет три позиции барабанов. В конце у трёх активных барабанов стоят ×31, ×9 999 и ×26. В записи есть только четыре вращения, потому что четвёртое уже доводит исход до 50 000×. Для разбора этого скачка важны значения до и после одного вращения.

Итог раунда 77038 — 50 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019f7741-e53b-7eeb-b56c-d1862253dfe6/27/base/77038)

[Источник](https://meta-gaming.live.stake-engine.com/mushroom-madness/v24/?replay=true&game=019f7741-e53b-7eeb-b56c-d1862253dfe6&version=27&mode=base&event=77038&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/mushroom-madness/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `base`, версия математики 27, ID исхода 77038. В ответе Engine указан множитель выплаты 50000×. Множитель стоимости режима 1×. В списке состояния 7 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 2 | Запуск или шаг бонуса | `freespinTrigger` | — |
| 7 | Завершение расчёта | `finalWin` | множитель = 5000000, уровень выплаты = 4 |

По порядку первого появления типы событий шли так: `reveal` → `freespinTrigger` → `freeSpin` (4×) → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=175`

[Читать последовательность · 7 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `831626285554fbdc57a5`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `08dadfbb991180afc67b`

[Открыть этот повтор в официальном клиенте](https://meta-gaming.live.stake-engine.com/mushroom-madness/v24/?replay=true&game=019f7741-e53b-7eeb-b56c-d1862253dfe6&version=27&mode=base&event=77038&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019f7741-e53b-7eeb-b56c-d1862253dfe6/27/base/77038)

## Гриб-волшебник и облако магии · иллюстрация издателя

*Обложка*

Фиолетовые и зелёные вспышки окружают фигуру в шляпке гриба. Жест руки направлен к одному клубку магии; остальные шляпки и деревья мельче внутри панорамы. Рука оказывается удобным началом визуальной траектории.

[Опубликованная иллюстрация · Engine Insights · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `869e2381d6130bfd5653`

[Источник](https://studio.engine.io/api/asset/image/01a17c95-1405-7df2-952c-b557f81cdcf1)

## Шкала риска остаётся у каждой карточки при прокрутке

*Серия кадров*

В Mushroom Madness у четырёх видимых карточек над ценой есть короткая шкала VOLATILITY. Кнопки ACTIVATE голубые, прямая покупка SUPER BONUS помечена розовой BUY. Баланс $996.10 и ставка $1.00 вынесены под весь ряд. Чтобы сравнить карточки при разной ширине экрана, посмотри, остаются ли видимыми цвет кнопки и шкала у обеих соседних позиций.

[132.03–133.16 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `f72daf400c7fd0d565b8`

[Источник](https://meta-gaming.live.engine.io/mushroom-madness/v24/)

## Грибной герой повторяется по краю и внутри поля

*Серия кадров*

Справа от поля стоит герой в красной шляпке, над барабанами нависают большие грибы. В клетках встречаются небольшие шляпки и зелёные флаконы. Стартовый длинный WILD в центре с яркой зелёной подписью отличается от крупной фигуры справа границами своей колонны. В своём оформлении проверь край поля на двух кадрах, с высоким WILD и без него.

[46.56–47.75 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `e7b6aad2ce951d9d0f8d`

[11.89–13.14 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `cb4885e9c7466a0a2b2e`

[Источник](https://meta-gaming.live.engine.io/mushroom-madness/v24/)

## Подтверждение на телефоне повторяет область выбранной карточки

*Серия кадров*

Вертикальное подтверждение 5X FEATURE CHANCE поверх общего меню повторяет крупную картинку корзины BONUS и 5X. Под ней коротко объяснено усиление вероятности на каждый спин, внизу отдельная зелёная CONFIRM. Строка баланса и ставки остаётся видна ниже затемнённой карточки. Проверь, различает ли игрок подтверждение и кнопку активации под ним, когда обе находятся на одной вертикальной линии.

[132.03–133.16 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `f72daf400c7fd0d565b8`

[157.51–158.16 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `d45d90942acc02ad0d9d`

[Источник](https://meta-gaming.live.engine.io/mushroom-madness/v24/)

## Сигнал линии приходит после серии звуков остановки

*Журнал демо*

В четырёх обычных спинах Mushroom Madness первые вызовы stop.ogg зарегистрированы через 2,832–3,139 с после spin-button.ogg. Только в четвёртом из этих спинов сервер вернул выплату, и после последнего stop.ogg через 1,179 с был вызван win-line.ogg. Для своей озвучки отдельно проверь слышимый интервал перед подтверждением выигрыша и интервалы между соседними остановками. Журнал отмечает вызовы AudioBufferSourceNode.start по часам страницы. Для измерения слышимого начала и оценки громкости нужен звуковой сигнал.

[Журнал вызовов звуковых файлов с относительным временем · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) · `8ecaa0649c483ef235ef`

[Источник](https://meta-gaming.live.engine.io/mushroom-madness/v24/)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 30. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 4 демораунда(ов).

[Кадр сеанса · 3.11–3.16 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `36449c7e1732da21318e`

[Кадр сеанса · 12.03–12.62 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `e0147c76006b0cc49d3b`

[Кадр сеанса · 16.19–16.30 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `77c2f29beea43cebb170`

[Кадр сеанса · 18.92–20.36 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `d5e84ce7dcd29fdf7ec4`

[Кадр сеанса · 26.34–27.56 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `e928f4ba111aeb7e8be2`

[Кадр сеанса · 34.02–35.25 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `8b7190ddeda39007ccd5`

[Кадр сеанса · 39.44–40.09 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `53f4f2d420323636d457`

[Кадр сеанса · 44.69–45.39 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `1f7d33aef56dd0b95c6b`

[Кадр сеанса · 46.56–47.75 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `e7b6aad2ce951d9d0f8d`

[Кадр сеанса · 50.03–50.73 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `53d15816cb48f9a35e07`

[После ввода спина · 1.75–2.47 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `a4b1813e769ca16625f4`

[После ввода спина · 3.53–4.28 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `d730d52645bf2ee69138`

[После ввода спина · 6.06–7.70 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `08384f666cc2c952ad6a`

[После ввода спина · 11.89–13.14 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `cb4885e9c7466a0a2b2e`

[Кадр сеанса · 75.61–76.88 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `9dbc485b2d78925c4ae0`

[Кадр сеанса · 77.94–79.16 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `3f252d331197c24ca7f1`

[Кадр сеанса · 80.91–82.30 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `ee04e39c222d24e2cbd6`

[Кадр сеанса · 84.69–86.30 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `7827d9b4a3db7b078a3f`

[Кадр сеанса · 88.08–89.22 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `bec349477dab2392ea3a`

[Кадр сеанса · 90.42–91.70 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `bcc1341c58ebaa8b8693`

[Кадр сеанса · 93.38–94.16 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `be442e91cd8626a30893`

[Кадр сеанса · 97.12–97.72 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `828b40b28374ab553eca`

[Кадр сеанса · 101.11–101.86 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `65f2b64db43593f182c9`

[Кадр сеанса · 102.88–103.62 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `50a47c83474847a83ee7`

[Кадр сеанса · 105.34–106.50 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `15f0af3bb7de106113cb`

[Кадр сеанса · 110.02–111.36 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `f0762e1baafebae6d813`

[Кадр сеанса · 114.89–116.03 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `19e421e49b8c733a49df`

[Кадр сеанса · 124.33–125.44 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `d2610855517920d05dbb`

[Кадр сеанса · 132.03–133.16 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `f72daf400c7fd0d565b8`

[Кадр сеанса · 140.89–141.72 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `3968bb3d63fe2b8cc286`

[Источник](https://meta-gaming.live.engine.io/mushroom-madness/v24/)

## Компоновка интерфейса при смене ориентации

*Серия кадров*

В завершение того же демосеанса окно браузера последовательно изменено до 390×844 и 844×390. Кадры позволяют сравнить область поля, размер кнопок и положение панели в состоянии, в котором находилась игра. Ввод с сенсорного экрана в этом сеансе не проверялся.

[Портретное окно · 390×844 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `d45d90942acc02ad0d9d`

[Альбомное окно · 844×390 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `a1f517337509011cdb20`

[Источник](https://meta-gaming.live.engine.io/mushroom-madness/v24/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `reveal` → `finalWin`.
- Ответ 2, нулевая выплата. `reveal` → `finalWin`.
- Ответ 3, нулевая выплата. `reveal` → `finalWin`.
- Ответ 4, есть выплата. `reveal` → `wins` → `finalWin`.

[Источник](https://meta-gaming.live.engine.io/mushroom-madness/v24/)

## Движение до ввода · сравнение кадров

*Серия кадров*

От окончания первого захвата до начала второго прошло 2,28 с. При делении экрана на девять зон больше всего изменившихся пикселей оказалось справа посередине. Изменения выше порога затронули около 8,9% уменьшенного кадра. Слева и посередине показаны исходные состояния, справа изменения выделены тёплым цветом. Между захватами не подавалась команда спина, наведения или нажатия. Причину движения можно уточнить по видео.

[Два состояния до спина и карта различий · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `170dcb425692cddfaff9`

[Источник](https://meta-gaming.live.engine.io/mushroom-madness/v24/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `3d88dda2db82fa333e84`

[Источник](https://meta-gaming.live.engine.io/mushroom-madness/v24/)

## Базовый спин 2 без выплаты · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Базовый спин 2 без выплаты · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `c564141ba7e81beec733`

[Источник](https://meta-gaming.live.engine.io/mushroom-madness/v24/)

## Базовый спин 3 без выплаты · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Базовый спин 3 без выплаты · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `7903645fcc6e25fbdd06`

[Источник](https://meta-gaming.live.engine.io/mushroom-madness/v24/)

## Базовый спин 4 с выплатой · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Базовый спин 4 с выплатой · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `7bc103062f7012b7fa8b`

[Источник](https://meta-gaming.live.engine.io/mushroom-madness/v24/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 58 с от открытия.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/04ba79ae3d0bff36459b.webm)

[Источник](https://meta-gaming.live.engine.io/mushroom-madness/v24/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 6,4 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 4,3 с от начала аудиозаписи (-17,2 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 60–250 Гц (71% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/0d5f778f3c5637167e1e.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `c51c2b5d4cd16e0b9281`

[Источник](https://meta-gaming.live.engine.io/mushroom-madness/v24/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.578 с | `spin-button.ogg` | — |
| 3.717 с | `stop.ogg` | — |
| 4.827 с | `stop.ogg` | — |
| 4.834 с | `stop.ogg` | — |
| 4.851 с | `stop.ogg` | — |
| 4.870 с | `stop.ogg` | — |

[Источник](https://meta-gaming.live.engine.io/mushroom-madness/v24/)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v24. Адрес ведёт к фиксированному исходу 77038 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. В этом сеансе были технические паузы из-за нагрузки компьютера. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 39 · `references/replay-scenes/183/Кадры.html`

[Окно повтора · 3,98 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `44b9b26e18783ee7fc48`

[Окно повтора · 17,06 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `f444d53502111cdf8d68`

[Окно повтора · 19,05 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `7638c52b51a6ae36177a`

[Окно повтора · 145,92 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `094a8b167ff80c64194a`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/7e23525f711daf01a597.webm)

[Источник](https://meta-gaming.live.stake-engine.com/mushroom-madness/v24/?replay=true&game=019f7741-e53b-7eeb-b56c-d1862253dfe6&version=27&mode=base&event=77038&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Три гриба предъявляют три отдельных правила перед лесной сценой

*Кадры публичного повтора*

На вступительной странице роль карточек выполняют три гриба со шляпками и ножками. Слева показано, что расширяющийся WILD собирает множители монет. Средний гриб сообщает о бонусе за 3+ скаттера и Mystery Bonus за пять. Справа указаны 50 000×. Затем открывается сводка конкретного повтора, где до последнего кадра видна кнопка START REPLAY. Спин не начался. Эти два экрана позволяют проверить, понятно ли различие между общим максимумом игры и заявленным исходом конкретного раунда.

[Кадр повтора · 38,92 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `77cead578b0ce082ed10`

[Кадр повтора · 136,89 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `313a0d5656acd29a8f28`

[Кадр повтора · 160,64 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `2cbe109b59b59ee7244f`

[Кадр повтора · 302,53 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `c995fd27420cb6516f91`

[Источник](https://meta-gaming.live.stake-engine.com/mushroom-madness/v24/?replay=true&game=019f7741-e53b-7eeb-b56c-d1862253dfe6&version=27&mode=base&event=77038&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Грибовар шевелится за открытым окном

*Кадры публичного повтора*

Справа от неподвижной карточки REPLAY у героя ложка в котле с фиолетовой жидкостью. На следующем кадре цветное облако закрывает котёл и нижнюю часть его лица; затем облако рассеивается, гриб уже наклонил шляпку иначе и улыбается. Этот жест можно увидеть до запуска игрового действия. При проверке своей пасхалки сначала сними такой отрывок без нажатий по герою, чтобы выделить естественный цикл.

[Кадр повтора · 160,64 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `2cbe109b59b59ee7244f`

[Кадр повтора · 169,53 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `d61d170dfed03e51a6a3`

[Кадр повтора · 178,55 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `e52cfb67305856eef248`

[Источник](https://meta-gaming.live.stake-engine.com/mushroom-madness/v24/?replay=true&game=019f7741-e53b-7eeb-b56c-d1862253dfe6&version=27&mode=base&event=77038&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Второй просмотр опубликованного исхода

*Кадры публичного повтора*

Запись окна официального клиента v24. Адрес ведёт к фиксированному исходу 77038 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 39 · `references/replay-scenes/183-b/Кадры.html`

[Окно повтора · 4,53 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `928b87dd9ed7f559ea6b`

[Окно повтора · 227,75 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `1b68f3e95b8f249254f2`

[Окно повтора · 268,06 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `d5a0522db48395ce4608`

[Окно повтора · 314,97 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `44043023eebf090551e4`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/14290850bbff331741c5.webm)

[Источник](https://meta-gaming.live.stake-engine.com/mushroom-madness/v24/?replay=true&game=019f7741-e53b-7eeb-b56c-d1862253dfe6&version=27&mode=base&event=77038&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Пять золотых BONUS остаются видны перед сменой палитры леса

*Кадры публичного повтора*

При появлении первых трёх табличек правая часть доски ещё меняется. Фиолетовые вспышки тянутся по краям четвёртой колонки и отражаются вокруг котла у героя. На следующем кадре уже пять ярких BONUS; правый герой держит зелёный пузырёк. Затем экран закрывает фиолетовая вспышка, у нижней кромки видно PRESS TO CONTINUE. При возврате поля тёплые зелёные кроны базы сменяются синими и бирюзовыми грибами, справа сохраняется знакомый герой и появляется счётчик. Для своей сцены проверь, различимы ли количество скаттеров и общая смена режима в разные моменты.

[Кадр повтора · 227,75 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `1b68f3e95b8f249254f2`

[Кадр повтора · 234,81 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `c1d314e92b32ff4eaf0f`

[Кадр повтора · 241,34 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `f771058bd69a4fc085f0`

[Кадр повтора · 249,08 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `1680d16f70129f6b5c10`

[Источник](https://meta-gaming.live.stake-engine.com/mushroom-madness/v24/?replay=true&game=019f7741-e53b-7eeb-b56c-d1862253dfe6&version=27&mode=base&event=77038&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Маскот на краю поля и высокий WILD одеты одинаково, но у них разные задачи

*Кадры публичного повтора*

Слева и в третьем столбце на всю высоту встают грибные маги с такими же шляпами и котлами, как у персонажа справа. На их шляпах читается 12×, под котлами — WILD; при 9 SPINS LEFT над варевом закручиваются зелёные и розовые кольца. После EPIC WIN 264.00 и появления 8 SPINS LEFT обе фигуры с 12× занимают прежние колонки, соседние символы уже сменились. У отдельного персонажа справа по-прежнему пузырёк без множителя. Этот пример подходит для проверки, различимы ли функции двух похожих фигур по месту, числу и подписи.

[Кадр повтора · 249,08 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `1680d16f70129f6b5c10`

[Кадр повтора · 256,19 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `bc1925b1aca4bc58830c`

[Кадр повтора · 275,80 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `d0c457dd48d9e1c884a2`

[Кадр повтора · 282,92 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `0166dab749c31292d921`

[Источник](https://meta-gaming.live.stake-engine.com/mushroom-madness/v24/?replay=true&game=019f7741-e53b-7eeb-b56c-d1862253dfe6&version=27&mode=base&event=77038&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Монета 2× прибавляет по два к двум закреплённым магам

*Кадры публичного повтора*

Сначала на шляпах обоих WILD видно 12×. На 7 SPINS LEFT справа от второго появляется монета 2×, внизу прежние $336.00. На следующем титре у обеих фигур уже 14×. Действие двух разных выплат можно дополнительно отличить по обрамлению: у голубого MEGA WIN 72.00 по бокам два высоких гриба, у розового EPIC WIN в последнем кадре — свечи и фиолетовая пара грибов. В финальном кадре этой записи отсчёт достигает 600.56 при общем $1,019.20; сам бонус ещё продолжается. Для своей монеты проверь, увидит ли зритель именно переход 12→14 на каждом символе и отличие текущей суммы от накопленной.

[Кадр повтора · 275,80 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `d0c457dd48d9e1c884a2`

[Кадр повтора · 298,34 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `b4c5c7e08c685095f815`

[Кадр повтора · 306,08 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `e7866e4ad57e29b70ed1`

[Кадр повтора · 322,14 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `9a5aa7257cfa30452f71`

[Источник](https://meta-gaming.live.stake-engine.com/mushroom-madness/v24/?replay=true&game=019f7741-e53b-7eeb-b56c-d1862253dfe6&version=27&mode=base&event=77038&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `e7866e4ad57e29b70ed1`

[Источник](https://meta-gaming.live.stake-engine.com/mushroom-madness/v24/?replay=true&game=019f7741-e53b-7eeb-b56c-d1862253dfe6&version=27&mode=base&event=77038&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 11, именованных клипов — 40. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| symbols.json · land · `Анимации.html#game=175&q=symbols.json+land` | Последний ключ 0,6667 с | Кости `mdn-mushroom`, `mdn-bubble`, `mdn-bubble10`, `mdn-bubble16`. |
| character.json · explode · `Анимации.html#game=175&q=character.json+explode` | Последний ключ 1,6667 с | Кости `ch_mouth`, `fx-bubble-pop_00`, `fx-explode`, `fx-explode2`. |
| transition.json · animation · `Анимации.html#game=175&q=transition.json+animation` | Последний ключ 2 с | Кости `fx-skull`, `fx-skull2`, `fx-skull3`, `fx-smoke-transition`. |
| MetaGaming.json · animation · `Анимации.html#game=175&q=MetaGaming.json+animation` | Последний ключ 4,3667 с | Кости `bar1`, `bone5`, `building`, `core`. |
| bg.json · animation · `Анимации.html#game=175&q=bg.json+animation` | Последний ключ 4 с | Кости `bonus_palm`, `bonus_palm2`, `bonus_palm3`, `bonus_palm4`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=175`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

В центре гриба с лицом виден 1000×, ниже расположен большой фиолетовый WILD. Грибной персонаж стоит за рамой справа на отдельном постаменте.

Вводные карты имеют форму грибов. На первой сравниваются номинал и wild, на второй условие через Bonus, на последней максимальная сумма.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/mushroom-madness/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/07/metagaming-mushroom-madness-slot-game-preview.webp)

[Mushroom Madness · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `9a8e422ce28f79a9aba3`

[Источник](https://bonustiime.com/slots/all-slots/mushroom-madness/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/07/metagaming-mushroom-madness-bonus-buy.webp)

[Mushroom Madness · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `d0b5df38f5e437709ac1`

[Источник](https://bonustiime.com/slots/all-slots/mushroom-madness/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/07/metagaming-mushroom-madness-intro-screen.webp)

[Mushroom Madness · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `bcf101fb26e2881e2756`

[Источник](https://bonustiime.com/slots/all-slots/mushroom-madness/)

## Выигрышные экраны и счёт · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `countup.ogg`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://meta-gaming.live.engine.io/mushroom-madness/v24/)

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `bonus-open.ogg`, `smoke-transition.ogg`, `trigger-1.ogg`, `trigger-2.ogg`, `trigger-3.ogg`, `trigger-4.ogg`, `trigger-5.ogg`, `free-spins-triggered.ogg`, `MetaGaming.atlas`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://meta-gaming.live.engine.io/mushroom-madness/v24/)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `stop.ogg`, `particles-travel.ogg`, `wild-hit.ogg`, `wild-expand.ogg`, `mushroom-particles.ogg`, `anticipation.ogg`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://meta-gaming.live.engine.io/mushroom-madness/v24/)

## Звуковые сигналы · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `click.ogg`, `bet-tick.ogg`, `close.ogg`, `confirm.ogg`, `spin-button.ogg`, `coin-land.ogg`, `multiplier-combined.ogg`, `multiplier-individual.ogg`, `potion-explode.ogg`, `madness-expands.ogg`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://meta-gaming.live.engine.io/mushroom-madness/v24/)

## Показатели Engine Insights

*Справка*

Оборот 2 655 910 USD · игроков 5 290 · ставок 854 327 · RTP 96.70% · дата релиза по данным Engine 2026-07-25.

[Источник](https://studio.engine.io/insights/games/meta-gaming/mushroom-madness?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Серия кадров · Справка · Данные повтора · Кадры публичного повтора · Опубликованный кадр |
| Символы и их движение | Справка · Серия кадров · Данные повтора · Журнал демо · Кадры публичного повтора · Настройки клиента |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора · Журнал демо · Кадры демо · Кадры публичного повтора · Настройки клиента |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Серия кадров · Кадры публичного повтора · Опубликованный кадр |
| Вход в бонус | Серия кадров · Кадры публичного повтора · Настройки клиента |
| Бонусная игра | Данные публичного повтора · Журнал демо · Кадры публичного повтора · Настройки клиента |
| Выход и зачисление | Настройки клиента |
| Маскот и взаимодействия | Серия кадров · Кадры публичного повтора |
| Задний план и эффекты | Серия кадров · Кадры публичного повтора · Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Журнал демо · Запись демо · Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `53734bd8d64a886dd891`

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `e7b6aad2ce951d9d0f8d` | `references/observed/183/field.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `d730d52645bf2ee69138` | `references/observed/183/spin-b.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `cb4885e9c7466a0a2b2e` | `references/observed/183/spin-d.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `831626285554fbdc57a5` | `references/replays/175.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `08dadfbb991180afc67b` | `references/replays/175.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `869e2381d6130bfd5653` | `references/studio-media/183-0.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `f72daf400c7fd0d565b8` | `references/observed/183/panel-3.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `d45d90942acc02ad0d9d` | `references/observed/183/layout-portrait.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `8ecaa0649c483ef235ef` | `references/studio-media/audio-calls-183.json` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `36449c7e1732da21318e` | `references/observed/183/launch-initial.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `e0147c76006b0cc49d3b` | `references/observed/183/opening.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `77c2f29beea43cebb170` | `references/observed/183/entry-1.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `d5e84ce7dcd29fdf7ec4` | `references/observed/183/entry-2.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `e928f4ba111aeb7e8be2` | `references/observed/183/entry-3.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `8b7190ddeda39007ccd5` | `references/observed/183/entry-4.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `53f4f2d420323636d457` | `references/observed/183/entry-5.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `1f7d33aef56dd0b95c6b` | `references/observed/183/entry-6.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `53d15816cb48f9a35e07` | `references/observed/183/idle-b.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `a4b1813e769ca16625f4` | `references/observed/183/spin-a.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `08384f666cc2c952ad6a` | `references/observed/183/spin-c.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `9dbc485b2d78925c4ae0` | `references/observed/183/base-repeat-2-1.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `3f252d331197c24ca7f1` | `references/observed/183/base-repeat-2-2.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `ee04e39c222d24e2cbd6` | `references/observed/183/base-repeat-2-3.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `7827d9b4a3db7b078a3f` | `references/observed/183/base-repeat-2-4.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `bec349477dab2392ea3a` | `references/observed/183/base-repeat-3-1.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `bcc1341c58ebaa8b8693` | `references/observed/183/base-repeat-3-2.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `be442e91cd8626a30893` | `references/observed/183/base-repeat-3-3.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `828b40b28374ab553eca` | `references/observed/183/base-repeat-3-4.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `65f2b64db43593f182c9` | `references/observed/183/base-repeat-4-1.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `50a47c83474847a83ee7` | `references/observed/183/base-repeat-4-2.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `15f0af3bb7de106113cb` | `references/observed/183/base-repeat-4-3.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `f0762e1baafebae6d813` | `references/observed/183/base-repeat-4-4.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `19e421e49b8c733a49df` | `references/observed/183/panel-1.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `d2610855517920d05dbb` | `references/observed/183/panel-2.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `3968bb3d63fe2b8cc286` | `references/observed/183/buy-choice.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `a1f517337509011cdb20` | `references/observed/183/layout-landscape.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `170dcb425692cddfaff9` | `references/observed/183/idle-motion.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `3d88dda2db82fa333e84` | `references/observed/183/spin-sequence.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `c564141ba7e81beec733` | `references/observed/183/base-repeat-2.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `7903645fcc6e25fbdd06` | `references/observed/183/base-repeat-3.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `7bc103062f7012b7fa8b` | `references/observed/183/base-repeat-4.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `04ba79ae3d0bff36459b` | `references/observed/183/demo.webm` | [04ba79ae3d0bff36459b.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/04ba79ae3d0bff36459b.webm) |
| `0d5f778f3c5637167e1e` | `references/observed/183/spin.opus` | [0d5f778f3c5637167e1e.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/0d5f778f3c5637167e1e.opus) |
| `c51c2b5d4cd16e0b9281` | `references/observed/183/audio-levels.png` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `860fd8363f5dcac2c304` | `references/replay-scenes/183/Кадры.html` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `44b9b26e18783ee7fc48` | `references/replay-scenes/183/open-0.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `f444d53502111cdf8d68` | `references/replay-scenes/183/open-3.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `7638c52b51a6ae36177a` | `references/replay-scenes/183/open-4.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `094a8b167ff80c64194a` | `references/replay-scenes/183/play-11.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `7e23525f711daf01a597` | `references/replay-scenes/183/replay.webm` | [7e23525f711daf01a597.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/7e23525f711daf01a597.webm) |
| `77cead578b0ce082ed10` | `references/replay-scenes/183/play-0.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `313a0d5656acd29a8f28` | `references/replay-scenes/183/play-10.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `2cbe109b59b59ee7244f` | `references/replay-scenes/183/play-13.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `c995fd27420cb6516f91` | `references/replay-scenes/183/play-32.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `d61d170dfed03e51a6a3` | `references/replay-scenes/183/play-14.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `e52cfb67305856eef248` | `references/replay-scenes/183/play-15.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `e00a802bd2ef27138664` | `references/replay-scenes/183-b/Кадры.html` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `928b87dd9ed7f559ea6b` | `references/replay-scenes/183-b/open-0.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `1b68f3e95b8f249254f2` | `references/replay-scenes/183-b/play-19.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `d5a0522db48395ce4608` | `references/replay-scenes/183-b/play-25.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `44043023eebf090551e4` | `references/replay-scenes/183-b/play-31.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `14290850bbff331741c5` | `references/replay-scenes/183-b/replay.webm` | [14290850bbff331741c5.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/14290850bbff331741c5.webm) |
| `c1d314e92b32ff4eaf0f` | `references/replay-scenes/183-b/play-20.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `f771058bd69a4fc085f0` | `references/replay-scenes/183-b/play-21.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `1680d16f70129f6b5c10` | `references/replay-scenes/183-b/play-22.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `bc1925b1aca4bc58830c` | `references/replay-scenes/183-b/play-23.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `d0c457dd48d9e1c884a2` | `references/replay-scenes/183-b/play-26.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `0166dab749c31292d921` | `references/replay-scenes/183-b/play-27.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `b4c5c7e08c685095f815` | `references/replay-scenes/183-b/play-29.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `e7866e4ad57e29b70ed1` | `references/replay-scenes/183-b/play-30.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `9a5aa7257cfa30452f71` | `references/replay-scenes/183-b/play-32.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `9a8e422ce28f79a9aba3` | `references/published-scenes/meta-gaming--mushroom-madness-1.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `d0b5df38f5e437709ac1` | `references/published-scenes/meta-gaming--mushroom-madness-2.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `bcf101fb26e2881e2756` | `references/published-scenes/meta-gaming--mushroom-madness-3.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `53734bd8d64a886dd891` | `references/production/175-mushroom-madness.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
