# Solar Girl · Donut Gaming

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№88 среди слотов, №94 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/donut-gaming/solar-girl?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/donut-gaming/solar-girl)

## Рисовка и читаемость · Объём и блики, Портретная иллюстрация

*Опубликованный кадр*

В Solar Girl тёмно-коричневые буквы читаются главным образом по тонкой кромке, статуэтки и кристаллы на том же поле ярко подсвечены. Костюм героини справа собран из крупных золотых поверхностей. Чёткий блик на шлеме и лучи короны подхватывают золото рамки и отделяют лицо от огненного фона.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `1d177c030f5869dc1707`

[Источник](https://bonustiime.com/slots/all-slots/solar-girl/)

## Рост персонажа до высоты барабана

*Справка*

На 14 линиях действует Wild Extend с диапазоном ×2–×500. При участии нескольких значений применяется сложение. В архивной строке не указана длительность раскрытия или число фриспинов.

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `c08a37a578a53220b650`

## Режимы и условия

*Справка*

Для цен и естественного триггера бонуса нужна внутриигровая справка Solar Girl.

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `c08a37a578a53220b650`

## Проверка для своего прототипа

*Гипотеза*

Снимите линию, пересекающую две расширенные колонны. Для переноса используйте одно простое движение — исходные числа сходятся к итоговой сумме, пока линия ещё видима.

## Публичный повтор максимального выигрыша · base

*Источник повтора*

На карточке Solar Girl кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 356 в режиме base, клиент v21, версия математики 23. Кнопка вернула для этого исхода максимум 10 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://donut-gaming.live.stake-engine.com/solar-girl/v21/?replay=true&game=019c04f0-c221-7b81-8a28-556d6a70dab5&version=23&mode=base&event=356&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/solar-girl/)

## Расширяющиеся Wild хранят собственное значение между раскрытиями

*Данные повтора*

Четыре позиции запускают десять вращений. Первый расширяющийся Wild на пятом барабане получает ×25. При следующем обновлении у него то же значение, но в записи изменилась строка. Затем за один шаг появляются два новых Wild. К концу серии уже пять существующих Wild обновляются отдельно, прежде чем на первом барабане добавится ещё один ×2. Именно удержание отдельных сущностей между вращениями отличает этот исход от одного общего бонусного множителя.

Итог раунда 356 — 10 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019c04f0-c221-7b81-8a28-556d6a70dab5/23/base/356)

[Источник](https://donut-gaming.live.stake-engine.com/solar-girl/v21/?replay=true&game=019c04f0-c221-7b81-8a28-556d6a70dab5&version=23&mode=base&event=356&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/solar-girl/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `base`, версия математики 23, ID исхода 356. В ответе Engine указан множитель выплаты 10000×. Множитель стоимости режима 1×. В списке состояния 37 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 2 | Завершение расчёта | `setTotalWin` | amount = 0 |
| 3 | Запуск или шаг бонуса | `freeSpinTrigger` | назначено FS = 10, позиций в списке 4 |
| 6 | Поле и особые события | `newExpandingWilds` | — |
| 32 | Поле и особые события | `newExpandingWilds` | — |
| 37 | Завершение расчёта | `finalWin` | amount = 1000000 |

По порядку первого появления типы событий шли так: `reveal` (6×) → `setTotalWin` (6×) → `freeSpinTrigger` → `updateFreeSpin` (5×) → `newExpandingWilds` (5×) → `updateExpandingWilds` (4×) → `winInfo` (4×) → `setWin` (3×) → `wincap` → `freeSpinEnd` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=088`

[Читать последовательность · 37 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `9e1aedae15249f6c359b`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `dd7622ae2d9c6de68c56`

[Открыть этот повтор в официальном клиенте](https://donut-gaming.live.stake-engine.com/solar-girl/v21/?replay=true&game=019c04f0-c221-7b81-8a28-556d6a70dab5&version=23&mode=base&event=356&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019c04f0-c221-7b81-8a28-556d6a70dab5/23/base/356)

## У солнечного шлема и кнопки молнии разные причины движения

*Серия кадров*

В двух кадрах до ввода на тёмном визоре появляются оранжевые буквы и меняются пряди волос. Отдельно проверили наведение в точку (827, 324) окна 880 × 550. В этом месте расположена маленькая шестиугольная кнопка с молнией прямо над SPIN. В обоих повторах после наведения молния стала светлее, при отведённом курсоре она серая. Это воспроизведённый отклик кнопки. Движение волос, встречающееся и при отведённом курсоре, само по себе не подтверждает интерактивность персонажа.

[36.58–38.97 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `42790d2cb91513c42861`

[40.66–43.64 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `8078716c904342839f28`

[66.19–68.16 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `a7d26dd8ec70eae7a9bf`

[69.75–71.72 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `b92905ef47bc69081bcc`

[74.05–77.55 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `8a39b01afe5a3a10b7c6`

[78.73–81.73 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `81c39829b712c39d6ecf`

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 23. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 1 демораунда(ов).

[Кадр сеанса · 1.75–1.75 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `e73bd290fcf845185bd3`

[Кадр сеанса · 9.78–12.23 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `0a2c4664e921806a9215`

[Кадр сеанса · 19.88–21.23 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `c39c7e9f36d83fb4b85a`

[Кадр сеанса · 24.62–28.22 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `9c4404ec8b17e9ea0fe4`

[Кадр сеанса · 33.53–36.00 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `f9487e5b20f4a14ebde5`

[Кадр сеанса · 36.58–38.97 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `42790d2cb91513c42861`

[Кадр сеанса · 40.66–43.64 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `8078716c904342839f28`

[Кадр сеанса · 60.30–63.91 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `9b69c9b6998495a19a60`

[Кадр сеанса · 66.19–68.16 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `a7d26dd8ec70eae7a9bf`

[Кадр сеанса · 69.75–71.72 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `b92905ef47bc69081bcc`

[Кадр сеанса · 74.05–77.55 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `8a39b01afe5a3a10b7c6`

[Кадр сеанса · 78.73–81.73 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `81c39829b712c39d6ecf`

[После ввода спина · 3.58–5.94 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `cd63459e45c2f2c1034f`

[После ввода спина · 7.03–8.91 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `e338de825b2997e3c94e`

[После ввода спина · 10.16–13.14 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `6f85285f86f5c47e9e1c`

[После ввода спина · 15.94–17.89 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `8412276beb558a42824a`

[Кадр сеанса · 106.66–109.08 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `12d7852614a7d33c8dbe`

[Кадр сеанса · 110.12–113.23 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `70dcbb793210fec1360e`

[Кадр сеанса · 114.88–117.45 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `9b2a26217adb6945de0e`

[Кадр сеанса · 120.30–122.72 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `8e4d688979ff56a2611e`

[Кадр сеанса · 127.34–130.31 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `6c1f7e3d7b39bc6a8155`

[Кадр сеанса · 133.28–136.34 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `2a1171e4e4667462ddeb`

[Кадр сеанса · 143.41–145.92 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `7020b4c1e138343c3452`

[Источник](https://donut-gaming.live.engine.io/solar-girl/v21/)

## Компоновка интерфейса при смене ориентации

*Серия кадров*

В завершение того же демосеанса окно браузера последовательно изменено до 390×844 и 844×390. Кадры позволяют сравнить область поля, размер кнопок и положение панели в состоянии, в котором находилась игра. Ввод с сенсорного экрана в этом сеансе не проверялся.

[Портретное окно · 390×844 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `e205293ce7dec18b9522`

[Альбомное окно · 844×390 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `58fe05fc07090c735275`

[Источник](https://donut-gaming.live.engine.io/solar-girl/v21/)

## Курсор на краю сцены · повтор наведения

*Проверка наведения*

В окне 880×550 курсор дважды переместили из точки [440, 77] в (827, 324). В целевой точке браузер показал указатель активного элемента. Кадры сняты спустя примерно 0,37 с после каждого движения. Видимое поведение можно сопоставить с обычным циклом сцены. Обнаружение пасхалки требует воспроизводимой игровой реакции.

[Курсор отведён · повтор 1 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `a7d26dd8ec70eae7a9bf`

[Курсор наведён · повтор 1 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `b92905ef47bc69081bcc`

[Курсор отведён · повтор 2 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `8a39b01afe5a3a10b7c6`

[Курсор наведён · повтор 2 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `81c39829b712c39d6ecf`

[Источник](https://donut-gaming.live.engine.io/solar-girl/v21/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `reveal` → `setTotalWin` → `finalWin`.

[Источник](https://donut-gaming.live.engine.io/solar-girl/v21/)

## Движение до ввода · сравнение кадров

*Серия кадров*

От окончания первого захвата до начала второго прошло 1,69 с. При делении экрана на девять зон больше всего изменившихся пикселей оказалось внизу слева. Изменения выше порога затронули около 6,3% уменьшенного кадра. Слева и посередине показаны исходные состояния, справа изменения выделены тёплым цветом. Между захватами не подавалась команда спина, наведения или нажатия. Причину движения можно уточнить по видео.

[Два состояния до спина и карта различий · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `3379de4a4b4447ea39d9`

[Источник](https://donut-gaming.live.engine.io/solar-girl/v21/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `33801f123398696d4b84`

[Источник](https://donut-gaming.live.engine.io/solar-girl/v21/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 85 с от открытия.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/17f146edb10be925517e.webm)

[Источник](https://donut-gaming.live.engine.io/solar-girl/v21/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 6,3 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 3,3 с от начала аудиозаписи (-12,2 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 60–250 Гц (74% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/4950335d1cb09e9d48e7.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) · `18e4fbbb495cf95c4e02`

[Источник](https://donut-gaming.live.engine.io/solar-girl/v21/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 2.939 с | `spin_leave.ogg` | — |

[Источник](https://donut-gaming.live.engine.io/solar-girl/v21/)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v21. Адрес ведёт к фиксированному исходу 356 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 38 · `references/replay-scenes/094/Кадры.html`

[Окно повтора · 4,64 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `4944291727c4e171a746`

[Окно повтора · 157,03 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `16b1100c105e1029c4a2`

[Окно повтора · 349,39 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `edeb5f80bfafd934939a`

[Окно повтора · 535,23 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `f99ec9fbb22e76589a3c`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/eb7f3d0171fff413b309.webm)

[Источник](https://donut-gaming.live.stake-engine.com/solar-girl/v21/?replay=true&game=019c04f0-c221-7b81-8a28-556d6a70dab5&version=23&mode=base&event=356&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Огненная полоса становится портретом во весь столбец

*Кадры публичного повтора*

Оставшийся в движении столбец окружает узкая полоса огня рядом с уже видимыми FS. Перед продолжением Solar Bonus Super показывает десяток вращений и условие накопления расширяющихся WILD. В самом раунде крупная фигура справа подсвечивается, фиолетовый корабль выходит за рамку ячейки, затем в этой колонке появляется портрет героини на всю высоту. Счётчик уже показывает 1/10.

[Кадр повтора · 63,84 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `d2278c6afe2fd9ba4d0b`

[Кадр повтора · 117,23 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `9cf197214069adcaf176`

[Кадр повтора · 181,95 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `1a58855d45a392206f56`

[Кадр повтора · 213,42 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `465e49e1e43b83c1ae73`

[Источник](https://donut-gaming.live.stake-engine.com/solar-girl/v21/?replay=true&game=019c04f0-c221-7b81-8a28-556d6a70dab5&version=23&mode=base&event=356&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Золотая вертикаль переживает смену остальных клеток

*Кадры публичного повтора*

Портрет в пятом столбце остаётся на месте, когда при 2/10 соседние колонки почти пусты. На заполненном поле портретов уже два — во втором и пятом столбцах. На пятом видна отдельная солнечная печать ×2. Второй портрет читается по форме, а усиление первого — по круглому значку поверх него.

[Кадр повтора · 213,42 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `465e49e1e43b83c1ae73`

[Кадр повтора · 225,91 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `9912cf53143ffd0e7709`

[Кадр повтора · 272,28 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `de10285bbe4407e01d24`

[Кадр повтора · 286,45 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `91f8986f62ab3473b401`

[Источник](https://donut-gaming.live.stake-engine.com/solar-girl/v21/?replay=true&game=019c04f0-c221-7b81-8a28-556d6a70dab5&version=23&mode=base&event=356&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `91f8986f62ab3473b401`

[Источник](https://donut-gaming.live.stake-engine.com/solar-girl/v21/?replay=true&game=019c04f0-c221-7b81-8a28-556d6a70dab5&version=23&mode=base&event=356&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 15, именованных клипов — 118. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| character.skel · activate · `Анимации.html#game=088&q=character.skel+activate` | Длительность 1,16667 с | Кости `main`, `head`, `arm_upper_right`, `arm_lower_right`. |
| background.skel · transition_bg_b · `Анимации.html#game=088&q=background.skel+transition_bg_b` | Длительность 0,66667 с | Кости `bg_light_top2`, `fire_04`, `fire_03`, `fire_01`. |
| logo.skel · activate · `Анимации.html#game=088&q=logo.skel+activate` | Длительность 0,93333 с | Кости `main`, `solar_o_fx`, `fire_shockwave`, `bone`. |
| symbols_f1.skel · f1_activate · `Анимации.html#game=088&q=symbols_f1.skel+f1_activate` | Длительность 1,33333 с | Кости `main`, `f1_fx`, `f1_support`, `fx_star_mid2`. |
| transition.skel · b1_appear · `Анимации.html#game=088&q=transition.skel+b1_appear` | Длительность 0,43333 с | Кости `bonus_bonus`, `bonus_solar`, `bonus_freespins1`, `bonus_freespins2`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=088`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

На тёмном поле видны фиолетовые камни и буквы, два золотых знака стоят рядом в нижнем ряду. Персонаж в короне занимает правую сторону кадра.

Начальная карта Wild Battle изображает целый высокий столбец с множителем. Crazy Bonus и Max Win стоят на соседних панелях.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/solar-girl/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/05/donutgaming-solar-girl-bonus-buy-1024x576.webp)

[Solar Girl · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `899df93914daeda2659a`

[Источник](https://bonustiime.com/slots/all-slots/solar-girl/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/05/donutgaming-solar-girl-intro-screen-1024x576.webp)

[Solar Girl · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `b0525cc44825d63744be`

[Источник](https://bonustiime.com/slots/all-slots/solar-girl/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/05/donutgaming-solar-girl-slot-game-preview-1024x576.webp)

[Solar Girl · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `1d177c030f5869dc1707`

[Источник](https://bonustiime.com/slots/all-slots/solar-girl/)

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `music_bonus.ogg`, `transition_bonus.ogg`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://donut-gaming.live.engine.io/solar-girl/v21/_app/immutable/chunks/kf6dnby4.js)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `wild_fall.ogg`, `wild_appear.ogg`, `wild_upgrade.ogg`, `wild_extend_start.ogg`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://donut-gaming.live.engine.io/solar-girl/v21/_app/immutable/chunks/kf6dnby4.js)

## Звуковые сигналы · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `music_basegame.ogg`, `win1_music.ogg`, `win2_music.ogg`, `win3_music.ogg`, `click.ogg`, `payline.ogg`, `payline_premium.ogg`, `add-balance.ogg`, `skip_win1.ogg`, `skip_win2.ogg`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://donut-gaming.live.engine.io/solar-girl/v21/_app/immutable/chunks/kf6dnby4.js)

## Показатели Engine Insights

*Справка*

Оборот 5 809 702 USD · игроков 10 055 · ставок 1 269 813 · RTP 96.10% · дата релиза по данным Engine 2026-04-21.

[Источник](https://studio.engine.io/insights/games/donut-gaming/solar-girl?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Опубликованный кадр · Справка · Серия кадров |
| Символы и их движение | Справка · Данные повтора · Настройки клиента |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора · Журнал демо |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка · Проверка наведения · Опубликованный кадр |
| Вход в бонус | Настройки клиента |
| Бонусная игра | Данные публичного повтора · Настройки клиента |
| Выход и зачисление | Настройки клиента |
| Маскот и взаимодействия | Справка |
| Задний план и эффекты | Проверка наведения · Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Запись демо · Журнал демо · Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `f930bcf0de4fb0afe722`

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `1d177c030f5869dc1707` | `references/published-scenes/donut-gaming--solar-girl-3.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `c08a37a578a53220b650` | `references/sources/catalog-2026-11.csv` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `9e1aedae15249f6c359b` | `references/replays/088.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `dd7622ae2d9c6de68c56` | `references/replays/088.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `42790d2cb91513c42861` | `references/observed/094/field.jpg` | [atlas-files-017.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) |
| `8078716c904342839f28` | `references/observed/094/idle-b.jpg` | [atlas-files-017.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) |
| `a7d26dd8ec70eae7a9bf` | `references/observed/094/decor-away-1.jpg` | [atlas-files-017.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) |
| `b92905ef47bc69081bcc` | `references/observed/094/decor-hover-1.jpg` | [atlas-files-017.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) |
| `8a39b01afe5a3a10b7c6` | `references/observed/094/decor-away-2.jpg` | [atlas-files-017.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) |
| `81c39829b712c39d6ecf` | `references/observed/094/decor-hover-2.jpg` | [atlas-files-017.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) |
| `e73bd290fcf845185bd3` | `references/observed/094/launch-initial.jpg` | [atlas-files-017.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) |
| `0a2c4664e921806a9215` | `references/observed/094/opening.jpg` | [atlas-files-017.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) |
| `c39c7e9f36d83fb4b85a` | `references/observed/094/entry-1.jpg` | [atlas-files-017.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) |
| `9c4404ec8b17e9ea0fe4` | `references/observed/094/entry-2.jpg` | [atlas-files-017.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) |
| `f9487e5b20f4a14ebde5` | `references/observed/094/entry-3.jpg` | [atlas-files-017.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) |
| `9b69c9b6998495a19a60` | `references/observed/094/scene-hover.jpg` | [atlas-files-017.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) |
| `cd63459e45c2f2c1034f` | `references/observed/094/spin-a.jpg` | [atlas-files-017.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) |
| `e338de825b2997e3c94e` | `references/observed/094/spin-b.jpg` | [atlas-files-017.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) |
| `6f85285f86f5c47e9e1c` | `references/observed/094/spin-c.jpg` | [atlas-files-017.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) |
| `8412276beb558a42824a` | `references/observed/094/spin-d.jpg` | [atlas-files-017.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) |
| `12d7852614a7d33c8dbe` | `references/observed/094/base-repeat-2-1.jpg` | [atlas-files-017.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) |
| `70dcbb793210fec1360e` | `references/observed/094/base-repeat-2-2.jpg` | [atlas-files-017.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) |
| `9b2a26217adb6945de0e` | `references/observed/094/base-repeat-2-3.jpg` | [atlas-files-017.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) |
| `8e4d688979ff56a2611e` | `references/observed/094/base-repeat-2-4.jpg` | [atlas-files-017.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) |
| `6c1f7e3d7b39bc6a8155` | `references/observed/094/panel-1.jpg` | [atlas-files-017.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) |
| `2a1171e4e4667462ddeb` | `references/observed/094/panel-2.jpg` | [atlas-files-017.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) |
| `7020b4c1e138343c3452` | `references/observed/094/buy-choice.jpg` | [atlas-files-017.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) |
| `e205293ce7dec18b9522` | `references/observed/094/layout-portrait.jpg` | [atlas-files-017.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) |
| `58fe05fc07090c735275` | `references/observed/094/layout-landscape.jpg` | [atlas-files-017.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) |
| `3379de4a4b4447ea39d9` | `references/observed/094/idle-motion.jpg` | [atlas-files-017.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) |
| `33801f123398696d4b84` | `references/observed/094/spin-sequence.jpg` | [atlas-files-017.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) |
| `17f146edb10be925517e` | `references/observed/094/demo.webm` | [17f146edb10be925517e.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/17f146edb10be925517e.webm) |
| `4950335d1cb09e9d48e7` | `references/observed/094/spin.opus` | [4950335d1cb09e9d48e7.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/4950335d1cb09e9d48e7.opus) |
| `18e4fbbb495cf95c4e02` | `references/observed/094/audio-levels.png` | [atlas-files-017.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-017.zip) |
| `9eaebec23b46976d8b2b` | `references/replay-scenes/094/Кадры.html` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `4944291727c4e171a746` | `references/replay-scenes/094/open-1.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `16b1100c105e1029c4a2` | `references/replay-scenes/094/play-7.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `edeb5f80bfafd934939a` | `references/replay-scenes/094/play-20.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `f99ec9fbb22e76589a3c` | `references/replay-scenes/094/play-32.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `eb7f3d0171fff413b309` | `references/replay-scenes/094/replay.webm` | [eb7f3d0171fff413b309.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/eb7f3d0171fff413b309.webm) |
| `d2278c6afe2fd9ba4d0b` | `references/replay-scenes/094/play-0.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `9cf197214069adcaf176` | `references/replay-scenes/094/play-4.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `1a58855d45a392206f56` | `references/replay-scenes/094/play-9.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `465e49e1e43b83c1ae73` | `references/replay-scenes/094/play-11.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `9912cf53143ffd0e7709` | `references/replay-scenes/094/play-12.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `de10285bbe4407e01d24` | `references/replay-scenes/094/play-15.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `91f8986f62ab3473b401` | `references/replay-scenes/094/play-16.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `899df93914daeda2659a` | `references/published-scenes/donut-gaming--solar-girl-1.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `b0525cc44825d63744be` | `references/published-scenes/donut-gaming--solar-girl-2.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `f930bcf0de4fb0afe722` | `references/production/088-solar-girl.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
