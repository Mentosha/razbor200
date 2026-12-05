# Sugar Rift 1K · Colorful Play

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№84 среди слотов, №90 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/colorful-play/sugar-gates-1k?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/colorful-play/sugar-gates-1k)

## Рисовка и читаемость · Объём и блики, Геометрическая графика

*Опубликованный кадр*

В опубликованном кадре каталожной Sugar Rift 1K справа виден логотип SUGAR GATES 1K. Предметы с золотой рамкой сгруппированы ступенями в левой верхней части поля. Гладкие розовые шары, синие бобы и леденцы с завитком снизу и справа различаются силуэтом и полосами света на чёрном фоне.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `61c98776f859cf8dabab`

[Источник](https://bonustiime.com/slots/all-slots/sugar-gates-1k/)

## Первая победа оставляет метку, вторая — число

*Справка*

Кластер от пяти по сторонам запускает каскад. После первого очищения остаётся метка. Второй выигрыш на той же координате выставляет ×2, последующие удваивают значение до ×1 024. На поле встречаются сахарные бомбы и символы множителей, у FS три ступени.

[Источник](https://studio.engine.io/insights/games/colorful-play/sugar-gates-1k?range=30d)

## Режимы и условия

*Справка*

Extra Chance 3×, Feature Spin, Regular Bonus, Random Bonus, Super Bonus и Super Feature Spin в ценовых группах 100×, 500× и 1 000×. Точное соответствие всех цен режимам профиль не указывает.

[Источник](https://studio.engine.io/insights/games/colorful-play/sugar-gates-1k?range=30d)

## Проверка для своего прототипа

*Гипотеза*

Снимите одну клетку трижды: после первой метки, после появления ×2 и после ×4. Если метка похожа на ×1, игрок может ожидать применение коэффициента слишком рано.

## Публичный повтор максимального выигрыша · base

*Источник повтора*

На карточке Sugar Rift 1K кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 79819 в режиме base, клиент v19, версия математики 4. Кнопка вернула для этого исхода максимум 50 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://colorful-play.live.stake-engine.com/sugar-gates-1k/v19/?replay=true&game=019e27af-ced0-7e7e-a58b-5d1ef4ee07ba&version=4&mode=base&event=79819&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/sugar-gates-1k/)

## Последний каскад использует прежний общий множитель и затем повышает его

*Данные повтора*

Четыре позиции открывают 12 вращений Super. В ходе серии бомбы меняют локальные значения на поле. В одном из поздних взрывов множитель клетки на первом барабане достигает 256. Последний расчёт выделяет три отдельных числа — множитель каскада 19, применённый общий множитель 57 и обновлённый общий множитель 76. Последовательность позволяет проверить, понятно ли игроку, что часть прироста переходит на будущее. После расчёта выплата достигает 50 000×.

Итог раунда 79819 — 50 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019e27af-ced0-7e7e-a58b-5d1ef4ee07ba/4/base/79819)

[Источник](https://colorful-play.live.stake-engine.com/sugar-gates-1k/v19/?replay=true&game=019e27af-ced0-7e7e-a58b-5d1ef4ee07ba&version=4&mode=base&event=79819&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/sugar-gates-1k/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `base`, версия математики 4, ID исхода 79819. В ответе Engine указан множитель выплаты 50000×. Множитель стоимости режима 1×. В списке состояния 173 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 1 | Поле и особые события | `resetPositionMultipliers` | — |
| 8 | Завершение расчёта | `setTotalWin` | amount = 40 |
| 9 | Запуск или шаг бонуса | `freeSpinTrigger` | тип бонуса = super, позиций в списке 4 |
| 170 | Поле и особые события | `updateTumbleWin` | amount = 5000000 |
| 173 | Завершение расчёта | `finalWin` | amount = 5000000 |

По порядку первого появления типы событий шли так: `resetPositionMultipliers` → `reveal` (12×) → `winInfo` (12×) → `updateTumbleWin` (23×) → `updatePositionMultipliers` (29×) → `tumbleBoard` (29×) → `setWin` (6×) → `setTotalWin` (12×) → `freeSpinTrigger` → `updateFreeSpin` (11×) → `applyTumbleMultiplier` (6×) → `updateGlobalMultiplier` (6×) → `explodeBombs` (17×) → `applyGlobalMultiplier` (5×) → `wincap` → `freeSpinEnd` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=084`

[Читать последовательность · 173 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `314685944c0b2409a71f`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `8ffdda3ea295a07add7c`

[Открыть этот повтор в официальном клиенте](https://colorful-play.live.stake-engine.com/sugar-gates-1k/v19/?replay=true&game=019e27af-ced0-7e7e-a58b-5d1ef4ee07ba&version=4&mode=base&event=79819&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019e27af-ced0-7e7e-a58b-5d1ef4ee07ba/4/base/79819)

## Три суммы вокруг одного каскада

*Серия кадров*

Справа в захваченном клиенте написано Sugar Rift 1K. После выигрыша на винограде 0.30 остаётся в верхнем картуше, поверх новой группы золотых молний появляется 2.00, а внизу WIN уже показывает $2.30. Так предыдущая сумма, текущая группа и накопление представлены тремя отдельными надписями. На кнопке ещё красный квадрат остановки.

[7.61–8.28 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `1f3c36fedeb5a50514f7`

[42.61–43.25 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `3b3938c43abc694d580e`

[51.56–52.17 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `d7d1ba54023f34e5caa8`

## Почему на опубликованном изображении другое название

*Серия кадров*

В опубликованной галерее на правой стороне того же сахарного храма читается Sugar Gates 1K, в декабрьской записи клиента — Sugar Rift 1K. Адрес игры в Engine сохраняет sugar-gates-1k. В обоих изображениях совпадают сладости, молнии и расположение колонн. Цены и подписи режимов на старом изображении относятся к показанному там варианту.

[Источник](https://bonustiime.com/slots/all-slots/sugar-gates-1k/)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 19. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 1 демораунда(ов).

[Кадр сеанса · 3.64–3.66 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `f6756043138dff701905`

[Кадр сеанса · 10.52–10.69 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `730802f422e1b31a79b4`

[Кадр сеанса · 12.91–13.03 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `2b6ac09c43ef0832c59b`

[Кадр сеанса · 14.69–14.80 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `2fcaf2e87e30c3ce4d96`

[Кадр сеанса · 17.05–17.66 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `0ac3f71f83bec9f645e1`

[Кадр сеанса · 20.61–21.20 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `ee45416a3a5ec5a0e54d`

[Кадр сеанса · 23.58–24.20 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `f1b5c670573c7fdfd394`

[Кадр сеанса · 26.55–27.16 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `207a5a1a86d061c1f9ea`

[Кадр сеанса · 27.75–28.34 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `6b5f8605446fa842f2c0`

[Кадр сеанса · 30.11–30.72 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `25f49ed121b37812b75b`

[Кадр сеанса · 32.05–33.08 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `ffd35e7aefdd7c6e71b9`

[После ввода спина · 1.08–1.69 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `3302ac55436338dfd5df`

[После ввода спина · 2.86–3.00 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `1265377d63d427a16a9e`

[После ввода спина · 4.64–5.28 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `e36436eeaeec01d1b401`

[После ввода спина · 7.61–8.28 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `1f3c36fedeb5a50514f7`

[Кадр сеанса · 42.61–43.25 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `3b3938c43abc694d580e`

[Кадр сеанса · 46.28–46.91 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `b31c5325e453746edc9e`

[Кадр сеанса · 51.56–52.17 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `d7d1ba54023f34e5caa8`

[Кадр сеанса · 59.27–59.97 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `39a5be0a3bf92e7cebbc`

[Источник](https://colorful-play.live.engine.io/sugar-gates-1k/v19/)

## Компоновка интерфейса при смене ориентации

*Серия кадров*

В завершение того же демосеанса окно браузера последовательно изменено до 390×844 и 844×390. Кадры позволяют сравнить область поля, размер кнопок и положение панели в состоянии, в котором находилась игра. Ввод с сенсорного экрана в этом сеансе не проверялся.

[Портретное окно · 390×844 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `f9dd9a708173dfbe2648`

[Альбомное окно · 844×390 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `954f3f0336a6cfd25954`

[Источник](https://colorful-play.live.engine.io/sugar-gates-1k/v19/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, есть выплата. `resetPositionMultipliers` → `reveal` → `winInfo` (3×) → `updateTumbleWin` (3×) → `updatePositionMultipliers` (4×) → `tumbleBoard` (4×) → `explodeBombs` → `setWin` → `setTotalWin` → `finalWin`.

[Источник](https://colorful-play.live.engine.io/sugar-gates-1k/v19/)

## Движение до ввода · сравнение кадров

*Серия кадров*

От окончания первого захвата до начала второго прошло 1,77 с. При делении экрана на девять зон больше всего изменившихся пикселей оказалось внизу справа. Изменения выше порога затронули около 0,6% уменьшенного кадра. Слева и посередине показаны исходные состояния, справа изменения выделены тёплым цветом. Между захватами не подавалась команда спина, наведения или нажатия. Причину движения можно уточнить по видео.

[Два состояния до спина и карта различий · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `d2b20f94aa21c78082d8`

[Источник](https://colorful-play.live.engine.io/sugar-gates-1k/v19/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `fcc359b5a5f297230b57`

[Источник](https://colorful-play.live.engine.io/sugar-gates-1k/v19/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 33 с от открытия.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/cbd2437e832583fe55c7.webm)

[Источник](https://colorful-play.live.engine.io/sugar-gates-1k/v19/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 6,1 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 3,7 с от начала аудиозаписи (-11,2 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 60–250 Гц (72% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/b5459b38d4616e3cea5c.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `f8070def3bc94c186b23`

[Источник](https://colorful-play.live.engine.io/sugar-gates-1k/v19/)

## Рисовка обложки

*Обложка*

Бородатый герой с фиолетовой сладостью

[Источник](https://studio.engine.io/api/asset/image/01a08f77-11ad-7151-aab4-31ea0af2570b)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v19. Адрес ведёт к фиксированному исходу 79819 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 38 · `references/replay-scenes/090/Кадры.html`

[Окно повтора · 6,39 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `39521b3772fa231b51da`

[Окно повтора · 90,61 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `03531d607ee83e6a2663`

[Окно повтора · 182,64 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `f0e1a5f25d7528db95a2`

[Окно повтора · 259,83 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `ed03d5409b15ceed556d`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/ff0e64e9a6757b15d1b0.webm)

[Источник](https://colorful-play.live.stake-engine.com/sugar-gates-1k/v19/?replay=true&game=019e27af-ced0-7e7e-a58b-5d1ef4ee07ba&version=4&mode=base&event=79819&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Леденцы меняют масштаб трижды

*Кадры публичного повтора*

После выигрыша грозди исчезают, оставив серые клетки с белым контуром и 0.40 над полем. Маленькие спиральные леденцы остаются заметными. Затем огромные розовые и фиолетовые леденцы закрывают края экрана. На следующем экране они собраны в маленький знак Super Bonus над подписью 12 FREE SPINS. Один и тот же рисунок служит символом в клетке, переходом и эмблемой режима.

[Кадр повтора · 47,86 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `ce7868ba6cfd91061a02`

[Кадр повтора · 53,80 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `8b40e0f1cdd70cd25d15`

[Кадр повтора · 76,95 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `692ff69fdda99cdeb19f`

[Кадр повтора · 97,17 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `5e1fddbe77193f063b44`

[Источник](https://colorful-play.live.stake-engine.com/sugar-gates-1k/v19/?replay=true&game=019e27af-ced0-7e7e-a58b-5d1ef4ee07ba&version=4&mode=base&event=79819&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Три разных места для множителя

*Кадры публичного повтора*

После исчезновения конфет на пустых клетках показываются бирюзовые 2× и синие 4×. В заполненной сетке отдельный круглый жетон несёт золотое 6×. На следующем вращении 6× уже стоит снаружи на крылатой эмблеме, внутри одновременно видны жетоны 3× и 2× и ещё одна маркированная клетка 8×. Рамка клетки, круглый жетон и наружный знак позволяют отличить три величины при беглом взгляде.

[Кадр повтора · 152,41 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `2bf3adcb169a6a9ab801`

[Кадр повтора · 159,52 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `52ba76090c206cb2503b`

[Кадр повтора · 189,80 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `5f3a432fc622814dab26`

[Источник](https://colorful-play.live.stake-engine.com/sugar-gates-1k/v19/?replay=true&game=019e27af-ced0-7e7e-a58b-5d1ef4ee07ba&version=4&mode=base&event=79819&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `5f3a432fc622814dab26`

[Источник](https://colorful-play.live.stake-engine.com/sugar-gates-1k/v19/?replay=true&game=019e27af-ced0-7e7e-a58b-5d1ef4ee07ba&version=4&mode=base&event=79819&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

В архивной галерее видна подпись Sugar Gates 1K. На верхних клетках сохраняются золотые рамки, а леденец и номинал 5× расположены на разных краях поля.

На том же экране меню отделяет Sweet Spin, Candy Spin и три бонусных предложения. В текущем Engine та же запись со slug sugar-gates-1k называется Sugar Rift 1K, поэтому кадры относятся к оформлению под прежней подписью.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/sugar-gates-1k/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/06/colorfulplay-sugar-gates-1k-slot-game-preview.webp)

[Sugar Rift 1K · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `61c98776f859cf8dabab`

[Источник](https://bonustiime.com/slots/all-slots/sugar-gates-1k/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/06/colorfulplay-sugar-gates-1k-bonus-buy.webp)

[Sugar Rift 1K · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `acd516439f00500df267`

[Источник](https://bonustiime.com/slots/all-slots/sugar-gates-1k/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/06/colorfulplay-sugar-gates-1k-intro-screen.webp)

[Sugar Rift 1K · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `de4e084e4ff5930cf012`

[Источник](https://bonustiime.com/slots/all-slots/sugar-gates-1k/)

## Показатели Engine Insights

*Справка*

Оборот 6 291 046 USD · игроков 8 306 · ставок 3 795 496 · RTP 96.11% · дата релиза по данным Engine 2026-06-06.

[Источник](https://studio.engine.io/insights/games/colorful-play/sugar-gates-1k?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Опубликованный кадр · Серия кадров |
| Символы и их движение | Данные повтора · Серия кадров |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора · Журнал демо |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка · Опубликованный кадр |
| Вход в бонус | Отдельного разбора пока нет |
| Бонусная игра | Данные публичного повтора |
| Выход и зачисление | Отдельного разбора пока нет |
| Маскот и взаимодействия | Отдельного разбора пока нет |
| Задний план и эффекты | Отдельного разбора пока нет |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Запись демо |

[Engine Insights](https://studio.engine.io/insights/games/colorful-play/sugar-gates-1k)

[Обложка издателя](https://studio.engine.io/api/asset/image/01a08f77-11ad-7151-aab4-31ea0af2570b)

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `61c98776f859cf8dabab` | `references/published-scenes/colorful-play--sugar-gates-1k-1.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `314685944c0b2409a71f` | `references/replays/084.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `8ffdda3ea295a07add7c` | `references/replays/084.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `1f3c36fedeb5a50514f7` | `references/observed/090/spin-d.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `3b3938c43abc694d580e` | `references/observed/090/panel-1.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `d7d1ba54023f34e5caa8` | `references/observed/090/panel-3.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `f6756043138dff701905` | `references/observed/090/launch-initial.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `730802f422e1b31a79b4` | `references/observed/090/opening.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `2b6ac09c43ef0832c59b` | `references/observed/090/entry-1.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `2fcaf2e87e30c3ce4d96` | `references/observed/090/entry-2.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `0ac3f71f83bec9f645e1` | `references/observed/090/entry-3.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `ee45416a3a5ec5a0e54d` | `references/observed/090/entry-4.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `f1b5c670573c7fdfd394` | `references/observed/090/entry-5.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `207a5a1a86d061c1f9ea` | `references/observed/090/entry-6.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `6b5f8605446fa842f2c0` | `references/observed/090/field.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `25f49ed121b37812b75b` | `references/observed/090/idle-b.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `ffd35e7aefdd7c6e71b9` | `references/observed/090/scene-hover.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `3302ac55436338dfd5df` | `references/observed/090/spin-a.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `1265377d63d427a16a9e` | `references/observed/090/spin-b.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `e36436eeaeec01d1b401` | `references/observed/090/spin-c.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `b31c5325e453746edc9e` | `references/observed/090/panel-2.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `39a5be0a3bf92e7cebbc` | `references/observed/090/panel-4.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `f9dd9a708173dfbe2648` | `references/observed/090/layout-portrait.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `954f3f0336a6cfd25954` | `references/observed/090/layout-landscape.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `d2b20f94aa21c78082d8` | `references/observed/090/idle-motion.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `fcc359b5a5f297230b57` | `references/observed/090/spin-sequence.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `cbd2437e832583fe55c7` | `references/observed/090/demo.webm` | [cbd2437e832583fe55c7.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/cbd2437e832583fe55c7.webm) |
| `b5459b38d4616e3cea5c` | `references/observed/090/spin.opus` | [b5459b38d4616e3cea5c.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/b5459b38d4616e3cea5c.opus) |
| `f8070def3bc94c186b23` | `references/observed/090/audio-levels.png` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `1959298c6473c40a43ba` | `references/replay-scenes/090/Кадры.html` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `39521b3772fa231b51da` | `references/replay-scenes/090/open-1.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `03531d607ee83e6a2663` | `references/replay-scenes/090/play-8.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `f0e1a5f25d7528db95a2` | `references/replay-scenes/090/play-21.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `ed03d5409b15ceed556d` | `references/replay-scenes/090/play-32.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `ff0e64e9a6757b15d1b0` | `references/replay-scenes/090/replay.webm` | [ff0e64e9a6757b15d1b0.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/ff0e64e9a6757b15d1b0.webm) |
| `ce7868ba6cfd91061a02` | `references/replay-scenes/090/play-2.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `8b40e0f1cdd70cd25d15` | `references/replay-scenes/090/play-3.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `692ff69fdda99cdeb19f` | `references/replay-scenes/090/play-6.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `5e1fddbe77193f063b44` | `references/replay-scenes/090/play-9.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `2bf3adcb169a6a9ab801` | `references/replay-scenes/090/play-17.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `52ba76090c206cb2503b` | `references/replay-scenes/090/play-18.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `5f3a432fc622814dab26` | `references/replay-scenes/090/play-22.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `acd516439f00500df267` | `references/published-scenes/colorful-play--sugar-gates-1k-2.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `de4e084e4ff5930cf012` | `references/published-scenes/colorful-play--sugar-gates-1k-3.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
