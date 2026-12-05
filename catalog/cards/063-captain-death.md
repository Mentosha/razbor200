# Captain Death · Valkyrie

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№63 среди слотов, №68 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/valkyrie/captain-death?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/valkyrie/captain-death)

## Рисовка и читаемость · Живописный фон, Объём и блики

*Опубликованный кадр*

У Captain Death свет от фонаря зеленит борт, мачты и складки одежды капитана. На бордовой доске та же сыроватая палитра собрана в плотные портреты морских чудовищ и металлические буквы. Сундук SCATTER получает заметное тёплое пятно в центре холодной сцены.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `458e127578d07eed1aef`

[Источник](https://bonustiime.com/slots/all-slots/captain-death/)

## Пушка добавляет специальные знаки в уже начавшийся раунд

*Справка*

На 5×4 три совпадения на соседних барабанах запускают падение. После каждого каскада общий множитель удваивается от ×1 и на очищенном месте появляется wild. Wild Cannon добавляет до пяти wild, Bonus Cannon в базе — 3–5 scatter.

[Источник](https://studio.engine.io/insights/games/valkyrie/captain-death?range=30d)

## Режимы и условия

*Справка*

Три, четыре и пять scatter дают 8, 10 и 15 FS с общим накопительным множителем. Bonus Enhancer 4×, Cannon Spin и Bonus по 100×, Super 250×, Mystery 500×.

[Источник](https://studio.engine.io/insights/games/valkyrie/captain-death?range=30d)

## Проверка для своего прототипа

*Гипотеза*

Чтобы новые wild отличались от обычной замены после каскада, покажите первый снаряд и его цель до остальных выстрелов. Для Bonus Cannon оставьте все попавшие scatter видимыми до объявления количества FS.

## Спокойный цикл можно прочитать по руке с фонарём · рендер рига

*Рендер рига*

У призрачного капитана в зелёном облике основная поза почти не меняется. Фонарь на 1,440 с приподнят, на 4,770 с отнесён дальше вправо. На 9,000 с он снова оказывается около клинка. Для похожего фонового движения проверьте, чтобы амплитуда руки и пятно света не затрагивали край игрового поля в середине цикла.

Публичная сборка v6, экспорт Spine 4.2.43, клип idle, облик green. Шесть поз рассчитаны официальным spine-pixi-v8 4.2.74 при постоянном масштабе. Метки относятся к локальному времени клипа. Фактический запуск в игре проверяется по записи. [Атлас рига](https://valkyrie.live.engine.io/captain-death/v6/assets/spines/character/character.atlas)

[Шесть поз · idle, облик green · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `f3488ddf63b839e3c9ee`

[Источник](https://valkyrie.live.engine.io/captain-death/v6/assets/spines/character/character.json)

## Публичный повтор максимального выигрыша · base

*Источник повтора*

На карточке Captain Death кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 18184 в режиме base, клиент v6, версия математики 15. Кнопка вернула для этого исхода максимум 100 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://valkyrie.live.stake-engine.com/captain-death/v6/?replay=true&game=019c217a-74d9-7ba5-bd96-f36b36d215fa&version=15&mode=base&event=18184&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/captain-death/)

## Общий множитель удваивается от ×2 до ×16 384

*Данные повтора*

В начале раунда журнал уже устанавливает ×2 и добавляет Wild. Четыре позиции затем переводят игру в freegame2 на десять вращений. Появления новых Wild сопровождают серию удвоений общего множителя. В последних четырёх обновлениях читаются ×2 048, ×4 096, ×8 192 и ×16 384. Последнее значение показывает состояние счётчика, а отдельной записью установлен итог в 100 000×. Это две разные величины для интерфейса.

Итог раунда 18184 — 100 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019c217a-74d9-7ba5-bd96-f36b36d215fa/15/base/18184)

[Источник](https://valkyrie.live.stake-engine.com/captain-death/v6/?replay=true&game=019c217a-74d9-7ba5-bd96-f36b36d215fa&version=15&mode=base&event=18184&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/captain-death/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `base`, версия математики 15, ID исхода 18184. В ответе Engine указан множитель выплаты 100000×. Множитель стоимости режима 1×. В списке состояния 112 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 4 | Поле и особые события | `tumbleInit` | — |
| 15 | Завершение расчёта | `setTotalWin` | amount = 660 |
| 16 | Запуск или шаг бонуса | `freeSpinTrigger` | назначено FS = 10, позиций в списке 4 |
| 106 | Поле и особые события | `tumbleDown` | — |
| 112 | Завершение расчёта | `finalWin` | amount = 10000000 |

По порядку первого появления типы событий шли так: `reveal` (8×) → `winInfo` (14×) → `updateGlobalMult` (14×) → `tumbleInit` (13×) → `tumbleExplode` (13×) → `spawnWild` (13×) → `tumbleDown` (13×) → `setWin` (4×) → `setTotalWin` (8×) → `freeSpinTrigger` → `updateFreeSpin` (7×) → `spawnSymbols` → `wincap` → `freeSpinEnd` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=063`

[Читать последовательность · 112 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `21c82a66f6fcd428ff18`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `32c9394b4fd78f548dbe`

[Открыть этот повтор в официальном клиенте](https://valkyrie.live.stake-engine.com/captain-death/v6/?replay=true&game=019c217a-74d9-7ba5-bd96-f36b36d215fa&version=15&mode=base&event=18184&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019c217a-74d9-7ba5-bd96-f36b36d215fa/15/base/18184)

## Корабельный борт разделяет смену раскладок и смену режима

*Серия кадров*

Между двумя заполненными полями видна сплошная поверхность из вертикальных тёмных досок. Верхний ряд круглых отметок, капитан слева и зелёный силуэт корабля справа остаются видны. В горизонтальном меню пять вариантов стоят в два ряда, в портрете под ставкой $1 помещается одна полная карта Bonus Enhancer и верх следующей Cannon Spin. Рисунок корабельных досок связывает темы поля и окружения, а однотонная середина подчёркивает момент нового заполнения.

[12.94–13.45 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `b21707b6394ce82bc31c`

[26.34–26.56 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `4285e57f5133e72e4e6b`

[33.53–33.72 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `46a358516f321d3f1cd3`

[63.98–64.45 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `d4064cda84be33c70395`

[65.14–65.22 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `8f8abf8221f2b2ac7323`

## Фонарь и сабля движутся раздельно до ввода

*Серия кадров*

Между двумя кадрами покоя у скелета капитана левая для зрителя рука по-прежнему держит эфес, а кончик сабли на противоположном краю чуть поднят. Зелёный фонарь в другой руке оказывается ниже относительно сабли. Изгиб щупалец и подол плаща также отличаются. Положение капитана относительно края доски сохраняется, команды спина между кадрами не было.

[12.94–13.45 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `b21707b6394ce82bc31c`

[15.31–15.75 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `2ded8a87e69f7f2c1848`

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 24. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 4 демораунда(ов).

[Кадр сеанса · 2.75–2.77 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `710789fdb5bf1c12fb47`

[Кадр сеанса · 9.14–9.22 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `daf13aeefbc6e95d57ed`

[Кадр сеанса · 11.50–11.72 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `6172803eb45941bd8187`

[Кадр сеанса · 12.94–13.45 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `b21707b6394ce82bc31c`

[Кадр сеанса · 15.31–15.75 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `2ded8a87e69f7f2c1848`

[После ввода спина · 0.56–0.75 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `017c3767b5fcba7f2859`

[После ввода спина · 1.72–1.84 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `59638914e78646c21cf0`

[После ввода спина · 3.12–3.59 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `7309b2ee463ba3a4fbc6`

[После ввода спина · 5.91–6.50 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `0f55bf3d566270c51d57`

[Кадр сеанса · 25.16–25.38 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `2e85d57cca826900c2cc`

[Кадр сеанса · 26.34–26.56 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `4285e57f5133e72e4e6b`

[Кадр сеанса · 28.22–28.81 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `fb4d45aa154020157267`

[Кадр сеанса · 30.75–31.28 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `c7c297736f7365803c34`

[Кадр сеанса · 32.31–32.50 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `bb1e38f010580e72ff20`

[Кадр сеанса · 33.53–33.72 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `46a358516f321d3f1cd3`

[Кадр сеанса · 35.38–35.89 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `5eac9256ae7e9e3e114a`

[Кадр сеанса · 37.70–38.33 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `fa94b06dcd4e875c0ae6`

[Кадр сеанса · 40.61–40.80 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `8a3592fc9f30926d5d8e`

[Кадр сеанса · 41.80–42.00 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `4ccb17e4edbfff952fad`

[Кадр сеанса · 43.67–44.31 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `ac00154338af544b2978`

[Кадр сеанса · 46.53–46.69 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `9452e68e866f9a8e1a65`

[Кадр сеанса · 47.72–47.80 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `1eda5a550e880e62678f`

[Кадр сеанса · 54.36–54.86 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `30a810d8a0d563bcca36`

[Кадр сеанса · 56.83–57.31 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `4f79616438206f25120d`

[Источник](https://valkyrie.live.engine.io/captain-death/v6/)

## Компоновка интерфейса при смене ориентации

*Серия кадров*

В завершение того же демосеанса окно браузера последовательно изменено до 390×844 и 844×390. Кадры позволяют сравнить область поля, размер кнопок и положение панели в состоянии, в котором находилась игра. Ввод с сенсорного экрана в этом сеансе не проверялся.

[Портретное окно · 390×844 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `d4064cda84be33c70395`

[Альбомное окно · 844×390 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `8f8abf8221f2b2ac7323`

[Источник](https://valkyrie.live.engine.io/captain-death/v6/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `reveal` → `setTotalWin` → `finalWin`.
- Ответ 2, нулевая выплата. `reveal` → `setTotalWin` → `finalWin`.
- Ответ 3, нулевая выплата. `reveal` → `setTotalWin` → `finalWin`.
- Ответ 4, нулевая выплата. `reveal` → `setTotalWin` → `finalWin`.

[Источник](https://valkyrie.live.engine.io/captain-death/v6/)

## Движение до ввода · сравнение кадров

*Серия кадров*

От окончания первого захвата до начала второго прошло 1,86 с. При делении экрана на девять зон больше всего изменившихся пикселей оказалось слева посередине. Изменения выше порога затронули около 4,6% уменьшенного кадра. Слева и посередине показаны исходные состояния, справа изменения выделены тёплым цветом. Между захватами не подавалась команда спина, наведения или нажатия. Причину движения можно уточнить по видео.

[Два состояния до спина и карта различий · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `00dd7819d3351c3df03e`

[Источник](https://valkyrie.live.engine.io/captain-death/v6/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `071c8688da2f115aa277`

[Источник](https://valkyrie.live.engine.io/captain-death/v6/)

## Базовый спин 2 без выплаты · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Базовый спин 2 без выплаты · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `7703ebbe77b43d30c38e`

[Источник](https://valkyrie.live.engine.io/captain-death/v6/)

## Базовый спин 3 без выплаты · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Базовый спин 3 без выплаты · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `b10204a7aa469f497c41`

[Источник](https://valkyrie.live.engine.io/captain-death/v6/)

## Базовый спин 4 без выплаты · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Базовый спин 4 без выплаты · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `1213e872a75b7568a2fa`

[Источник](https://valkyrie.live.engine.io/captain-death/v6/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 18 с от открытия.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/8985bd555ff954fa798f.webm)

[Источник](https://valkyrie.live.engine.io/captain-death/v6/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 6,5 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 0,1 с от начала аудиозаписи (-27,6 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 250–1200 Гц (53% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/c17383b5d6d0ad66decf.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `f3f542948f89fdb06836`

[Источник](https://valkyrie.live.engine.io/captain-death/v6/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.050 с | `sounds.ogg` | sfx_btn_bet |
| 2.957 с | `sounds.ogg` | sfx_reelstop |

[Источник](https://valkyrie.live.engine.io/captain-death/v6/assets/audio/sounds.json)

## Рисовка обложки

*Обложка*

Пират-скелет в треуголке

[Источник](https://studio.engine.io/api/asset/image/019f7035-1841-718c-b1cc-c555bc128fc9)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v6. Адрес ведёт к фиксированному исходу 18184 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 60 · `references/replay-scenes/068/Кадры.html`

[Окно повтора · 3,53 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-038.zip) · `c361aecdae50a5cc68c3`

[Окно повтора · 98,28 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) · `bf617c9befff21cd3ef0`

[Окно повтора · 211,09 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) · `819ede9d3c7ccf7f4c1c`

[Окно повтора · 374,38 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) · `63f95e9af77b390e910e`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/f78ca1a4cee9eb3f986e.webm)

[Источник](https://valkyrie.live.stake-engine.com/captain-death/v6/?replay=true&game=019c217a-74d9-7ba5-bd96-f36b36d215fa&version=15&mode=base&event=18184&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Фонарь капитана меняет цвет вместе с локацией

*Кадры публичного повтора*

Четыре сундука SCATTER лежат на фоне зелёного моря с парусником. Перед началом десяти вращений появляется отдельная деревянная вывеска с двумя фонарями. За ней уже берег с красным небом, дерево, подвесной огонь и открытый сундук. Свет в глазницах капитана и ручном фонаре тоже стал красным. Деревянное поле и шкала ×4…×512 остались в тех же координатах.

[Кадр повтора · 44,25 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) · `04e4a7461a42179a4565`

[Кадр повтора · 51,38 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) · `75c443f6d326492ce5ad`

[Кадр повтора · 63,84 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) · `4b0e750c487095c618fd`

[Источник](https://valkyrie.live.stake-engine.com/captain-death/v6/?replay=true&game=019c217a-74d9-7ba5-bd96-f36b36d215fa&version=15&mode=base&event=18184&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Шкала множителей движется отдельно от суммы на поле

*Кадры публичного повтора*

На шестом вращении первый шар сверху показывает ×128, тогда как над черепом WILD всплывает 25.60 и подсвечиваются три зелёных морских чудовища. На 7/10, пока поле между раскладками почти пусто, сверху уже ×512. Позже на том же 7/10 в шаре видно ×1,024. Эти числа снабжены знаком умножения, а текущая выплата и нижний WIN сохраняют денежную форму.

[Кадр повтора · 144,59 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) · `5e49c0155e1113e5f856`

[Кадр повтора · 151,12 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) · `dd36df305021422c03e0`

[Кадр повтора · 199,24 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) · `ee1abe21517248e54b23`

[Кадр повтора · 218,94 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) · `ab4233a6af0c39e79e17`

[Источник](https://valkyrie.live.stake-engine.com/captain-death/v6/?replay=true&game=019c217a-74d9-7ba5-bd96-f36b36d215fa&version=15&mode=base&event=18184&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Коронованный осьминог появляется после достижения максимума

*Кадры публичного повтора*

На 7/10 MEGA WIN проходит через 98,320.49. Число уже доходит до 100,000.00, когда старый титул сменён одной вспышкой. В следующем кадре над сокровищами стоит коронованный осьминог с MAX WIN. Внизу ещё читается прежний WIN $933.80. Сумма на большом экране совпадает с заявленным результатом этого раунда при ставке $1.

[Кадр повтора · 274,08 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) · `2d00b9b53bf6f4e05287`

[Кадр повтора · 281,24 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) · `b41fa099098e1a15c4e3`

[Кадр повтора · 288,88 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) · `56b48cbad499ad081118`

[Кадр повтора · 295,47 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) · `2afb53b5e3294f084e16`

[Источник](https://valkyrie.live.stake-engine.com/captain-death/v6/?replay=true&game=019c217a-74d9-7ba5-bd96-f36b36d215fa&version=15&mode=base&event=18184&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден итог опубликованного раунда

*Проверка воспроизведения*

На записи появился экран завершения либо полный итог опубликованного исхода. Выбранный кадр позволяет проверить, что именно увидел игрок.

[Виден итог опубликованного раунда · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) · `2afb53b5e3294f084e16`

[Источник](https://valkyrie.live.stake-engine.com/captain-death/v6/?replay=true&game=019c217a-74d9-7ba5-bd96-f36b36d215fa&version=15&mode=base&event=18184&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 19, именованных клипов — 49. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| wild.json · hit · `Анимации.html#game=063&q=wild.json+hit` | Последний ключ 1 с | Кости `wild_text_w`, `wild_text_i`, `wild_text_l`, `wild_text_d`. |
| anchor.json · hit · `Анимации.html#game=063&q=anchor.json+hit` | Последний ключ 1 с | Кости `anchor_base`, `bubble_01`, `bubble_1`, `bubble_02`. |
| popups.json · big_win_idle · `Анимации.html#game=063&q=popups.json+big_win_idle` | Последний ключ 2 с | Кости `1_bw`, `bw_text`, `base`, `bw_potion_1`. |
| character.json · idle · `Анимации.html#game=063&q=character.json+idle` | Последний ключ 9 с | Кости `base`, `base27`, `base2`, `base3`. |
| intro_outro.json · in · `Анимации.html#game=063&q=intro_outro.json+in` | Последний ключ 0,9167 с | Кости `ribbon`, `ui_label_r_2`, `ui_label_l_2`, `ribbon5`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=063`

## Записи игровых трансляций

*Ссылка на запись*

Отдельные ролики в подборке Valkyrie Studio. У каждого есть собственная страница просмотра. Время в подписи относится ко всему фрагменту трансляции.

[Эпизод 1 · zenmastereu · 60 с](https://cliprally.com/clips/f43fa01b-a718-4b14-8c49-fee389875d12)

[Эпизод 2 · zenmastereu · 30 с](https://cliprally.com/clips/0ea47ca5-febf-42f1-a2cd-2085b05561a6)

[Источник](https://cliprally.com/games/captain-death)

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Над сеткой закреплена узкая шкала с круглыми делениями. У левого края стоит капитан, внутри поля — портреты WILD и отдельная метка SCATTER.

Круглые номиналы расположены в цепочку на фоне пустой сцены. Под ними прочитывается отдельная строка о максимальной сумме.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/captain-death/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/07/valkyrie-captain-death-slot-game-preview.webp)

[Captain Death · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `458e127578d07eed1aef`

[Источник](https://bonustiime.com/slots/all-slots/captain-death/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/07/valkyrie-captain-death-bonus-buy.webp)

[Captain Death · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `cbf8c478ca1001241f35`

[Источник](https://bonustiime.com/slots/all-slots/captain-death/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/07/valkyrie-captain-death-intro-screen.webp)

[Captain Death · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `b0f5f57c9a6d370d14fb`

[Источник](https://bonustiime.com/slots/all-slots/captain-death/)

## Маскот и его реакции · character.json

*Настройки клиента*

В риге `character.json` 110 костей. Клипы в этой сборке: `idle`. Последний ключ в файле: idle — 9 с.

[Источник](https://valkyrie.live.engine.io/captain-death/v6/assets/spines/character/character.json)

## Символы, эффекты и движение · wild.json

*Настройки клиента*

В риге `wild.json` 33 костей. Клипы в этой сборке: `hit`, `landing`, `spawn`. Последний ключ в файле: hit — 1 с, landing — 0.5 с, spawn — 0.5 с.

[Источник](https://valkyrie.live.engine.io/captain-death/v6/assets/spines/symbols/special/wild.json)

## Выигрышные экраны и счёт · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `popups.atlas`, `popups.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/captain-death/v6/)

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `scatter.atlas`, `scatter.json`, `intro_outro.atlas`, `intro_outro.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/captain-death/v6/)

## Маскот и его реакции · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `character.atlas`, `character.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/captain-death/v6/)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `symbols.json`, `bottle.atlas`, `bottle.json`, `hat.atlas`, `hat.json`, `anchor.atlas`, `anchor.json`, `high_1.atlas`, `high_1.json`, `high_2.atlas`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/captain-death/v6/)

## Звуки и музыка · карта клиента

*Настройки клиента*

Имена взяты из звуковой карты этой версии. Они позволяют найти дорожки остановки, расчёта или перехода. Синхронность с жестом и слышимая громкость требуют записи.

| Группа | Идентификаторы |
|---|---|
| Посадка и остановки | `sfx_reelstop`, `sfx_scatter_land` |
| Выигрыш и счёт | `sfx_countup_loop`, `sfx_popup_bigwin`, `sfx_popup_maxwin`, `sfx_popup_megawin`, `sfx_popup_superwin`, `sfx_scatter_win`, `sfx_wild_win`, `sfx_win` |
| Ожидание | `sfx_anticipation` |
| scene | `bgm_basegame`, `bgm_freegame` |
| mechanic | `sfx_cannon_hit`, `sfx_multiplier_01`, `sfx_multiplier_02`, `sfx_multiplier_03` |

[Источник](https://valkyrie.live.engine.io/captain-death/v6/assets/audio/sounds.json)

## Показатели Engine Insights

*Справка*

Оборот 8 247 913 USD · игроков 13 686 · ставок 6 419 002 · RTP 96.70% · дата релиза по данным Engine 2026-07-10.

[Источник](https://studio.engine.io/insights/games/valkyrie/captain-death?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Опубликованный кадр · Рендер рига · Серия кадров · Кадры публичного повтора |
| Символы и их движение | Рендер рига · Настройки клиента |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора · Журнал демо · Кадры демо · Настройки клиента |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка · Серия кадров · Опубликованный кадр |
| Вход в бонус | Настройки клиента |
| Бонусная игра | Данные публичного повтора · Настройки клиента |
| Выход и зачисление | Настройки клиента |
| Маскот и взаимодействия | Рендер рига · Настройки клиента |
| Задний план и эффекты | Опубликованный кадр · Рендер рига · Серия кадров · Кадры публичного повтора · Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Запись демо · Журнал демо · Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `3eacc4682ee8cb1b72f6`

[Engine Insights](https://studio.engine.io/insights/games/valkyrie/captain-death)

[Обложка издателя](https://studio.engine.io/api/asset/image/019f7035-1841-718c-b1cc-c555bc128fc9)

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `458e127578d07eed1aef` | `references/published-scenes/valkyrie--captain-death-1.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `f3488ddf63b839e3c9ee` | `references/rig-previews/valkyrie--captain-death.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `21c82a66f6fcd428ff18` | `references/replays/063.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `32c9394b4fd78f548dbe` | `references/replays/063.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `b21707b6394ce82bc31c` | `references/observed/068/field.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `4285e57f5133e72e4e6b` | `references/observed/068/base-repeat-2-2.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `46a358516f321d3f1cd3` | `references/observed/068/base-repeat-3-2.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `d4064cda84be33c70395` | `references/observed/068/layout-portrait.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `8f8abf8221f2b2ac7323` | `references/observed/068/layout-landscape.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `2ded8a87e69f7f2c1848` | `references/observed/068/idle-b.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `710789fdb5bf1c12fb47` | `references/observed/068/launch-initial.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `daf13aeefbc6e95d57ed` | `references/observed/068/opening.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `6172803eb45941bd8187` | `references/observed/068/entry-1.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `017c3767b5fcba7f2859` | `references/observed/068/spin-a.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `59638914e78646c21cf0` | `references/observed/068/spin-b.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `7309b2ee463ba3a4fbc6` | `references/observed/068/spin-c.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `0f55bf3d566270c51d57` | `references/observed/068/spin-d.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `2e85d57cca826900c2cc` | `references/observed/068/base-repeat-2-1.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `fb4d45aa154020157267` | `references/observed/068/base-repeat-2-3.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `c7c297736f7365803c34` | `references/observed/068/base-repeat-2-4.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `bb1e38f010580e72ff20` | `references/observed/068/base-repeat-3-1.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `5eac9256ae7e9e3e114a` | `references/observed/068/base-repeat-3-3.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `fa94b06dcd4e875c0ae6` | `references/observed/068/base-repeat-3-4.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `8a3592fc9f30926d5d8e` | `references/observed/068/base-repeat-4-1.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `4ccb17e4edbfff952fad` | `references/observed/068/base-repeat-4-2.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `ac00154338af544b2978` | `references/observed/068/base-repeat-4-3.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `9452e68e866f9a8e1a65` | `references/observed/068/base-repeat-4-4.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `1eda5a550e880e62678f` | `references/observed/068/controls-attempt.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `30a810d8a0d563bcca36` | `references/observed/068/panel-1.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `4f79616438206f25120d` | `references/observed/068/buy-choice.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `00dd7819d3351c3df03e` | `references/observed/068/idle-motion.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `071c8688da2f115aa277` | `references/observed/068/spin-sequence.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `7703ebbe77b43d30c38e` | `references/observed/068/base-repeat-2.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `b10204a7aa469f497c41` | `references/observed/068/base-repeat-3.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `1213e872a75b7568a2fa` | `references/observed/068/base-repeat-4.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `8985bd555ff954fa798f` | `references/observed/068/demo.webm` | [8985bd555ff954fa798f.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/8985bd555ff954fa798f.webm) |
| `c17383b5d6d0ad66decf` | `references/observed/068/spin.opus` | [c17383b5d6d0ad66decf.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/c17383b5d6d0ad66decf.opus) |
| `f3f542948f89fdb06836` | `references/observed/068/audio-levels.png` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `f871567f7a22b6b65939` | `references/replay-scenes/068/Кадры.html` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `c361aecdae50a5cc68c3` | `references/replay-scenes/068/open-0.jpg` | [atlas-files-038.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-038.zip) |
| `bf617c9befff21cd3ef0` | `references/replay-scenes/068/play-9.jpg` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `819ede9d3c7ccf7f4c1c` | `references/replay-scenes/068/play-26.jpg` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `63f95e9af77b390e910e` | `references/replay-scenes/068/play-49.jpg` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `f78ca1a4cee9eb3f986e` | `references/replay-scenes/068/replay.webm` | [f78ca1a4cee9eb3f986e.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/f78ca1a4cee9eb3f986e.webm) |
| `04e4a7461a42179a4565` | `references/replay-scenes/068/play-1.jpg` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `75c443f6d326492ce5ad` | `references/replay-scenes/068/play-2.jpg` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `4b0e750c487095c618fd` | `references/replay-scenes/068/play-4.jpg` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `5e49c0155e1113e5f856` | `references/replay-scenes/068/play-16.jpg` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `dd36df305021422c03e0` | `references/replay-scenes/068/play-17.jpg` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `ee1abe21517248e54b23` | `references/replay-scenes/068/play-24.jpg` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `ab4233a6af0c39e79e17` | `references/replay-scenes/068/play-27.jpg` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `2d00b9b53bf6f4e05287` | `references/replay-scenes/068/play-35.jpg` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `b41fa099098e1a15c4e3` | `references/replay-scenes/068/play-36.jpg` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `56b48cbad499ad081118` | `references/replay-scenes/068/play-37.jpg` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `2afb53b5e3294f084e16` | `references/replay-scenes/068/play-38.jpg` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `cbf8c478ca1001241f35` | `references/published-scenes/valkyrie--captain-death-2.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `b0f5f57c9a6d370d14fb` | `references/published-scenes/valkyrie--captain-death-3.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `3eacc4682ee8cb1b72f6` | `references/production/063-captain-death.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
