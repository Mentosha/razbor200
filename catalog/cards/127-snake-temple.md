# Snake Temple · Valkyrie

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№127 среди слотов, №133 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/valkyrie/snake-temple?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/valkyrie/snake-temple)

## Рисовка и читаемость · Живописный фон, Портретная иллюстрация

*Опубликованный кадр*

Тёплый свет падает на плечо героини со змеёй и на каменные перекладины храма. На зелёном поле нефритовые маски и золотые круглые Wild близки по цвету окружению, поэтому особенно заметны голубая надпись WILD и жёлтая SCATTER.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `500f069f0ee7e12b05d9`

[Источник](https://bonustiime.com/slots/all-slots/snake-temple/)

## След змеи собирает карту wild

*Справка*

Змеи проходят по полю и оставляют замены на пути. В Deathmode за 2000× описан исход «всё или ничего» с требованием змеи на каждом барабане. Источник — ноябрьский срез до 26.11.2026.

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `c08a37a578a53220b650`

## Проверка для своего прототипа

*Гипотеза*

На последнем барабане оставь видимыми следы предыдущих. Проверяй, можно ли без подсказки сосчитать, сколько барабанов уже покрыто до завершения прохода.

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `c08a37a578a53220b650`

## Змея при приземлении выходит за нижний край рамки · рендер рига

*Рендер рига*

В первых двух позах голова чуть колеблется внутри фиолетовой окантовки. На 0,170 с нижняя челюсть и язык опускаются, на 0,265 с пасть видна особенно отчётливо у нижнего края. На 0,500 с змея возвращается к исходному силуэту. Знакомое положение рамки помогает заметить сравнительно небольшое движение головы и перьев.

Публичная сборка v7, экспорт Spine 4.2.43, клип landing. Шесть поз рассчитаны официальным spine-pixi-v8 4.2.74 при постоянном масштабе. Метки относятся к локальному времени клипа. Фактический запуск в игре проверяется по записи. [Атлас рига](https://valkyrie.live.engine.io/snake-temple/v7/assets/spines/symbols/highs/snake.atlas)

[Шесть поз · landing · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `548cc67e32f88566aa96`

[Источник](https://valkyrie.live.engine.io/snake-temple/v7/assets/spines/symbols/highs/snake.json)

## Публичный повтор максимального выигрыша · base

*Источник повтора*

На карточке Snake Temple кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 42820 в режиме base, клиент v7, версия математики 12. Кнопка вернула для этого исхода максимум 20 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://valkyrie.live.stake-engine.com/snake-temple/v7/?replay=true&game=019d376b-0e15-768b-85af-cac61eae32c8&version=12&mode=base&event=42820&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/snake-temple/)

## Пять вертикальных змей закрепляют основу, горизонтальные дополняют её

*Данные повтора*

Три скаттера приносят десять вращений. В одном событии появляются пять вертикальных змей. Следующий шаг закрепляет на поле 14 Wild. Позднее две отдельные горизонтальные змеи добавляют позиции в разных строках, в последнем случае закрепляется одна клетка на четвёртом барабане. Исход достигает лимита после формирования этой конфигурации. Направление движения и оставшиеся после него Wild дают два разных признака прогресса.

Итог раунда 42820 — 20 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019d376b-0e15-768b-85af-cac61eae32c8/12/base/42820)

[Источник](https://valkyrie.live.stake-engine.com/snake-temple/v7/?replay=true&game=019d376b-0e15-768b-85af-cac61eae32c8&version=12&mode=base&event=42820&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/snake-temple/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `base`, версия математики 12, ID исхода 42820. В ответе Engine указан множитель выплаты 20000×. Множитель стоимости режима 1×. В списке состояния 40 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 2 | Завершение расчёта | `setTotalWin` | amount = 0 |
| 3 | Запуск или шаг бонуса | `freeSpinTrigger` | назначено FS = 10, позиций в списке 3 |
| 40 | Завершение расчёта | `finalWin` | amount = 2000000 |

По порядку первого появления типы событий шли так: `reveal` (8×) → `setTotalWin` (8×) → `freeSpinTrigger` → `updateFreeSpin` (7×) → `spawnVerticalSnakes` → `lockWilds` (3×) → `winInfo` (4×) → `setWin` (3×) → `spawnHorizontalSnakes` (2×) → `wincap` → `freeSpinEnd` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=127`

[Читать последовательность · 40 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `31169800b2107538a123`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `94d908c544f7db76f016`

[Открыть этот повтор в официальном клиенте](https://valkyrie.live.stake-engine.com/snake-temple/v7/?replay=true&game=019d376b-0e15-768b-85af-cac61eae32c8&version=12&mode=base&event=42820&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019d376b-0e15-768b-85af-cac61eae32c8/12/base/42820)

## Бирюза отделяет голову змеи от золота · иллюстрация издателя

*Обложка*

На фронтальном золотом идоле глазницы, лобная вставка и часть носа бирюзовые. Белое название расположено ниже пасти. Хорошо различимые камни работают как метки симметрии головы.

[Опубликованная иллюстрация · Engine Insights · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `57505dffc03ce1313c33`

[Источник](https://studio.engine.io/api/asset/image/019fc4d5-e3ed-7465-aa86-d162e7946548)

## Шанс змей и бонуса вынесен на одну карточку с ценой спина

*Серия кадров*

В Snake Temple меню содержит всего две большие карточки — LUCKY SPIN за $4.00 и DEATHMODE за $2,000.00 при исходной ставке $1.00. На подтверждении дешёвого режима прямо сказано, что повышается вероятность змей и любого бонуса, кнопка обозначена ACTIVATE. После выбора внизу поля ставка уже $4.00. В похожем усилителе проверь, можно ли установить текущую цену одного спина, не открывая меню повторно.

[62.61–63.34 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `82de45387b55ee485d08`

[66.75–67.36 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `9c032975f608514e3d94`

[8.31–8.94 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `74220d2eacc16cc6aa0d`

[Источник](https://valkyrie.live.engine.io/snake-temple/v7/)

## Змея в руках героини связывает боковую фигуру с доской

*Серия кадров*

Слева от каменной рамы Snake Temple героиня в головном уборе держит синюю змею, которая извивается вдоль её ног. На поле встречаются собственные змеиные головы, золотые WILD и SCATTER с крупной надписью у основания. Бордово-розовый логотип стоит на верхней раме, ступенчатая пирамида видна вдали. В похожей композиции подбери для маленького змеиного символа такой контраст контура, чтобы его можно было узнать отдельно от синих изгибов около героини.

[24.58–24.70 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `844e3b1e380ba002e3d8`

[23.81–24.92 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `1141a5d3714dd6eee65b`

[Источник](https://valkyrie.live.engine.io/snake-temple/v7/)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 19. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 2 демораунда(ов).

[Кадр сеанса · 3.23–3.25 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `0bfcdc3bba5271458306`

[Кадр сеанса · 12.70–13.33 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `d3272b3c9c339fe059fc`

[Кадр сеанса · 18.06–18.66 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `35e0f24c528b2b1a945f`

[Кадр сеанса · 22.80–22.97 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `43208c1e4bacfb0ab2c1`

[Кадр сеанса · 24.58–24.70 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `844e3b1e380ba002e3d8`

[Кадр сеанса · 27.55–27.62 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `f6148889cf007335897d`

[После ввода спина · 1.17–1.75 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `b9d34b920a5878c6dd76`

[После ввода спина · 2.52–3.73 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `f532d4d681d65b37184e`

[После ввода спина · 5.31–6.09 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `071866306e3623dcb47d`

[После ввода спина · 10.06–10.67 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `abd556d8bb6a0de04da9`

[Кадр сеанса · 44.77–45.36 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `39f645f940551e73c560`

[Кадр сеанса · 62.61–63.34 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `82de45387b55ee485d08`

[Кадр сеанса · 66.75–67.36 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `9c032975f608514e3d94`

[После подтверждения в демо · 0.55–0.62 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `9ef8938fcbbdb33f2227`

[После подтверждения в демо · 4.11–4.72 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `76852a10d45b84e79315`

[После подтверждения в демо · 8.31–8.94 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `74220d2eacc16cc6aa0d`

[После подтверждения в демо · 13.02–13.62 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `a8e605ce623ee0a30cd3`

[После подтверждения в демо · 18.95–19.59 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `34f1936108413ac71483`

[После подтверждения в демо · 23.81–24.92 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `1141a5d3714dd6eee65b`

[Источник](https://valkyrie.live.engine.io/snake-temple/v7/)

## Компоновка интерфейса при смене ориентации

*Серия кадров*

В завершение того же демосеанса окно браузера последовательно изменено до 390×844 и 844×390. Кадры позволяют сравнить область поля, размер кнопок и положение панели в состоянии, в котором находилась игра. Ввод с сенсорного экрана в этом сеансе не проверялся.

[Портретное окно · 390×844 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `63ec87465485cb7ab406`

[Альбомное окно · 844×390 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `e811351b1f8f018b3ba7`

[Источник](https://valkyrie.live.engine.io/snake-temple/v7/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, есть выплата. `spawnHorizontalSnakes` → `lockWilds` → `reveal` → `winInfo` → `setWin` → `setTotalWin` → `finalWin`.
- Ответ 2, нулевая выплата. `reveal` → `setTotalWin` → `finalWin`.

[Источник](https://valkyrie.live.engine.io/snake-temple/v7/)

## Движение до ввода · сравнение кадров

*Серия кадров*

От окончания первого захвата до начала второго прошло 2,84 с. При делении экрана на девять зон больше всего изменившихся пикселей оказалось слева посередине. Изменения выше порога затронули около 3,3% уменьшенного кадра. Слева и посередине показаны исходные состояния, справа изменения выделены тёплым цветом. Между захватами не подавалась команда спина, наведения или нажатия. Причину движения можно уточнить по видео.

[Два состояния до спина и карта различий · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `c88ecbdf9eecdfcbc213`

[Источник](https://valkyrie.live.engine.io/snake-temple/v7/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `af4b99fdb3544c4d53d8`

[Источник](https://valkyrie.live.engine.io/snake-temple/v7/)

## После подтверждения режима · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После подтверждения режима · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `b44cff5b50965f2a5b18`

[Источник](https://valkyrie.live.engine.io/snake-temple/v7/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 32 с от открытия. Действие на окне подтверждения отмечено около 71 с.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/2a8e37d18955780cfbcd.webm)

[Источник](https://valkyrie.live.engine.io/snake-temple/v7/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 6,2 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 2,7 с от начала аудиозаписи (-19,1 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 250–1200 Гц (64% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/ab2c2b68f701f736966c.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `bdfa8d42a3e9f0d620be`

[Источник](https://valkyrie.live.engine.io/snake-temple/v7/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.050 с | `sounds.ogg` | sfx_btn_bet |
| 2.410 с | `sounds.ogg` | sfx_snake |

[Источник](https://valkyrie.live.engine.io/snake-temple/v7/assets/audio/sounds.json)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v7. Адрес ведёт к фиксированному исходу 42820 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. В этом сеансе были технические паузы из-за нагрузки компьютера. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 39 · `references/replay-scenes/133/Кадры.html`

[Окно повтора · 3,50 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `ff00c2cc25db4ae6ca1a`

[Окно повтора · 79,27 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `619a80ba447814574e21`

[Окно повтора · 185,55 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `48aae612b6f7192497f0`

[Окно повтора · 838,66 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `0423e438b57b13cc2edb`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/828891d2591b8b2a508e.webm)

[Источник](https://valkyrie.live.stake-engine.com/snake-temple/v7/?replay=true&game=019d376b-0e15-768b-85af-cac61eae32c8&version=12&mode=base&event=42820&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Змеиные головы открывают ночной храм, а героиня сохраняет место

*Кадры публичного повтора*

В базовой доске светло-зелёные джунгли и лестница пирамиды видны справа. Золотые SCATTER со змеиными пастями и яркими перьями уступают место каменной табличке YOU WON 10 FREE SPINS. После перехода на той же стороне видны полная луна и лава, стекающая из пасти в стене. Героиня с синей змеёй остаётся слева от поля; сама золотая змея-анимация уже разыгрывается внутри клеток. Для своего входа проверь, различает ли игрок декоративное животное рядом с персонажем и инструмент фичи на поле.

[Кадр повтора · 18,22 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `dda0d13e15bebcde2b6f`

[Кадр повтора · 24,70 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `45bbc4713a6afc44fd3e`

[Кадр повтора · 31,17 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `5baddcbb4c0feaa204fa`

[Кадр повтора · 53,16 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `420b9d7504a977900a42`

[Источник](https://valkyrie.live.stake-engine.com/snake-temple/v7/?replay=true&game=019d376b-0e15-768b-85af-cac61eae32c8&version=12&mode=base&event=42820&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Золотая змея проходит поперёк поля столбец за столбцом

*Кадры публичного повтора*

На ходе 4/10 голова опускается в третьем столбце, справа за ней видны две сплошных полосы чешуи. На следующем кадре тело идёт через первые две колонки, на правой стороне открылись ряды золотых жетонов с голубой подписью WILD. После этого золотые маски видны сразу в нескольких рядах, а по центру растёт сумма. SUPER WIN показывает 1,306.00, при переходе к 5/10 те же $1,306.00 видны в нижнем WIN. Так на двух соседних ходах можно проследить и след персонажа, и зачисление этой выплаты.

[Кадр повтора · 53,16 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `420b9d7504a977900a42`

[Кадр повтора · 60,86 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `20b79e9122c35af0e730`

[Кадр повтора · 71,55 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `82aa768607cecaf84bb2`

[Кадр повтора · 86,97 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `5eeb070c94c22b85a5b8`

[Кадр повтора · 94,09 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `fec144765166bd15ce83`

[Источник](https://valkyrie.live.stake-engine.com/snake-temple/v7/?replay=true&game=019d376b-0e15-768b-85af-cac61eae32c8&version=12&mode=base&event=42820&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Тело змеи может перекрывать целый ряд и по горизонтали

*Кадры публичного повтора*

На ходе 6/10 полосы золотой чешуи пересекают всю доску слева направо. После их ухода становятся видны пять масок WILD в одном ряду. На отдельных группах поверх того же поля показаны 20.00, позднее 1.00 и 1,000.00. Затем на синей табличке SUPER WIN, под лежащим ягуаром и монетами, сумма равна 3,068.00. Чтобы проверить свою подсветку, сравни самый плотный кадр с уже заполненными wild: отличима ли оплаченная группа от других символов той же формы?

[Кадр повтора · 161,20 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `0b2e0cb8dd272a0a393a`

[Кадр повтора · 170,14 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `e243851386334e05a22a`

[Кадр повтора · 193,84 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `cc37dedec96bf005af43`

[Кадр повтора · 215,22 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `f8e8189c7fc647f26dfb`

[Источник](https://valkyrie.live.stake-engine.com/snake-temple/v7/?replay=true&game=019d376b-0e15-768b-85af-cac61eae32c8&version=12&mode=base&event=42820&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## У порога 20 000 ягуара сменяет заклинательница змей

*Кадры публичного повтора*

В этом опубликованном исходе предварительная сводка указывает $20,000.00 при ставке $1.00. На ходе 7/10 бирюзовый SUPER WIN со спящим ягуаром доходит до 19,984.25. Затем за розовыми буквами MAX WIN сидит женщина с золотыми змеями на руках и красной змеёй у ног. Большая зелёная сумма внизу останавливается на 20,000.00. Нижний счётчик WIN в этом кадре всё ещё показывает $15,108.60. Это наблюдение подтверждает показ самого предела выплаты до обновления панели. Для своего MAX сохрани одновременно титр, сумму и положение счётчика ходов.

[Кадр повтора · 13,44 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `c1bb88ed6ee968a8c9c9`

[Кадр повтора · 237,33 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `3a7d704a7e2d0ed693c0`

[Кадр повтора · 245,50 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `ac0746356fc5e05cd239`

[Кадр повтора · 252,03 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `e0169a5af2e789c3af8c`

[Кадр повтора · 280,55 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `5132824575cb92bd72eb`

[Источник](https://valkyrie.live.stake-engine.com/snake-temple/v7/?replay=true&game=019d376b-0e15-768b-85af-cac61eae32c8&version=12&mode=base&event=42820&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Выход из бонуса возвращает солнечные джунгли и сохраняет победную доску

*Кадры публичного повтора*

На последнем MAX WIN за наградой видны ночное небо и лава. После исчезновения титра поле освещено дневным светом, справа снова зелёная пирамида. Золотые WILD по-прежнему занимают те же клетки. Вместо 7/10 больше нет счётчика ходов, внизу WIN $20,000.00 и ставка $1.00, справа REPLAY EVENT. Такой выход проверяют по двум последовательным состояниям — когда исчез признак бонусного режима и когда окончательная сумма вместе с оплатившей её раскладкой доступны в базе.

[Кадр повтора · 245,50 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `ac0746356fc5e05cd239`

[Кадр повтора · 632,02 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `2f0df5f7b55b09f36241`

[Кадр повтора · 838,66 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `0423e438b57b13cc2edb`

[Кадр повтора · 873,09 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `4600e9ac02d75928b36d`

[Источник](https://valkyrie.live.stake-engine.com/snake-temple/v7/?replay=true&game=019d376b-0e15-768b-85af-cac61eae32c8&version=12&mode=base&event=42820&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден итог опубликованного раунда

*Проверка воспроизведения*

На записи появился экран завершения либо полный итог опубликованного исхода. Выбранный кадр позволяет проверить, что именно увидел игрок.

[Виден итог опубликованного раунда · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `4600e9ac02d75928b36d`

[Источник](https://valkyrie.live.stake-engine.com/snake-temple/v7/?replay=true&game=019d376b-0e15-768b-85af-cac61eae32c8&version=12&mode=base&event=42820&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 22, именованных клипов — 58. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| wild.json · hit · `Анимации.html#game=127&q=wild.json+hit` | Последний ключ 1 с | Кости `3d`, `text2`, `text3`, `text4`. |
| intro_outro.json · intro/idle · `Анимации.html#game=127&q=intro_outro.json+intro%2Fidle` | Последний ключ 2,6667 с | Кости `intro_win_base`, `intro_win_skulll1`, `intro_win_cupl`, `intro_win_candlel2`. |
| blade.json · hit · `Анимации.html#game=127&q=blade.json+hit` | Последний ключ 1 с | Кости `3d`, `all33`, `all34`, `all37`. |
| character.json · idle · `Анимации.html#game=127&q=character.json+idle` | Последний ключ 4 с | Кости `torso`, `torso20`, `torso21`, `torso22`. |
| big_win.json · idle · `Анимации.html#game=127&q=big_win.json+idle` | Последний ключ 1,3333 с | Кости `bwdeco7`, `bwdeco6`, `bwdeco5`, `bwdeco4`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=127`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Золотые лица WILD занимают обычные клетки, SCATTER имеет многоцветные перья. Персонаж с длинной змеёй вынесен слева на передний план.

В меню на Lucky Spin показан тот же разукрашенный Scatter, тогда как Deathmode иллюстрирован целой сеткой подсвеченных знаков.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/snake-temple/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/08/valkyrie-snake-temple-slot-game-preview.webp)

[Snake Temple · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `500f069f0ee7e12b05d9`

[Источник](https://bonustiime.com/slots/all-slots/snake-temple/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/08/valkyrie-snake-temple-bonus-buy.webp)

[Snake Temple · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `6c7dd068606bd186fb75`

[Источник](https://bonustiime.com/slots/all-slots/snake-temple/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/08/valkyrie-snake-temple-intro-screen.webp)

[Snake Temple · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `b71591ebcaa36cdfe43e`

[Источник](https://bonustiime.com/slots/all-slots/snake-temple/)

## Маскот и его реакции · character.json

*Настройки клиента*

В риге `character.json` 87 костей. Клипы в этой сборке: `idle`. Последний ключ в файле: idle — 4 с.

[Источник](https://valkyrie.live.engine.io/snake-temple/v7/assets/spines/character/character.json)

## Символы, эффекты и движение · wild.json

*Настройки клиента*

В риге `wild.json` 40 костей. Клипы в этой сборке: `appear`, `hit`, `landing`. Последний ключ в файле: appear — 1.3333 с, hit — 1 с, landing — 0.5 с.

[Источник](https://valkyrie.live.engine.io/snake-temple/v7/assets/spines/symbols/special/wild.json)

## Выигрышные экраны и счёт · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `super_win.atlas`, `super_win.json`, `big_win.atlas`, `big_win.json`, `mega_win.atlas`, `mega_win.json`, `max_win.atlas`, `max_win.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/snake-temple/v7/)

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `scatter.atlas`, `scatter.json`, `intro_outro.atlas`, `intro_outro.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/snake-temple/v7/)

## Маскот и его реакции · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `character.atlas`, `character.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/snake-temple/v7/)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `symbols.json`, `low_symb_j.atlas`, `low_symb_j.json`, `low_symb_q.atlas`, `low_symb_q.json`, `low_symb_k.atlas`, `low_symb_k.json`, `low_symb_a.atlas`, `low_symb_a.json`, `vase.atlas`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/snake-temple/v7/)

## Звуки и музыка · карта клиента

*Настройки клиента*

Имена взяты из звуковой карты этой версии. Они позволяют найти дорожки остановки, расчёта или перехода. Синхронность с жестом и слышимая громкость требуют записи.

| Группа | Идентификаторы |
|---|---|
| Посадка и остановки | `sfx_reelstop`, `sfx_reelstop_02` |
| Выигрыш и счёт | `sfx_countup_loop`, `sfx_girl_win`, `sfx_popup_big_win`, `sfx_popup_max_win`, `sfx_popup_mega_win`, `sfx_popup_super_win`, `sfx_raptor_win`, `sfx_scatter_win` |
| Ожидание | `sfx_anticipation` |
| scene | `bgm_basegame`, `bgm_freegame` |

[Источник](https://valkyrie.live.engine.io/snake-temple/v7/assets/audio/sounds.json)

## Показатели Engine Insights

*Справка*

Оборот 4 001 345 USD · игроков 9 181 · ставок 10 149 512 · RTP 96.70% · дата релиза по данным Engine 2026-08-02.

[Источник](https://studio.engine.io/insights/games/valkyrie/snake-temple?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Опубликованный кадр · Рендер рига · Серия кадров · Кадры публичного повтора |
| Символы и их движение | Справка · Рендер рига · Серия кадров · Кадры публичного повтора · Настройки клиента |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора · Журнал демо · Кадры публичного повтора · Настройки клиента |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Серия кадров · Кадры демо · Опубликованный кадр |
| Вход в бонус | Кадры демо · Кадры публичного повтора · Настройки клиента |
| Бонусная игра | Данные публичного повтора · Серия кадров · Кадры публичного повтора · Настройки клиента |
| Выход и зачисление | Рендер рига · Кадры публичного повтора · Настройки клиента |
| Маскот и взаимодействия | Серия кадров · Кадры публичного повтора · Настройки клиента |
| Задний план и эффекты | Опубликованный кадр · Серия кадров · Кадры публичного повтора · Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Запись демо · Журнал демо · Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `e2884750c18dbe920f5e`

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `500f069f0ee7e12b05d9` | `references/published-scenes/valkyrie--snake-temple-1.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `c08a37a578a53220b650` | `references/sources/catalog-2026-11.csv` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `548cc67e32f88566aa96` | `references/rig-previews/valkyrie--snake-temple.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `31169800b2107538a123` | `references/replays/127.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `94d908c544f7db76f016` | `references/replays/127.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `57505dffc03ce1313c33` | `references/studio-media/133-0.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `82de45387b55ee485d08` | `references/observed/133/panel-1.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `9c032975f608514e3d94` | `references/observed/133/buy-choice.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `74220d2eacc16cc6aa0d` | `references/observed/133/feature-3.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `844e3b1e380ba002e3d8` | `references/observed/133/field.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `1141a5d3714dd6eee65b` | `references/observed/133/feature-6.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `0bfcdc3bba5271458306` | `references/observed/133/launch-initial.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `d3272b3c9c339fe059fc` | `references/observed/133/opening.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `35e0f24c528b2b1a945f` | `references/observed/133/entry-1.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `43208c1e4bacfb0ab2c1` | `references/observed/133/entry-2.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `f6148889cf007335897d` | `references/observed/133/idle-b.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `b9d34b920a5878c6dd76` | `references/observed/133/spin-a.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `f532d4d681d65b37184e` | `references/observed/133/spin-b.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `071866306e3623dcb47d` | `references/observed/133/spin-c.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `abd556d8bb6a0de04da9` | `references/observed/133/spin-d.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `39f645f940551e73c560` | `references/observed/133/controls-attempt.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `9ef8938fcbbdb33f2227` | `references/observed/133/feature-1.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `76852a10d45b84e79315` | `references/observed/133/feature-2.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `a8e605ce623ee0a30cd3` | `references/observed/133/feature-4.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `34f1936108413ac71483` | `references/observed/133/feature-5.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `63ec87465485cb7ab406` | `references/observed/133/layout-portrait.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `e811351b1f8f018b3ba7` | `references/observed/133/layout-landscape.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `c88ecbdf9eecdfcbc213` | `references/observed/133/idle-motion.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `af4b99fdb3544c4d53d8` | `references/observed/133/spin-sequence.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `b44cff5b50965f2a5b18` | `references/observed/133/feature-sequence.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `2a8e37d18955780cfbcd` | `references/observed/133/demo.webm` | [2a8e37d18955780cfbcd.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/2a8e37d18955780cfbcd.webm) |
| `ab2c2b68f701f736966c` | `references/observed/133/spin.opus` | [ab2c2b68f701f736966c.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/ab2c2b68f701f736966c.opus) |
| `bdfa8d42a3e9f0d620be` | `references/observed/133/audio-levels.png` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `8e42c94f281fd717b961` | `references/replay-scenes/133/Кадры.html` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `ff00c2cc25db4ae6ca1a` | `references/replay-scenes/133/open-0.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `619a80ba447814574e21` | `references/replay-scenes/133/play-4.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `48aae612b6f7192497f0` | `references/replay-scenes/133/play-13.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `0423e438b57b13cc2edb` | `references/replay-scenes/133/play-27.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `828891d2591b8b2a508e` | `references/replay-scenes/133/replay.webm` | [828891d2591b8b2a508e.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/828891d2591b8b2a508e.webm) |
| `dda0d13e15bebcde2b6f` | `references/replay-scenes/133/open-3.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `45bbc4713a6afc44fd3e` | `references/replay-scenes/133/open-4.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `5baddcbb4c0feaa204fa` | `references/replay-scenes/133/open-5.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `420b9d7504a977900a42` | `references/replay-scenes/133/play-1.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `20b79e9122c35af0e730` | `references/replay-scenes/133/play-2.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `82aa768607cecaf84bb2` | `references/replay-scenes/133/play-3.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `5eeb070c94c22b85a5b8` | `references/replay-scenes/133/play-5.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `fec144765166bd15ce83` | `references/replay-scenes/133/play-6.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `0b2e0cb8dd272a0a393a` | `references/replay-scenes/133/play-10.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `e243851386334e05a22a` | `references/replay-scenes/133/play-11.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `cc37dedec96bf005af43` | `references/replay-scenes/133/play-14.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `f8e8189c7fc647f26dfb` | `references/replay-scenes/133/play-17.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `c1bb88ed6ee968a8c9c9` | `references/replay-scenes/133/open-2.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `3a7d704a7e2d0ed693c0` | `references/replay-scenes/133/play-20.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `ac0746356fc5e05cd239` | `references/replay-scenes/133/play-21.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `e0169a5af2e789c3af8c` | `references/replay-scenes/133/play-22.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `5132824575cb92bd72eb` | `references/replay-scenes/133/play-25.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `2f0df5f7b55b09f36241` | `references/replay-scenes/133/play-26.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `4600e9ac02d75928b36d` | `references/replay-scenes/133/play-32.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `6c7dd068606bd186fb75` | `references/published-scenes/valkyrie--snake-temple-2.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `b71591ebcaa36cdfe43e` | `references/published-scenes/valkyrie--snake-temple-3.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `e2884750c18dbe920f5e` | `references/production/127-snake-temple.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
