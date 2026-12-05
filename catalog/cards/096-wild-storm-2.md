# Wild Storm 2 · Colorful Play

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№96 среди слотов, №102 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/colorful-play/wild-storm-2?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/colorful-play/wild-storm-2)

## Рисовка и читаемость · Контурная иллюстрация, Объём и блики

*Опубликованный кадр*

В Wild Storm 2 доска встроена в тёмно-красную стену сарая с белыми балками. Синие лейки, оранжевая морковь и красные яблоки дают однозначные цвета предметам, а буквы выглядят вырезанными из дерева. В бело-голубой воронке число вынесено вниз крупным жёлтым шрифтом.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `72c4d2e7f22a693f1100`

[Источник](https://bonustiime.com/slots/all-slots/wild-storm-2/)

## Торнадо меняет координаты, сохраняя значение

*Справка*

На 5×4 и 18 линиях Tornado Wild перемещается по сетке. В FS он может накапливать множители, а рядом могут появляться дополнительные случайные wild. Scatter запускают фриспины, в ходе серии возможны дополнительные.

[Источник](https://studio.engine.io/insights/games/colorful-play/wild-storm-2?range=30d)

## Режимы и условия

*Справка*

Extra Chance 3×, Feature Spin и Regular Bonus по 100×, Super и Random по 500×, Super Feature Spin 1 000×.

[Источник](https://studio.engine.io/insights/games/colorful-play/wild-storm-2?range=30d)

## Проверка для своего прототипа

*Гипотеза*

Отметьте предыдущее место торнадо на момент перелёта. Когда одновременно приземляется второй wild, игрок сможет отличить нового участника от переместившегося.

## Публичный повтор максимального выигрыша · base

*Источник повтора*

На карточке Wild Storm 2 кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 4582 в режиме base, клиент v9, версия математики 4. Кнопка вернула для этого исхода максимум 25 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://colorful-play.live.stake-engine.com/wild-storm-2/v9/?replay=true&game=019f379c-707c-793c-ab3a-5d54c8708b9e&version=4&mode=base&event=4582&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/wild-storm-2/)

## Wild перемещаются и удваиваются, сохраняя свой номер

*Данные повтора*

Четыре отмеченные позиции дают восемь начальных вращений. На поле появляются три Wild. Первый из них помечен номером 0 и множителем 2. Журнал задаёт ему маршрут из четырёх шагов, после чего при первом удвоении тот же номер уже находится в другом углу со значением 4. Перед завершением одновременно перемещаются 14 Wild, добавляется пятнадцатый и обновляются множители всех 15. Для проверки читаемости достаточно проследить один номер от появления до удвоения.

Итог раунда 4582 — 25 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019f379c-707c-793c-ab3a-5d54c8708b9e/4/base/4582)

[Источник](https://colorful-play.live.stake-engine.com/wild-storm-2/v9/?replay=true&game=019f379c-707c-793c-ab3a-5d54c8708b9e&version=4&mode=base&event=4582&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/wild-storm-2/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `base`, версия математики 4, ID исхода 4582. В ответе Engine указан множитель выплаты 25000×. Множитель стоимости режима 1×. В списке состояния 80 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 3 | Завершение расчёта | `setTotalWin` | amount = 0 |
| 4 | Запуск или шаг бонуса | `freeSpinTrigger` | позиций в списке 4 |
| 17 | Поле и особые события | `doubleWildMultipliers` | позиций в списке 4 |
| 78 | Поле и особые события | `doubleWildMultipliers` | позиций в списке 15 |
| 80 | Завершение расчёта | `finalWin` | amount = 2500000 |

По порядку первого появления типы событий шли так: `resetWilds` → `reveal` (11×) → `setTotalWin` (11×) → `freeSpinTrigger` → `updateFreeSpin` (11×) → `newWilds` (7×) → `moveWilds` (9×) → `winInfo` (9×) → `setWin` (8×) → `doubleWildMultipliers` (9×) → `wincap` → `freeSpinEnd` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=096`

[Читать последовательность · 80 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `1c7da3d1b954ff6ea5e2`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `c31a398427f4013cefa1`

[Открыть этот повтор в официальном клиенте](https://colorful-play.live.stake-engine.com/wild-storm-2/v9/?replay=true&game=019f379c-707c-793c-ab3a-5d54c8708b9e&version=4&mode=base&event=4582&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019f379c-707c-793c-ab3a-5d54c8708b9e/4/base/4582)

## Два режима за $500 имеют разные глаголы и рисунки

*Серия кадров*

На опубликованном меню Random Bonus за $500 обозначен облаками, HIDDEN и вопросительным знаком, кнопка голубая ACTIVATE. Super Bonus за те же $500 показывает воронку над облаками и зелёную BUY. В середине у Feature за $100 виден смерч 128×, у Super Feature за $1000 — 1024×. Под всеми шестью карточками находится одна ставка $1. Сравнение отделяет число на самой воронке от цены выбранного действия.

[Источник](https://bonustiime.com/slots/all-slots/wild-storm-2/)

## Покупка показывает облака на поле до объявления серии

*Серия кадров*

В Wild Storm 2 подтверждение покупки за $100 показывает обычный Bonus, четыре голубые молнии из пяти и обещание восьми спинов с одним гарантированным wild на первом. После нажатия BUY видны вращающиеся колонки и красный квадрат остановки. Позже облака BONUS стоят в разных рядах первых двух колонок. Облака остаются ярко-голубыми, соседние буквы и секатор уже затемнены, правые колонки ещё размыты.

[34.42–35.61 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `d4a92b8fbf687f2784fa`

[72.89–73.53 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `7bf029e95f3e07dcb9cd`

[6.47–7.11 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `e65f205796c64822c021`

[17.20–18.38 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `9f3b49446acf98936d18`

## Первое и второе облака в записи купленного входа

*Серия кадров*

На отметке 83,00 с вращаются все колонки. К 85,40 с первое облако остановилось во второй строке слева. К 90,20 с второе видно наверху соседней колонки; между ними читается вертикальное смещение в одну клетку. На 97,40 с оба облака остаются на своих местах, а правая часть поля продолжает двигаться. Лист показывает удержание сцены с двумя облаками до смены размера окна. Момент третьего облака и первый бесплатный спин здесь не зафиксированы.

[Иллюстрация к наблюдению · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `4f1375ef7a0d85a55d96`

[Источник](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/36478e4908e2902631c9.webm)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 27. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 2 демораунда(ов).

[Кадр сеанса · 2.97–2.98 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `8e57c7fde75f4ae8b8cd`

[Кадр сеанса · 8.77–9.42 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `a158ae2871e6b62de726`

[Кадр сеанса · 11.80–12.42 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `8dada6a20625a4034bca`

[Кадр сеанса · 14.75–15.31 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `5a0b6b3c37953c36a859`

[Кадр сеанса · 19.45–20.69 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `7a4bd1cf775b428fa193`

[Кадр сеанса · 24.20–24.95 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `f6252b3125363335649a`

[Кадр сеанса · 28.36–29.56 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `4129da0db791481ebaf5`

[Кадр сеанса · 33.11–33.77 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `6ccc685a4e1d0aabf5a0`

[Кадр сеанса · 34.42–35.61 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `d4a92b8fbf687f2784fa`

[Кадр сеанса · 37.36–38.56 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `d2a301f7b790327f6ccb`

[Кадр сеанса · 41.45–42.64 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `b2540835b6bf8483607c`

[После ввода спина · 1.81–3.05 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `2557c64eaabf6bddf1e7`

[После ввода спина · 4.14–4.84 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `5e95994f4e86b3f86925`

[После ввода спина · 6.52–7.19 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `6b80712a06b12841d84f`

[После ввода спина · 9.53–10.22 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `1f04e52199b0a9abdaa9`

[Кадр сеанса · 56.86–57.59 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `039d02145a25937084e8`

[Кадр сеанса · 58.64–59.33 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `c82a32386912dfb50a58`

[Кадр сеанса · 61.06–62.22 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `83d0cb0181297ec941dd`

[Кадр сеанса · 64.58–65.31 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `9cac7bc9bd6152b4c2dd`

[Кадр сеанса · 67.00–67.67 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `c1759438322c0650670a`

[Кадр сеанса · 72.89–73.53 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `7bf029e95f3e07dcb9cd`

[После подтверждения в демо · 0.50–1.19 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `044f0350d9f82af83d7c`

[После подтверждения в демо · 3.03–4.11 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `d41a44f13d2c9712caea`

[После подтверждения в демо · 6.47–7.11 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `e65f205796c64822c021`

[После подтверждения в демо · 10.00–10.75 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `34aea6c5bb8997f157f8`

[После подтверждения в демо · 13.56–14.23 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `915f7d544dc60a1da183`

[После подтверждения в демо · 17.20–18.38 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `9f3b49446acf98936d18`

[Источник](https://colorful-play.live.engine.io/wild-storm-2/v9/)

## Компоновка интерфейса при смене ориентации

*Серия кадров*

В завершение того же демосеанса окно браузера последовательно изменено до 390×844 и 844×390. Кадры позволяют сравнить область поля, размер кнопок и положение панели в состоянии, в котором находилась игра. Ввод с сенсорного экрана в этом сеансе не проверялся.

[Портретное окно · 390×844 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `b554c797b143c018a837`

[Альбомное окно · 844×390 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `4b0c82cb728d93ac6229`

[Источник](https://colorful-play.live.engine.io/wild-storm-2/v9/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `resetWilds` → `reveal` → `setTotalWin` → `finalWin`.
- Ответ 2, есть выплата. `resetWilds` → `reveal` (9×) → `setTotalWin` (9×) → `freeSpinTrigger` → `updateFreeSpin` (9×) → `newWilds` (4×) → `moveWilds` (7×) → `winInfo` (6×) → `setWin` (6×) → `doubleWildMultipliers` (6×) → `freeSpinEnd` → `finalWin`.

[Источник](https://colorful-play.live.engine.io/wild-storm-2/v9/)

## Движение до ввода · сравнение кадров

*Серия кадров*

От окончания первого захвата до начала второго прошло 1,75 с. При делении экрана на девять зон больше всего изменившихся пикселей оказалось в центре. Изменения выше порога затронули около 0,4% уменьшенного кадра. Слева и посередине показаны исходные состояния, справа изменения выделены тёплым цветом. Между захватами не подавалась команда спина, наведения или нажатия. Причину движения можно уточнить по видео.

[Два состояния до спина и карта различий · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `7ac4e3b4aa77d336aea5`

[Источник](https://colorful-play.live.engine.io/wild-storm-2/v9/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `49047c9621ee55883ba4`

[Источник](https://colorful-play.live.engine.io/wild-storm-2/v9/)

## После подтверждения режима · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После подтверждения режима · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `54959c5fe1a7b53c37d3`

[Источник](https://colorful-play.live.engine.io/wild-storm-2/v9/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 44 с от открытия. Действие на окне подтверждения отмечено около 75 с.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/36478e4908e2902631c9.webm)

[Источник](https://colorful-play.live.engine.io/wild-storm-2/v9/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 6,1 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 5,6 с от начала аудиозаписи (-15,7 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 60–250 Гц (73% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/8c2edc4754c952179b92.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `56cf9b6bf39f9e499eb1`

[Источник](https://colorful-play.live.engine.io/wild-storm-2/v9/)

## Рисовка обложки

*Обложка*

Один бело-голубой вихрь

[Источник](https://studio.engine.io/api/asset/image/019fb9e7-0528-7c79-87fb-535cd6568815)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v9. Адрес ведёт к фиксированному исходу 4582 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 37 · `references/replay-scenes/102/Кадры.html`

[Окно повтора · 9,27 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `2ebb4ecaf98e42e2ec0c`

[Окно повтора · 90,58 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `fe9e090d767621671c37`

[Окно повтора · 175,39 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `f43a9bac57a7a754859b`

[Окно повтора · 246,75 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `10366a950fa846d653c6`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/40e872010add00880474.webm)

[Источник](https://colorful-play.live.stake-engine.com/wild-storm-2/v9/?replay=true&game=019f379c-707c-793c-ab3a-5d54c8708b9e&version=4&mode=base&event=4582&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Облака BONUS превращаются в грозу над фермой

*Кадры публичного повтора*

Четыре тучи BONUS остаются ярко-синими, рядом садовые ножницы, лейки и яблоко уходят в тень. Молния рассекает вид на тропинку, после неё сквозь кадр проходят крупные голубые облака. Следующая открытка собирает тучи в один маленький знак и объявляет Super Bonus на восемь спинов.

[Кадр повтора · 59,61 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `addc1e9c9b733d3c9bd4`

[Кадр повтора · 66,23 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `d8aa25cdb9167d793021`

[Кадр повтора · 82,31 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `504424202e0711af6757`

[Кадр повтора · 97,61 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `db9ed0323bc20c788abb`

[Источник](https://colorful-play.live.stake-engine.com/wild-storm-2/v9/?replay=true&game=019f379c-707c-793c-ab3a-5d54c8708b9e&version=4&mode=base&event=4582&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Вихри остаются резкими на движущихся барабанах

*Кадры публичного повтора*

На поле стоят три воронки с золотыми подписями 2×. При следующем движении всё вокруг размыто, а воронки и цифры остаются в фокусе. Пока справа всё ещё шесть оставшихся вращений, воронки сменяют расположение над полем и выстраиваются у нижнего края. Сквозь весь кадр видны тонкие косые полосы дождя, в том числе за стенками амбара.

[Кадр повтора · 161,25 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `ed04da269b191d1c6cd0`

[Кадр повтора · 168,97 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `d73a9f43e8bbbf20a461`

[Кадр повтора · 196,19 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `997ff4c7c49a63ecb0c6`

[Кадр повтора · 227,05 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `c90396c0b4a88defcbf3`

[Источник](https://colorful-play.live.stake-engine.com/wild-storm-2/v9/?replay=true&game=019f379c-707c-793c-ab3a-5d54c8708b9e&version=4&mode=base&event=4582&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) · `d73a9f43e8bbbf20a461`

[Источник](https://colorful-play.live.stake-engine.com/wild-storm-2/v9/?replay=true&game=019f379c-707c-793c-ab3a-5d54c8708b9e&version=4&mode=base&event=4582&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Внутри амбара видны два смерча с крупными значениями 16× и 512×, рядом маленькая туча с подписью BONUS. У этих двух типов специальных знаков разные силуэты.

В меню жёлтые, голубые и зелёные кнопки различают действия. Картинка тучи повторяется на двух карточках бонуса справа.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/wild-storm-2/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/07/colorfulplay-wild-storm-2-slot-game-preview.webp)

[Wild Storm 2 · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `72c4d2e7f22a693f1100`

[Источник](https://bonustiime.com/slots/all-slots/wild-storm-2/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/07/colorfulplay-wild-storm-2-bonus-buy.webp)

[Wild Storm 2 · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `02cf33145ff077b68ccd`

[Источник](https://bonustiime.com/slots/all-slots/wild-storm-2/)

## Показатели Engine Insights

*Справка*

Оборот 5 116 167 USD · игроков 10 594 · ставок 2 457 556 · RTP 96.11% · дата релиза по данным Engine 2026-07-24.

[Источник](https://studio.engine.io/insights/games/colorful-play/wild-storm-2?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Отдельного разбора пока нет |
| Поле, рисовка и нижняя панель | Опубликованный кадр · Серия кадров · Кадры публичного повтора |
| Символы и их движение | Данные повтора · Кадры публичного повтора |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора · Журнал демо |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка · Серия кадров · Кадры демо · Опубликованный кадр |
| Вход в бонус | Серия кадров · Кадры демо |
| Бонусная игра | Данные публичного повтора · Серия кадров |
| Выход и зачисление | Отдельного разбора пока нет |
| Маскот и взаимодействия | Отдельного разбора пока нет |
| Задний план и эффекты | Отдельного разбора пока нет |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Запись демо |

[Engine Insights](https://studio.engine.io/insights/games/colorful-play/wild-storm-2)

[Обложка издателя](https://studio.engine.io/api/asset/image/019fb9e7-0528-7c79-87fb-535cd6568815)

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `72c4d2e7f22a693f1100` | `references/published-scenes/colorful-play--wild-storm-2-1.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `1c7da3d1b954ff6ea5e2` | `references/replays/096.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `c31a398427f4013cefa1` | `references/replays/096.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `d4a92b8fbf687f2784fa` | `references/observed/102/field.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `7bf029e95f3e07dcb9cd` | `references/observed/102/buy-choice.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `e65f205796c64822c021` | `references/observed/102/feature-3.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `9f3b49446acf98936d18` | `references/observed/102/feature-6.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `4f1375ef7a0d85a55d96` | `references/gallery/wild-storm-two-clouds-pts.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `36478e4908e2902631c9` | `references/observed/102/demo.webm` | [36478e4908e2902631c9.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/36478e4908e2902631c9.webm) |
| `8e57c7fde75f4ae8b8cd` | `references/observed/102/launch-initial.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `a158ae2871e6b62de726` | `references/observed/102/opening.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `8dada6a20625a4034bca` | `references/observed/102/entry-1.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `5a0b6b3c37953c36a859` | `references/observed/102/entry-2.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `7a4bd1cf775b428fa193` | `references/observed/102/entry-3.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `f6252b3125363335649a` | `references/observed/102/entry-4.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `4129da0db791481ebaf5` | `references/observed/102/entry-5.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `6ccc685a4e1d0aabf5a0` | `references/observed/102/entry-6.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `d2a301f7b790327f6ccb` | `references/observed/102/idle-b.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `b2540835b6bf8483607c` | `references/observed/102/scene-hover.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `2557c64eaabf6bddf1e7` | `references/observed/102/spin-a.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `5e95994f4e86b3f86925` | `references/observed/102/spin-b.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `6b80712a06b12841d84f` | `references/observed/102/spin-c.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `1f04e52199b0a9abdaa9` | `references/observed/102/spin-d.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `039d02145a25937084e8` | `references/observed/102/base-repeat-2-1.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `c82a32386912dfb50a58` | `references/observed/102/base-repeat-2-2.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `83d0cb0181297ec941dd` | `references/observed/102/base-repeat-2-3.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `9cac7bc9bd6152b4c2dd` | `references/observed/102/base-repeat-2-4.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `c1759438322c0650670a` | `references/observed/102/panel-1.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `044f0350d9f82af83d7c` | `references/observed/102/feature-1.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `d41a44f13d2c9712caea` | `references/observed/102/feature-2.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `34aea6c5bb8997f157f8` | `references/observed/102/feature-4.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `915f7d544dc60a1da183` | `references/observed/102/feature-5.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `b554c797b143c018a837` | `references/observed/102/layout-portrait.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `4b0c82cb728d93ac6229` | `references/observed/102/layout-landscape.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `7ac4e3b4aa77d336aea5` | `references/observed/102/idle-motion.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `49047c9621ee55883ba4` | `references/observed/102/spin-sequence.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `54959c5fe1a7b53c37d3` | `references/observed/102/feature-sequence.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `8c2edc4754c952179b92` | `references/observed/102/spin.opus` | [8c2edc4754c952179b92.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/8c2edc4754c952179b92.opus) |
| `56cf9b6bf39f9e499eb1` | `references/observed/102/audio-levels.png` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `37065e58f8cb43dfd325` | `references/replay-scenes/102/Кадры.html` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `2ebb4ecaf98e42e2ec0c` | `references/replay-scenes/102/open-2.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `fe9e090d767621671c37` | `references/replay-scenes/102/play-8.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `f43a9bac57a7a754859b` | `references/replay-scenes/102/play-20.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `10366a950fa846d653c6` | `references/replay-scenes/102/play-31.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `40e872010add00880474` | `references/replay-scenes/102/replay.webm` | [40e872010add00880474.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/40e872010add00880474.webm) |
| `addc1e9c9b733d3c9bd4` | `references/replay-scenes/102/play-4.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `d8aa25cdb9167d793021` | `references/replay-scenes/102/play-5.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `504424202e0711af6757` | `references/replay-scenes/102/play-7.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `db9ed0323bc20c788abb` | `references/replay-scenes/102/play-9.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `ed04da269b191d1c6cd0` | `references/replay-scenes/102/play-18.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `d73a9f43e8bbbf20a461` | `references/replay-scenes/102/play-19.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `997ff4c7c49a63ecb0c6` | `references/replay-scenes/102/play-23.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `c90396c0b4a88defcbf3` | `references/replay-scenes/102/play-28.jpg` | [atlas-files-042.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-042.zip) |
| `02cf33145ff077b68ccd` | `references/published-scenes/colorful-play--wild-storm-2-2.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
