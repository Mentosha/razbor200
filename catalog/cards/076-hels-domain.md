# Hels Domain · Valkyrie

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№76 среди слотов, №81 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/valkyrie/hels-domain?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/valkyrie/hels-domain)

## Рисовка и читаемость · Живописный фон, Объём и блики

*Опубликованный кадр*

В Hels Domain клетки выглядят как углубления в массивном деревянном шкафу. Книги, цветные черепа и золотые круги отражают небольшие пятна света на фоне тёмных полок. Отдельно читается почти бесцветная сидящая героиня справа, чья нога пересекает край доски.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `8a2c2a5099606a9aa86d`

[Источник](https://bonustiime.com/slots/all-slots/hels-domain/)

## Четыре торговых режима Хель

*Справка*

Пути строятся по соседним барабанам слева направо на 6×5. Wild несут ×2–×50, в одной комбинации их значения накапливаются. У всех четырёх бонусов десять спинов. Три scatter дают Discounted Goods, четыре — Shopping Spree с минимумом ×5, пять — Secret Deal без младших символов, шесть — Black Market минимум с двумя wild каждый спин.

[Источник](https://studio.engine.io/insights/games/valkyrie/hels-domain?range=30d)

## Режимы и условия

*Справка*

Ante 3×, Tricksterspin 50× с двумя и более wild-множителями, Fuspin 2 500× с тремя и более.

[Источник](https://studio.engine.io/insights/games/valkyrie/hels-domain?range=30d)

## Проверка для своего прототипа

*Гипотеза*

При сравнении Secret Deal и Black Market сохраните на входной карточке по одному визуальному признаку: исчезающие младшие знаки и гарантированные wild. Проверьте этот признак на первом спине.

## Публичный повтор максимального выигрыша · base

*Источник повтора*

На карточке Hels Domain кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 12943 в режиме base, клиент v17, версия математики 15. Кнопка вернула для этого исхода максимум 20 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://valkyrie.live.stake-engine.com/hels-domain/v17/?replay=true&game=019b8446-5100-791f-82a6-7e9625af2cf1&version=15&mode=base&event=12943&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/hels-domain/)

## В Super-режиме исход решают две комбинации с разными множителями

*Данные повтора*

Пять скаттеров открывают десять вращений freegame3. В первом расчёте H3 даёт четыре способа собрать комбинацию и глобальный множитель 500. База 1 200 внутренних единиц превращается в 600 000. После пустого раскрытия приходит H2 на шести барабанах с 12 способами и множителем 250. У этой комбинации больше база, и она приносит 1 500 000 до применения общего лимита. Визуальный акцент только на крупнейшем множителе скрыл бы более дорогой результат.

Итог раунда 12943 — 20 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019b8446-5100-791f-82a6-7e9625af2cf1/15/base/12943)

[Источник](https://valkyrie.live.stake-engine.com/hels-domain/v17/?replay=true&game=019b8446-5100-791f-82a6-7e9625af2cf1&version=15&mode=base&event=12943&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/hels-domain/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `base`, версия математики 15, ID исхода 12943. В ответе Engine указан множитель выплаты 20000×. Множитель стоимости режима 1×. В списке состояния 16 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 2 | Запуск или шаг бонуса | `freeSpinTrigger` | назначено FS = 10, позиций в списке 5 |
| 7 | Завершение расчёта | `setTotalWin` | amount = 600000 |
| 16 | Завершение расчёта | `finalWin` | amount = 2000000 |

По порядку первого появления типы событий шли так: `reveal` (4×) → `freeSpinTrigger` → `updateFreeSpin` (3×) → `winInfo` (2×) → `setWin` → `setTotalWin` (2×) → `wincap` → `freeSpinEnd` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=076`

[Читать последовательность · 16 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `3c8fa3271b6fa4b14133`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `756a018e2e8e9d88ec2e`

[Открыть этот повтор в официальном клиенте](https://valkyrie.live.stake-engine.com/hels-domain/v17/?replay=true&game=019b8446-5100-791f-82a6-7e9625af2cf1&version=15&mode=base&event=12943&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019b8446-5100-791f-82a6-7e9625af2cf1/15/base/12943)

## Пустые полки сами обозначают четыре ряда нового спина

*Серия кадров*

При очистке центрального стеллажа остаются три деревянные перекладины, кружка слева и сапоги Хель справа перед полем. Затем за ними появляются шесть колонок с черепами, книгами и разноцветными каменными буквами. После включения усилителя нижняя подпись меняется с BET $1 на BONUS ENHANCER $3, в крайней правой кнопке вместо золотого знака появляется крестик. Контроль выбранного режима вынесен в постоянную нижнюю полосу.

[21.70–21.80 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `4e74bfecd7bd2c347acb`

[1.73–1.84 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `e8f63cd24f5799845581`

[16.02–16.14 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `faf199e83343217fb09c`

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 30. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 5 демораунда(ов).

[Кадр сеанса · 9.14–9.17 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `da30c093a56f7ff292e3`

[Кадр сеанса · 18.73–18.78 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `ed3a5fdd2ffcd8d78bb1`

[Кадр сеанса · 20.50–20.59 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `d725096f95e21096f9c0`

[Кадр сеанса · 21.70–21.80 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `4e74bfecd7bd2c347acb`

[Кадр сеанса · 23.61–24.12 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `7b09c154223593adc8fc`

[После ввода спина · 0.55–0.62 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `0f422f0a430b7fa61975`

[После ввода спина · 1.73–1.84 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `e8f63cd24f5799845581`

[После ввода спина · 3.52–3.58 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `215f10b7ec5a8460d32d`

[После ввода спина · 5.89–5.97 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `a194d923543f2d7e36e5`

[Кадр сеанса · 34.16–34.22 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `e0ecc089fe66275c75c1`

[Кадр сеанса · 35.34–35.44 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `a3576b7fc189404cd2d4`

[Кадр сеанса · 37.12–37.22 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `f513f60f0894d0c6c28d`

[Кадр сеанса · 39.08–39.58 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `7759e1399efec65c11f0`

[Кадр сеанса · 40.70–40.78 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `dabdb5691663a97ee777`

[Кадр сеанса · 41.88–41.95 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `45a43621368d56c17554`

[Кадр сеанса · 43.66–43.73 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `5c1dbb0d98f316cd3d1e`

[Кадр сеанса · 46.05–46.14 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `31de396b8770b7fc1ae2`

[Кадр сеанса · 47.81–47.88 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `771f956b37103f1d95d3`

[Кадр сеанса · 49.00–49.09 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `094d4ba34354f8e160f5`

[Кадр сеанса · 50.78–50.86 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `9929dbf3af7aeb8e7db4`

[Кадр сеанса · 53.17–53.25 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `4afec277d880fd01773e`

[Кадр сеанса · 54.34–54.42 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `dffd2482c893b559b47e`

[Кадр сеанса · 62.08–62.25 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `35f22e6146a3ab7903aa`

[Кадр сеанса · 63.88–63.95 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `b8230273a899ce09b3f4`

[После подтверждения в демо · 0.58–0.70 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `0f0e354ef3857a30da73`

[После подтверждения в демо · 2.97–3.06 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `eef967ca8298462b401c`

[После подтверждения в демо · 5.94–6.09 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `54ca5ab5f72cf490f199`

[После подтверждения в демо · 8.89–9.02 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `9e95f0c974cf0cb4ca19`

[После подтверждения в демо · 11.91–12.05 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `c0d1c8732c605512195f`

[После подтверждения в демо · 16.02–16.14 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `faf199e83343217fb09c`

[Источник](https://valkyrie.live.engine.io/hels-domain/v17/)

## Компоновка интерфейса при смене ориентации

*Серия кадров*

В завершение того же демосеанса окно браузера последовательно изменено до 390×844 и 844×390. Кадры позволяют сравнить область поля, размер кнопок и положение панели в состоянии, в котором находилась игра. Ввод с сенсорного экрана в этом сеансе не проверялся.

[Портретное окно · 390×844 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `cac65504d6a0d082b4ee`

[Альбомное окно · 844×390 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `d3996a2bccf6117a120e`

[Источник](https://valkyrie.live.engine.io/hels-domain/v17/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `reveal` → `finalWin`.
- Ответ 2, нулевая выплата. `reveal` → `finalWin`.
- Ответ 3, нулевая выплата. `reveal` → `finalWin`.
- Ответ 4, нулевая выплата. `reveal` → `finalWin`.
- Ответ 5, нулевая выплата. `reveal` → `finalWin`.

[Источник](https://valkyrie.live.engine.io/hels-domain/v17/)

## Движение до ввода · сравнение кадров

*Серия кадров*

От окончания первого захвата до начала второго прошло 1,81 с. При делении экрана на девять зон больше всего изменившихся пикселей оказалось справа посередине. Изменения выше порога затронули около 1,3% уменьшенного кадра. Слева и посередине показаны исходные состояния, справа изменения выделены тёплым цветом. Между захватами не подавалась команда спина, наведения или нажатия. Причину движения можно уточнить по видео.

[Два состояния до спина и карта различий · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `002b15c590d48779bcf3`

[Источник](https://valkyrie.live.engine.io/hels-domain/v17/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `b95988e5df8798a959ac`

[Источник](https://valkyrie.live.engine.io/hels-domain/v17/)

## Базовый спин 2 без выплаты · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Базовый спин 2 без выплаты · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `a77605c0afaa04a0f16b`

[Источник](https://valkyrie.live.engine.io/hels-domain/v17/)

## Базовый спин 3 без выплаты · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Базовый спин 3 без выплаты · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `c4929a66014e006dcc91`

[Источник](https://valkyrie.live.engine.io/hels-domain/v17/)

## Базовый спин 4 без выплаты · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Базовый спин 4 без выплаты · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `26cd52cc112957a02923`

[Источник](https://valkyrie.live.engine.io/hels-domain/v17/)

## После подтверждения режима · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После подтверждения режима · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `81097c4900021e17afb6`

[Источник](https://valkyrie.live.engine.io/hels-domain/v17/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 27 с от открытия. Действие на окне подтверждения отмечено около 66 с.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/a25ce785ba0fcd1da5d7.webm)

[Источник](https://valkyrie.live.engine.io/hels-domain/v17/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 5,9 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 2,3 с от начала аудиозаписи (-18,4 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 60–250 Гц (75% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/8a013e039c65042ebaab.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `b01b140b3b34cc935f7f`

[Источник](https://valkyrie.live.engine.io/hels-domain/v17/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.036 с | `sounds.m4a` | sfx_btn_bet |
| 2.335 с | `sounds.m4a` | — |
| 2.926 с | `sounds.m4a` | — |
| 2.926 с | `sounds.m4a` | — |
| 2.926 с | `sounds.m4a` | — |
| 2.927 с | `sounds.m4a` | sfx_scatter_land |
| 2.927 с | `sounds.m4a` | — |

[Источник](https://valkyrie.live.engine.io/hels-domain/v17/assets/audio/sounds.json)

## Рисовка обложки

*Обложка*

Серокожая женщина с рогами

[Источник](https://studio.engine.io/api/asset/image/019e843f-42af-70f9-8856-866c480f61ae)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v17. Адрес ведёт к фиксированному исходу 12943 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. В этом сеансе были технические паузы из-за нагрузки компьютера. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 38 · `references/replay-scenes/081/Кадры.html`

[Окно повтора · 3,56 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `0c6e9728bc47f660ec7a`

[Окно повтора · 54,94 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `eea73aba4b479f2d51e9`

[Окно повтора · 116,09 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `2d4f1b0f52bbcf85a3ee`

[Окно повтора · 185,00 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `365dd5d217dc38033dcc`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/908e2f333635f1de9aa6.webm)

[Источник](https://valkyrie.live.stake-engine.com/hels-domain/v17/?replay=true&game=019b8446-5100-791f-82a6-7e9625af2cf1&version=15&mode=base&event=12943&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Правила сделки появляются на полке, где потом считается выигрыш

*Кадры публичного повтора*

На деревянном прилавке вместо ячеек появляется табличка Secret Deal. Она сообщает о десяти суперспинах, удалении карточных символов и минимальном множителе монеты 5×. Уже на 1/10 на полках выделены фиолетовые черепа и монеты 1K× и 50×. На поле стоит итог 6000.00 за 4 WAYS, прежде чем отдельная зелёная вывеска NICE WIN начинает свой счёт.

[Кадр повтора · 33,06 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `b27dbc1575b61beaadf1`

[Кадр повтора · 41,28 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `d1c75c3342ab616fa235`

[Кадр повтора · 47,81 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `d0411a23ef82cb86fc3b`

[Кадр повтора · 54,94 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `eea73aba4b479f2d51e9`

[Источник](https://valkyrie.live.stake-engine.com/hels-domain/v17/?replay=true&game=019b8446-5100-791f-82a6-7e9625af2cf1&version=15&mode=base&event=12943&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Каждая ступень оформлена как новая магазинная вывеска

*Кадры публичного повтора*

На третьем вращении видно сочетание монет 5× и 50×. Пока идёт выплата, синяя BIG WIN сменяется фиолетовой MEGA, бордовой INSANE и золочёной MAX WIN с цепочками, рунами и цветными камнями. Финальное 20,000.00 совпадает с заявленным при входе итогом $20,000. Под ним видны прежний WIN $6,000.00 и счётчик 3/10.

[Кадр повтора · 109,56 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `79ce3bcd5644493c214d`

[Кадр повтора · 123,81 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `2304a49a0ef608a3f943`

[Кадр повтора · 139,25 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `c5d8af1b6551899e09d0`

[Кадр повтора · 154,25 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `4e3391e6c8ad98d55252`

[Источник](https://valkyrie.live.stake-engine.com/hels-domain/v17/?replay=true&game=019b8446-5100-791f-82a6-7e9625af2cf1&version=15&mode=base&event=12943&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден итог опубликованного раунда

*Проверка воспроизведения*

На записи появился экран завершения либо полный итог опубликованного исхода. Выбранный кадр позволяет проверить, что именно увидел игрок.

[Виден итог опубликованного раунда · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `4e3391e6c8ad98d55252`

[Источник](https://valkyrie.live.stake-engine.com/hels-domain/v17/?replay=true&game=019b8446-5100-791f-82a6-7e9625af2cf1&version=15&mode=base&event=12943&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 31, именованных клипов — 61. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| mascot.json · big_hit · `Анимации.html#game=076&q=mascot.json+big_hit` | Последний ключ 2,33333 с | Кости `all3`, `all4`, `arm_l_2`, `arm_l_3`. |
| scatter.json · landing · `Анимации.html#game=076&q=scatter.json+landing` | Последний ключ 0,5 с | Кости `bag`, `bone2`, `book_glow2`, `book_glow3`. |
| premium_1.json · win · `Анимации.html#game=076&q=premium_1.json+win` | Последний ключ 0,5 с | Кости `book`, `book2`, `book5`, `book6`. |
| outro.json · in · `Анимации.html#game=076&q=outro.json+in` | Последний ключ 0,5 с | Кости `bone2`, `bone3`, `bone4`, `bone5`. |
| big_win_popup.json · in · `Анимации.html#game=076&q=big_win_popup.json+in` | Последний ключ 0,5 с | Кости `botle_1_chain_1`, `botle_1_chain_2`, `botle_2`, `fire_1`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=076`

## Записи игровых трансляций

*Ссылка на запись*

Отдельные ролики в подборке Valkyrie Studio. У каждого есть собственная страница просмотра. Время в подписи относится ко всему фрагменту трансляции.

[Эпизод 1 · tokyogambling · 75 с](https://cliprally.com/clips/b22c32d4-0c35-4683-b19d-6e0249569bd7)

[Эпизод 2 · tokyogambling · 75 с](https://cliprally.com/clips/d542ddcd-b9c6-4084-92b7-2405fb4e8aa8)

[Источник](https://cliprally.com/games/hels-domain)

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Барабаны встроены в полки библиотеки. В нижних рядах видны круглые монеты с номиналами, фигура Хель сидит справа за полем.

На заставке несколько монет наложены друг на друга, а сообщение о волатильности лежит на отдельной красной ленте под ними.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/hels-domain/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/05/valkyrie-hels-domain-slot-game-preview.webp)

[Hels Domain · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `8a2c2a5099606a9aa86d`

[Источник](https://bonustiime.com/slots/all-slots/hels-domain/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/05/valkyrie-hels-domain-bonus-buy.webp)

[Hels Domain · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `88185117ce38d0fd0e79`

[Источник](https://bonustiime.com/slots/all-slots/hels-domain/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/05/valkyrie-hels-domain-intro-screen.webp)

[Hels Domain · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `f7651394758a6d36a3f5`

[Источник](https://bonustiime.com/slots/all-slots/hels-domain/)

## Маскот и его реакции · mascot.json

*Настройки клиента*

В риге `mascot.json` 181 костей. Клипы в этой сборке: `bait`, `big_hit`, `idle`, `max_win`, `mega_hit`. Последний ключ в файле: bait — 2.33333 с, big_hit — 2.33333 с, idle — 2.33333 с, max_win — 2.33333 с, mega_hit — 2.33333 с.

[Источник](https://valkyrie.live.engine.io/hels-domain/v17/assets/spines/character/mascot.json)

## Вход, выход и бонусная сцена · scatter.json

*Настройки клиента*

В риге `scatter.json` 25 костей. Клипы в этой сборке: `landing`, `win`. Последний ключ в файле: landing — 0.5 с, win — 0.5 с.

[Источник](https://valkyrie.live.engine.io/hels-domain/v17/assets/spines/symbols/special/scatter.json)

## Символы, эффекты и движение · wild.json

*Настройки клиента*

В риге `wild.json` 10 костей. Клипы в этой сборке: `win`. Последний ключ в файле: win — 0.5 с.

[Источник](https://valkyrie.live.engine.io/hels-domain/v17/assets/spines/symbols/special/wild.json)

## Выигрышные экраны и счёт · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `nice_win_popup.atlas`, `nice_win_popup.json`, `big_win_popup.atlas`, `big_win_popup.json`, `mega_win_popup.atlas`, `mega_win_popup.json`, `insane_win_popup.atlas`, `insane_win_popup.json`, `max_win_popup.atlas`, `max_win_popup.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/hels-domain/v17/)

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `scatter.atlas`, `scatter.json`, `intro_1.atlas`, `intro_1.json`, `intro_2.atlas`, `intro_2.json`, `intro_3.atlas`, `intro_3.json`, `intro_4.atlas`, `intro_4.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/hels-domain/v17/)

## Маскот и его реакции · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `mascot.atlas`, `mascot.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/hels-domain/v17/)

## Задний план и оформление поля · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `background_1.atlas`, `background_1.json`, `background_2.atlas`, `background_2.json`, `background_3.atlas`, `background_3.json`, `background_4.atlas`, `background_4.json`, `foreground_3.json`, `foreground_4.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/hels-domain/v17/)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `premium_1.atlas`, `premium_1.json`, `premium_2.atlas`, `premium_2.json`, `premium_3.atlas`, `premium_3.json`, `premium_4.atlas`, `premium_4.json`, `low_9.atlas`, `low_9.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/hels-domain/v17/)

## Звуки и музыка · карта клиента

*Настройки клиента*

Имена взяты из звуковой карты этой версии. Они позволяют найти дорожки остановки, расчёта или перехода. Синхронность с жестом и слышимая громкость требуют записи.

| Группа | Идентификаторы |
|---|---|
| Посадка и остановки | `sfx_reelstop`, `sfx_reelstop_02`, `sfx_scatter_land` |
| Выигрыш и счёт | `sfx_character_big_win`, `sfx_character_maxwin`, `sfx_character_megawin`, `sfx_countup_loop`, `sfx_popup_bigwin`, `sfx_popup_insanewin`, `sfx_popup_maxwin`, `sfx_popup_megawin` |
| Ожидание | `sfx_anticipation` |
| scene | `bgm_basegame`, `bgm_freegame`, `bgm_superfreegame` |
| mechanic | `sfx_multiplier_high_land`, `sfx_multiplier_low_land`, `sfx_multiplier_mid_land`, `sfx_scatter_hit` |

[Источник](https://valkyrie.live.engine.io/hels-domain/v17/assets/audio/sounds.json)

## Показатели Engine Insights

*Справка*

Оборот 7 184 663 USD · игроков 7 458 · ставок 3 532 335 · RTP 97.70% · дата релиза по данным Engine 2026-05-30.

[Источник](https://studio.engine.io/insights/games/valkyrie/hels-domain?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Опубликованный кадр · Серия кадров · Настройки клиента |
| Символы и их движение | Настройки клиента |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора · Журнал демо · Кадры демо · Кадры публичного повтора · Настройки клиента |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка · Данные повтора · Кадры демо · Кадры публичного повтора · Опубликованный кадр |
| Вход в бонус | Кадры демо · Настройки клиента |
| Бонусная игра | Данные публичного повтора · Настройки клиента |
| Выход и зачисление | Настройки клиента |
| Маскот и взаимодействия | Настройки клиента |
| Задний план и эффекты | Опубликованный кадр · Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Запись демо · Журнал демо · Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `a43c8ee80cfca8981f76`

[Engine Insights](https://studio.engine.io/insights/games/valkyrie/hels-domain)

[Обложка издателя](https://studio.engine.io/api/asset/image/019e843f-42af-70f9-8856-866c480f61ae)

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `8a2c2a5099606a9aa86d` | `references/published-scenes/valkyrie--hels-domain-1.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `3c8fa3271b6fa4b14133` | `references/replays/076.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `756a018e2e8e9d88ec2e` | `references/replays/076.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `4e74bfecd7bd2c347acb` | `references/observed/081/field.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `e8f63cd24f5799845581` | `references/observed/081/spin-b.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `faf199e83343217fb09c` | `references/observed/081/feature-6.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `da30c093a56f7ff292e3` | `references/observed/081/launch-initial.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `ed3a5fdd2ffcd8d78bb1` | `references/observed/081/opening.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `d725096f95e21096f9c0` | `references/observed/081/entry-1.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `7b09c154223593adc8fc` | `references/observed/081/idle-b.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `0f422f0a430b7fa61975` | `references/observed/081/spin-a.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `215f10b7ec5a8460d32d` | `references/observed/081/spin-c.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `a194d923543f2d7e36e5` | `references/observed/081/spin-d.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `e0ecc089fe66275c75c1` | `references/observed/081/base-repeat-2-1.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `a3576b7fc189404cd2d4` | `references/observed/081/base-repeat-2-2.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `f513f60f0894d0c6c28d` | `references/observed/081/base-repeat-2-3.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `7759e1399efec65c11f0` | `references/observed/081/base-repeat-2-4.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `dabdb5691663a97ee777` | `references/observed/081/base-repeat-3-1.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `45a43621368d56c17554` | `references/observed/081/base-repeat-3-2.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `5c1dbb0d98f316cd3d1e` | `references/observed/081/base-repeat-3-3.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `31de396b8770b7fc1ae2` | `references/observed/081/base-repeat-3-4.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `771f956b37103f1d95d3` | `references/observed/081/base-repeat-4-1.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `094d4ba34354f8e160f5` | `references/observed/081/base-repeat-4-2.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `9929dbf3af7aeb8e7db4` | `references/observed/081/base-repeat-4-3.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `4afec277d880fd01773e` | `references/observed/081/base-repeat-4-4.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `dffd2482c893b559b47e` | `references/observed/081/controls-attempt.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `35f22e6146a3ab7903aa` | `references/observed/081/panel-1.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `b8230273a899ce09b3f4` | `references/observed/081/buy-choice.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `0f0e354ef3857a30da73` | `references/observed/081/feature-1.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `eef967ca8298462b401c` | `references/observed/081/feature-2.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `54ca5ab5f72cf490f199` | `references/observed/081/feature-3.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `9e95f0c974cf0cb4ca19` | `references/observed/081/feature-4.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `c0d1c8732c605512195f` | `references/observed/081/feature-5.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `cac65504d6a0d082b4ee` | `references/observed/081/layout-portrait.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `d3996a2bccf6117a120e` | `references/observed/081/layout-landscape.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `002b15c590d48779bcf3` | `references/observed/081/idle-motion.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `b95988e5df8798a959ac` | `references/observed/081/spin-sequence.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `a77605c0afaa04a0f16b` | `references/observed/081/base-repeat-2.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `c4929a66014e006dcc91` | `references/observed/081/base-repeat-3.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `26cd52cc112957a02923` | `references/observed/081/base-repeat-4.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `81097c4900021e17afb6` | `references/observed/081/feature-sequence.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `a25ce785ba0fcd1da5d7` | `references/observed/081/demo.webm` | [a25ce785ba0fcd1da5d7.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/a25ce785ba0fcd1da5d7.webm) |
| `8a013e039c65042ebaab` | `references/observed/081/spin.opus` | [8a013e039c65042ebaab.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/8a013e039c65042ebaab.opus) |
| `b01b140b3b34cc935f7f` | `references/observed/081/audio-levels.png` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `e01f4753fe54655cc604` | `references/replay-scenes/081/Кадры.html` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `0c6e9728bc47f660ec7a` | `references/replay-scenes/081/open-0.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `eea73aba4b479f2d51e9` | `references/replay-scenes/081/play-2.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `2d4f1b0f52bbcf85a3ee` | `references/replay-scenes/081/play-11.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `365dd5d217dc38033dcc` | `references/replay-scenes/081/play-20.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `908e2f333635f1de9aa6` | `references/replay-scenes/081/replay.webm` | [908e2f333635f1de9aa6.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/908e2f333635f1de9aa6.webm) |
| `b27dbc1575b61beaadf1` | `references/replay-scenes/081/open-5.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `d1c75c3342ab616fa235` | `references/replay-scenes/081/play-0.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `d0411a23ef82cb86fc3b` | `references/replay-scenes/081/play-1.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `79ce3bcd5644493c214d` | `references/replay-scenes/081/play-10.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `2304a49a0ef608a3f943` | `references/replay-scenes/081/play-12.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `c5d8af1b6551899e09d0` | `references/replay-scenes/081/play-14.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `4e3391e6c8ad98d55252` | `references/replay-scenes/081/play-16.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `88185117ce38d0fd0e79` | `references/published-scenes/valkyrie--hels-domain-2.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `f7651394758a6d36a3f5` | `references/published-scenes/valkyrie--hels-domain-3.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `a43c8ee80cfca8981f76` | `references/production/076-hels-domain.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
