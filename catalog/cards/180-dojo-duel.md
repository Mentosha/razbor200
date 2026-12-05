# Dojo Duel · Titan Gaming

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№180 среди слотов, №188 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/titan/dojo-duel?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/titan/dojo-duel)

## Рисовка и читаемость · Контурная иллюстрация, Плоская заливка

*Опубликованный кадр*

Две фигуры поединка помещены в тёплое светлое окно посреди доски, где силуэты читаются по белому и тёмному костюмам. Над ними маленькие круглые индикаторы, а по бокам заметно более насыщенные веера и буквы на холодном фоне.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `225695efad64a1b54935`

[Источник](https://bonustiime.com/slots/all-slots/dojo-duel/)

## Размер Dojo Frame определяет площадку дуэли

*Справка*

Основной образ — рамка додзё случайного размера на шести барабанах. VS запускает бой внутри обозначенной области. В игре есть Battle-режимы.

[Источник](https://studio.engine.io/insights/games/titan/dojo-duel?range=30d)

## Проверка для своего прототипа

*Гипотеза*

Сохрани по углам рамки ориентиры во время боя. На узком экране проверь прежде всего самую широкую рамку, где края легче всего теряются за маскотом.

[Источник](https://studio.engine.io/insights/games/titan/dojo-duel?range=30d)

## Публичный повтор максимального выигрыша · bonus1Battle

*Источник повтора*

На карточке Dojo Duel кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 2501 в режиме bonus1Battle, клиент v15, версия математики 1. Кнопка вернула для этого исхода максимум 50 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://titan.live.stake-engine.com/dojo-duel/v15/?replay=true&game=019bc175-e457-77e4-96ad-d03cfeda3849&version=1&mode=bonus1Battle&event=2501&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/dojo-duel/)

## Одна сторона расширила рамку, другой хватило единственного расчёта линий

*Данные повтора*

Купленная дуэль открывается тремя позициями и десятью вращениями. Первая сторона четырежды повышает уровень и продлевает серию, доходит до 18 раскрытий и рамки шириной шесть барабанов. Вторая успевает сделать семь раскрытий без повышения уровня. Её единственный расчёт содержит сразу 16 линий и 7 200 000 внутренних единиц до ограничения. Разные траектории дают одинаковые засчитанные 25 000× каждой стороне. Даже один этап оплаты может дать тот же итог, что длинная лестница.

Итог раунда 2501 — 50 000× базовой ставки. Стоимость режима bonus1Battle в записи — 100× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019bc175-e457-77e4-96ad-d03cfeda3849/1/bonus1Battle/2501)

[Источник](https://titan.live.stake-engine.com/dojo-duel/v15/?replay=true&game=019bc175-e457-77e4-96ad-d03cfeda3849&version=1&mode=bonus1Battle&event=2501&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/dojo-duel/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `bonus1Battle`, версия математики 1, ID исхода 2501. В ответе Engine указан множитель выплаты 50000×. Множитель стоимости режима 100×. В списке состояния 8 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 2 | Запуск или шаг бонуса | `freeSpinTrigger` | назначено FS = 10, позиций в списке 3 |
| 3 | Запуск или шаг бонуса | `enterBonus` | — |
| 7 | Завершение расчёта | `wincap` | amount = 5000000 |
| 8 | Завершение расчёта | `finalWin` | amount = 5000000 |

По порядку первого появления типы событий шли так: `reveal` → `freeSpinTrigger` → `enterBonus` → `bonusBattle` → `battleResult` → `setWin` → `wincap` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=180`

[Читать последовательность · 8 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `d65f7cfdf48597ce7fd7`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `5ec7c27644cf792da9fe`

[Открыть этот повтор в официальном клиенте](https://titan.live.stake-engine.com/dojo-duel/v15/?replay=true&game=019bc175-e457-77e4-96ad-d03cfeda3849&version=1&mode=bonus1Battle&event=2501&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019bc175-e457-77e4-96ad-d03cfeda3849/1/bonus1Battle/2501)

## Светлая надпись VS разделяет соперников · иллюстрация издателя

*Обложка*

По краям узкой полосы стоят два бойца лицом друг к другу, их головы разведены в стороны от центрального знака. Тёплый храм и цветы поддерживают арену, но не закрывают место столкновения.

[Опубликованная иллюстрация · Engine Insights · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `f70e45e475e97ab305a6`

[Источник](https://studio.engine.io/api/asset/image/01a17c98-1d7d-7eb9-af77-ff57db459fb0)

## Число бойцов меняет ширину wild

*Иллюстрация в правилах*

В иллюстрации wild reel один боец в белом помещается в длинную узкую раму. В рисунке wild block против него встаёт соперник в чёрном, между ними появляется VS, а рама расширяется. Стойка первого бойца остаётся узнаваемой. Для своего Spine-рига проверь оба силуэта на расстоянии: двухперсонажное состояние должно читаться даже до появления букв VS.

[Одиночный wild-барабан · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) · `8b34a8b18f3b74f35763`

[Два бойца в wild-блоке · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) · `95eb4721e34b3e58ff1e`

[Источник](https://titan.live.engine.io/dojo-duel/v15/gamerules/gamerulesconfig.json)

## Одна линия выигрыша и общий итог используют разные места

*Серия кадров*

Когда фон на поле Dojo Duel темнеет, тонкая жёлтая линия изгибается по трём зелёным J, а 0.10 появляется между клетками. Позднее на той же раскладке линия исчезла, все символы снова яркие и WIN $0.30 стоит под бамбуковой рамой. Для показа нескольких линий сравни два таких кадра: можно ли объяснить разницу между суммой отдельной линии и итогом спина?

[52.66–53.12 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `e6861e2b9dec1ac004de`

[56.83–57.33 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `c38c0d57d881cadc96b1`

[Источник](https://titan.live.engine.io/dojo-duel/v15/)

## Четыре покупки сохраняют горизонтальный ряд в портрете

*Серия кадров*

При ставке $1 у BONUS BOOST за $2 и DOJO SPINS за $30 одна жёлтая кнопка ACTIVATE. У DUEL OF HONOR за $100 и GRANDMASTER’S CHALLENGE за $300 по две соседние кнопки — фиолетовая BATTLE и зелёная BUY. В окне 390×844 все четыре карточки по-прежнему стоят в один ряд, каждая из парных кнопок занимает примерно 40 пикселей по ширине кадра. Для своего меню проверь эти два разных действия большим пальцем на физическом телефоне.

[5.98–6.45 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `7972fa0603a81f7e4f31`

[140.47–140.55 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `600eb25cc51b7b9d57f2`

[Источник](https://titan.live.engine.io/dojo-duel/v15/)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 42. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 3 демораунда(ов).

[Кадр сеанса · 3.14–3.16 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `7308aa2178aecbf0cf66`

[Кадр сеанса · 13.38–13.47 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `5c42018a72fb3d3f0cb6`

[Кадр сеанса · 15.84–16.42 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `f81186b45afd9f895eb1`

[Кадр сеанса · 18.69–18.83 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `212d9a80443feff33ca5`

[Кадр сеанса · 21.66–21.81 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `65f8427bdfb312fac290`

[Кадр сеанса · 22.91–23.45 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `86c8cd322e8d47aa0771`

[Кадр сеанса · 25.22–25.42 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `09fd595de56c9f880b00`

[После ввода спина · 1.05–1.19 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `ff53a7972571848d450b`

[После ввода спина · 2.25–2.38 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `2e3f13484e8b2830893e`

[После ввода спина · 3.98–4.58 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `7dbd4c1fb155a97eb44f`

[После ввода спина · 6.97–7.14 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `cbd61f54f46ed1dbe243`

[Кадр сеанса · 37.14–38.33 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `485441060c4d07136db4`

[Кадр сеанса · 39.47–39.62 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `337b496f1853a9e44467`

[Кадр сеанса · 41.34–41.41 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `14117fc720f4ee573310`

[Кадр сеанса · 43.62–43.77 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `024947faf24c49211aa0`

[Кадр сеанса · 44.81–44.95 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `9062f7f55af4bd9f7e0b`

[Кадр сеанса · 46.09–46.16 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `95d4739c9c701c872095`

[Кадр сеанса · 47.86–47.92 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `b158ac93ff91c926cd55`

[Кадр сеанса · 50.17–50.75 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `49f00f1ac0246561f775`

[Кадр сеанса · 52.66–53.12 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `e6861e2b9dec1ac004de`

[Кадр сеанса · 56.83–57.33 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `c38c0d57d881cadc96b1`

[После подтверждения в демо · 0.55–1.09 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `88e1b63b18bb14489b23`

[После подтверждения в демо · 2.97–3.55 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `1a0765ad8d04f4451c15`

[После подтверждения в демо · 5.98–6.45 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `7972fa0603a81f7e4f31`

[После подтверждения в демо · 9.38–9.53 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `13b0ed2b370c208e68f8`

[После подтверждения в демо · 12.34–12.48 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `8d97261951bc1fbfd1e4`

[После подтверждения в демо · 15.47–15.95 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `f51148c91929a9d46659`

[После подтверждения в демо · 20.75–20.83 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `f363a6cea4e20490c1cc`

[После подтверждения в демо · 24.83–24.97 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `76b18506d232465a7728`

[После подтверждения в демо · 28.47–28.53 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `6e88ecdbeaeb0e3da3f8`

[После подтверждения в демо · 31.97–32.53 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `6952749b3f51f2f5e471`

[После подтверждения в демо · 36.09–36.17 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `9daa4d37e68c3888d32e`

[После подтверждения в демо · 39.72–39.83 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `d3cf64c27ac93564e686`

[После подтверждения в демо · 43.27–43.38 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `d4b9ec85594004d62f26`

[После подтверждения в демо · 47.38–47.50 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `fafc75f902108c76ad65`

[После подтверждения в демо · 50.94–51.05 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `7844899fc312b5ce29c5`

[После подтверждения в демо · 54.52–54.59 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `7a90f98796e4c77f3c23`

[После подтверждения в демо · 58.11–58.66 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `efd9beef2b16df0c0e39`

[После подтверждения в демо · 61.66–61.78 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `ea11adddadea17057cf7`

[После подтверждения в демо · 65.23–65.33 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `62c6d1372716d3c64d31`

[После подтверждения в демо · 68.84–69.42 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `424c7bb6036f8f177f38`

[После подтверждения в демо · 72.94–73.06 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `6d7f0c10d4b235c66743`

[Источник](https://titan.live.engine.io/dojo-duel/v15/)

## Компоновка интерфейса при смене ориентации

*Серия кадров*

В завершение того же демосеанса окно браузера последовательно изменено до 390×844 и 844×390. Кадры позволяют сравнить область поля, размер кнопок и положение панели в состоянии, в котором находилась игра. Ввод с сенсорного экрана в этом сеансе не проверялся.

[Портретное окно · 390×844 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `600eb25cc51b7b9d57f2`

[Альбомное окно · 844×390 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `4c656184cac800f07b80`

[Источник](https://titan.live.engine.io/dojo-duel/v15/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `reveal` → `finalWin`.
- Ответ 2, нулевая выплата. `reveal` → `finalWin`.
- Ответ 3, есть выплата. `reveal` → `winInfo` → `setWin` → `finalWin`.

[Источник](https://titan.live.engine.io/dojo-duel/v15/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `96ea91f80f798090d1a2`

[Источник](https://titan.live.engine.io/dojo-duel/v15/)

## Базовый спин 2 без выплаты · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Базовый спин 2 без выплаты · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `36a605bf7162143a6d10`

[Источник](https://titan.live.engine.io/dojo-duel/v15/)

## Базовый спин 3 с выплатой · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Базовый спин 3 с выплатой · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `b6f5b1a6b9f7ab02eedc`

[Источник](https://titan.live.engine.io/dojo-duel/v15/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 28 с от открытия. Действие на окне подтверждения отмечено около 62 с.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/39227afd8f2e1f752ca6.webm)

[Источник](https://titan.live.engine.io/dojo-duel/v15/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 5,9 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 2,8 с от начала аудиозаписи (-21,0 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 60–250 Гц (73% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/569a5ead425f99b09340.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) · `73b7eb70d1548a0ca1ae`

[Источник](https://titan.live.engine.io/dojo-duel/v15/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.495 с | `spin_button.webm` | — |
| 0.543 с | `reel_spin.webm` | — |
| 0.543 с | `reel_spin.webm` | — |
| 2.989 с | `reel_stop.webm` | — |
| 2.990 с | `reel_stop.webm` | — |
| 3.521 с | `reel_stop.webm` | — |
| 3.546 с | `reel_stop.webm` | — |
| 4.113 с | `reel_stop.webm` | — |

[Источник](https://titan.live.engine.io/dojo-duel/v15/)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v15. Адрес ведёт к фиксированному исходу 2501 в режиме bonus1Battle. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 23 · `references/replay-scenes/188/Кадры.html`

[Окно повтора · 4,09 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `6bef4ed80047f6fc1773`

[Окно повтора · 18,77 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `5216e766b2ed1b7453eb`

[Окно повтора · 29,39 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `bcd53dbe677419357812`

[Окно повтора · 40,08 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `d09408e75b7548463696`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/55ff676c0a7407ef7f31.webm)

[Источник](https://titan.live.stake-engine.com/dojo-duel/v15/?replay=true&game=019bc175-e457-77e4-96ad-d03cfeda3849&version=1&mode=bonus1Battle&event=2501&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Один противник, два одинаковых поля и отдельный выбор стороны

*Кадры публичного повтора*

На исходном поле 6×4 появляются три портрета BONUS BUY BATTLE. Затем Billy the Bully показан отдельно в круглом медальоне. Средняя карточка объясняет, что игрок выбирает одно из двух полей, а Billy получает другое; справа написано, что победитель получает выплаты обеих досок и при победе Billy игрок не получает выплаты. После памятки две доски получают одинаковую раскладку и надпись PICK A SLOT. В конце записи выбор всё ещё открыт. Для такого экрана проверь, видит ли зритель риск нулевой выплаты до необратимого выбора стороны.

[Кадр повтора · 29,39 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `bcd53dbe677419357812`

[Кадр повтора · 34,14 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `f2d3f6ba4e671580a6bf`

[Кадр повтора · 40,08 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `d09408e75b7548463696`

[Кадр повтора · 105,39 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) · `1a8b4d628e6feb2c01a9`

[Источник](https://titan.live.stake-engine.com/dojo-duel/v15/?replay=true&game=019bc175-e457-77e4-96ad-d03cfeda3849&version=1&mode=bonus1Battle&event=2501&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Второй просмотр опубликованного исхода

*Кадры публичного повтора*

Запись окна официального клиента v15. Адрес ведёт к фиксированному исходу 2501 в режиме bonus1Battle. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. На экране выбора для этого просмотра выбрана левая доска. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 51 · `references/replay-scenes/188-b/Кадры.html`

[Окно повтора · 7,30 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `ea8a7e3599b1dc9bf894`

[Окно повтора · 56,02 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `e90b37e5ccf83dc8cbf5`

[Окно повтора · 121,92 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `a95d746bab53a914c6e2`

[Окно повтора · 244,23 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `ec93c4b253f4274e7d95`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/08504d46d287bdf45aef.webm)

[Источник](https://titan.live.stake-engine.com/dojo-duel/v15/?replay=true&game=019bc175-e457-77e4-96ad-d03cfeda3849&version=1&mode=bonus1Battle&event=2501&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Выбор доски закрепляется портретом соперника и разными счётчиками

*Кадры публичного повтора*

После экрана PICK A SLOT с двумя одинаковыми раскладками в левом додзё опять видны три BATTLE, на правом уже другой набор, над каждым показаны 0.00 и 10 FS. Крупный Билли появляется между рамами. После его исчезновения маленький портрет остаётся у счётчика справа. При следующем снимке на левой доске уже 9 FS, там красными стойками выделен участок, а справа всё ещё 10 FS. Для своего двойного поля проверь, останется ли ясно, за какую сторону играет маскот, после того как он перестал занимать центр.

[Кадр повтора · 56,02 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `e90b37e5ccf83dc8cbf5`

[Кадр повтора · 66,70 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `41db6ce3eca577217fb5`

[Кадр повтора · 70,86 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `83fdab2e7ade6aafa897`

[Кадр повтора · 81,08 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `4c7602be02001bb4140e`

[Источник](https://titan.live.stake-engine.com/dojo-duel/v15/?replay=true&game=019bc175-e457-77e4-96ad-d03cfeda3849&version=1&mode=bonus1Battle&event=2501&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Три выигравшие Q видны только на одной из двух досок

*Кадры публичного повтора*

При 8 FS на каждом поле слева все символы остаются яркими, маленький знак инь-ян уже занял первую ячейку верхней шкалы. Справа поле темнеет, но три Q во втором ряду сохраняют яркую розовую обводку. Следом при 7 FS у портрета Билли справа уже 0.40, слева по-прежнему 0.00. Для своего параллельного показа проверь, можно ли связать подсветку с правильным банком, пока вторая половина экрана остаётся активной.

[Кадр повтора · 101,73 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `92fb1e2a193a8482a99d`

[Кадр повтора · 111,38 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `886028d39e7f5f54d948`

[Кадр повтора · 121,92 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `a95d746bab53a914c6e2`

[Источник](https://titan.live.stake-engine.com/dojo-duel/v15/?replay=true&game=019bc175-e457-77e4-96ad-d03cfeda3849&version=1&mode=bonus1Battle&event=2501&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Победителя дуэли внутри барабанов видно раньше, чем меняется банк

*Кадры публичного повтора*

В правом додзё три средних барабана заменяет площадка с бойцами: у белого ×6, у чёрного ×4. Остальные символы и левое додзё остаются видимы. Далее белый лежит, чёрный стоит над ×4; справа наверху пока 0.40, позднее у поднявшего кулак победителя по-прежнему ×4, а банк Билли уже 280.40. Одновременно слева выпали отдельные VS. Если внутри большой битвы есть ещё один поединок, проверь, различает ли игрок победу персонажа в конкретном столбце, сумму всей стороны и ещё не определившийся общий исход.

[Кадр повтора · 183,67 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `ca049adbb778d9a4f222`

[Кадр повтора · 193,31 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `fcf6aea9a7aaa52d6642`

[Кадр повтора · 204,45 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `e6536228bedf5e63f13a`

[Кадр повтора · 208,61 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `c5ddbb5bc5ee5644094f`

[Источник](https://titan.live.stake-engine.com/dojo-duel/v15/?replay=true&game=019bc175-e457-77e4-96ad-d03cfeda3849&version=1&mode=bonus1Battle&event=2501&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Раскрытие новых VS слева продолжается, пока победитель справа держит позу

*Кадры публичного повтора*

На последних кадрах справа по-прежнему стоит боец с поднятым кулаком и ×4, наверху 280.40 и 6 FS. Слева уже 2 FS и 0.00; несколько символов VS превращаются в соседние вертикальные сцены с белым и чёрным бойцами. Видны пары ×4/×6 и ×2/×3. Обе стороны получают разное экранное время, поэтому полезно проверить, видно ли состояние предыдущей дуэли во время появления новой. Запись обрывается до определения общей победы.

[Кадр повтора · 208,61 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `c5ddbb5bc5ee5644094f`

[Кадр повтора · 223,45 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `dcbc142c31097ff1e3c6`

[Кадр повтора · 234,14 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `f1e2be208090d21c2e3c`

[Кадр повтора · 244,23 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `ec93c4b253f4274e7d95`

[Источник](https://titan.live.stake-engine.com/dojo-duel/v15/?replay=true&game=019bc175-e457-77e4-96ad-d03cfeda3849&version=1&mode=bonus1Battle&event=2501&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `ec93c4b253f4274e7d95`

[Источник](https://titan.live.stake-engine.com/dojo-duel/v15/?replay=true&game=019bc175-e457-77e4-96ad-d03cfeda3849&version=1&mode=bonus1Battle&event=2501&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 24, именованных клипов — 138. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| p1_fighter.skel · win1 · `Анимации.html#game=180&q=p1_fighter.skel+win1` | Длительность 1,33333 с | Метки 0,26667 с — `rumble` / 0,86667 с — `camera`. Кости `leg_L`, `shin_L`, `core`, `leg_R`. |
| transition-vs.skel · activate1 · `Анимации.html#game=180&q=transition-vs.skel+activate1` | Длительность 1 с | Метки 0,4 с — `transition`. Кости `door_l`, `door_r`, `yin_yang_center`, `rays`. |
| symbol-H2.skel · activate · `Анимации.html#game=180&q=symbol-H2.skel+activate` | Длительность 1 с | Кости `scroll`, `scrollUp`, `scrollDown`, `starGlowUp`. |
| bg_0.skel · animation · `Анимации.html#game=180&q=bg_0.skel+animation` | Длительность 30 с | Кости `pettle_move_4`, `pettle_rotate_4`, `pettle_move_5`, `pettle_rotate_5`. |
| win_popups.skel · big_in · `Анимации.html#game=180&q=win_popups.skel+big_in` | Длительность 0,8 с | Кости `plate 1`, `basis2`, `star_12`, `star_1_2`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=180`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Два бойца с VS занимают центральные барабаны. ×8 и ×7 подписаны под ними, а общая сумма и остаток серии находятся в нижней части экрана.

На базовой раскладке в тех же координатах снова видны обычные маленькие веера, буквы и монеты. Поле сохраняет то же положение относительно панелей.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/dojo-duel/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/01/Dojo-Duel-slot-feature-vs.webp)

[Dojo Duel · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `225695efad64a1b54935`

[Источник](https://bonustiime.com/slots/all-slots/dojo-duel/)

## База · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/01/Dojo-Duel-slot-game-preview.webp)

[Dojo Duel · база · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `107957ab8956b478002d`

[Источник](https://bonustiime.com/slots/all-slots/dojo-duel/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/01/Dojo-Duel-slot-bonus-buy.webp)

[Dojo Duel · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `d09f049192d368e26a1b`

[Источник](https://bonustiime.com/slots/all-slots/dojo-duel/)

## Показатели Engine Insights

*Справка*

Оборот 2 561 613 USD · игроков 4 650 · ставок 1 363 228 · RTP 96.34% · дата релиза по данным Engine 2026-01-20.

[Источник](https://studio.engine.io/insights/games/titan/dojo-duel?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Отдельного разбора пока нет |
| Поле, рисовка и нижняя панель | Опубликованный кадр · Серия кадров · Кадры публичного повтора |
| Символы и их движение | Иллюстрация в правилах · Серия кадров · Кадры публичного повтора |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора · Серия кадров · Журнал демо · Кадры демо · Кадры публичного повтора |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Серия кадров · Кадры публичного повтора · Опубликованный кадр |
| Вход в бонус | Кадры публичного повтора |
| Бонусная игра | Данные публичного повтора · Кадры публичного повтора |
| Выход и зачисление | Отдельного разбора пока нет |
| Маскот и взаимодействия | Иллюстрация в правилах · Кадры публичного повтора |
| Задний план и эффекты | Отдельного разбора пока нет |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Запись демо · Журнал демо |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `8a7efc0c4aab795266d0`

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `225695efad64a1b54935` | `references/published-scenes/titan--dojo-duel-1.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `d65f7cfdf48597ce7fd7` | `references/replays/180.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `5ec7c27644cf792da9fe` | `references/replays/180.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `f70e45e475e97ab305a6` | `references/studio-media/188-0.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `8b34a8b18f3b74f35763` | `references/studio-media/rules-188-0.jpg` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `95eb4721e34b3e58ff1e` | `references/studio-media/rules-188-1.jpg` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `e6861e2b9dec1ac004de` | `references/observed/188/panel-1.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `c38c0d57d881cadc96b1` | `references/observed/188/buy-choice.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `7972fa0603a81f7e4f31` | `references/observed/188/feature-3.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `600eb25cc51b7b9d57f2` | `references/observed/188/layout-portrait.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `7308aa2178aecbf0cf66` | `references/observed/188/launch-initial.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `5c42018a72fb3d3f0cb6` | `references/observed/188/opening.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `f81186b45afd9f895eb1` | `references/observed/188/entry-1.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `212d9a80443feff33ca5` | `references/observed/188/entry-2.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `65f8427bdfb312fac290` | `references/observed/188/entry-3.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `86c8cd322e8d47aa0771` | `references/observed/188/field.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `09fd595de56c9f880b00` | `references/observed/188/idle-b.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `ff53a7972571848d450b` | `references/observed/188/spin-a.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `2e3f13484e8b2830893e` | `references/observed/188/spin-b.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `7dbd4c1fb155a97eb44f` | `references/observed/188/spin-c.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `cbd61f54f46ed1dbe243` | `references/observed/188/spin-d.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `485441060c4d07136db4` | `references/observed/188/base-repeat-2-1.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `337b496f1853a9e44467` | `references/observed/188/base-repeat-2-2.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `14117fc720f4ee573310` | `references/observed/188/base-repeat-2-3.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `024947faf24c49211aa0` | `references/observed/188/base-repeat-2-4.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `9062f7f55af4bd9f7e0b` | `references/observed/188/base-repeat-3-1.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `95d4739c9c701c872095` | `references/observed/188/base-repeat-3-2.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `b158ac93ff91c926cd55` | `references/observed/188/base-repeat-3-3.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `49f00f1ac0246561f775` | `references/observed/188/base-repeat-3-4.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `88e1b63b18bb14489b23` | `references/observed/188/feature-1.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `1a0765ad8d04f4451c15` | `references/observed/188/feature-2.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `13b0ed2b370c208e68f8` | `references/observed/188/feature-4.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `8d97261951bc1fbfd1e4` | `references/observed/188/feature-5.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `f51148c91929a9d46659` | `references/observed/188/feature-6.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `f363a6cea4e20490c1cc` | `references/observed/188/feature-first.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `76b18506d232465a7728` | `references/observed/188/feature-play-1.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `6e88ecdbeaeb0e3da3f8` | `references/observed/188/feature-play-2.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `6952749b3f51f2f5e471` | `references/observed/188/feature-play-3.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `9daa4d37e68c3888d32e` | `references/observed/188/feature-play-4.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `d3cf64c27ac93564e686` | `references/observed/188/feature-play-5.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `d4b9ec85594004d62f26` | `references/observed/188/feature-play-6.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `fafc75f902108c76ad65` | `references/observed/188/feature-play-7.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `7844899fc312b5ce29c5` | `references/observed/188/feature-play-8.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `7a90f98796e4c77f3c23` | `references/observed/188/feature-play-9.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `efd9beef2b16df0c0e39` | `references/observed/188/feature-play-10.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `ea11adddadea17057cf7` | `references/observed/188/feature-play-11.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `62c6d1372716d3c64d31` | `references/observed/188/feature-play-12.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `424c7bb6036f8f177f38` | `references/observed/188/feature-play-13.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `6d7f0c10d4b235c66743` | `references/observed/188/feature-play-14.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `4c656184cac800f07b80` | `references/observed/188/layout-landscape.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `96ea91f80f798090d1a2` | `references/observed/188/spin-sequence.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `36a605bf7162143a6d10` | `references/observed/188/base-repeat-2.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `b6f5b1a6b9f7ab02eedc` | `references/observed/188/base-repeat-3.jpg` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `39227afd8f2e1f752ca6` | `references/observed/188/demo.webm` | [39227afd8f2e1f752ca6.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/39227afd8f2e1f752ca6.webm) |
| `569a5ead425f99b09340` | `references/observed/188/spin.opus` | [569a5ead425f99b09340.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/569a5ead425f99b09340.opus) |
| `73b7eb70d1548a0ca1ae` | `references/observed/188/audio-levels.png` | [atlas-files-028.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-028.zip) |
| `6626267b2b8329e5b1ad` | `references/replay-scenes/188/Кадры.html` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `6bef4ed80047f6fc1773` | `references/replay-scenes/188/open-0.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `5216e766b2ed1b7453eb` | `references/replay-scenes/188/open-5.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `bcd53dbe677419357812` | `references/replay-scenes/188/play-1.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `d09408e75b7548463696` | `references/replay-scenes/188/play-3.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `55ff676c0a7407ef7f31` | `references/replay-scenes/188/replay.webm` | [55ff676c0a7407ef7f31.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/55ff676c0a7407ef7f31.webm) |
| `f2d3f6ba4e671580a6bf` | `references/replay-scenes/188/play-2.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `1a8b4d628e6feb2c01a9` | `references/replay-scenes/188/play-16.jpg` | [atlas-files-046.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-046.zip) |
| `0433244a3e14facdb03e` | `references/replay-scenes/188-b/Кадры.html` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `ea8a7e3599b1dc9bf894` | `references/replay-scenes/188-b/open-0.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `e90b37e5ccf83dc8cbf5` | `references/replay-scenes/188-b/play-7.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `a95d746bab53a914c6e2` | `references/replay-scenes/188-b/play-20.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `ec93c4b253f4274e7d95` | `references/replay-scenes/188-b/play-44.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `08504d46d287bdf45aef` | `references/replay-scenes/188-b/replay.webm` | [08504d46d287bdf45aef.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/08504d46d287bdf45aef.webm) |
| `41db6ce3eca577217fb5` | `references/replay-scenes/188-b/play-9.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `83fdab2e7ade6aafa897` | `references/replay-scenes/188-b/play-10.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `4c7602be02001bb4140e` | `references/replay-scenes/188-b/play-12.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `92fb1e2a193a8482a99d` | `references/replay-scenes/188-b/play-16.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `886028d39e7f5f54d948` | `references/replay-scenes/188-b/play-18.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `ca049adbb778d9a4f222` | `references/replay-scenes/188-b/play-32.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `fcf6aea9a7aaa52d6642` | `references/replay-scenes/188-b/play-34.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `e6536228bedf5e63f13a` | `references/replay-scenes/188-b/play-36.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `c5ddbb5bc5ee5644094f` | `references/replay-scenes/188-b/play-37.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `dcbc142c31097ff1e3c6` | `references/replay-scenes/188-b/play-40.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `f1e2be208090d21c2e3c` | `references/replay-scenes/188-b/play-42.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `107957ab8956b478002d` | `references/published-scenes/titan--dojo-duel-2.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `d09f049192d368e26a1b` | `references/published-scenes/titan--dojo-duel-3.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `8a7efc0c4aab795266d0` | `references/production/180-dojo-duel.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
