# Tome of Hercules · Valkyrie

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№100 среди слотов, №106 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/valkyrie/tome-of-hercules?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/valkyrie/tome-of-hercules)

## Рисовка и читаемость · Объём и блики, Портретная иллюстрация

*Опубликованный кадр*

В Tome of Hercules углы клеток и амулеты окованы золотом, драгоценные камни выделены отдельными бликами на чёрном. Трёхголовый пёс в разорванной золотой рамке занимает сразу несколько клеток, а маленькая львиная голова с ×3 помещается в одну. На фоне светлых полотнищ справа отчётливо читаются дубина, броня и плащ героя.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `7f2892d36719bad97624`

[Источник](https://bonustiime.com/slots/all-slots/tome-of-hercules/)

## Кластер, удар и освобождение поля

*Справка*

На поле 5×5 совпадение начинается с четырёх одинаковых соседей. Каскад может оплатить несколько групп за одно нажатие. В правилах выделены Slash & Consume, Free Spins и Cerberus Spin. База стоит 1×, ante — 2×.

[Источник](https://studio.engine.io/insights/games/valkyrie/tome-of-hercules?range=30d)

## Проверка для своего прототипа

*Гипотеза*

Покажи одну оплату до первого исчезновения группы. После удара Геракла зритель должен различить, какие предметы уже оплачены и какие участвуют в следующем каскаде.

[Источник](https://studio.engine.io/insights/games/valkyrie/tome-of-hercules?range=30d)

## Цепи стягиваются вокруг центра перехода · рендер рига

*Рендер рига*

В начале клипа несколько изогнутых цепей лежат над широким золотым вихрем. На 0,227 с их концы сближаются, на 0,353 с светлая область заметно уменьшилась. На 0,493 с остаётся маленькая спираль, к 0,667 с исчезает и она. Такой рисунок переводит взгляд к точке, в которой может проявиться следующий объект. Он показывает только слой перехода, а расположение нового объекта проверяется по игровому кадру.

Публичная сборка v11, экспорт Spine 4.2.43, клип transition. Шесть поз рассчитаны официальным spine-pixi-v8 4.2.74 при постоянном масштабе. Метки относятся к локальному времени клипа. Фактический запуск в игре проверяется по записи. [Атлас рига](https://valkyrie.live.engine.io/tome-of-hercules/v11/assets/spines/transition/cerberus_transition.atlas)

[Шесть поз · transition · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `7a40157bd4b824cd6cd2`

[Источник](https://valkyrie.live.engine.io/tome-of-hercules/v11/assets/spines/transition/cerberus_transition.json)

## Публичный повтор максимального выигрыша · base

*Источник повтора*

На карточке Tome of Hercules кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 148172 в режиме base, клиент v11, версия математики 9. Кнопка вернула для этого исхода максимум 4 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://valkyrie.live.stake-engine.com/tome-of-hercules/v11/?replay=true&game=019f4200-e337-76d7-bc99-700226acd219&version=9&mode=base&event=148172&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/tome-of-hercules/)

## Опыт, клетки-триггеры и Цербер меняют функцию Wild по ходу одного исхода

*Данные повтора*

До бонуса серия кластеров накапливает опыт и трижды запускает функции. Перед выдачей восьми вращений счётчик опыта достигает 82. Поле получает 12 клеток-триггеров. Сначала активируются сразу восемь, а затем Wild расчищают клетки по направлению и получают опыт за результат. В конце появляется закреплённый Цербер на четырёх позициях. Бонус отдельно приносит 3 996,7×, окончательные 4 000× включают выигрыш базовой части. Для переноса этого приёма полезно различать счёт опыта и денежную сумму.

Итог раунда 148172 — 4 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019f4200-e337-76d7-bc99-700226acd219/9/base/148172)

[Источник](https://valkyrie.live.stake-engine.com/tome-of-hercules/v11/?replay=true&game=019f4200-e337-76d7-bc99-700226acd219&version=9&mode=base&event=148172&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/tome-of-hercules/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `base`, версия математики 9, ID исхода 148172. В ответе Engine указан множитель выплаты 4000×. Множитель стоимости режима 1×. В списке состояния 358 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 6 | Поле и особые события | `tumbleInit` | — |
| 84 | Завершение расчёта | `setTotalWin` | amount = 2840 |
| 85 | Запуск или шаг бонуса | `freeSpinTrigger` | назначено FS = 8 |
| 353 | Поле и особые события | `tumbleDown` | — |
| 358 | Завершение расчёта | `finalWin` | amount = 400000 |

По порядку первого появления типы событий шли так: `setTriggerBoxes` (2×) → `reveal` (3×) → `winInfo` (58×) → `setXP` (16×) → `explodeWinSymbols` (56×) → `tumbleInit` (57×) → `tumbleExplode` (57×) → `tumbleDown` (57×) → `useFeature` (3×) → `spawnWilds` (11×) → `completedFeature` (3×) → `wildConsume` (4×) → `setTotalWin` (11×) → `freeSpinTrigger` → `activateTriggerBoxes` (4×) → `updateFreeSpin` (8×) → `wildSlash` (3×) → `spawnCerberus` → `wincap` → `freeSpinEnd` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=100`

[Читать последовательность · 358 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `36362703497151837cd5`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `14b984d6df66c1106345`

[Открыть этот повтор в официальном клиенте](https://valkyrie.live.stake-engine.com/tome-of-hercules/v11/?replay=true&game=019f4200-e337-76d7-bc99-700226acd219&version=9&mode=base&event=148172&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019f4200-e337-76d7-bc99-700226acd219/9/base/148172)

## Фолиант на бесцветном каменном фоне · иллюстрация издателя

*Обложка*

Обложку фолианта стягивают цепи, а бронзовый портрет и название вписаны между металлическими углами. Двор с колоннами почти монохромный. Так книга сохраняет объём даже в уменьшенной миниатюре.

[Опубликованная иллюстрация · Engine Insights · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `7c41e1147426fb5f5fa2`

[Источник](https://studio.engine.io/api/asset/image/01a0a11f-ed33-7909-a507-c6f0504915dd)

## Левая миниатюра повторяет координату W на опустевшем поле

*Серия кадров*

До спина на доске 5×5 крупный Цербер занимает квадрат на двух правых барабанах. Во время зафиксированного спина символы исчезают, кроме золотой W в левом верхнем углу. Такая же W видна в левом верхнем углу маленькой сетки под круглым индикатором. Пока большие символы меняются, игроку остаётся неподвижная координата. Справа Геркулес продолжает стоять у шатра, поэтому размер свободной части поля не меняется.

[26.86–28.06 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `bd01486858f6644b870c`

[3.50–4.16 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `cc1094deecd65817def8`

[10.61–11.23 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) · `d5a9fe30ebe17cd60724`

[Источник](https://valkyrie.live.engine.io/tome-of-hercules/v11/)

## Меню с единственным модификатором оставляет воздух вокруг цены

*Серия кадров*

Над сильно расфокусированным лагерем в центре остаётся одна карточка EXTRA WILD SQUARE. Два наложенных друг на друга золотых квадрата показывают объект усиления, ниже видны $2.00 и ACTIVATE. Ставка $1.00 с −/+ вынесена наверх, крестик — в правый угол. При единственном варианте покупку полезно проверить именно на читаемость связи между текущей ставкой и указанной ценой.

[64.84–65.47 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `bf9883fb6ea932eaecaa`

[Источник](https://valkyrie.live.engine.io/tome-of-hercules/v11/)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 13. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 1 демораунда(ов).

[Кадр сеанса · 14.97–15.59 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `07d184183e500b495213`

[Кадр сеанса · 22.69–23.38 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `6f2b2b2410d7b6000560`

[Кадр сеанса · 26.86–28.06 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `bd01486858f6644b870c`

[Кадр сеанса · 30.48–31.14 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `679e948a3fdd6781922b`

[После ввода спина · 1.09–2.28 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `2e7db967697202db85ad`

[После ввода спина · 3.50–4.16 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `cc1094deecd65817def8`

[После ввода спина · 5.84–6.44 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `d64b4e555500063878ea`

[После ввода спина · 10.61–11.23 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) · `d5a9fe30ebe17cd60724`

[Кадр сеанса · 49.45–50.16 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `89bfd2db8cd19e6c9442`

[Кадр сеанса · 64.84–65.47 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `bf9883fb6ea932eaecaa`

[Кадр сеанса · 70.19–70.80 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `a2018c0e9436b000bae8`

[Кадр сеанса · 77.92–78.50 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `9adf8a7b8740b59de3e5`

[Кадр сеанса · 87.41–88.03 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `f0cc5bacd763d3e983de`

[Источник](https://valkyrie.live.engine.io/tome-of-hercules/v11/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `setTriggerBoxes` → `reveal` → `setXP` → `setTotalWin` → `finalWin`.

[Источник](https://valkyrie.live.engine.io/tome-of-hercules/v11/)

## Движение до ввода · сравнение кадров

*Серия кадров*

От окончания первого захвата до начала второго прошло 2,42 с. При делении экрана на девять зон больше всего изменившихся пикселей оказалось справа посередине. Изменения выше порога затронули около 6,9% уменьшенного кадра. Слева и посередине показаны исходные состояния, справа изменения выделены тёплым цветом. Между захватами не подавалась команда спина, наведения или нажатия. Причину движения можно уточнить по видео.

[Два состояния до спина и карта различий · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `fa502c9d3147b7b41713`

[Источник](https://valkyrie.live.engine.io/tome-of-hercules/v11/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) · `3f864b74518ee300025d`

[Источник](https://valkyrie.live.engine.io/tome-of-hercules/v11/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 36 с от открытия.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/ebad07d84f572a2bc212.webm)

[Источник](https://valkyrie.live.engine.io/tome-of-hercules/v11/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 5,9 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 4,1 с от начала аудиозаписи (-35,4 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 60–250 Гц (85% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/575971dd1e036b860378.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `4ab884c19aebffdabea4`

[Источник](https://valkyrie.live.engine.io/tome-of-hercules/v11/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.558 с | `sounds.ogg` | sfx_btn_general |
| 2.413 с | `sounds.ogg` | sfx_reelstart |
| 4.753 с | `sounds.ogg` | sfx_reelstop |
| 5.890 с | `sounds.ogg` | sfx_char_idle |

[Источник](https://valkyrie.live.engine.io/tome-of-hercules/v11/assets/audio/sounds.json)

## Рисовка обложки

*Обложка*

Одна коричневая книга с золотой круглой печатью

[Источник](https://studio.engine.io/api/asset/image/01a0bdbf-ec2c-736e-90ff-0cbb6b2bf033)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v11. Адрес ведёт к фиксированному исходу 148172 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 39 · `references/replay-scenes/106/Кадры.html`

[Окно повтора · 3,56 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `8efe6b0f4c30f3e5af01`

[Окно повтора · 92,36 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `aba01afa62531e5ab9a1`

[Окно повтора · 177,39 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `a410335915cfaeb5a8bb`

[Окно повтора · 262,76 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `dc4cd8419507483632d3`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/568ff09c1e6e545efaab.webm)

[Источник](https://valkyrie.live.stake-engine.com/tome-of-hercules/v11/?replay=true&game=019f4200-e337-76d7-bc99-700226acd219&version=9&mode=base&event=148172&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Три места показывают разное — выделенные клетки, опыт и сумму оплаты

*Кадры публичного повтора*

У Геракла одно и то же действие можно читать на трёх масштабах. При общей темноте поля остаются яркими три синих камня и львиная голова ×2. В круге слева уже 12, под ним список показывает синий символ ×4 за 0.20, красный ×4 за 0.20, фиолетовый ×4 за 0.90. Внизу WIN ещё $0.00. После исчезновения четырёх выделенных символов наверху остаются пустые клетки и золотой след, а список сохраняется. В своём каскаде проверь, сможет ли зритель отличить число опыта в круге от денег в списке, пока итог ещё не перенесли в нижнюю панель.

[Кадр повтора · 22,30 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `eb58eb502ca97e0bc208`

[Кадр повтора · 37,16 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `2ed21a8b59a05e570948`

[Кадр повтора · 52,58 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `5cfb2dd245b9622b3ba6`

[Кадр повтора · 59,11 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `bc865e62252451944feb`

[Источник](https://valkyrie.live.stake-engine.com/tome-of-hercules/v11/?replay=true&game=019f4200-e337-76d7-bc99-700226acd219&version=9&mode=base&event=148172&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Три книги раскрываются на диагонали, четвёртая остаётся на месте

*Кадры публичного повтора*

Перед эффектом видны четыре закрытых тома: один в левом верхнем углу, два рядом в середине, ещё один справа вверху. Через поле проходит яркая золотая полоса от зелёного щита внизу слева к правому верхнему углу, три книги на её пути раскрыты. После расчистки одиночная верхняя левая книга по-прежнему закрыта. Если свой эффект выбирает часть одинаковых символов, проверь, различимы ли край луча, раскрытый предмет и такой же предмет вне зоны действия. Здесь это видно даже без подписи.

[Кадр повтора · 140,50 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `4c714fa827017eb607d0`

[Кадр повтора · 148,76 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `678e5d74d2bf10ef3e56`

[Кадр повтора · 157,69 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `572fdce07bfeec25c3de`

[Источник](https://valkyrie.live.stake-engine.com/tome-of-hercules/v11/?replay=true&game=019f4200-e337-76d7-bc99-700226acd219&version=9&mode=base&event=148172&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Перед бонусом меняются место, эмблема и счётчик, Геракл остаётся узнаваем

*Кадры публичного повтора*

Сначала поле стоит между палатками на земле. Его на миг закрывают коронованный лев, цепи и плотное белое облако. Затем вокруг той же раскладки уже каменные колонны и мозаичный пол, в левой эмблеме видны три головы Цербера, а рядом со ставкой — WILD SPAWNS LEFT 8. Сам Геракл остаётся справа с дубиной на плече, сумма $28.40 переходит через весь переход. На следующих кадрах фиолетовые метки на клетках повторяются на маленькой карте слева. Для своего входа удобно проверить, может ли зритель назвать изменившееся правило по панели, одновременно узнав героя и предыдущую сумму.

[Кадр повтора · 199,25 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `27cdc5ea5791fd6f0112`

[Кадр повтора · 208,14 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `a699e42d6fe8e9762a12`

[Кадр повтора · 215,26 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `a5c1b9765b5182483f8b`

[Кадр повтора · 233,70 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `929a2a4034897c7f8f16`

[Источник](https://valkyrie.live.stake-engine.com/tome-of-hercules/v11/?replay=true&game=019f4200-e337-76d7-bc99-700226acd219&version=9&mode=base&event=148172&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Расстановка меток переживает расчёт и остаётся видна под книгами

*Кадры публичного повтора*

На бонусной доске с восемью оставшимися появлениями Wild видна группа фиолетовых клеток с головой льва. После нового заполнения контуры остаются вокруг символов, а на следующем расчёте открытые книги перекрывают только часть фиолетовых ячеек. На последнем кадре индикатор доходит до 7, внизу WIN $113.60, в окне всё ещё храм. Левую миниатюру можно сопоставить с клетками, часть которых временно заслонила крупная анимация. Центральный итог $4,000.00 был указан только в параметрах запуска этого фрагмента.

[Кадр повтора · 233,70 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `929a2a4034897c7f8f16`

[Кадр повтора · 247,34 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `b84472944425f29c25ec`

[Кадр повтора · 262,76 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `dc4cd8419507483632d3`

[Источник](https://valkyrie.live.stake-engine.com/tome-of-hercules/v11/?replay=true&game=019f4200-e337-76d7-bc99-700226acd219&version=9&mode=base&event=148172&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `dc4cd8419507483632d3`

[Источник](https://valkyrie.live.stake-engine.com/tome-of-hercules/v11/?replay=true&game=019f4200-e337-76d7-bc99-700226acd219&version=9&mode=base&event=148172&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 30, именованных клипов — 102. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| cerberus_transition.json · transition · `Анимации.html#game=100&q=cerberus_transition.json+transition` | Последний ключ 0,6667 с | Метки 0,4 с — `move`. Кости `chain3_11`, `chain4_15`, `chains2_22`, `Swirl`. |
| character.json · big_win · `Анимации.html#game=100&q=character.json+big_win` | Последний ключ 1,5667 с | Кости `fire_1_2`, `fire_1_3`, `fire_1_4`, `fire_1_5`. |
| Counters.json · Eye_anim/eye_win · `Анимации.html#game=100&q=Counters.json+Eye_anim%2Feye_win` | Последний ключ 0,5 с | Кости `Counter_glow`, `Counter_glow_add`, `eyelash`, `eyelash_low`. |
| apple.json · on_hit · `Анимации.html#game=100&q=apple.json+on_hit` | Последний ключ 1 с | Кости `apple`, `back_glow`, `gl1`, `gl3`. |
| bigwin.json · idle · `Анимации.html#game=100&q=bigwin.json+idle` | Последний ключ 2,3333 с | Кости `big`, `big_text4`, `big_win_text4`, `glou7`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=100`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Крупный бык перекрывает несколько клеток в золотой рамке. Слева от поля есть отдельная маленькая сетка и круглый индикатор.

В магазине единственный модификатор Extra Wild Square представлен схемой из двух накладывающихся квадратов над ценой и Activate.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/tome-of-hercules/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/09/valkyrie-tome-of-hercules-slot-game-preview.webp)

[Tome of Hercules · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `7f2892d36719bad97624`

[Источник](https://bonustiime.com/slots/all-slots/tome-of-hercules/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/09/valkyrie-tome-of-hercules-bonus-buy.webp)

[Tome of Hercules · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `5c41701d4f1821b6b45e`

[Источник](https://bonustiime.com/slots/all-slots/tome-of-hercules/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/09/valkyrie-tome-of-hercules-intro-screen.webp)

[Tome of Hercules · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `dcb12fec14388c587379`

[Источник](https://bonustiime.com/slots/all-slots/tome-of-hercules/)

## Маскот и его реакции · character.json

*Настройки клиента*

В риге `character.json` 126 костей. Клипы в этой сборке: `bait`, `big_win`, `idle`, `max_win`, `mega_win`. Последний ключ в файле: bait — 1.4333 с, big_win — 1.5667 с, idle — 2.3333 с, max_win — 1.6333 с, mega_win — 1.4 с.

[Источник](https://valkyrie.live.engine.io/tome-of-hercules/v11/assets/spines/character/character.json)

## Выигрышные экраны и счёт · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `nicewin.atlas`, `nicewin.json`, `bigwin.atlas`, `bigwin.json`, `megawin.atlas`, `megawin.json`, `insanewin.atlas`, `insanewin.json`, `maxwin.atlas`, `maxwin.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/tome-of-hercules/v11/)

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `outro.atlas`, `outro.json`, `intro.atlas`, `intro.json`, `transition.atlas`, `transition.json`, `cerberus_transition.atlas`, `cerberus_transition.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/tome-of-hercules/v11/)

## Маскот и его реакции · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `character.atlas`, `character.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/tome-of-hercules/v11/)

## Задний план и оформление поля · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `foreground_basegame.atlas`, `foreground_basegame.json`, `foreground_freeegame.atlas`, `foreground_freegame.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/tome-of-hercules/v11/)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `symbols.json`, `high_symbols.atlas`, `coin.json`, `chalice.json`, `apple.json`, `sword.json`, `low_symbols.atlas`, `green.json`, `blue.json`, `purple.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/tome-of-hercules/v11/)

## Звуки и музыка · карта клиента

*Настройки клиента*

Имена взяты из звуковой карты этой версии. Они позволяют найти дорожки остановки, расчёта или перехода. Синхронность с жестом и слышимая громкость требуют записи.

| Группа | Идентификаторы |
|---|---|
| Посадка и остановки | `sfx_reelstop` |
| Выигрыш и счёт | `sfx_book_win`, `sfx_cerberus_win`, `sfx_countup_loop`, `sfx_high_win`, `sfx_lion_win`, `sfx_low_win`, `sfx_popup_bigwin`, `sfx_popup_bigwin_out` |
| scene | `bgm_basegame`, `bgm_freegame`, `sfx_cerberus_transition`, `sfx_transition` |
| mechanic | `sfx_book_explode`, `sfx_high_explode`, `sfx_lion_explode`, `sfx_low_explode` |

[Источник](https://valkyrie.live.engine.io/tome-of-hercules/v11/assets/audio/sounds.json)

## Показатели Engine Insights

*Справка*

Оборот 4 919 654 USD · игроков 7 941 · ставок 12 276 002 · RTP 96.70% · дата релиза по данным Engine 2026-09-15.

[Источник](https://studio.engine.io/insights/games/valkyrie/tome-of-hercules?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Опубликованный кадр · Серия кадров · Кадры публичного повтора · Настройки клиента |
| Символы и их движение | Рендер рига · Данные повтора · Кадры публичного повтора · Настройки клиента |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора · Журнал демо · Кадры публичного повтора · Настройки клиента |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Серия кадров · Опубликованный кадр |
| Вход в бонус | Кадры публичного повтора · Настройки клиента |
| Бонусная игра | Данные публичного повтора · Кадры публичного повтора · Настройки клиента |
| Выход и зачисление | Настройки клиента |
| Маскот и взаимодействия | Серия кадров · Кадры публичного повтора · Настройки клиента |
| Задний план и эффекты | Рендер рига · Кадры публичного повтора · Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Запись демо · Журнал демо · Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `c327592dccea8d100ebd`

[Engine Insights](https://studio.engine.io/insights/games/valkyrie/tome-of-hercules)

[Обложка издателя](https://studio.engine.io/api/asset/image/01a0bdbf-ec2c-736e-90ff-0cbb6b2bf033)

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `7f2892d36719bad97624` | `references/published-scenes/valkyrie--tome-of-hercules-1.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `7a40157bd4b824cd6cd2` | `references/rig-previews/valkyrie--tome-of-hercules.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `36362703497151837cd5` | `references/replays/100.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `14b984d6df66c1106345` | `references/replays/100.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `7c41e1147426fb5f5fa2` | `references/studio-media/106-0.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `bd01486858f6644b870c` | `references/observed/106/field.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `cc1094deecd65817def8` | `references/observed/106/spin-b.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `d5a9fe30ebe17cd60724` | `references/observed/106/spin-d.jpg` | [atlas-files-019.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) |
| `bf9883fb6ea932eaecaa` | `references/observed/106/panel-1.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `07d184183e500b495213` | `references/observed/106/opening.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `6f2b2b2410d7b6000560` | `references/observed/106/entry-1.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `679e948a3fdd6781922b` | `references/observed/106/idle-b.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `2e7db967697202db85ad` | `references/observed/106/spin-a.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `d64b4e555500063878ea` | `references/observed/106/spin-c.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `89bfd2db8cd19e6c9442` | `references/observed/106/controls-attempt.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `a2018c0e9436b000bae8` | `references/observed/106/panel-2.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `9adf8a7b8740b59de3e5` | `references/observed/106/panel-3.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `f0cc5bacd763d3e983de` | `references/observed/106/panel-4.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `fa502c9d3147b7b41713` | `references/observed/106/idle-motion.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `3f864b74518ee300025d` | `references/observed/106/spin-sequence.jpg` | [atlas-files-019.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-019.zip) |
| `ebad07d84f572a2bc212` | `references/observed/106/demo.webm` | [ebad07d84f572a2bc212.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/ebad07d84f572a2bc212.webm) |
| `575971dd1e036b860378` | `references/observed/106/spin.opus` | [575971dd1e036b860378.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/575971dd1e036b860378.opus) |
| `4ab884c19aebffdabea4` | `references/observed/106/audio-levels.png` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `0d692c06cd72f49ab931` | `references/replay-scenes/106/Кадры.html` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `8efe6b0f4c30f3e5af01` | `references/replay-scenes/106/open-0.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `aba01afa62531e5ab9a1` | `references/replay-scenes/106/play-8.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `a410335915cfaeb5a8bb` | `references/replay-scenes/106/play-20.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `dc4cd8419507483632d3` | `references/replay-scenes/106/play-32.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `568ff09c1e6e545efaab` | `references/replay-scenes/106/replay.webm` | [568ff09c1e6e545efaab.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/568ff09c1e6e545efaab.webm) |
| `eb58eb502ca97e0bc208` | `references/replay-scenes/106/open-4.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `2ed21a8b59a05e570948` | `references/replay-scenes/106/play-0.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `5cfb2dd245b9622b3ba6` | `references/replay-scenes/106/play-2.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `bc865e62252451944feb` | `references/replay-scenes/106/play-3.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `4c714fa827017eb607d0` | `references/replay-scenes/106/play-15.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `678e5d74d2bf10ef3e56` | `references/replay-scenes/106/play-16.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `572fdce07bfeec25c3de` | `references/replay-scenes/106/play-17.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `27cdc5ea5791fd6f0112` | `references/replay-scenes/106/play-23.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `a699e42d6fe8e9762a12` | `references/replay-scenes/106/play-24.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `a5c1b9765b5182483f8b` | `references/replay-scenes/106/play-25.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `929a2a4034897c7f8f16` | `references/replay-scenes/106/play-28.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `b84472944425f29c25ec` | `references/replay-scenes/106/play-30.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `5c41701d4f1821b6b45e` | `references/published-scenes/valkyrie--tome-of-hercules-2.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `dcb12fec14388c587379` | `references/published-scenes/valkyrie--tome-of-hercules-3.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `c327592dccea8d100ebd` | `references/production/100-tome-of-hercules.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
