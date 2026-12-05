# Splat · Partyhat Play

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№109 среди слотов, №115 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/partyhat-play/splat?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/partyhat-play/splat)

## Рисовка и читаемость · Контурная иллюстрация, Плоская заливка

*Опубликованный кадр*

У букв стекают капли краски, но у каждой сохраняется толстая наружная обводка. Тот же рисованный контур отделяет маску и баллон бойца справа от светлого забора за полем. Пятна краски выходят даже на шины под рамой.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `74fb2c1940ac47467006`

[Источник](https://bonustiime.com/slots/all-slots/splat/)

## Запас шариков и выстрел после фриспина

*Справка*

На пяти барабанах с 25 линиями собранные wild пополняют запас пейнтбольных шариков. В конце бесплатного вращения расходуемый шарик добавляет временный wild с множителем. Есть отдельная перезарядка. Источник — ноябрьский срез до 26.11.2026.

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `c08a37a578a53220b650`

## Проверка для своего прототипа

*Гипотеза*

Покажи расход одного шарика одновременно с появлением краски в целевой клетке. В паузе перед следующим вращением игрок должен отличить запас от множителя самого попадания.

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `c08a37a578a53220b650`

## Отдача меняет угол предмета, ноги персонажа удерживают позу · рендер рига

*Рендер рига*

В начале клипа у ствола игрового маркера видна короткая вспышка. На 0,160 с обе руки откинулись вверх вместе с маркером, но ступни маскота сохраняют положение. На 0,340 с он снова целится в сторону поля. Зритель считывает действие по углу локтей и направлению взгляда. Сравните в своей сцене именно эту раннюю реакцию с моментом срабатывания клетки.

Публичная сборка v26, экспорт Spine 4.2.43, клип shooting. Шесть поз рассчитаны официальным spine-pixi-v8 4.2.74 при постоянном масштабе. Метки относятся к локальному времени клипа. Фактический запуск в игре проверяется по записи. [Атлас рига](https://partyhat-play.live.engine.io/splat/v26/dev/Spines/Character/side_character.atlas)

[Шесть поз · shooting · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `74bb2a3a6daeefc41072`

[Источник](https://partyhat-play.live.engine.io/splat/v26/dev/Spines/Character/side_character.json)

## Публичный повтор максимального выигрыша · base

*Источник повтора*

На карточке Splat кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 1422 в режиме base, клиент v26, версия математики 8. Кнопка вернула для этого исхода максимум 20 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://partyhat-play.live.stake-engine.com/splat/v26/?replay=true&game=019d0170-4a58-7bc6-8788-1bf076dc1c1e&version=8&mode=base&event=1422&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/splat/)

## Число выстрелов увеличивается за счёт собранных пейнтбольных шаров

*Данные повтора*

Четыре позиции открывают Super на 16 вращений. Изначально в залпе три выстрела. На первом вращении журнал задаёт каждому свою цель и величину Wild, затем отдельно зарегистрированный сбор увеличивает запас с трёх до четырёх. На двенадцатом вращении сбор двух шаров поднимает запас с девяти до 11. На четырнадцатом действительно записано 11 выстрелов, после которых раунд доходит до лимита. Хорошая проверка интерфейса — можно ли по сбору заранее предсказать размер следующего залпа.

Итог раунда 1422 — 20 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019d0170-4a58-7bc6-8788-1bf076dc1c1e/8/base/1422)

[Источник](https://partyhat-play.live.stake-engine.com/splat/v26/?replay=true&game=019d0170-4a58-7bc6-8788-1bf076dc1c1e&version=8&mode=base&event=1422&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/splat/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `base`, версия математики 8, ID исхода 1422. В ответе Engine указан множитель выплаты 20000×. Множитель стоимости режима 1×. В списке состояния 98 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 2 | Завершение расчёта | `setTotalWin` | amount = 0 |
| 3 | Запуск или шаг бонуса | `freeSpinTrigger` | назначено FS = 16, позиций в списке 4 |
| 4 | Запуск или шаг бонуса | `enterBonus` | — |
| 12 | Поле и особые события | `paintballCollect` | индекс вращения = 1, позиций в списке 1 |
| 84 | Поле и особые события | `paintballCollect` | индекс вращения = 12, позиций в списке 2 |
| 98 | Завершение расчёта | `finalWin` | amount = 2000000 |

По порядку первого появления типы событий шли так: `reveal` (15×) → `setTotalWin` (15×) → `freeSpinTrigger` → `enterBonus` → `splatBonusSetup` → `updateFreeSpin` (14×) → `paintballShots` (14×) → `winInfo` (14×) → `setWin` (13×) → `paintballCollect` (7×) → `wincap` → `freeSpinEnd` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=109`

[Читать последовательность · 98 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `511e128792924d305685`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `eb903bba689e64f41596`

[Открыть этот повтор в официальном клиенте](https://partyhat-play.live.stake-engine.com/splat/v26/?replay=true&game=019d0170-4a58-7bc6-8788-1bf076dc1c1e&version=8&mode=base&event=1422&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019d0170-4a58-7bc6-8788-1bf076dc1c1e/8/base/1422)

## Цветная краска против силуэта прицела · иллюстрация издателя

*Обложка*

В центре узкого баннера горилла в красной повязке целится влево. Передний план читается по чёрному контуру оружия; мелкие фигуры и разноцветные пятна остаются за ним.

[Опубликованная иллюстрация · Engine Insights · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `d1adfb5387311ea8333c`

[Источник](https://studio.engine.io/api/asset/image/01a17bc5-e7aa-789c-b39a-0e489ace04f6)

## Маскот стоит у края деревянной мишени

*Серия кадров*

Доска собрана из вертикальных досок и окружена заграждениями площадки для пейнтбола. На буквах видны неровные края потёков, WILD окружён цветными кляксами. Справа маскот направляет маркер вдоль нижней части поля. В выбранной последовательности видны сменившиеся знаки, а сам персонаж сохраняет позицию. Его отдельный клип shooting разобран в той же карточке.

[27.52–28.83 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) · `59834940214d5d8af890`

[3.45–4.80 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) · `39ce0f58e78e73a2205d`

[11.19–12.53 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) · `6a51745aa9ba62fe8b3e`

[Источник](https://partyhat-play.live.engine.io/splat/v26/)

## Рамка справки отделяет общие условия от таблицы выплат

*Серия кадров*

Тёмное окно имеет три вкладки INFO, FEATURES и RULES в левой колонке. На INFO сверху краткие параметры, затем HOW TO WIN с условиями, ниже ряд самостоятельных карточек PAYTABLE. За модальным окном поле расфокусировано. Если справка вашей игры тоже открывается прямо во время просмотра раскладки, проверь размер чисел и возможность быстро вернуться к текущей комбинации.

[67.48–68.70 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) · `b5ab37f8ee260bb920ef`

[Источник](https://partyhat-play.live.engine.io/splat/v26/)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 15. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 1 демораунда(ов).

[Кадр сеанса · 2.70–2.72 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) · `eb031e1ec9ea70d0e20f`

[Кадр сеанса · 12.62–13.27 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) · `56e17ffe80634e535816`

[Кадр сеанса · 17.97–18.75 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) · `f6479d97c67db979c218`

[Кадр сеанса · 24.00–25.81 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) · `7428ac8505c48148a26d`

[Кадр сеанса · 27.52–28.83 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) · `59834940214d5d8af890`

[Кадр сеанса · 30.50–31.80 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) · `97aeace5e62741e9bf56`

[После ввода спина · 1.08–2.44 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) · `63a8240ad1af7bf8364d`

[После ввода спина · 3.45–4.80 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) · `39ce0f58e78e73a2205d`

[После ввода спина · 6.47–7.73 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) · `70e2404f9817651a262d`

[После ввода спина · 11.19–12.53 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) · `6a51745aa9ba62fe8b3e`

[Кадр сеанса · 54.19–54.98 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) · `a42301d0b875856bbe46`

[Кадр сеанса · 67.48–68.70 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) · `b5ab37f8ee260bb920ef`

[Кадр сеанса · 74.97–76.16 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) · `b56009b37224f9a9c133`

[Кадр сеанса · 78.55–79.20 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) · `a3150cdec3ea702d2e21`

[Кадр сеанса · 88.67–90.00 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) · `86c703c453e8a38e23ce`

[Источник](https://partyhat-play.live.engine.io/splat/v26/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `reveal` → `setTotalWin` → `finalWin`.

[Источник](https://partyhat-play.live.engine.io/splat/v26/)

## Движение до ввода · сравнение кадров

*Серия кадров*

От окончания первого захвата до начала второго прошло 1,67 с. При делении экрана на девять зон больше всего изменившихся пикселей оказалось справа посередине. Изменения выше порога затронули около 3,7% уменьшенного кадра. Слева и посередине показаны исходные состояния, справа изменения выделены тёплым цветом. Между захватами не подавалась команда спина, наведения или нажатия. Причину движения можно уточнить по видео.

[Два состояния до спина и карта различий · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) · `499368a87e270bd3e42b`

[Источник](https://partyhat-play.live.engine.io/splat/v26/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) · `5c3464ce234b4794ab5f`

[Источник](https://partyhat-play.live.engine.io/splat/v26/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 38 с от открытия.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/1dd2c7b5cdcb9cfe7687.webm)

[Источник](https://partyhat-play.live.engine.io/splat/v26/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 6,4 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 3,7 с от начала аудиозаписи (-15,0 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 60–250 Гц (85% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/67bc94eeb6ec6a935fdc.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) · `36dedd6f58baac3c4088`

[Источник](https://partyhat-play.live.engine.io/splat/v26/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.617 с | `sfx-sprite-J__uOmVM.mp3` | — |
| 3.352 с | `sfx-sprite-J__uOmVM.mp3` | — |
| 3.990 с | `sfx-sprite-J__uOmVM.mp3` | — |
| 4.033 с | `sfx-sprite-J__uOmVM.mp3` | — |
| 4.577 с | `sfx-sprite-J__uOmVM.mp3` | — |
| 4.578 с | `sfx-sprite-J__uOmVM.mp3` | — |

[Источник](https://partyhat-play.live.engine.io/splat/v26/)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v26. Адрес ведёт к фиксированному исходу 1422 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. В этом сеансе были технические паузы из-за нагрузки компьютера. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 41 · `references/replay-scenes/115/Кадры.html`

[Окно повтора · 3,69 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `4846473a366a700040aa`

[Окно повтора · 126,72 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `4eb89ae4c3cacf9ca403`

[Окно повтора · 200,97 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `b35e95fc9ad67f0a6c3e`

[Окно повтора · 265,66 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `6f650335c7be5d550380`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/6307a16cd2fc62104939.webm)

[Источник](https://partyhat-play.live.stake-engine.com/splat/v26/?replay=true&game=019d0170-4a58-7bc6-8788-1bf076dc1c1e&version=8&mode=base&event=1422&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Скаттер-граната сменяется деревянным тиром и работой маскота

*Кадры публичного повтора*

Памятка перед игрой показывает синий баллончик SCATTER, рисованный всплеск WILD и максимальный множитель 20,000×. Затем в базовом раунде видны три увеличенных SCATTER, а следом четвёртый в нижней правой клетке, рядом со стволом маркера. После них вместо обычных пяти барабанов на том же пейнтбольном поле встают девять мишеней. Обезьяна остаётся на своём месте справа, поднимает маркер, а на очередной мишени появляется розовая клякса. В своём переходе проверь, сохраняет ли такой неподвижный ориентир связь между первой и второй доской.

[Кадр повтора · 20,56 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `d397950a2e8eaa5ef5b5`

[Кадр повтора · 104,16 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `68931b606ce4632593dc`

[Кадр повтора · 111,31 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `9085a7024aa0c788c20f`

[Кадр повтора · 118,41 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `c23a7a5e93ac21fd3ec8`

[Источник](https://partyhat-play.live.stake-engine.com/splat/v26/?replay=true&game=019d0170-4a58-7bc6-8788-1bf076dc1c1e&version=8&mode=base&event=1422&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Количество фриспинов складывается из девяти открытых мишеней

*Кадры публичного повтора*

Цифры проявляются в трёх столбцах деревянной доски. Слева сверху вниз видны 1, 2, 1, в центре 3, 1, 3, справа 2, 2, 1. После раскрытия последней мишени сумма над ними ещё растёт, затем показывает 16. Следующая табличка повторяет 16 FREE SPINS, ниже — CLICK TO CONTINUE. По такой серии можно проверить и вычисление, и то, в какой момент зритель уже знает полную награду: сами слагаемые становятся доступны раньше центрального итога.

[Кадр повтора · 126,72 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `4eb89ae4c3cacf9ca403`

[Кадр повтора · 132,66 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `e8ca5b11fd83405f54b4`

[Кадр повтора · 143,94 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `f47b6e05e7f133a3fecf`

[Кадр повтора · 150,47 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `415d16b45617ad594911`

[Источник](https://partyhat-play.live.stake-engine.com/splat/v26/?replay=true&game=019d0170-4a58-7bc6-8788-1bf076dc1c1e&version=8&mode=base&event=1422&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Краска на переднем плане остаётся следом на арене

*Кадры публичного повтора*

За табличкой о 16 вращениях видны чистый газон и красные надувные укрытия. При переходе зелёные, бирюзовые и красные брызги на миг перекрывают пространство почти до самого игрока. В следующем состоянии они уходят с переднего плана, а укрытия и газон остаются разноцветными; к деревянной рамке прикреплён счётчик 0/3. Проверь в своём переходе, можно ли определить режим уже после исчезновения полноэкранного эффекта: у Splat для этого достаточно сравнить покрытие одной и той же площадки.

[Кадр повтора · 150,47 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `415d16b45617ad594911`

[Кадр повтора · 157,02 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `bb952caf601f4885ae98`

[Кадр повтора · 164,17 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `5f7b640699a394c5c8b7`

[Кадр повтора · 176,59 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `67644998d14e68831f86`

[Источник](https://partyhat-play.live.stake-engine.com/splat/v26/?replay=true&game=019d0170-4a58-7bc6-8788-1bf076dc1c1e&version=8&mode=base&event=1422&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Маскот опускает маркер, цветная линия обводит конкретные клетки

*Кадры публичного повтора*

Пока обезьяна справа держит маркер дулом вверх, слева на доске читаются WILD и зелёные кляксы 5×, 3× и 3×. Затем она целится горизонтально; поверх поля проходит тонкая цветная диагональ и появляется 0.30. Позднее другая ломаная поднимается от нижней левой кляксы к зелёной Q, рядом снова виден номинал. У своего маскота проверь, сохраняют ли кончик предмета, подсветка клетки и размер награды правильный порядок внимания, когда рядом несколько одинаковых множителей.

[Кадр повтора · 176,59 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `67644998d14e68831f86`

[Кадр повтора · 181,94 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `595542a8041ce1c7263f`

[Кадр повтора · 187,42 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `2e59063334d6650a7e17`

[Источник](https://partyhat-play.live.stake-engine.com/splat/v26/?replay=true&game=019d0170-4a58-7bc6-8788-1bf076dc1c1e&version=8&mode=base&event=1422&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Большой выигрыш меняет предмет вокруг суммы и уступает следующей раскладке

*Кадры публичного повтора*

У BIG WIN на тёмном поле видны голубое свечение, зелёная клякса и 50.65; на ступени EPIC WIN свечение розовое, рядом с титром появляются синяя граната и кольцо чеки, ниже — 89.20. Позднее доска вновь яркая, на ней другие клетки, очередная локальная сумма 0.50 и слева 0/4. Это подтверждает продолжение бонуса после титра. На стартовой карточке было заявлено $20,000, но в этой серии его конечное зачисление ещё не показано.

[Кадр повтора · 234,19 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `ea13d3135bc7c973a3b0`

[Кадр повтора · 240,12 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `46005ea5657e62f90da2`

[Кадр повтора · 246,20 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `acd3d29e09adcb52c8b9`

[Кадр повтора · 265,66 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `6f650335c7be5d550380`

[Источник](https://partyhat-play.live.stake-engine.com/splat/v26/?replay=true&game=019d0170-4a58-7bc6-8788-1bf076dc1c1e&version=8&mode=base&event=1422&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `6f650335c7be5d550380`

[Источник](https://partyhat-play.live.stake-engine.com/splat/v26/?replay=true&game=019d0170-4a58-7bc6-8788-1bf076dc1c1e&version=8&mode=base&event=1422&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 38, именованных клипов — 135. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| transition.json · transition · `Анимации.html#game=109&q=transition.json+transition` | Последний ключ 1,6667 с | Метки 0,7 с — `transit`. Кости `bone10`, `bone22`, `bone27`, `bone30`. |
| side_character.json · win_to_shoot · `Анимации.html#game=109&q=side_character.json+win_to_shoot` | Последний ключ 2,6667 с | Кости `head_head`, `head_control`, `ik_1`, `hip`. |
| SCATTER.json · win · `Анимации.html#game=109&q=SCATTER.json+win` | Последний ключ 1 с | Кости `scatter`, `h_symbol`, `scatter2`, `scatter3`. |
| element_11.json · win · `Анимации.html#game=109&q=element_11.json+win` | Последний ключ 0,6333 с | Кости `h_symbol4`, `vfx`, `11_amount`, `element_sdw_3`. |
| base_background_l.json · idle · `Анимации.html#game=109&q=base_background_l.json+idle` | Последний ключ 33,3333 с | Кости `cloud_51`, `cloud_50`, `cloud_49`, `cloud_48`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=109`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Горилла держит маркер справа так, что ствол обращён в сторону поля. WILD имеет форму цветного кляксообразного следа — связующий образ между персонажем и сеткой.

Пять карточек магазина располагаются в один ряд с отдельными иллюстрациями, ценами и действиями; старая раскладка остаётся размытой сзади.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/splat/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/07/partyhatplay-splat-slot-game-preview.webp)

[Splat · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `74fb2c1940ac47467006`

[Источник](https://bonustiime.com/slots/all-slots/splat/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/07/partyhatplay-splat-bonus-buy.webp)

[Splat · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `e9b8b6b47830d0e60058`

[Источник](https://bonustiime.com/slots/all-slots/splat/)

## Маскот и его реакции · side_character.json

*Настройки клиента*

В риге `side_character.json` 48 костей. Клипы в этой сборке: `idle`, `shooting`, `shoot_to_idle`, `win_to_shoot`. Последний ключ в файле: idle — 1.5 с, shooting — 1 с, shoot_to_idle — 2.1667 с, win_to_shoot — 2.6667 с.

[Источник](https://partyhat-play.live.engine.io/splat/v26/dev/Spines/Character/side_character.json)

## Символы, эффекты и движение · WILD.json

*Настройки клиента*

В риге `WILD.json` 16 костей. Клипы в этой сборке: `landing`, `win`. Последний ключ в файле: landing — 0.3333 с, win — 1 с.

[Источник](https://partyhat-play.live.engine.io/splat/v26/dev/Spines/Symbols/W/WILD.json)

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `pop_up.atlas`, `transition.atlas`, `fs_reelframe_counter.atlas`, `bonus_background.atlas`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://partyhat-play.live.engine.io/splat/v26/assets/index-DRTfnYF-.js)

## Маскот и его реакции · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `side_character.json`, `side_character.atlas`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://partyhat-play.live.engine.io/splat/v26/assets/index-DRTfnYF-.js)

## Задний план и оформление поля · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `base_background.atlas`, `e.background.spine.atlas`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://partyhat-play.live.engine.io/splat/v26/assets/index-DRTfnYF-.js)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `antisipation.atlas`, `WILD.json`, `WILD.atlas`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://partyhat-play.live.engine.io/splat/v26/assets/index-DRTfnYF-.js)

## Звуковые сигналы · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `sfx-sprite-J__uOmVM.mp3`, `sfx-sprite2-B0z325FL.mp3`, `game-sprite-B0HpHgnO.mp3`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://partyhat-play.live.engine.io/splat/v26/assets/index-DRTfnYF-.js)

## Показатели Engine Insights

*Справка*

Оборот 4 625 927 USD · игроков 651 · ставок 12 451 827 · RTP 97.70% · дата релиза по данным Engine 2026-06-06.

[Источник](https://studio.engine.io/insights/games/partyhat-play/splat?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Отдельного разбора пока нет |
| Поле, рисовка и нижняя панель | Опубликованный кадр · Серия кадров · Кадры публичного повтора · Настройки клиента |
| Символы и их движение | Рендер рига · Серия кадров · Кадры публичного повтора · Настройки клиента |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора · Серия кадров · Журнал демо · Кадры публичного повтора |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Серия кадров · Опубликованный кадр |
| Вход в бонус | Кадры публичного повтора · Настройки клиента |
| Бонусная игра | Справка · Данные публичного повтора · Кадры публичного повтора · Настройки клиента |
| Выход и зачисление | Настройки клиента |
| Маскот и взаимодействия | Рендер рига · Серия кадров · Кадры публичного повтора · Настройки клиента |
| Задний план и эффекты | Серия кадров · Кадры публичного повтора · Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Запись демо · Журнал демо · Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `c7780c38dfa3286d40ad`

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `74fb2c1940ac47467006` | `references/published-scenes/partyhat-play--splat-1.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `c08a37a578a53220b650` | `references/sources/catalog-2026-11.csv` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `74bb2a3a6daeefc41072` | `references/rig-previews/partyhat-play--splat.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `511e128792924d305685` | `references/replays/109.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `eb903bba689e64f41596` | `references/replays/109.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `d1adfb5387311ea8333c` | `references/studio-media/115-0.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `59834940214d5d8af890` | `references/observed/115/field.jpg` | [atlas-files-019.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) |
| `39ce0f58e78e73a2205d` | `references/observed/115/spin-b.jpg` | [atlas-files-019.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) |
| `6a51745aa9ba62fe8b3e` | `references/observed/115/spin-d.jpg` | [atlas-files-019.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) |
| `b5ab37f8ee260bb920ef` | `references/observed/115/panel-2.jpg` | [atlas-files-019.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) |
| `eb031e1ec9ea70d0e20f` | `references/observed/115/launch-initial.jpg` | [atlas-files-019.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) |
| `56e17ffe80634e535816` | `references/observed/115/opening.jpg` | [atlas-files-019.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) |
| `f6479d97c67db979c218` | `references/observed/115/entry-1.jpg` | [atlas-files-019.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) |
| `7428ac8505c48148a26d` | `references/observed/115/entry-2.jpg` | [atlas-files-019.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) |
| `97aeace5e62741e9bf56` | `references/observed/115/idle-b.jpg` | [atlas-files-019.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) |
| `63a8240ad1af7bf8364d` | `references/observed/115/spin-a.jpg` | [atlas-files-019.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) |
| `70e2404f9817651a262d` | `references/observed/115/spin-c.jpg` | [atlas-files-019.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) |
| `a42301d0b875856bbe46` | `references/observed/115/panel-1.jpg` | [atlas-files-019.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) |
| `b56009b37224f9a9c133` | `references/observed/115/rules-candidate.jpg` | [atlas-files-019.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) |
| `a3150cdec3ea702d2e21` | `references/observed/115/panel-3.jpg` | [atlas-files-019.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) |
| `86c703c453e8a38e23ce` | `references/observed/115/panel-4.jpg` | [atlas-files-019.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) |
| `499368a87e270bd3e42b` | `references/observed/115/idle-motion.jpg` | [atlas-files-019.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) |
| `5c3464ce234b4794ab5f` | `references/observed/115/spin-sequence.jpg` | [atlas-files-019.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) |
| `1dd2c7b5cdcb9cfe7687` | `references/observed/115/demo.webm` | [1dd2c7b5cdcb9cfe7687.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/1dd2c7b5cdcb9cfe7687.webm) |
| `67bc94eeb6ec6a935fdc` | `references/observed/115/spin.opus` | [67bc94eeb6ec6a935fdc.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/67bc94eeb6ec6a935fdc.opus) |
| `36dedd6f58baac3c4088` | `references/observed/115/audio-levels.png` | [atlas-files-019.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) |
| `21b208e362a9633f4a6c` | `references/replay-scenes/115/Кадры.html` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `4846473a366a700040aa` | `references/replay-scenes/115/open-0.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `4eb89ae4c3cacf9ca403` | `references/replay-scenes/115/play-13.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `b35e95fc9ad67f0a6c3e` | `references/replay-scenes/115/play-25.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `6f650335c7be5d550380` | `references/replay-scenes/115/play-34.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `6307a16cd2fc62104939` | `references/replay-scenes/115/replay.webm` | [6307a16cd2fc62104939.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/6307a16cd2fc62104939.webm) |
| `d397950a2e8eaa5ef5b5` | `references/replay-scenes/115/open-3.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `68931b606ce4632593dc` | `references/replay-scenes/115/play-10.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `9085a7024aa0c788c20f` | `references/replay-scenes/115/play-11.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `c23a7a5e93ac21fd3ec8` | `references/replay-scenes/115/play-12.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `e8ca5b11fd83405f54b4` | `references/replay-scenes/115/play-14.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `f47b6e05e7f133a3fecf` | `references/replay-scenes/115/play-16.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `415d16b45617ad594911` | `references/replay-scenes/115/play-17.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `bb952caf601f4885ae98` | `references/replay-scenes/115/play-18.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `5f7b640699a394c5c8b7` | `references/replay-scenes/115/play-19.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `67644998d14e68831f86` | `references/replay-scenes/115/play-21.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `595542a8041ce1c7263f` | `references/replay-scenes/115/play-22.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `2e59063334d6650a7e17` | `references/replay-scenes/115/play-23.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `ea13d3135bc7c973a3b0` | `references/replay-scenes/115/play-29.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `46005ea5657e62f90da2` | `references/replay-scenes/115/play-30.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `acd3d29e09adcb52c8b9` | `references/replay-scenes/115/play-31.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `e9b8b6b47830d0e60058` | `references/published-scenes/partyhat-play--splat-2.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `c7780c38dfa3286d40ad` | `references/production/109-splat.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
