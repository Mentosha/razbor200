# Wings Of Valhalla · Valkyrie

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№177 среди слотов, №185 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/valkyrie/wings-of-valhalla?range=30d) · [Демо](https://valkyriestudio.gg/game/wings-of-valhalla)

## Рисовка и читаемость · Живописный фон, Объём и блики

*Серия кадров*

Белые перья на крыльях валькирии отсвечивают голубым от снежного пейзажа. Щит, доспех и шлемы SCATTER объединяет тёплое золото. WILD по соседству выполнены как прямоугольные каменные плиты с резным краем и крупным холодным или красным числом.

[Валькирия меняет положение, два вида значения остаются читаемыми · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `41f57440ae38e265bcc3`

[Источник](https://valkyrie.live.engine.io/wings-of-valhalla/v10/)

## Три числа wild и общий выигрыш за серию

*Серия кадров*

На кадре Wings of Valhalla видны расположенные рядом в верхнем ряду wild ×4, ×15 и ×2, ещё два wild занимают нижний ряд. На панели одновременно стоят выигрыш $3360, ставка $10 и 10/10 FS. Другой кадр показывает отдельный титр MEGA WIN. Эти изображения не устанавливают порядок арифметических операций между wild.

[Источник](https://bonustiime.com/slots/all-slots/wings-of-valhalla/)

## Проверка для своего прототипа

*Гипотеза*

Сравни число на игровом поле, сумму большого выигрыша и итог серии при подготовке собственного титра. Перед затемнением кадра цель должна читаться однозначно: какая сумма будет сейчас считаться и куда она пойдёт после титра.

[Источник](https://bonustiime.com/slots/all-slots/wings-of-valhalla/)

## Публичный повтор максимального выигрыша · base

*Источник повтора*

На карточке Wings Of Valhalla кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 59985 в режиме base, клиент v10, версия математики 20. Кнопка вернула для этого исхода максимум 5 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://valkyrie.live.stake-engine.com/wings-of-valhalla/v10/?replay=true&game=019bcce8-02c1-72e1-9d88-b6a95496777e&version=20&mode=base&event=59985&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/wings-of-valhalla/)

## Две позиции дают продление, а три новых Wild меняют стоимость линий

*Данные повтора*

Три скаттера запускают десять вращений. На раннем этапе закрепляется в том числе GW ×2. До продления комбинация H6 по одной линии получает ×16 и даёт 5 600 внутренних единиц. Затем две позиции прибавляют пять вращений. При очередном закреплении появляются сразу три Wild, включая BW ×5. В следующем расчёте для H6 с той же базой 350 уже есть линия ×60, которая приносит 21 000. Общий результат достигает лимита до исчерпания продлённой серии.

Итог раунда 59985 — 5 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019bcce8-02c1-72e1-9d88-b6a95496777e/20/base/59985)

[Источник](https://valkyrie.live.stake-engine.com/wings-of-valhalla/v10/?replay=true&game=019bcce8-02c1-72e1-9d88-b6a95496777e&version=20&mode=base&event=59985&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/wings-of-valhalla/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `base`, версия математики 20, ID исхода 59985. В ответе Engine указан множитель выплаты 5000×. Множитель стоимости режима 1×. В списке состояния 78 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 4 | Завершение расчёта | `setTotalWin` | amount = 200 |
| 5 | Запуск или шаг бонуса | `freeSpinTrigger` | назначено FS = 10, позиций в списке 3 |
| 60 | Продление | `freeSpinRetrigger` | назначено FS = 15, позиций в списке 2 |
| 78 | Завершение расчёта | `finalWin` | amount = 500000 |

По порядку первого появления типы событий шли так: `reveal` (14×) → `winInfo` (13×) → `setWin` (12×) → `setTotalWin` (14×) → `freeSpinTrigger` → `updateFreeSpin` (13×) → `lockWilds` (7×) → `freeSpinRetrigger` → `wincap` → `freeSpinEnd` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=177`

[Читать последовательность · 78 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `b6dd536d2ca763361705`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `c6f1c2cbcc556544c664`

[Открыть этот повтор в официальном клиенте](https://valkyrie.live.stake-engine.com/wings-of-valhalla/v10/?replay=true&game=019bcce8-02c1-72e1-9d88-b6a95496777e&version=20&mode=base&event=59985&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019bcce8-02c1-72e1-9d88-b6a95496777e/20/base/59985)

## Шлем работает как короткая эмблема · иллюстрация издателя

*Обложка*

На вертикальной плитке показан золотой шлем с двумя крыльями. Лица внутри нет. Крылатая рамка и голубая подсветка связывают эмблему с валькирией на опубликованном игровом кадре, где доступно больше места для полной фигуры.

[Опубликованная иллюстрация · Engine Insights · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `0bb0321aa241da457779`

[Источник](https://studio.engine.io/api/asset/image/019d1cc9-5e67-7ea3-92b6-61bfe9950812)

## Валькирия меняет положение, два вида значения остаются читаемыми

*Серия кадров*

На широком экране женщина со щитом помещается слева от поля в полный рост. В портрете её крылья и верх тела видны над логотипом, все пять столбцов и четыре ряда по-прежнему помещаются в кадр. Множитель написан на самом WILD, выигрыш $1.40 остался в нижнем интерфейсе. Если у героя широкий силуэт, проверь, видны ли на телефоне одновременно его щит, крайние клетки и сумма.

[31.03–31.67 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `41f57440ae38e265bcc3`

[18.22–18.91 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `7299d515f78987168cb3`

[125.95–126.12 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `8460d18fa81eb7330139`

[Источник](https://valkyrie.live.engine.io/wings-of-valhalla/v10/)

## После включения усилителя его цена остаётся рядом с выигрышем

*Серия кадров*

При базовой ставке $1.00 меню различает BONUS ENHANCER за $2.50 и LOCKING WILDS за $100.00. На подтверждении первого предстоит нажать ACTIVATE. Позже на обычном игровом поле в нижнем блоке написано BONUS ENHANCER $2.50, а справа от кнопки спина появился крестик. В своём интерфейсе проверь, можно ли после закрытия магазина назвать активный режим и отличить его цену от выплаты.

[87.41–88.53 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `df9c51d5c460dad7cc71`

[90.39–90.97 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `317640874ff8bd0e96a4`

[18.22–18.91 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `7299d515f78987168cb3`

[Источник](https://valkyrie.live.engine.io/wings-of-valhalla/v10/)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 32. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 5 демораунда(ов).

[Кадр сеанса · 7.45–7.47 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `730e1e3ffd87c1f555b6`

[Кадр сеанса · 14.91–15.53 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `c3bb310f025891795894`

[Кадр сеанса · 19.06–19.66 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `af14a27969c4fb457b33`

[Кадр сеанса · 26.20–26.33 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `c363a596c0eea31932ed`

[Кадр сеанса · 29.75–30.34 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `bfb9cac127a149277ae4`

[Кадр сеанса · 31.03–31.67 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `41f57440ae38e265bcc3`

[Кадр сеанса · 33.92–34.03 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `b9ac8ad8f77ec6a41a04`

[После ввода спина · 0.52–1.19 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `13bbb0b681056dacbfe2`

[После ввода спина · 2.28–2.92 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `8c0b3015afbb29693e44`

[После ввода спина · 4.64–5.28 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `50f34cb3c8907bc12f84`

[После ввода спина · 8.80–9.48 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `2721418ff258dad235f8`

[Кадр сеанса · 50.56–51.22 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `9c4f67b97281a8f975b8`

[Кадр сеанса · 52.31–52.97 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `f1cffdaa57efe0e2d97a`

[Кадр сеанса · 54.77–55.42 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `aea28f6ffe77d5292de1`

[Кадр сеанса · 58.27–58.95 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `04ede4d273f02560f59f`

[Кадр сеанса · 60.62–60.78 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `862aab83a45141647d34`

[Кадр сеанса · 62.41–63.06 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `f6d75819063d9a791d42`

[Кадр сеанса · 64.78–65.47 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `bfc75a3b5cbea366413e`

[Кадр сеанса · 67.81–68.52 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `2fc050d8a2a4f98e12c8`

[Кадр сеанса · 70.72–70.89 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `71fff849b1944dde8dc1`

[Кадр сеанса · 72.52–72.66 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `76197bccd50724f4ed30`

[Кадр сеанса · 74.31–74.97 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `2b876834dc39281e33ea`

[Кадр сеанса · 77.25–77.41 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `ee0d7997ca3fcb92905d`

[Кадр сеанса · 79.05–79.73 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `3e521725bd56b0985976`

[Кадр сеанса · 87.41–88.53 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `df9c51d5c460dad7cc71`

[Кадр сеанса · 90.39–90.97 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `317640874ff8bd0e96a4`

[После подтверждения в демо · 0.50–1.05 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `3dd69aa7ba0ca9ce5262`

[После подтверждения в демо · 3.41–3.47 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `1e34635d4853e8452e9f`

[После подтверждения в демо · 6.94–7.11 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `fa37a76aed85d240e52c`

[После подтверждения в демо · 10.50–10.67 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `e6da447fa15788ce9734`

[После подтверждения в демо · 14.06–14.22 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `4a230c9fa2c6b8db09f7`

[После подтверждения в демо · 18.22–18.91 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `7299d515f78987168cb3`

[Источник](https://valkyrie.live.engine.io/wings-of-valhalla/v10/)

## Компоновка интерфейса при смене ориентации

*Серия кадров*

В завершение того же демосеанса окно браузера последовательно изменено до 390×844 и 844×390. Кадры позволяют сравнить область поля, размер кнопок и положение панели в состоянии, в котором находилась игра. Ввод с сенсорного экрана в этом сеансе не проверялся.

[Портретное окно · 390×844 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `8460d18fa81eb7330139`

[Альбомное окно · 844×390 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `e21c5a63d35f80b28e47`

[Источник](https://valkyrie.live.engine.io/wings-of-valhalla/v10/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `reveal` → `setTotalWin` → `finalWin`.
- Ответ 2, нулевая выплата. `reveal` → `setTotalWin` → `finalWin`.
- Ответ 3, нулевая выплата. `reveal` → `setTotalWin` → `finalWin`.
- Ответ 4, нулевая выплата. `reveal` → `setTotalWin` → `finalWin`.
- Ответ 5, есть выплата. `reveal` → `winInfo` → `setWin` → `setTotalWin` → `finalWin`.

[Источник](https://valkyrie.live.engine.io/wings-of-valhalla/v10/)

## Движение до ввода · сравнение кадров

*Серия кадров*

От окончания первого захвата до начала второго прошло 2,25 с. При делении экрана на девять зон больше всего изменившихся пикселей оказалось слева посередине. Изменения выше порога затронули около 6,2% уменьшенного кадра. Слева и посередине показаны исходные состояния, справа изменения выделены тёплым цветом. Между захватами не подавалась команда спина, наведения или нажатия. Причину движения можно уточнить по видео.

[Два состояния до спина и карта различий · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `453c11a78a49fe954a20`

[Источник](https://valkyrie.live.engine.io/wings-of-valhalla/v10/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `70a6212a2ad7adeac9cd`

[Источник](https://valkyrie.live.engine.io/wings-of-valhalla/v10/)

## Базовый спин 2 без выплаты · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Базовый спин 2 без выплаты · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `5e9c74706302495c54ad`

[Источник](https://valkyrie.live.engine.io/wings-of-valhalla/v10/)

## Базовый спин 3 без выплаты · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Базовый спин 3 без выплаты · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `a5c7cada042f6801b1e2`

[Источник](https://valkyrie.live.engine.io/wings-of-valhalla/v10/)

## Базовый спин 4 без выплаты · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Базовый спин 4 без выплаты · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `18da3dce6992622af857`

[Источник](https://valkyrie.live.engine.io/wings-of-valhalla/v10/)

## После подтверждения режима · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После подтверждения режима · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `c0b1400d336a2085abfa`

[Источник](https://valkyrie.live.engine.io/wings-of-valhalla/v10/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 39 с от открытия. Действие на окне подтверждения отмечено около 93 с.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/3128a88fa764230d031a.webm)

[Источник](https://valkyrie.live.engine.io/wings-of-valhalla/v10/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 6,1 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 2,4 с от начала аудиозаписи (-18,6 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 60–250 Гц (73% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/4b2f04841ebab19de655.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `cbfca648875224a868a0`

[Источник](https://valkyrie.live.engine.io/wings-of-valhalla/v10/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.010 с | `sounds.m4a` | — |
| 2.317 с | `sounds.m4a` | — |
| 2.317 с | `sounds.m4a` | — |
| 2.923 с | `sounds.m4a` | — |
| 2.923 с | `sounds.m4a` | — |
| 2.923 с | `sounds.m4a` | — |

[Источник](https://valkyrie.live.engine.io/wings-of-valhalla/v10/)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v10. Адрес ведёт к фиксированному исходу 59985 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. В этом сеансе были технические паузы из-за нагрузки компьютера. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 41 · `references/replay-scenes/185/Кадры.html`

[Окно повтора · 3,56 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `867f48989146d340e3c5`

[Окно повтора · 97,45 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `e1af6c9713345dc28557`

[Окно повтора · 181,76 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `02280f96e499314f9b0e`

[Окно повтора · 264,89 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `45a6199fed020c79feb9`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/3fb1b79f8ebdade3c0dc.webm)

[Источник](https://valkyrie.live.stake-engine.com/wings-of-valhalla/v10/?replay=true&game=019bcce8-02c1-72e1-9d88-b6a95496777e&version=20&mode=base&event=59985&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Валькирия остаётся слева, когда зимняя ночь сменяется золотой долиной

*Кадры публичного повтора*

Три золотых шлема SCATTER образуют диагональ на малиновом поле. Поверх них разворачивается красное знамя, два копья держат золотые крылья и число 10. У снежных домов ночью горят окна. После PRESS TO CONTINUE тот же персонаж со щитом уже виден на фоне тёплого неба, золотых мостов и дворца; деревянные стойки доски сменены золочёными. Чтобы новый режим узнавался на уменьшенном экране, сравни вид из центра поля и из его краёв сразу после закрытия заставки.

[Кадр повтора · 26,91 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `930936018826f0caccd4`

[Кадр повтора · 37,59 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `adc5fbae6668e73351a8`

[Кадр повтора · 45,81 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `db15ba4880b9f3d1c6bb`

[Кадр повтора · 57,67 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `1c771ad34557d60fb51c`

[Источник](https://valkyrie.live.stake-engine.com/wings-of-valhalla/v10/?replay=true&game=019bcce8-02c1-72e1-9d88-b6a95496777e&version=20&mode=base&event=59985&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Холодный ×10 и золотые ×2, ×4 закрепляют выигрышную группу

*Кадры публичного повтора*

На ходе 2/10 по одной строке стоят синий ×10 WILD и два золотых, ×2 и ×4. Остальные клетки приглушены, рядом с портретом появляется ×16. На 4/10 эта тройка осталась на тех же местах, выше и ниже от неё уже видны два ×3. Обычные молоты и буквы вокруг успели смениться. Для своего закрепляющегося wild проверь одну пару стоп-кадров с одинаковыми координатами; по цвету, форме и цифре должно быть понятно, что осталось и что добавилось.

[Кадр повтора · 57,67 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `1c771ad34557d60fb51c`

[Кадр повтора · 91,52 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `a64a40fe4246b09cca57`

[Кадр повтора · 110,08 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `225ccfdb2c58e3fee2da`

[Источник](https://valkyrie.live.stake-engine.com/wings-of-valhalla/v10/?replay=true&game=019bcce8-02c1-72e1-9d88-b6a95496777e&version=20&mode=base&event=59985&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Количество линий остаётся поверх ярких wild

*Кадры публичного повтора*

На 7/10 восемь синих и золотых wild образовали почти сплошной блок в нижней части доски, слева в панели WIN $503.50. На 8/10 при подсветке группы на ней видны 87.00 и 5 LINES. Для контрольного снимка проверь оба числа при максимальной яркости wild: в этом кадре светлые буквы с тёмным краем наложены прямо на золотой рисунок. Последний кадр всё ещё показывает 8/10 и $579.00 в поле WIN; финал всего повтора не снят.

[Кадр повтора · 239,38 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `a04fa9b77004eddf99fe`

[Кадр повтора · 258,36 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `4506f96364cde35b4b44`

[Кадр повтора · 264,89 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `45a6199fed020c79feb9`

[Источник](https://valkyrie.live.stake-engine.com/wings-of-valhalla/v10/?replay=true&game=019bcce8-02c1-72e1-9d88-b6a95496777e&version=20&mode=base&event=59985&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `45a6199fed020c79feb9`

[Источник](https://valkyrie.live.stake-engine.com/wings-of-valhalla/v10/?replay=true&game=019bcce8-02c1-72e1-9d88-b6a95496777e&version=20&mode=base&event=59985&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 19, именованных клипов — 68. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| intro_outro.json · intro · `Анимации.html#game=177&q=intro_outro.json+intro` | Последний ключ 2 с | Кости `shrp`, `outro_right_spear`, `outro_right_spear2`, `outro_right_flag_part`. |
| scatter.json · hit · `Анимации.html#game=177&q=scatter.json+hit` | Последний ключ 1 с | Кости `helment`, `3d`, `3dl`, `3dr`. |
| h1.json · hit · `Анимации.html#game=177&q=h1.json+hit` | Последний ключ 1 с | Кости `mian3`, `mian5`, `mian6`, `mian7`. |
| popups.json · bigwin_in · `Анимации.html#game=177&q=popups.json+bigwin_in` | Последний ключ 0,8333 с | Кости `axes`, `bgaxe2`, `bgaxe1`, `bigwin`. |
| character.json · idle · `Анимации.html#game=177&q=character.json+idle` | Последний ключ 2 с | Кости `valkyrie`, `valkyrie_vskirt3`, `valkyrie_vskirt4`, `valkyrie_vskirt5`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=177`

## Записи игровых трансляций

*Ссылка на запись*

Отдельные ролики в подборке Valkyrie Studio. У каждого есть собственная страница просмотра. Время в подписи относится ко всему фрагменту трансляции.

[Эпизод 1 · tokyogambling · 75 с](https://cliprally.com/clips/b05f8739-9bfb-4996-8125-0d15c851fece)

[Эпизод 2 · tokyogambling · 75 с](https://cliprally.com/clips/8dff8fe6-c068-4819-9331-639d78ca4de7)

[Источник](https://cliprally.com/games/wings-of-valhalla)

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Крылатая воительница стоит слева от пяти барабанов. На верхней строке нескольких барабанов WILD несёт множители на золотом или голубом фоне.

При Mega Win заголовок встаёт поверх затемнённого поля, а 627,82 находится крупно ниже в отдельной строке. Это два снятых состояния, длительность смены неизвестна.

Опубликованные изображения самой игры из галереи BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны. Текущий ранг сверяется отдельно в Engine Insights.

[Источник](https://bonustiime.com/slots/all-slots/wings-of-valhalla/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/03/Wings-of-Valhalla-slot-feature-sticky-wild-multiplier.webp)

[Wings Of Valhalla · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `b8c8f489eb2125bf5222`

[Источник](https://bonustiime.com/slots/all-slots/wings-of-valhalla/)

## Экран выигрыша · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/03/Wings-of-Valhalla-slot-big-win.webp)

[Wings Of Valhalla · экран выигрыша · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `4d57b03a0ef5d827ad42`

[Источник](https://bonustiime.com/slots/all-slots/wings-of-valhalla/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/03/Wings-of-Valhalla-slot-bonus-buy.webp)

[Wings Of Valhalla · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `3e43678c942f7d0d5ac2`

[Источник](https://bonustiime.com/slots/all-slots/wings-of-valhalla/)

## Показатели Engine Insights

*Справка*

Оборот 2 625 681 USD · игроков 1 827 · ставок 1 665 032 · RTP 97.80% · дата релиза по данным Engine 2026-03-14.

[Источник](https://studio.engine.io/insights/games/valkyrie/wings-of-valhalla?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Отдельного разбора пока нет |
| Поле, рисовка и нижняя панель | Серия кадров · Кадры публичного повтора · Опубликованный кадр |
| Символы и их движение | Серия кадров · Данные повтора · Кадры публичного повтора |
| Выигрыш и крупные суммы | Серия кадров · Источник повтора · Данные повтора · Данные публичного повтора · Журнал демо · Кадры демо · Кадры публичного повтора · Опубликованный кадр |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Серия кадров · Кадры демо · Опубликованный кадр |
| Вход в бонус | Кадры демо · Кадры публичного повтора |
| Бонусная игра | Данные публичного повтора · Кадры публичного повтора |
| Выход и зачисление | Отдельного разбора пока нет |
| Маскот и взаимодействия | Серия кадров · Кадры публичного повтора |
| Задний план и эффекты | Серия кадров · Кадры публичного повтора |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Запись демо · Журнал демо |

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `41f57440ae38e265bcc3` | `references/observed/185/field.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `b6dd536d2ca763361705` | `references/replays/177.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `c6f1c2cbcc556544c664` | `references/replays/177.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `0bb0321aa241da457779` | `references/studio-media/185-0.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `7299d515f78987168cb3` | `references/observed/185/feature-6.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `8460d18fa81eb7330139` | `references/observed/185/layout-portrait.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `df9c51d5c460dad7cc71` | `references/observed/185/panel-1.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `317640874ff8bd0e96a4` | `references/observed/185/buy-choice.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `730e1e3ffd87c1f555b6` | `references/observed/185/launch-initial.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `c3bb310f025891795894` | `references/observed/185/opening.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `af14a27969c4fb457b33` | `references/observed/185/entry-1.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `c363a596c0eea31932ed` | `references/observed/185/entry-2.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `bfb9cac127a149277ae4` | `references/observed/185/entry-3.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `b9ac8ad8f77ec6a41a04` | `references/observed/185/idle-b.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `13bbb0b681056dacbfe2` | `references/observed/185/spin-a.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `8c0b3015afbb29693e44` | `references/observed/185/spin-b.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `50f34cb3c8907bc12f84` | `references/observed/185/spin-c.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `2721418ff258dad235f8` | `references/observed/185/spin-d.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `9c4f67b97281a8f975b8` | `references/observed/185/base-repeat-2-1.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `f1cffdaa57efe0e2d97a` | `references/observed/185/base-repeat-2-2.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `aea28f6ffe77d5292de1` | `references/observed/185/base-repeat-2-3.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `04ede4d273f02560f59f` | `references/observed/185/base-repeat-2-4.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `862aab83a45141647d34` | `references/observed/185/base-repeat-3-1.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `f6d75819063d9a791d42` | `references/observed/185/base-repeat-3-2.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `bfc75a3b5cbea366413e` | `references/observed/185/base-repeat-3-3.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `2fc050d8a2a4f98e12c8` | `references/observed/185/base-repeat-3-4.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `71fff849b1944dde8dc1` | `references/observed/185/base-repeat-4-1.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `76197bccd50724f4ed30` | `references/observed/185/base-repeat-4-2.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `2b876834dc39281e33ea` | `references/observed/185/base-repeat-4-3.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `ee0d7997ca3fcb92905d` | `references/observed/185/base-repeat-4-4.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `3e521725bd56b0985976` | `references/observed/185/controls-attempt.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `3dd69aa7ba0ca9ce5262` | `references/observed/185/feature-1.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `1e34635d4853e8452e9f` | `references/observed/185/feature-2.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `fa37a76aed85d240e52c` | `references/observed/185/feature-3.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `e6da447fa15788ce9734` | `references/observed/185/feature-4.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `4a230c9fa2c6b8db09f7` | `references/observed/185/feature-5.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `e21c5a63d35f80b28e47` | `references/observed/185/layout-landscape.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `453c11a78a49fe954a20` | `references/observed/185/idle-motion.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `70a6212a2ad7adeac9cd` | `references/observed/185/spin-sequence.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `5e9c74706302495c54ad` | `references/observed/185/base-repeat-2.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `a5c7cada042f6801b1e2` | `references/observed/185/base-repeat-3.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `18da3dce6992622af857` | `references/observed/185/base-repeat-4.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `c0b1400d336a2085abfa` | `references/observed/185/feature-sequence.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `3128a88fa764230d031a` | `references/observed/185/demo.webm` | [3128a88fa764230d031a.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/3128a88fa764230d031a.webm) |
| `4b2f04841ebab19de655` | `references/observed/185/spin.opus` | [4b2f04841ebab19de655.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/4b2f04841ebab19de655.opus) |
| `cbfca648875224a868a0` | `references/observed/185/audio-levels.png` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `22bbc788023471eb0ce4` | `references/replay-scenes/185/Кадры.html` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `867f48989146d340e3c5` | `references/replay-scenes/185/open-0.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `e1af6c9713345dc28557` | `references/replay-scenes/185/play-8.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `02280f96e499314f9b0e` | `references/replay-scenes/185/play-21.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `45a6199fed020c79feb9` | `references/replay-scenes/185/play-34.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `3fb1b79f8ebdade3c0dc` | `references/replay-scenes/185/replay.webm` | [3fb1b79f8ebdade3c0dc.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/3fb1b79f8ebdade3c0dc.webm) |
| `930936018826f0caccd4` | `references/replay-scenes/185/open-3.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `adc5fbae6668e73351a8` | `references/replay-scenes/185/open-5.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `db15ba4880b9f3d1c6bb` | `references/replay-scenes/185/play-0.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `1c771ad34557d60fb51c` | `references/replay-scenes/185/play-2.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `a64a40fe4246b09cca57` | `references/replay-scenes/185/play-7.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `225ccfdb2c58e3fee2da` | `references/replay-scenes/185/play-10.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `a04fa9b77004eddf99fe` | `references/replay-scenes/185/play-30.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `4506f96364cde35b4b44` | `references/replay-scenes/185/play-33.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `b8c8f489eb2125bf5222` | `references/published-scenes/valkyrie--wings-of-valhalla-1.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `4d57b03a0ef5d827ad42` | `references/published-scenes/valkyrie--wings-of-valhalla-2.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `3e43678c942f7d0d5ac2` | `references/published-scenes/valkyrie--wings-of-valhalla-3.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
