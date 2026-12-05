# Nuclear Bombs · Evoslot

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№179 среди слотов, №187 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/evoslot/nuclear-bombs?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/evoslot/nuclear-bombs)

## Рисовка и читаемость · Объём и блики, Геометрическая графика

*Серия кадров*

На ягодах и кусочках фруктов густые капли, неровные края и небольшие блики. На круглом корпусе бомбы с 1000× есть особенно яркая засветка, а плоский чёрный знак радиации на жёлтом диске BONUS узнаётся даже рядом с ней.

[Цифры на падающих бомбах видны ещё до заполнения поля · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `c6412587d565cd2b84aa`

[Источник](https://evoslot.live.engine.io/nuclear-bombs/v97/)

## Фрукты платят в любых позициях

*Справка*

На поле 6×5 оплаченные фрукты исчезают и запускают каскад. Среди заявленных событий — множители, загадочные символы и удаление символов. В игре есть платное усиление ставки.

[Источник](https://studio.engine.io/insights/games/evoslot/nuclear-bombs?range=30d)

## Проверка для своего прототипа

*Гипотеза*

Сравни обычное исчезновение оплаченных фруктов и удаление от специального события на одном и том же цвете. Только первая фаза должна сообщать о самостоятельной оплате группы.

[Источник](https://studio.engine.io/insights/games/evoslot/nuclear-bombs?range=30d)

## Публичный повтор максимального выигрыша · base

*Источник повтора*

На карточке Nuclear Bombs кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 715193 в режиме base, клиент v97, версия математики 107. Кнопка вернула для этого исхода максимум 50 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://evoslot.live.stake-engine.com/nuclear-bombs/v97/?replay=true&game=019e6dd7-7674-78f5-b107-e78329d98d99&version=107&mode=base&event=715193&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/nuclear-bombs/)

## Пять ступеней прогрессии добавляют ещё восемь вращений

*Данные повтора*

Три скаттера открывают восемь вращений. Счётчик очищенных символов переводит игру через пять ступеней. Первые три последовательно убирают H10, H9 и H8 из допустимого набора. Последующие две оставляют набор прежним. За ступени назначены +1, +3, +1, +1 и +2 вращения, у каждой отмечен гарантированный каскад. К финалу счётчик достигает 396 символов на пятой ступени. В последнем событии бомбы значение 1 000 записано на самой бомбе, а выплата этого события вынесена отдельно.

Итог раунда 715193 — 50 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019e6dd7-7674-78f5-b107-e78329d98d99/107/base/715193)

[Источник](https://evoslot.live.stake-engine.com/nuclear-bombs/v97/?replay=true&game=019e6dd7-7674-78f5-b107-e78329d98d99&version=107&mode=base&event=715193&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/nuclear-bombs/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `base`, версия математики 107, ID исхода 715193. В ответе Engine указан множитель выплаты 50000×. Множитель стоимости режима 1×. В списке состояния 257 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 3 | Поле и особые события | `updateTumbleWin` | amount = 30 |
| 7 | Завершение расчёта | `setTotalWin` | amount = 33000 |
| 8 | Запуск или шаг бонуса | `freeSpinTrigger` | назначено FS = 8, позиций в списке 3 |
| 252 | Поле и особые события | `updateTumbleWin` | amount = 23 |
| 257 | Завершение расчёта | `finalWin` | amount = 5000000 |

По порядку первого появления типы событий шли так: `reveal` (17×) → `winInfo` (43×) → `updateTumbleWin` (43×) → `tumbleBoard` (44×) → `bombExplosion` (14×) → `setWin` (12×) → `setTotalWin` (17×) → `freeSpinTrigger` → `updateFreeSpin` (16×) → `stageProgressionChangedSymbolsCount` (42×) → `stageProgressionUpgrade` (5×) → `wincap` → `freeSpinEnd` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=179`

[Читать последовательность · 257 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `d7eca34c9e1c26e93489`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `01be9d7aa1193c78d197`

[Открыть этот повтор в официальном клиенте](https://evoslot.live.stake-engine.com/nuclear-bombs/v97/?replay=true&game=019e6dd7-7674-78f5-b107-e78329d98d99&version=107&mode=base&event=715193&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019e6dd7-7674-78f5-b107-e78329d98d99/107/base/715193)

## Знак радиации помещён прямо на бомбе · иллюстрация издателя

*Обложка*

Золотой корпус бомбы выделяется на светло-салатовом фоне. Чёрный знак радиации и небольшие оранжевые плавники дают сразу два ориентира: опасный предмет и направление его носа.

[Опубликованная иллюстрация · Engine Insights · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `8c4fc7eb30431f69fae3`

[Источник](https://studio.engine.io/api/asset/image/01a0a1b3-2e02-74d4-ba0f-2801b80c90ba)

## Цифры на падающих бомбах видны ещё до заполнения поля

*Серия кадров*

На промежуточном кадре Nuclear Bombs иконки занимают нижнюю часть столбцов, сверху остаётся чёрное пространство. На двух бомбах уже видны 20× и 250×. При более заполненной сетке отдельными пятнами читаются розовое 1000× и жёлтый знак радиации BONUS. В ответе снятого раунда выплата нулевая. Для похожей механики проверь, различает ли игрок число на попавшем символе и уже начисленную сумму.

[153.62–156.11 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `2c86f64f43f3875619dc`

[17.80–21.91 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `c6412587d565cd2b84aa`

[243.88–248.06 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `a44da3d0c54061686cc7`

[Источник](https://evoslot.live.engine.io/nuclear-bombs/v97/)

## Один и тот же кислотно-зелёный цвет связывает обучение с игровой рамой

*Серия кадров*

На заставке Nuclear Bombs три металлические карточки NUKES, BONUS STAGES и MAX WIN покрыты зелёными потёками. На портретном поле тот же цвет лежит на краях решётки, а свободное место между нижним краем и кнопками заняла полицейская машина. В портрете остаются все шесть столбцов и пять рядов. Для похожего фона проверь, можно ли различить зелёный бонусный символ там, где он вплотную подходит к декоративной раме.

[45.12–47.48 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `a5f7ad3acb52cfde3429`

[17.80–21.91 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `c6412587d565cd2b84aa`

[243.88–248.06 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `a44da3d0c54061686cc7`

[Источник](https://evoslot.live.engine.io/nuclear-bombs/v97/)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 20. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 1 демораунда(ов).

[Кадр сеанса · 2.86–2.88 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `1d8f1425e354793caa7c`

[Кадр сеанса · 12.31–16.02 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `4ba5b8ffc1035992c6be`

[Кадр сеанса · 28.94–31.44 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `004c12805956d2ea24db`

[Кадр сеанса · 35.58–38.02 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `aecaec142a3027d9f0e2`

[Кадр сеанса · 45.12–47.48 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `a5f7ad3acb52cfde3429`

[Кадр сеанса · 57.50–61.16 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `f42c8814a0ccca463820`

[Кадр сеанса · 68.12–71.23 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `f070c0a6849f5d7405ee`

[Кадр сеанса · 74.77–77.77 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `d945529a3928ebdc2e82`

[Кадр сеанса · 79.41–84.20 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `1ac7922be7e023bc6bed`

[Кадр сеанса · 87.30–90.84 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `3c10c405aeff4fe7a85d`

[После ввода спина · 4.59–8.75 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `106f7320714a17a2df11`

[После ввода спина · 9.98–12.31 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `122ee548810affaa1732`

[После ввода спина · 13.59–15.97 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `f933e974cb6686056f08`

[После ввода спина · 17.80–21.91 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `c6412587d565cd2b84aa`

[Кадр сеанса · 153.62–156.11 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `2c86f64f43f3875619dc`

[Кадр сеанса · 159.08–161.51 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `62c5aa347ec2ca01cb22`

[Кадр сеанса · 166.20–169.80 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `06a86d3135c37b241953`

[Кадр сеанса · 181.06–183.47 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `14d5629e669a9f295b11`

[Кадр сеанса · 198.16–202.34 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `a9557d3dbd9ce443ff0f`

[Кадр сеанса · 215.38–219.53 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `db4862ad948d02336f5b`

[Источник](https://evoslot.live.engine.io/nuclear-bombs/v97/)

## Компоновка интерфейса при смене ориентации

*Серия кадров*

В завершение того же демосеанса окно браузера последовательно изменено до 390×844 и 844×390. Кадры позволяют сравнить область поля, размер кнопок и положение панели в состоянии, в котором находилась игра. Ввод с сенсорного экрана в этом сеансе не проверялся.

[Портретное окно · 390×844 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `a44da3d0c54061686cc7`

[Альбомное окно · 844×390 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `f5596406ac1f51e46705`

[Источник](https://evoslot.live.engine.io/nuclear-bombs/v97/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `reveal` → `setTotalWin` → `finalWin`.

[Источник](https://evoslot.live.engine.io/nuclear-bombs/v97/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 126 с от открытия.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/ce2f449576177364901d.webm)

[Источник](https://evoslot.live.engine.io/nuclear-bombs/v97/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 1.779 с | `fx_start_spin.opus` | — |

[Источник](https://evoslot.live.engine.io/nuclear-bombs/v97/)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v97. Адрес ведёт к фиксированному исходу 715193 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 39 · `references/replay-scenes/187/Кадры.html`

[Окно повтора · 3,69 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `8f1107d03f39c54732a3`

[Окно повтора · 119,11 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `9d416f39e01256b9fdee`

[Окно повтора · 234,91 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `c1d96ce33046d7a508c7`

[Окно повтора · 351,27 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `f3f0eac2ee4638ede584`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/913bc8192e44288e251f.webm)

[Источник](https://evoslot.live.stake-engine.com/nuclear-bombs/v97/?replay=true&game=019e6dd7-7674-78f5-b107-e78329d98d99&version=107&mode=base&event=715193&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Два знака радиации оставляют правую половину пустой перед следующей колонкой

*Кадры публичного повтора*

Старая доска уходит вниз по диагонали. В новой раскладке уже заполнены три из шести колонок. BONUS стоят сверху в первой и третьей. Пока остальные предметы темнеют, края четвёртой пустой колонки покрываются ярко-зелёной слизью. Внутри рамки опускается красная бомба 100×, а две дальние колонки всё ещё чёрные. Для своего ожидания проверь, различает ли игрок уже выпавший скаттер, активную колонку и ещё не начавшиеся колонки без звука.

[Кадр повтора · 146,99 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `291705f35b56bf9dbe6a`

[Кадр повтора · 165,99 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `d74e54f21e762bd57792`

[Кадр повтора · 202,24 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `b1733994da4c0e555b61`

[Кадр повтора · 218,86 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `37019e9788051770cca8`

[Кадр повтора · 243,77 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `f6d9b3c04ae8e4c4f6c5`

[Источник](https://evoslot.live.stake-engine.com/nuclear-bombs/v97/?replay=true&game=019e6dd7-7674-78f5-b107-e78329d98d99&version=107&mode=base&event=715193&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Третий BONUS переводит светящуюся рамку дальше вправо

*Кадры публичного повтора*

Пока в четвёртой колонке приземляются бомба 100× и обычные предметы, два радиационных знака в верхнем ряду остаются подсвеченными. Сверху в четвёртую колонку попадает третий BONUS. Зелёная рамка оказывается уже вокруг пятой, где опускается жёлтый банан. На последнем сохранённом кадре шестая колонка ещё пуста. Здесь можно сравнить паузы и направление внимания перед входом; сама награда за вход и выплата заявленных в сводке 50 000× в запись не вошли.

[Кадр повтора · 243,77 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `f6d9b3c04ae8e4c4f6c5`

[Кадр повтора · 292,45 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `3903f2fc8741b11c3c8c`

[Кадр повтора · 313,83 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `905df095048f54448b1f`

[Кадр повтора · 351,27 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `f3f0eac2ee4638ede584`

[Источник](https://evoslot.live.stake-engine.com/nuclear-bombs/v97/?replay=true&game=019e6dd7-7674-78f5-b107-e78329d98d99&version=107&mode=base&event=715193&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `f3f0eac2ee4638ede584`

[Источник](https://evoslot.live.stake-engine.com/nuclear-bombs/v97/?replay=true&game=019e6dd7-7674-78f5-b107-e78329d98d99&version=107&mode=base&event=715193&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 34, именованных клипов — 200. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| transition.json · transition · `Анимации.html#game=179&q=transition.json+transition` | Последний ключ 1,6667 с | Метки 0,3333 с — `transition`. Кости `transition`, `lower_door`, `top_door`, `50000`. |
| B.json · win · `Анимации.html#game=179&q=B.json+win` | Последний ключ 1,6667 с | Метки 0,7333 с — `multiplier`. Кости `B`, `3d`, `text_placeholder`, `rays1`. |
| background.json · idle · `Анимации.html#game=179&q=background.json+idle` | Последний ключ 3,3333 с | Кости `Sign`, `Fog_01`, `Fog_02`, `Fog_03`. |
| max_win_popup.json · end · `Анимации.html#game=179&q=max_win_popup.json+end` | Последний ключ 0,6667 с | Кости `x`, `m`, `a`, `m_3d`. |
| progress_bar.json · 2x_win · `Анимации.html#game=179&q=progress_bar.json+2x_win` | Последний ключ 0,8333 с | Метки 0,4667 с — `multiplier`. Кости `2x+`, `text_placeholder_6`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=179`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Значения 20×, 250×, 5× и 1000× написаны на самих бомбах. Знаки BONUS обозначены символом радиации и отдельной подписью.

Стартовые карточки Nukes и Bonus Stages раздельно показывают взрыв бомбы и развитие бонуса, максимум выигрыша написан на третьей.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/nuclear-bombs/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/07/evoslot-nuclear-bombs-slot-game-preview.webp)

[Nuclear Bombs · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `892b44508eee60be1406`

[Источник](https://bonustiime.com/slots/all-slots/nuclear-bombs/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/07/evoslot-nuclear-bombs-bonus-buy.webp)

[Nuclear Bombs · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `92b358f683da4ea456cc`

[Источник](https://bonustiime.com/slots/all-slots/nuclear-bombs/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/07/evoslot-nuclear-bombs-intro-screen.webp)

[Nuclear Bombs · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `92fd74389616f79d3d56`

[Источник](https://bonustiime.com/slots/all-slots/nuclear-bombs/)

## Показатели Engine Insights

*Справка*

Оборот 2 565 452 USD · игроков 6 547 · ставок 2 094 513 · RTP 96.00% · дата релиза по данным Engine 2026-06-29.

[Источник](https://studio.engine.io/insights/games/evoslot/nuclear-bombs?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Серия кадров · Опубликованный кадр |
| Символы и их движение | Данные повтора · Серия кадров · Кадры публичного повтора |
| Выигрыш и крупные суммы | Справка · Источник повтора · Данные повтора · Данные публичного повтора · Серия кадров · Журнал демо |
| Ожидание перед бонусом | Кадры публичного повтора |
| Меню, цены и правила | Опубликованный кадр |
| Вход в бонус | Отдельного разбора пока нет |
| Бонусная игра | Данные публичного повтора · Кадры публичного повтора |
| Выход и зачисление | Отдельного разбора пока нет |
| Маскот и взаимодействия | Отдельного разбора пока нет |
| Задний план и эффекты | Серия кадров · Кадры публичного повтора |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Журнал демо |

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `c6412587d565cd2b84aa` | `references/observed/187/spin-d.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `d7eca34c9e1c26e93489` | `references/replays/179.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `01be9d7aa1193c78d197` | `references/replays/179.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `8c4fc7eb30431f69fae3` | `references/studio-media/187-0.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `2c86f64f43f3875619dc` | `references/observed/187/action-a.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `a44da3d0c54061686cc7` | `references/observed/187/layout-portrait.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `a5f7ad3acb52cfde3429` | `references/observed/187/entry-3.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `1d8f1425e354793caa7c` | `references/observed/187/launch-initial.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `4ba5b8ffc1035992c6be` | `references/observed/187/opening.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `004c12805956d2ea24db` | `references/observed/187/entry-1.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `aecaec142a3027d9f0e2` | `references/observed/187/entry-2.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `f42c8814a0ccca463820` | `references/observed/187/entry-4.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `f070c0a6849f5d7405ee` | `references/observed/187/entry-5.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `d945529a3928ebdc2e82` | `references/observed/187/entry-6.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `1ac7922be7e023bc6bed` | `references/observed/187/field.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `3c10c405aeff4fe7a85d` | `references/observed/187/idle-b.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `106f7320714a17a2df11` | `references/observed/187/spin-a.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `122ee548810affaa1732` | `references/observed/187/spin-b.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `f933e974cb6686056f08` | `references/observed/187/spin-c.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `62c5aa347ec2ca01cb22` | `references/observed/187/action-b.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `06a86d3135c37b241953` | `references/observed/187/panel-1.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `14d5629e669a9f295b11` | `references/observed/187/panel-2.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `a9557d3dbd9ce443ff0f` | `references/observed/187/panel-3.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `db4862ad948d02336f5b` | `references/observed/187/panel-4.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `f5596406ac1f51e46705` | `references/observed/187/layout-landscape.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `ce2f449576177364901d` | `references/observed/187/demo.webm` | [ce2f449576177364901d.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/ce2f449576177364901d.webm) |
| `52f60b891f44f7d70498` | `references/replay-scenes/187/Кадры.html` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `8f1107d03f39c54732a3` | `references/replay-scenes/187/open-0.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `9d416f39e01256b9fdee` | `references/replay-scenes/187/play-7.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `c1d96ce33046d7a508c7` | `references/replay-scenes/187/play-20.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `f3f0eac2ee4638ede584` | `references/replay-scenes/187/play-32.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `913bc8192e44288e251f` | `references/replay-scenes/187/replay.webm` | [913bc8192e44288e251f.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/913bc8192e44288e251f.webm) |
| `291705f35b56bf9dbe6a` | `references/replay-scenes/187/play-10.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `d74e54f21e762bd57792` | `references/replay-scenes/187/play-12.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `b1733994da4c0e555b61` | `references/replay-scenes/187/play-16.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `37019e9788051770cca8` | `references/replay-scenes/187/play-18.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `f6d9b3c04ae8e4c4f6c5` | `references/replay-scenes/187/play-21.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `3903f2fc8741b11c3c8c` | `references/replay-scenes/187/play-26.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `905df095048f54448b1f` | `references/replay-scenes/187/play-28.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `892b44508eee60be1406` | `references/published-scenes/evoslot--nuclear-bombs-1.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `92b358f683da4ea456cc` | `references/published-scenes/evoslot--nuclear-bombs-2.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `92fd74389616f79d3d56` | `references/published-scenes/evoslot--nuclear-bombs-3.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
