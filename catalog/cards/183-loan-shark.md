# Loan Shark · Paperclip Gaming

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№183 среди слотов, №191 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/paperclip/loan-shark?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/paperclip/loan-shark)

## Рисовка и читаемость · Контурная иллюстрация, Плоская заливка

*Серия кадров*

Мягкий свет жёлтого абажура отделяет кресло от зеленоватой стеклянной стены. У акулы чёткие плоскости тёмного костюма, белая нижняя часть морды и маленький красный огонёк у рта. Жёлто-зелёные завитки дыма видны немного левее головы на более тёмном фоне.

[Акула подносит сигару к пасти, а за иллюминатором меняются силуэты · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `75eff4271de8edcd30a8`

[Источник](https://paperclip.live.engine.io/loan-shark/v10/)

## Проценты накапливаются у соседних денежных призов

*Справка*

На поле 7×7 платят кластеры от пяти. В бонусных респинах денежные призы закрепляются. Compound Interest повышает значения связанных призов после очередного респина.

[Источник](https://studio.engine.io/insights/games/paperclip/loan-shark?range=30d)

## Проверка для своего прототипа

*Гипотеза*

Покажи один закреплённый приз вне группы и два соединённых. В следующем ходе протестируй, понимает ли игрок по кадрам, почему выросли только связанные суммы.

[Источник](https://studio.engine.io/insights/games/paperclip/loan-shark?range=30d)

## Жест с сигарой читается по движению от руки к пасти · рендер рига

*Рендер рига*

На 0,480 с акула в кресле подносит сигару к пасти. На 1,020 с рука уже отведена, видны зубы и красная точка на кончике сигары. На 1,590 с корпус откинут назад, на 2,220 с над рукой ещё поднимается дым. Если жест служит реакцией на выигрыш, проверь, различимы ли отдельно движение руки и растворение дыма на фоне поля.

Публичная сборка v10, экспорт Spine 4.3.23, клип win. Шесть поз рассчитаны официальным spine-pixi-v8 4.3.13 при постоянном масштабе. Метки относятся к локальному времени клипа. Фактический запуск в игре проверяется по записи. [Атлас рига](https://paperclip.live.engine.io/loan-shark/v10/assets/sd/ls_master.atlas)

[Шесть поз · win · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `0ed5d3128c1573a51bae`

[Источник](https://paperclip.live.engine.io/loan-shark/v10/assets/ls_character.skel)

## Публичный повтор максимального выигрыша · BASE

*Источник повтора*

На карточке Loan Shark кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 462223 в режиме BASE, клиент v10, версия математики 1. Кнопка вернула для этого исхода максимум 25 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://paperclip.live.stake-engine.com/loan-shark/v10/?replay=true&game=019f46b1-cb55-710e-9e21-7538cb869e36&version=1&mode=BASE&event=462223&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/loan-shark/)

## Сложные проценты меняют призы до умножения двух кластеров

*Данные повтора*

Раунд решается на одном поле. Два Дона влияют на призы, и перед сбором меняется 19 значений. У одной позиции с участием обоих Донов сумма растёт с 2 до 11. Главный кластер охватывает 23 позиции и собирает базу 230×. Два разных множителя, ×18 от Дона и ×8 от Wild, доводят её до 33 120×. Вместе со вторым кластером расчёт даёт 33 136×, а выплата ограничивается 25 000×. Это конкретный пример для дизайна поэтапного подсчёта.

Итог раунда 462223 — 25 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019f46b1-cb55-710e-9e21-7538cb869e36/1/BASE/462223)

[Источник](https://paperclip.live.stake-engine.com/loan-shark/v10/?replay=true&game=019f46b1-cb55-710e-9e21-7538cb869e36&version=1&mode=BASE&event=462223&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/loan-shark/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `BASE`, версия математики 1, ID исхода 462223. В ответе Engine указан множитель выплаты 25000×. Множитель стоимости режима 1×. В списке состояния 5 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 4 | Поле и особые события | `prizeCollect` | — |
| 5 | Завершение расчёта | `finalWin` | — |

По порядку первого появления типы событий шли так: `s` → `reveal` → `compoundInterest` → `prizeCollect` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=183`

[Читать последовательность · 5 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `3a81b9efa0a89d1c384f`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `93e87e691606760a33fc`

[Открыть этот повтор в официальном клиенте](https://paperclip.live.stake-engine.com/loan-shark/v10/?replay=true&game=019f46b1-cb55-710e-9e21-7538cb869e36&version=1&mode=BASE&event=462223&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019f46b1-cb55-710e-9e21-7538cb869e36/1/BASE/462223)

## Акула как хозяин заведения · иллюстрация издателя

*Обложка*

В прорези панорамного баннера читаются шляпа, улыбка акулы и трубка, идущая за силуэтом. Бирюзовое подводное окружение остаётся за тёмной фигурой. Шляпа даёт социальную роль персонажу раньше текста.

[Опубликованная иллюстрация · Engine Insights · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `aea48567719e0b041ae4`

[Источник](https://studio.engine.io/api/asset/image/01a17caa-7862-73e5-90b3-0c3c4d56fbef)

## Акула подносит сигару к пасти, а за иллюминатором меняются силуэты

*Серия кадров*

На исходном поле Loan Shark акула сидит в кресле справа, сигара опущена, во второй руке стакан. На следующем выбранном кадре у морды виден красный огонёк и над ним зелёный завиток дыма. Независимую область для взгляда даёт иллюминатор слева — там встречаются крупный силуэт рыбы и целая стайка. Кадры показывают смену позы и фона, привязку жеста к конкретному исходу спина они не устанавливают.

[28.33–28.86 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `f4a942e882a8e4b0ce89`

[45.42–46.03 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `75eff4271de8edcd30a8`

[6.52–7.11 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `46b08e4240c77324cdaf`

[17.80–18.44 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `2609b9dc9265a33d8e3f`

[Источник](https://paperclip.live.engine.io/loan-shark/v10/)

## В подтверждении покупки отдельно объясняют условие выплаты

*Серия кадров*

В меню Loan Shark семь карт. У BONUS за $100 и SUPER за $300 бирюзовые кнопки BUY, а у MYSTERY за $500 розовая ACTIVATE. При подтверждении BONUS появляется крупная карточка с четырьмя подсвеченными молниями из пяти. В тексте указаны три возобновляемых респина, превращение триггеров в Shark Wild и группы от пяти. Ставка и итоговая цена нужны на первом экране, а описание того, как окупается собранная группа, удобно проверить на втором.

[75.14–75.84 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `d326ac4676a6e0afa253`

[77.00–77.66 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `d058e544dddb1dc6f85a`

[Источник](https://paperclip.live.engine.io/loan-shark/v10/)

## Светящиеся долговые расписки стоят рядом с остающимися в тени предметами

*Серия кадров*

В одном из состояний Loan Shark остальная доска темнеет, а надпись Debt на золотистом листке остаётся читаемой даже среди оранжевого свечения. На широком кадре WIN $1.75 расположен внизу слева от центра. В портрете другой кадр того же сеанса показывает WIN $1.90 справа внизу, логотип над полем и сдвинутую под него акулу. Проверь, сохраняет ли подсвеченный предмет свою форму при уменьшении в портрете.

[17.80–18.44 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `2609b9dc9265a33d8e3f`

[112.03–112.55 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `75563bd088fcadfcab67`

[Источник](https://paperclip.live.engine.io/loan-shark/v10/)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 32. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 4 демораунда(ов).

[Кадр сеанса · 2.78–2.81 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `4172bff06495496ebc07`

[Кадр сеанса · 6.83–6.91 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `cdd25abfd69904fab063`

[Кадр сеанса · 9.80–9.95 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `973055252972fdcef928`

[Кадр сеанса · 13.36–14.00 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `0862e6b0b259ade9b93d`

[Кадр сеанса · 17.52–18.17 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `e918c450333ef5e6044c`

[Кадр сеанса · 21.08–21.25 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `0ec82f6f36ed30f9d9bd`

[Кадр сеанса · 24.06–24.69 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `87a61b339267b84825a9`

[Кадр сеанса · 27.02–27.67 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `ce202323692e45cbe986`

[Кадр сеанса · 28.33–28.86 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `f4a942e882a8e4b0ce89`

[Кадр сеанса · 30.58–31.19 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `3792aecc8b3852e51a4d`

[После ввода спина · 1.17–1.33 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `e41cbfd32476fbe55279`

[После ввода спина · 2.36–2.53 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `b46dc32f783e6654be97`

[После ввода спина · 4.16–4.30 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `53ce84a62ea3282dedfe`

[После ввода спина · 7.11–7.70 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `739dde4cd84356782576`

[Кадр сеанса · 45.42–46.03 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `75eff4271de8edcd30a8`

[Кадр сеанса · 47.20–47.28 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `029d79a1b56dd35da33a`

[Кадр сеанса · 48.98–49.58 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `0b453da510b77eb59941`

[Кадр сеанса · 51.95–52.59 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `7103681ee52a697b08d2`

[Кадр сеанса · 54.97–55.62 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `04538ba74aa3c8218518`

[Кадр сеанса · 56.70–57.30 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `fb90c49c7361683089bc`

[Кадр сеанса · 59.08–59.17 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `40db6f7718a7e0cc53f8`

[Кадр сеанса · 61.45–62.11 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `cb57b782bdd1038f47d6`

[Кадр сеанса · 63.23–63.94 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `e701c4f32cecb12a6917`

[Кадр сеанса · 69.27–69.81 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `e7d409464667fde5aace`

[Кадр сеанса · 75.14–75.84 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `d326ac4676a6e0afa253`

[Кадр сеанса · 77.00–77.66 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `d058e544dddb1dc6f85a`

[После подтверждения в демо · 0.59–1.20 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `b181cd0ce9f9b6809417`

[После подтверждения в демо · 3.42–3.58 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `d6b1730338732b801de2`

[После подтверждения в демо · 6.52–7.11 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `46b08e4240c77324cdaf`

[После подтверждения в демо · 9.95–10.67 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `f30411af4db287e27c71`

[После подтверждения в демо · 14.11–14.81 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `39a0120f69f9cb3d7b12`

[После подтверждения в демо · 17.80–18.44 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `2609b9dc9265a33d8e3f`

[Источник](https://paperclip.live.engine.io/loan-shark/v10/)

## Компоновка интерфейса при смене ориентации

*Серия кадров*

В завершение того же демосеанса окно браузера последовательно изменено до 390×844 и 844×390. Кадры позволяют сравнить область поля, размер кнопок и положение панели в состоянии, в котором находилась игра. Ввод с сенсорного экрана в этом сеансе не проверялся.

[Портретное окно · 390×844 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `75563bd088fcadfcab67`

[Альбомное окно · 844×390 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `4085fa41fefddb42eb92`

[Источник](https://paperclip.live.engine.io/loan-shark/v10/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `s` → `reveal` → `cumulativeTumbleWin` → `finalWin`.
- Ответ 2, нулевая выплата. `s` → `reveal` → `cumulativeTumbleWin` → `finalWin`.
- Ответ 3, есть выплата. `s` → `reveal` → `tumbleWin` → `tumbleBoard` → `cumulativeTumbleWin` → `finalWin`.
- Ответ 4, есть выплата. `s` → `reveal` → `tumbleWin` (3×) → `tumbleBoard` (3×) → `cumulativeTumbleWin` → `bonusEnter` → `bonusReveal` (14×) → `prizeCollect` → `bonusExit` → `finalWin`.

[Источник](https://paperclip.live.engine.io/loan-shark/v10/)

## Движение до ввода · сравнение кадров

*Серия кадров*

От окончания первого захвата до начала второго прошло 1,72 с. При делении экрана на девять зон больше всего изменившихся пикселей оказалось справа посередине. Изменения выше порога затронули около 6,9% уменьшенного кадра. Слева и посередине показаны исходные состояния, справа изменения выделены тёплым цветом. Между захватами не подавалась команда спина, наведения или нажатия. Причину движения можно уточнить по видео.

[Два состояния до спина и карта различий · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `2e60bc9fffb507a54b4a`

[Источник](https://paperclip.live.engine.io/loan-shark/v10/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `88368275cbceac8b65ea`

[Источник](https://paperclip.live.engine.io/loan-shark/v10/)

## Базовый спин 2 без выплаты · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Базовый спин 2 без выплаты · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `30f9a3c7554a730d26fc`

[Источник](https://paperclip.live.engine.io/loan-shark/v10/)

## Базовый спин 3 с выплатой · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Базовый спин 3 с выплатой · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `a8dcd4d590e7e81efd33`

[Источник](https://paperclip.live.engine.io/loan-shark/v10/)

## После подтверждения режима · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После подтверждения режима · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `2b8ca22674b874424cc0`

[Источник](https://paperclip.live.engine.io/loan-shark/v10/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 36 с от открытия. Действие на окне подтверждения отмечено около 84 с.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/43544873dc6c5b1d65ac.webm)

[Источник](https://paperclip.live.engine.io/loan-shark/v10/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 5,9 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 0,9 с от начала аудиозаписи (-16,3 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 60–250 Гц (71% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/40db571b44070825ba64.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) · `f4f779995c3d6534513e`

[Источник](https://paperclip.live.engine.io/loan-shark/v10/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.103 с | `ls_sounds.ogg` | p_shared_click |
| 0.104 с | `ls_sounds.ogg` | p_lnshr_reel_start |
| 0.104 с | `ls_sounds.ogg` | p_shared_reel_spin |
| 0.104 с | `ls_sounds.ogg` | p_shared_reel_spin |
| 2.514 с | `ls_sounds.ogg` | p_lnshr_symbols_land_0 |
| 2.990 с | `ls_sounds.ogg` | p_lnshr_symbols_land_1 |
| 2.990 с | `ls_sounds.ogg` | p_lnshr_reel_stop_0 |
| 3.575 с | `ls_sounds.ogg` | p_lnshr_symbols_land_0 |
| 3.575 с | `ls_sounds.ogg` | p_lnshr_reel_stop_1 |
| 4.187 с | `ls_sounds.ogg` | p_lnshr_symbols_land_3 |
| 4.276 с | `ls_sounds.ogg` | p_lnshr_symbols_land_5 |
| 4.777 с | `ls_sounds.ogg` | p_lnshr_symbols_land_6 |
| 4.777 с | `ls_sounds.ogg` | p_lnshr_reel_stop_2 |
| 4.777 с | `ls_sounds.ogg` | p_lnshr_reel_stop_3 |
| 5.358 с | `ls_sounds.ogg` | p_lnshr_symbols_land_4 |
| 5.359 с | `ls_sounds.ogg` | p_lnshr_reel_stop_4 |
| 5.940 с | `ls_sounds.ogg` | p_lnshr_symbols_land_5 |
| 5.940 с | `ls_sounds.ogg` | p_lnshr_reel_stop_5 |

[Источник](https://paperclip.live.engine.io/loan-shark/v10/assets/ls_sounds.json)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v10. Адрес ведёт к фиксированному исходу 462223 в режиме BASE. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 48 · `references/replay-scenes/191/Кадры.html`

[Окно повтора · 4,00 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `700971a73c5ac9d73397`

[Окно повтора · 80,45 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `8750dc1d839052031d1a`

[Окно повтора · 167,77 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `8993f442b6418c662e15`

[Окно повтора · 252,05 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `2b337500a644fd7f095d`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/f6188ce92099bb5fb496.webm)

[Источник](https://paperclip.live.stake-engine.com/loan-shark/v10/?replay=true&game=019f46b1-cb55-710e-9e21-7538cb869e36&version=1&mode=BASE&event=462223&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Сначала растут числа долгов, затем поднимается портрет с ×2

*Кадры публичного повтора*

У группы прямоугольных долгов по порядку появляются бирюзовые края. В исследованном раунде за цифрами 3–8 открываются зелёные сейфы со значениями 10–19. Белая промежуточная сумма 48.00 появляется прямо над группой. На следующем выбранном кадре портрет с ×2 выходит за границу клетки, рядом записаны зелёные 230.00 и вынесенное отдельно ×2. Когда на поле уже 25,000.00, нижний TOTAL WIN ещё $0.00. Для своего расчёта проверь кадр, на котором множитель отделяется от своей клетки: видно ли одновременно, к какой сумме он относится?

[Кадр повтора · 19,30 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `ed12bd42016e4f022981`

[Кадр повтора · 31,17 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `a7c2d10fb4260ff36cd8`

[Кадр повтора · 69,17 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `706cdfdb9a0156b841aa`

[Кадр повтора · 85,20 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `294c45902f010a578335`

[Источник](https://paperclip.live.stake-engine.com/loan-shark/v10/?replay=true&game=019f46b1-cb55-710e-9e21-7538cb869e36&version=1&mode=BASE&event=462223&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Титулы проходят пять ступеней: от расписки до акулы за столом

*Кадры публичного повтора*

У синего BIG WIN лежат ручка, расписка и стопка банкнот. Зелёный SUPER WIN добавляет бутылку и стакан, после него видна фиолетовая надпись MEGA WIN. У красного EPIC WIN раскрыт чемодан с наличными. На золотой ступени MAX WIN сам кредитор сидит по центру за столом, подписывает лист и держит второй лист с надписью Debt. Силуэт рыбы вокруг титула и положение золотой суммы сохраняются. В своей серии закрой надписи и проверь, различимы ли соседние ступени по предметам и силуэту героя.

[Кадр повтора · 109,55 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `9324f77c8f6795bdd6ef`

[Кадр повтора · 126,19 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `7f14ab3ddc4c8722c643`

[Кадр повтора · 145,77 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `22b8d961017f89cd5d14`

[Кадр повтора · 151,70 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `0c6c1aaeb4d3d685bbf0`

[Кадр повтора · 178,47 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `dfb3934f6bbd7451ddea`

[Источник](https://paperclip.live.stake-engine.com/loan-shark/v10/?replay=true&game=019f46b1-cb55-710e-9e21-7538cb869e36&version=1&mode=BASE&event=462223&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## За титулом MAX снова видны долги, теперь с итогом $25,000.00

*Кадры публичного повтора*

Когда на экране MAX WIN уже 24,603.66, число ещё движется. Следующий выбранный кадр возвращает детальную доску с прежними сейфами и портретами акул. Внизу появляются GAME REPLAY и TOTAL WIN $25,000.00 при ставке $1.00. Сумма точно совпадает с заявленной в начальной сводке публикуемого раунда. Для проверки выхода сохрани такой кадр с вернувшимся полем: он доказывает, что зритель может увидеть окончательное число и после исчезновения полноэкранного титула.

[Кадр повтора · 10,41 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `833105ce874309162133`

[Кадр повтора · 184,38 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `a1cc4ba1133c3308dc8f`

[Кадр повтора · 189,70 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `a17c0b3fa9603e9d1fa9`

[Кадр повтора · 194,45 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `50e3d2c980710f751bbf`

[Источник](https://paperclip.live.stake-engine.com/loan-shark/v10/?replay=true&game=019f46b1-cb55-710e-9e21-7538cb869e36&version=1&mode=BASE&event=462223&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден итог опубликованного раунда

*Проверка воспроизведения*

На записи появился экран завершения либо полный итог опубликованного исхода. Выбранный кадр позволяет проверить, что именно увидел игрок.

[Виден итог опубликованного раунда · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) · `50e3d2c980710f751bbf`

[Источник](https://paperclip.live.stake-engine.com/loan-shark/v10/?replay=true&game=019f46b1-cb55-710e-9e21-7538cb869e36&version=1&mode=BASE&event=462223&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 6, именованных клипов — 98. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| ls_screens.skel · epicwin · `Анимации.html#game=183&q=ls_screens.skel+epicwin` | Длительность 8,03398 с | Метки 0,06667 с — `big` / 1,56667 с — `super` / 3,4 с — `mega` / 5,53333 с — `epic`. Кости `big_win_coin_1`, `big_win_f_paper`, `big_win_pen`, `big_win_text_bullet_hole`. |
| ls_character.skel · win · `Анимации.html#game=183&q=ls_character.skel+win` | Длительность 3 с | Кости `character_b_arm`, `character_b_eyelid`, `character_b_eyelid2`, `character_b_finger_7`. |
| ls_reelhouse.skel · 1_splash_intro · `Анимации.html#game=183&q=ls_reelhouse.skel+1_splash_intro` | Длительность 1,2 с | Кости `boss_shark_prize`, `boss_shark_prize2`, `boss_shark_prize3`, `Bubble013`. |
| ls_backgrounds.skel · 0_base_idle · `Анимации.html#game=183&q=ls_backgrounds.skel+0_base_idle` | Длительность 20 с | Кости `bone`, `bone4`, `fog_00000`, `normal_background`. |
| ls_highlight.skel · active · `Анимации.html#game=183&q=ls_highlight.skel+active` | Длительность 0,46667 с | Кости `tile_ring`, `tile_ring2`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=183`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Акула сидит в кресле справа. Счётчики и FS-знак размещены внутри зауженных колонок в нарочито строгой золотой раме.

Карта Blood in the Water показывает подряд несколько FS. На средней карте Boss Shark Prize изображена акула в костюме, а в подписи сказано про сбор билетов в wild.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/loan-shark/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/08/paperclip-loan-shark-slot-game-preview.webp)

[Loan Shark · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `8df691261fd38cb61796`

[Источник](https://bonustiime.com/slots/all-slots/loan-shark/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/08/paperclip-loan-shark-bonus-buy.webp)

[Loan Shark · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `696931474990503cd96a`

[Источник](https://bonustiime.com/slots/all-slots/loan-shark/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/08/paperclip-loan-shark-intro-screen.webp)

[Loan Shark · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `4c80bd17d8376ae16bed`

[Источник](https://bonustiime.com/slots/all-slots/loan-shark/)

## Маскот и его реакции · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `ls_character.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/loan-shark/v10/assets/index-BJHbluo8.js)

## Задний план и оформление поля · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `ls_backgrounds.skel`, `ls_reelhouse.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/loan-shark/v10/assets/index-BJHbluo8.js)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `ls_symbols.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/loan-shark/v10/assets/index-BJHbluo8.js)

## Звуковые сигналы · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `ls_sounds.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/loan-shark/v10/assets/index-BJHbluo8.js)

## Звуки и музыка · карта клиента

*Настройки клиента*

Имена взяты из звуковой карты этой версии. Они позволяют найти дорожки остановки, расчёта или перехода. Синхронность с жестом и слышимая громкость требуют записи.

| Группа | Идентификаторы |
|---|---|
| Посадка и остановки | `p_lnshr_reel_stop_0`, `p_lnshr_reel_stop_1`, `p_lnshr_reel_stop_2`, `p_lnshr_reel_stop_3`, `p_lnshr_reel_stop_4`, `p_lnshr_reel_stop_5`, `p_lnshr_reel_stop_6`, `p_lnshr_symbols_land_0` |
| Выигрыш и счёт | `p_lnshr_cluster_win_0`, `p_lnshr_cluster_win_1`, `p_lnshr_cluster_win_2`, `p_lnshr_cluster_win_3`, `p_lnshr_cluster_win_4`, `p_lnshr_fs_win`, `p_lnshr_totalwin_intro`, `p_lnshr_totalwin_outro` |
| Ожидание | `p_lnshr_anticipation` |
| Бонус | `p_lnshr_amb_bonus_loop`, `p_lnshr_bgm_bonus_l0`, `p_lnshr_bgm_bonus_l1`, `p_lnshr_bonus_board_safe_land_0`, `p_lnshr_bonus_board_safe_land_1`, `p_lnshr_bonus_board_safe_land_2`, `p_lnshr_bonus_board_safe_land_3`, `p_lnshr_bonus_board_safe_land_4` |
| scene | `p_lnshr_bgm_base_l0`, `p_lnshr_bgm_base_l1`, `p_lnshr_bgm_base_l2`, `p_lnshr_bgm_bonus_l0`, `p_lnshr_bgm_bonus_l1`, `p_lnshr_bgm_fanfare` |
| mechanic | `p_lnshr_fs_mult_boss_reveal`, `p_lnshr_fs_mult_killer_reveal` |

[Источник](https://paperclip.live.engine.io/loan-shark/v10/assets/ls_sounds.json)

## Маскот и его реакции · длительности клипов

*Настройки клиента*

Риг `ls_character.skel`, версия формата Spine 4.3.23, костей: 121. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| idle | 19.400 с |
| win | 3.000 с |

[Источник](https://paperclip.live.engine.io/loan-shark/v10/assets/ls_character.skel)

## Задний план и оформление поля · длительности клипов

*Настройки клиента*

Риг `ls_backgrounds.skel`, версия формата Spine 4.3.23, костей: 189. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| 0_base_idle | 20.000 с |
| 0_bonus_idle | 20.000 с |
| 1_zoom_in | 1.667 с |
| 1_zoom_out | 1.667 с |
| 2_base_enter | 0.667 с |
| 2_bonus_enter | 0.667 с |
| 3_shake | 0.333 с |

[Источник](https://paperclip.live.engine.io/loan-shark/v10/assets/ls_backgrounds.skel)

## Скелетная анимация · длительности клипов

*Настройки клиента*

Риг `ls_screens.skel`, версия формата Spine 4.3.23, костей: 403. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| bigwin | 1.633 с |
| bonus_intro | 1.267 с |
| bonus_outro | 0.633 с |
| epicwin | 8.034 с |
| epic_intro | 1.267 с |
| epic_outro | 0.633 с |
| maxwin | 10.833 с |
| megawin | 5.567 с |
| smallwin | 1.633 с |
| superwin | 3.467 с |
| super_intro | 1.267 с |
| super_outro | 0.633 с |
| total_win_end | 1.000 с |
| total_win_idle | 2.000 с |
| total_win_start | 1.333 с |

[Источник](https://paperclip.live.engine.io/loan-shark/v10/assets/ls_screens.skel)

## Символы, эффекты и движение · длительности клипов

*Настройки клиента*

Риг `ls_symbols.skel`, версия формата Spine 4.3.23, костей: 402. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| bonus_land | 0.667 с |
| bonus_static | 2.000 с |
| bonus_win | 1.333 с |
| boss_land | 0.700 с |
| boss_spawn | 1.700 с |
| boss_static | 2.000 с |
| boss_win | 1.600 с |
| dissolve | 1.000 с |
| h1_land | 0.667 с |
| h1_static | 2.000 с |
| h1_win | 0.667 с |
| h2_land | 0.667 с |
| h2_static | 0.000 с |
| h2_win | 0.667 с |
| h3_land | 0.400 с |
| h3_static | 0.000 с |
| h3_win | 0.667 с |
| l1_static | 0.000 с |
| l1_win | 0.667 с |
| l2_static | 0.000 с |
| l2_win | 0.667 с |
| l3_static | 0.000 с |
| l3_win | 0.667 с |
| l4_static | 0.000 с |
| l4_win | 0.667 с |
| prize_bronze_land | 0.667 с |
| prize_bronze_static | 2.000 с |
| prize_bronze_to_gold | 0.933 с |
| prize_bronze_to_silver | 0.967 с |
| prize_bronze_to_titanium | 1.000 с |
| prize_bronze_win | 1.333 с |
| prize_empty_static | 0.000 с |
| prize_gold_land | 0.667 с |
| prize_gold_static | 2.000 с |
| prize_gold_to_titanium | 1.033 с |
| prize_gold_win | 1.333 с |
| prize_silver_land | 0.667 с |
| prize_silver_static | 2.000 с |
| prize_silver_to_gold | 1.033 с |
| prize_silver_to_titanium | 1.033 с |
| prize_silver_win | 1.333 с |
| prize_titanium_land | 0.667 с |
| prize_titanium_static | 2.000 с |
| prize_titanium_win | 1.333 с |
| wild_land | 0.700 с |
| wild_spawn | 1.533 с |
| wild_static | 2.000 с |
| wild_win | 1.333 с |

[Источник](https://paperclip.live.engine.io/loan-shark/v10/assets/ls_symbols.skel)

## Показатели Engine Insights

*Справка*

Оборот 2 505 670 USD · игроков 5 371 · ставок 779 593 · RTP 96.00% · дата релиза по данным Engine 2026-08-10.

[Источник](https://studio.engine.io/insights/games/paperclip/loan-shark?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Серия кадров · Опубликованный кадр · Настройки клиента |
| Символы и их движение | Рендер рига · Серия кадров · Кадры публичного повтора · Настройки клиента |
| Выигрыш и крупные суммы | Рендер рига · Источник повтора · Данные повтора · Данные публичного повтора · Серия кадров · Журнал демо · Кадры демо · Кадры публичного повтора |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Серия кадров · Кадры демо · Опубликованный кадр |
| Вход в бонус | Серия кадров · Кадры демо |
| Бонусная игра | Серия кадров |
| Выход и зачисление | Отдельного разбора пока нет |
| Маскот и взаимодействия | Рендер рига · Серия кадров · Кадры публичного повтора · Настройки клиента |
| Задний план и эффекты | Серия кадров · Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Запись демо · Журнал демо · Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `1243c1165eac95f2f198`

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `75eff4271de8edcd30a8` | `references/observed/191/base-repeat-2-1.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `0ed5d3128c1573a51bae` | `references/rig-previews/paperclip--loan-shark.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `3a81b9efa0a89d1c384f` | `references/replays/183.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `93e87e691606760a33fc` | `references/replays/183.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `aea48567719e0b041ae4` | `references/studio-media/191-0.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `f4a942e882a8e4b0ce89` | `references/observed/191/field.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `46b08e4240c77324cdaf` | `references/observed/191/feature-3.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `2609b9dc9265a33d8e3f` | `references/observed/191/feature-6.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `d326ac4676a6e0afa253` | `references/observed/191/panel-2.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `d058e544dddb1dc6f85a` | `references/observed/191/buy-choice.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `75563bd088fcadfcab67` | `references/observed/191/layout-portrait.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `4172bff06495496ebc07` | `references/observed/191/launch-initial.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `cdd25abfd69904fab063` | `references/observed/191/opening.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `973055252972fdcef928` | `references/observed/191/entry-1.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `0862e6b0b259ade9b93d` | `references/observed/191/entry-2.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `e918c450333ef5e6044c` | `references/observed/191/entry-3.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `0ec82f6f36ed30f9d9bd` | `references/observed/191/entry-4.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `87a61b339267b84825a9` | `references/observed/191/entry-5.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `ce202323692e45cbe986` | `references/observed/191/entry-6.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `3792aecc8b3852e51a4d` | `references/observed/191/idle-b.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `e41cbfd32476fbe55279` | `references/observed/191/spin-a.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `b46dc32f783e6654be97` | `references/observed/191/spin-b.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `53ce84a62ea3282dedfe` | `references/observed/191/spin-c.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `739dde4cd84356782576` | `references/observed/191/spin-d.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `029d79a1b56dd35da33a` | `references/observed/191/base-repeat-2-2.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `0b453da510b77eb59941` | `references/observed/191/base-repeat-2-3.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `7103681ee52a697b08d2` | `references/observed/191/base-repeat-2-4.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `04538ba74aa3c8218518` | `references/observed/191/base-repeat-3-1.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `fb90c49c7361683089bc` | `references/observed/191/base-repeat-3-2.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `40db6f7718a7e0cc53f8` | `references/observed/191/base-repeat-3-3.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `cb57b782bdd1038f47d6` | `references/observed/191/base-repeat-3-4.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `e701c4f32cecb12a6917` | `references/observed/191/controls-attempt.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `e7d409464667fde5aace` | `references/observed/191/panel-1.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `b181cd0ce9f9b6809417` | `references/observed/191/feature-1.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `d6b1730338732b801de2` | `references/observed/191/feature-2.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `f30411af4db287e27c71` | `references/observed/191/feature-4.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `39a0120f69f9cb3d7b12` | `references/observed/191/feature-5.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `4085fa41fefddb42eb92` | `references/observed/191/layout-landscape.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `2e60bc9fffb507a54b4a` | `references/observed/191/idle-motion.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `88368275cbceac8b65ea` | `references/observed/191/spin-sequence.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `30f9a3c7554a730d26fc` | `references/observed/191/base-repeat-2.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `a8dcd4d590e7e81efd33` | `references/observed/191/base-repeat-3.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `2b8ca22674b874424cc0` | `references/observed/191/feature-sequence.jpg` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `43544873dc6c5b1d65ac` | `references/observed/191/demo.webm` | [43544873dc6c5b1d65ac.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/43544873dc6c5b1d65ac.webm) |
| `40db571b44070825ba64` | `references/observed/191/spin.opus` | [40db571b44070825ba64.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/40db571b44070825ba64.opus) |
| `f4f779995c3d6534513e` | `references/observed/191/audio-levels.png` | [atlas-files-029.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-029.zip) |
| `69930421497d19fcd9bf` | `references/replay-scenes/191/Кадры.html` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `700971a73c5ac9d73397` | `references/replay-scenes/191/open-0.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `8750dc1d839052031d1a` | `references/replay-scenes/191/play-9.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `8993f442b6418c662e15` | `references/replay-scenes/191/play-25.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `2b337500a644fd7f095d` | `references/replay-scenes/191/play-41.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `f6188ce92099bb5fb496` | `references/replay-scenes/191/replay.webm` | [f6188ce92099bb5fb496.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/f6188ce92099bb5fb496.webm) |
| `ed12bd42016e4f022981` | `references/replay-scenes/191/open-4.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `a7c2d10fb4260ff36cd8` | `references/replay-scenes/191/play-0.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `706cdfdb9a0156b841aa` | `references/replay-scenes/191/play-7.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `294c45902f010a578335` | `references/replay-scenes/191/play-10.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `9324f77c8f6795bdd6ef` | `references/replay-scenes/191/play-15.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `7f14ab3ddc4c8722c643` | `references/replay-scenes/191/play-18.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `22b8d961017f89cd5d14` | `references/replay-scenes/191/play-21.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `0c6c1aaeb4d3d685bbf0` | `references/replay-scenes/191/play-22.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `dfb3934f6bbd7451ddea` | `references/replay-scenes/191/play-27.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `833105ce874309162133` | `references/replay-scenes/191/open-2.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `a1cc4ba1133c3308dc8f` | `references/replay-scenes/191/play-28.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `a17c0b3fa9603e9d1fa9` | `references/replay-scenes/191/play-29.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `50e3d2c980710f751bbf` | `references/replay-scenes/191/play-30.jpg` | [atlas-files-047.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-047.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `8df691261fd38cb61796` | `references/published-scenes/paperclip--loan-shark-1.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `696931474990503cd96a` | `references/published-scenes/paperclip--loan-shark-2.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `4c80bd17d8376ae16bed` | `references/published-scenes/paperclip--loan-shark-3.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `1243c1165eac95f2f198` | `references/production/183-loan-shark.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
