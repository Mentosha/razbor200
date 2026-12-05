# The Deep · Black Coffee Studios

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№138 среди слотов, №144 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/black-coffee-studios/the-kraken?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/black-coffee-studios/the-kraken)

## Рисовка и читаемость · Живописный фон, Объём и блики

*Серия кадров*

Зелёный подводный свет окутывает внешнюю раму и извивающиеся щупальца. Внутри сетки синий фон значительно темнее, поэтому золотые осьминоги BONUS хорошо различимы по силуэту даже рядом с оранжевыми буквами.

[После вводного экрана кнопка спина уходит в нижний угол · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `cae182a353d032dfdc85`

[Источник](https://black-coffee-studios.live.engine.io/the-kraken/v28/)

## Цепочка множительных wild на глубине

*Справка*

Для The Deep в ноябрьском разборе зафиксированы поле 5×4, цепочки wild-множителей и шкала волатильности. Подводные существа играют роль символов, а щупальца участвуют в оформлении сцены. Источник — ноябрьский срез до 26.11.2026.

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `c08a37a578a53220b650`

## Проверка для своего прототипа

*Гипотеза*

Проверь видимость перехода между двумя wild на фоне щупалец. Уменьши контраст декора в момент передачи числа, если его траектория теряется.

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `c08a37a578a53220b650`

## Слой пузырей открывает и освобождает сцену снизу вверх · рендер рига

*Рендер рига*

В начале видна только небольшая голубая кромка внизу; на 0,680 с через середину проходят крупные прозрачные пузыри. На 1,060 с они ещё перекрывают центр, на 1,480 с большие круги уже уходят через верхнюю границу, в конце слой чист. Жидкость и пузыри движутся в одном направлении, но различаются масштабом. Так можно проверить, когда снова читается поле во время смены сцены.

Публичная сборка v28, экспорт Spine 4.2.43, клип 1_transition. Шесть поз рассчитаны официальным spine-pixi-v8 4.2.74 при постоянном масштабе. Метки относятся к локальному времени клипа. Фактический запуск в игре проверяется по записи. [Атлас рига](https://black-coffee-studios.live.engine.io/the-kraken/v28/assets/transition.atlas)

[Шесть поз · 1_transition · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `9f118cc3ab7386363616`

[Источник](https://black-coffee-studios.live.engine.io/the-kraken/v28/assets/transition.skel)

## Публичный повтор максимального выигрыша · base

*Источник повтора*

На карточке The Deep кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 38975 в режиме base, клиент v28, версия математики 13. Кнопка вернула для этого исхода максимум 10 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://black-coffee-studios.live.stake-engine.com/the-kraken/v28/?replay=true&game=019ce228-38fa-7024-bfb6-c3ca024d7c69&version=13&mode=base&event=38975&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/the-kraken/)

## Один Wild последовательно растёт с ×5 до ×45

*Данные повтора*

Пять скаттеров открывают 12 вращений Super. В первом раскрытии на верхней клетке первого барабана появляется Wild ×5. После выигрышных линий он проходит через ×9, ×13 и ×17 и продолжает прибавлять по четыре, достигнув ×45. На последнем из всех двенадцати вращений у горизонтальной линии уже совокупный множитель 90. База 20 даёт 1 800 внутренних единиц на этой линии, а в сумме по ней и трём соседним линиям засчитано 195 890. Итог серии достигает лимита.

Итог раунда 38975 — 10 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019ce228-38fa-7024-bfb6-c3ca024d7c69/13/base/38975)

[Источник](https://black-coffee-studios.live.stake-engine.com/the-kraken/v28/?replay=true&game=019ce228-38fa-7024-bfb6-c3ca024d7c69&version=13&mode=base&event=38975&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/the-kraken/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `base`, версия математики 13, ID исхода 38975. В ответе Engine указан множитель выплаты 10000×. Множитель стоимости режима 1×. В списке состояния 50 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 2 | Запуск или шаг бонуса | `freeSpinTrigger` | назначено FS = 12 |
| 49 | Завершение расчёта | `freeSpinEnd` | уровень выплаты = 3, amount = 1000000 |
| 50 | Завершение расчёта | `finalWin` | amount = 1000000 |

По порядку первого появления типы событий шли так: `reveal` (13×) → `freeSpinTrigger` → `updateFreeSpin` (12×) → `winInfo` (11×) → `setWin` (11×) → `freeSpinEnd` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=138`

[Читать последовательность · 50 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `2493a3dc08e5066dd94c`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `0216c1dc3023aa6532db`

[Открыть этот повтор в официальном клиенте](https://black-coffee-studios.live.stake-engine.com/the-kraken/v28/?replay=true&game=019ce228-38fa-7024-bfb6-c3ca024d7c69&version=13&mode=base&event=38975&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019ce228-38fa-7024-bfb6-c3ca024d7c69/13/base/38975)

## Хищник находится на границе света · иллюстрация издателя

*Обложка*

Оранжевая зубастая рыба выделена на бирюзово-зелёном фоне с затопленными обломками. Живой силуэт крупный, а вертикали затонувших конструкций уходят в глубину. Эта дистанция подходит для различения игрового объекта и дальнего декора.

[Опубликованная иллюстрация · Engine Insights · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `a5eb58a7b2126de84523`

[Источник](https://studio.engine.io/api/asset/image/01a17ca5-fdcb-78c2-bc6e-e01cb80b6a40)

## Вводный экран показывает два разных применения клеток

*Серия кадров*

На вводном экране морская рама окружает четыре знака BONUS и текст о сборе 4+ скаттеров. На другой обучающей раскладке вместо них видны штурвалы с ×8, ×12, ×5, ×15 и пояснение о цепочке wild. Логотип и круглая кнопка справа сохраняются. Оба примера можно прочитать до первого игрового спина.

[10.89–11.03 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `f46d9b4f45dff2f19c2d`

[13.27–13.38 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `b6976c275d48127b5bd0`

[Источник](https://black-coffee-studios.live.engine.io/the-kraken/v28/)

## После вводного экрана кнопка спина уходит в нижний угол

*Серия кадров*

В обучающей раскладке справа по центру стоит большой круг с двумя стрелками, игровая сетка окружена изумрудными щупальцами и корабельными обломками. После открытия поля круг перемещается вниз вправо, слева появляются BUY FREESPINS и EXTRA CHANCE, а внизу — кредит, ставка и выигрыш. Хороший объект для сравнения — положение пальца после нажатия «начать» и перед первым игровым спином.

[21.70–22.25 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `cae182a353d032dfdc85`

[36.44–36.53 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `61f1f2c9e209f0529605`

[Источник](https://black-coffee-studios.live.engine.io/the-kraken/v28/)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 16. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения.

[Кадр сеанса · 7.92–8.03 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `aa2003fa843c07291d62`

[Кадр сеанса · 10.89–11.03 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `f46d9b4f45dff2f19c2d`

[Кадр сеанса · 13.27–13.38 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `b6976c275d48127b5bd0`

[Кадр сеанса · 15.64–15.78 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `a835d3645ed41d3552e9`

[Кадр сеанса · 18.61–18.75 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `c037756722df58289199`

[Кадр сеанса · 20.98–21.11 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `3d2609261e3488db4b25`

[Кадр сеанса · 21.70–22.25 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `cae182a353d032dfdc85`

[Кадр сеанса · 23.36–23.48 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `6b8470448cdad92a06c2`

[Кадр сеанса · 24.09–24.67 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `718f7eaf5ac3ee2b6b98`

[После ввода спина · 1.09–1.69 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `3c7f9412532a6168d311`

[После ввода спина · 2.44–3.02 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `cb68c6e65603f43307d2`

[После ввода спина · 4.66–4.80 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `23cd142052dc50b8b177`

[После ввода спина · 7.03–7.14 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `666015f09013bade2606`

[Кадр сеанса · 33.45–33.61 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `cc555c0b693cf7bea3ca`

[Кадр сеанса · 36.44–36.53 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `61f1f2c9e209f0529605`

[Кадр сеанса · 37.11–37.62 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `e36fb1629b8293eb3b21`

[Источник](https://black-coffee-studios.live.engine.io/the-kraken/v28/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 6,2 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 6,0 с от начала аудиозаписи (-107,7 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 60–250 Гц (98% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/7187350b03c98fa90a8b.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) · `8788d610b80dff70c478`

[Источник](https://black-coffee-studios.live.engine.io/the-kraken/v28/)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v28. Адрес ведёт к фиксированному исходу 38975 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 58 · `references/replay-scenes/144/Кадры.html`

[Окно повтора · 3,56 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `2f9f26e5c2a8f110a2b8`

[Окно повтора · 132,61 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `7159bc8ac02565586bf1`

[Окно повтора · 262,06 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `3f7c60037e4fb17a32cd`

[Окно повтора · 395,05 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `8e902212b29871fc8568`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/e08146fb458109a1e624.webm)

[Источник](https://black-coffee-studios.live.stake-engine.com/the-kraken/v28/?replay=true&game=019ce228-38fa-7024-bfb6-c3ca024d7c69&version=13&mode=base&event=38975&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Пузырьки снимают зелёный свет с океана и открывают фиолетовый бонус

*Кадры публичного повтора*

Пять золотых осьминогов BONUS занимают клетки в разных частях доски. Экран закрывают белые гребни и большие синие пузыри. В фиолетовом свете появляется плита с рунами, щупальцами и якорем, на ней 12 SUPER SPINS. То же число ненадолго дублирует боковой счётчик. Когда вращения начинаются, на поле уже видны круглые бирюзовые ×5 и ×2, за ними сохранён фиолетовый фон с крупным щупальцем. Сопоставь эту игровую последовательность с изолированной раскадровкой пузырей в карточке, чтобы увидеть, в какой момент фоновый цвет нового режима становится различим.

[Кадр повтора · 20,47 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `9b1686b5ca66786f4acd`

[Кадр повтора · 26,98 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `a57694e20147e290ef9c`

[Кадр повтора · 36,42 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `05db34ee7a157e05d401`

[Кадр повтора · 46,02 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `9ba0cecb804b865fad24`

[Кадр повтора · 64,92 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `cbc3f45a51e726169c25`

[Источник](https://black-coffee-studios.live.stake-engine.com/the-kraken/v28/?replay=true&game=019ce228-38fa-7024-bfb6-c3ca024d7c69&version=13&mode=base&event=38975&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Сумма на свитке уже $45.00, нижний счётчик ещё её догоняет

*Кадры публичного повтора*

Розовые щупальца держат свиток под надписью BIG WIN. На первом выбранном кадре на нём $2.36, затем SUPER WIN показывает $45.00 при десяти оставшихся спинах. После возврата к доске уже осталось девять, а нижний WIN последовательно показывает $16.70 и $40.69. При начале следующего BIG WIN за плашкой видны предыдущие $45.00. Для своего счётчика проверь, различит ли игрок по положению и подписи окончательную сумму прошлой выплаты и растущий счётчик следующей.

[Кадр повтора · 85,11 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `d29f1d2cf9ea5a4e71c2`

[Кадр повтора · 112,42 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `6a9d33e5e8a318389e4a`

[Кадр повтора · 119,55 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `9cca279399a4f2a3fdbe`

[Кадр повтора · 126,70 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `57b5af6872a13309d778`

[Кадр повтора · 132,61 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `7159bc8ac02565586bf1`

[Источник](https://black-coffee-studios.live.stake-engine.com/the-kraken/v28/?replay=true&game=019ce228-38fa-7024-bfb6-c3ca024d7c69&version=13&mode=base&event=38975&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Штурвалы с множителями остаются резкими на вращающемся фоне

*Кадры публичного повтора*

В верхнем ряду первой и третьей колонок при девяти оставшихся спинах стоят два штурвала ×9. При семи они показывают ×17, при шести — ×21. Особенно хорошо закрепление видно в третьей колонке: золотая рама и цифры ×21 резкие, прямо под ними обычные символы превращены в вертикальные полосы. Отдельная табличка ×2 во второй колонке на выбранных кадрах осталась прежней. Отрывок завершился на SENSATIONAL WIN за отдельный ход, когда слева ещё пять спинов. Такой кадр позволяет проверить сохранение разных значений и читаемость номера клетки, даже пока барабан под ней движется.

[Кадр повтора · 126,70 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `57b5af6872a13309d778`

[Кадр повтора · 231,17 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `92e055aaade7fd4cfbbc`

[Кадр повтора · 296,49 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `e6dd55c28a84c9435ec6`

[Кадр повтора · 395,05 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `8e902212b29871fc8568`

[Источник](https://black-coffee-studios.live.stake-engine.com/the-kraken/v28/?replay=true&game=019ce228-38fa-7024-bfb6-c3ca024d7c69&version=13&mode=base&event=38975&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `e6dd55c28a84c9435ec6`

[Источник](https://black-coffee-studios.live.stake-engine.com/the-kraken/v28/?replay=true&game=019ce228-38fa-7024-bfb6-c3ca024d7c69&version=13&mode=base&event=38975&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 5, именованных клипов — 88. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| tk_symbols.skel · wild_upgrade · `Анимации.html#game=138&q=tk_symbols.skel+wild_upgrade` | Длительность 1,23333 с | Метки 0,26667 с — `update_mult`. Кости `wild`, `slot_mult`, `wild_wheel`, `wild_wheel3`. |
| transition.skel · 1_transition · `Анимации.html#game=138&q=transition.skel+1_transition` | Длительность 2 с | Кости `bone`, `bone2`, `bone3`, `bone4`. |
| tk_screens.skel · 8_bigwin_end · `Анимации.html#game=138&q=tk_screens.skel+8_bigwin_end` | Длительность 0,7 с | Кости `bigwin_texts`, `bigwin_texts2`, `slot_num`, `win_imgs`. |
| tk_background.skel · 3_shake · `Анимации.html#game=138&q=tk_background.skel+3_shake` | Длительность 0,2 с | Кости `bg_cont`. |
| tk_reelhouse.skel · 1_idle · `Анимации.html#game=138&q=tk_reelhouse.skel+1_idle` | Длительность 2,53333 с | Кости `title`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=138`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

На кадре прежнего релиза The Kraken сверху по центру сидит золотой осьминог с надписью BONUS. Золотые штурвалы с x8, x10 и x30 занимают отдельные клетки рядом с рыбами.

Счётчик FREE SPINS LEFT находится в отдельном блоке слева и показывает 0. Итоговая сумма выигрыша пока остаётся под полем, поверх барабанов нет итоговой плашки.

В опубликованной студией записи барабаны показаны в движении. Сквозь синий фон видны щупальца сбоку от поля, прямоугольная кнопка стопа справа от панели остаётся резкой.

Щупальца обхватывают центральную табличку с 10 FREE SPINS. Крупные прозрачные пузыри проходят перед ней.

На вращающемся поле видны резкие золотые штурвалы с множителями. Плашка количества оставшихся спинов стоит слева.

На остановленном поле золотой осьминог с подписью BONUS соседствует с множителями в штурвалах. В левом блоке осталось пять вращений.

На центральной доске видны сумма CA$1,482.00 и подпись IN 10 FREE SPINS. По краям остались водоросли, якорь и щупальца.

Поверх барабанов размещены слово MEGA и золотые цифры крупнее надписи ранга.

Среди источников есть кадры записи студии с таймкодами публикации. Длительности отдельных переходов в клиенте не измерены. Отдельный статический снимок подготовлен независимой галереей. В старой версии на экране указано The Kraken.

[Источник](https://bonustiime.com/slots/all-slots/the-kraken/)

## Бонусный режим · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/03/The-Kraken-slot-feature-sticky-wild-multiplier.webp) · [Оригинал 2](https://x.com/blackcoffeeslot/status/2038736602797687047) · [Оригинал 3](https://x.com/blackcoffeeslot/status/2038736602797687047)

[The Deep · бонусный режим · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `88c72ecfcde7a1632573`

[The Deep · бонусный режим · 32 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `70612c517ecf961b7aa8`

[The Deep · бонусный режим · 71 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `7207b0bd2eee838fa105`

[Источник](https://bonustiime.com/slots/all-slots/the-kraken/)

## Вращение · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, публикация студии. [Оригинал 1](https://pbs.twimg.com/amplify_video_thumb/2038735662652751874/img/X1G5xtOlbpFrTk1l.jpg)

[The Deep · вращение · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `b3f88f4ab2e09259753b`

[Источник](https://x.com/blackcoffeeslot/status/2038736602797687047)

## Вход в бонус · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, студия игры. [Оригинал 1](https://x.com/blackcoffeeslot/status/2038736602797687047)

[The Deep · вход в бонус · 4 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `a364b268538ea3d7753d`

[Источник](https://x.com/blackcoffeeslot/status/2038736602797687047)

## Выход из бонуса · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, студия игры. [Оригинал 1](https://x.com/blackcoffeeslot/status/2038736602797687047)

[The Deep · выход из бонуса · 141 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `b2b21aaa98b41b4bf2ed`

[Источник](https://x.com/blackcoffeeslot/status/2038736602797687047)

## Экран выигрыша · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, студия игры. [Оригинал 1](https://x.com/blackcoffeeslot/status/2038736602797687047)

[The Deep · экран выигрыша · 196 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `82363adc3d02c41226ce`

[Источник](https://x.com/blackcoffeeslot/status/2038736602797687047)

## Контрольная проверка интерфейса

*Настройки клиента*

Названия двух клипов привязаны к контролам крестика и галочки в меню покупки. В tk_screens.skel есть 6_buy_screen_cross_hover и 6_buy_screen_tick_hover. Они относятся к состояниям кнопок покупки. Связь со скрытой реакцией окружения не установлена. имена в официальном бинарном риге

[Источник](https://black-coffee-studios.live.engine.io/the-kraken/v28/assets/tk_screens.skel)

## Материал издателя · видеозапись

*Опубликованное видео*

Запись двух бонусов, опубликованная студией под прежним названием The Kraken. Полная длительность публикации — 204.666 с. Время отдельной фазы нужно измерять внутри клипа.

[Открыть публикацию студии](https://x.com/blackcoffeeslot/status/2038736602797687047)

[Источник](https://x.com/blackcoffeeslot/status/2038736602797687047)

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `transition.skel`, `transition.atlas`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://black-coffee-studios.live.engine.io/the-kraken/v28/assets/index-DcwvXdhR.js)

## Задний план и оформление поля · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `tk_background.skel`, `tk_reelhouse.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://black-coffee-studios.live.engine.io/the-kraken/v28/assets/index-DcwvXdhR.js)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `tk_symbols.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://black-coffee-studios.live.engine.io/the-kraken/v28/assets/index-DcwvXdhR.js)

## Скелетная анимация · длительности клипов

*Настройки клиента*

Риг `tk_screens.skel`, версия формата Spine 4.2.43, костей: 30. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| 1_idle | 2.533 с |
| 5_show_ante_screen | 0.000 с |
| 5_show_buy_screen | 0.000 с |
| 6_buy_screen_cross_hover | 0.000 с |
| 6_buy_screen_tick_hover | 0.000 с |
| 7_fs_idle | 1.967 с |
| 7_fs_intro | 0.300 с |
| 7_fs_outro | 0.500 с |
| 8_bigwin_end | 0.700 с |
| 8_bigwin_idle | 2.033 с |
| 8_bigwin_start | 1.400 с |
| 9_max | 0.167 с |
| 9_mega | 0.167 с |
| 9_sensational | 0.167 с |
| 9_super | 0.167 с |

[Источник](https://black-coffee-studios.live.engine.io/the-kraken/v28/assets/tk_screens.skel)

## Задний план и оформление поля · длительности клипов

*Настройки клиента*

Риг `tk_background.skel`, версия формата Spine 4.2.43, костей: 2. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| 0_idle | 0.000 с |
| 1_base | 0.367 с |
| 1_bonus | 0.367 с |
| 3_shake | 0.200 с |

[Источник](https://black-coffee-studios.live.engine.io/the-kraken/v28/assets/tk_background.skel)

## Символы, эффекты и движение · длительности клипов

*Настройки клиента*

Риг `tk_symbols.skel`, версия формата Spine 4.2.43, костей: 102. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| bonus_land | 2.600 с |
| bonus_spin | 0.000 с |
| bonus_static | 3.833 с |
| bonus_win | 2.600 с |
| h1_land | 0.600 с |
| h1_spin | 0.000 с |
| h1_static | 0.000 с |
| h1_win | 1.333 с |
| h2_land | 0.400 с |
| h2_spin | 0.000 с |
| h2_static | 0.000 с |
| h2_win | 1.333 с |
| h3_land | 0.400 с |
| h3_spin | 0.000 с |
| h3_static | 0.000 с |
| h3_win | 1.333 с |
| h4_land | 0.433 с |
| h4_spin | 0.000 с |
| h4_static | 0.000 с |
| h4_win | 1.333 с |
| l1_spin | 0.000 с |
| l1_static | 0.000 с |
| l1_win | 1.333 с |
| l2_spin | 0.000 с |
| l2_static | 0.000 с |
| l2_win | 1.333 с |
| l3_spin | 0.000 с |
| l3_static | 0.000 с |
| l3_win | 1.333 с |
| l4_spin | 0.000 с |
| l4_static | 0.000 с |
| l4_win | 1.333 с |
| l5_spin | 0.000 с |
| l5_static | 0.000 с |
| l5_win | 1.333 с |
| wild_land | 0.933 с |
| wild_spin | 0.000 с |
| wild_static | 0.000 с |
| wild_upgrade | 1.233 с |
| wild_win | 1.333 с |

[Источник](https://black-coffee-studios.live.engine.io/the-kraken/v28/assets/tk_symbols.skel)

## Вход, выход и бонусная сцена · длительности клипов

*Настройки клиента*

Риг `transition.skel`, версия формата Spine 4.2.43, костей: 83. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| 0_idle | 0.000 с |
| 1_base | 0.367 с |
| 1_bonus | 0.367 с |
| 1_transition | 2.000 с |
| 3_shake | 0.200 с |
| animation | 2.000 с |

[Источник](https://black-coffee-studios.live.engine.io/the-kraken/v28/assets/transition.skel)

## Показатели Engine Insights

*Справка*

Оборот 3 656 275 USD · игроков 1 796 · ставок 657 504 · RTP 96.50% · дата релиза по данным Engine 2026-03-20.

[Источник](https://studio.engine.io/insights/games/black-coffee-studios/the-kraken?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Серия кадров |
| Поле, рисовка и нижняя панель | Серия кадров · Рендер рига · Кадры публичного повтора · Настройки клиента |
| Символы и их движение | Справка · Рендер рига · Данные повтора · Серия кадров · Кадры публичного повтора · Опубликованный кадр · Настройки клиента |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора · Кадры публичного повтора · Опубликованный кадр |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Опубликованный кадр |
| Вход в бонус | Кадры публичного повтора · Опубликованный кадр · Настройки клиента |
| Бонусная игра | Данные публичного повтора · Кадры публичного повтора · Опубликованный кадр · Настройки клиента |
| Выход и зачисление | Опубликованный кадр · Настройки клиента |
| Маскот и взаимодействия | Отдельного разбора пока нет |
| Задний план и эффекты | Серия кадров · Рендер рига · Кадры публичного повтора · Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Запись демо |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `e0151d857c999d8557e8`

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `cae182a353d032dfdc85` | `references/observed/144/field.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `c08a37a578a53220b650` | `references/sources/catalog-2026-11.csv` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `9f118cc3ab7386363616` | `references/rig-previews/black-coffee-studios--the-kraken.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `2493a3dc08e5066dd94c` | `references/replays/138.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `0216c1dc3023aa6532db` | `references/replays/138.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `a5eb58a7b2126de84523` | `references/studio-media/144-0.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `f46d9b4f45dff2f19c2d` | `references/observed/144/entry-1.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `b6976c275d48127b5bd0` | `references/observed/144/entry-2.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `61f1f2c9e209f0529605` | `references/observed/144/action-b.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `aa2003fa843c07291d62` | `references/observed/144/opening.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `a835d3645ed41d3552e9` | `references/observed/144/entry-3.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `c037756722df58289199` | `references/observed/144/entry-4.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `3d2609261e3488db4b25` | `references/observed/144/entry-5.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `6b8470448cdad92a06c2` | `references/observed/144/idle-b.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `718f7eaf5ac3ee2b6b98` | `references/observed/144/scene-hover.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `3c7f9412532a6168d311` | `references/observed/144/spin-a.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `cb68c6e65603f43307d2` | `references/observed/144/spin-b.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `23cd142052dc50b8b177` | `references/observed/144/spin-c.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `666015f09013bade2606` | `references/observed/144/spin-d.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `cc555c0b693cf7bea3ca` | `references/observed/144/action-a.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `e36fb1629b8293eb3b21` | `references/observed/144/panel-1.jpg` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `7187350b03c98fa90a8b` | `references/observed/144/spin.opus` | [7187350b03c98fa90a8b.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/7187350b03c98fa90a8b.opus) |
| `8788d610b80dff70c478` | `references/observed/144/audio-levels.png` | [atlas-files-023.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-023.zip) |
| `7d631ad76c60cf8a03b2` | `references/replay-scenes/144/Кадры.html` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `2f9f26e5c2a8f110a2b8` | `references/replay-scenes/144/open-0.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `7159bc8ac02565586bf1` | `references/replay-scenes/144/play-14.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `3f7c60037e4fb17a32cd` | `references/replay-scenes/144/play-32.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `8e902212b29871fc8568` | `references/replay-scenes/144/play-51.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `e08146fb458109a1e624` | `references/replay-scenes/144/replay.webm` | [e08146fb458109a1e624.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/e08146fb458109a1e624.webm) |
| `9b1686b5ca66786f4acd` | `references/replay-scenes/144/open-4.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `a57694e20147e290ef9c` | `references/replay-scenes/144/open-5.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `05db34ee7a157e05d401` | `references/replay-scenes/144/play-0.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `9ba0cecb804b865fad24` | `references/replay-scenes/144/play-1.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `cbc3f45a51e726169c25` | `references/replay-scenes/144/play-4.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `d29f1d2cf9ea5a4e71c2` | `references/replay-scenes/144/play-7.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `6a9d33e5e8a318389e4a` | `references/replay-scenes/144/play-11.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `9cca279399a4f2a3fdbe` | `references/replay-scenes/144/play-12.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `57b5af6872a13309d778` | `references/replay-scenes/144/play-13.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `92e055aaade7fd4cfbbc` | `references/replay-scenes/144/play-28.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `e6dd55c28a84c9435ec6` | `references/replay-scenes/144/play-37.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `88c72ecfcde7a1632573` | `references/published-scenes/black-coffee-studios--the-kraken-1.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `70612c517ecf961b7aa8` | `references/published-scenes/black-coffee-studios--the-kraken-clip-032.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `7207b0bd2eee838fa105` | `references/published-scenes/black-coffee-studios--the-kraken-clip-071.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `b3f88f4ab2e09259753b` | `references/published-scenes/black-coffee-studios--the-kraken-2.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `a364b268538ea3d7753d` | `references/published-scenes/black-coffee-studios--the-kraken-clip-004.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `b2b21aaa98b41b4bf2ed` | `references/published-scenes/black-coffee-studios--the-kraken-clip-141.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `82363adc3d02c41226ce` | `references/published-scenes/black-coffee-studios--the-kraken-clip-196.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `e0151d857c999d8557e8` | `references/production/138-the-kraken.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
