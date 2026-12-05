# Tavern Drop · Paperclip Gaming

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№194 среди слотов, №202 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/paperclip/tavern-drop?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/paperclip/tavern-drop)

## Рисовка и читаемость · Контурная иллюстрация, Плоская заливка

*Серия кадров*

Хозяйка таверны выделена белым наружным контуром, на ленте, волосах и складках видны крупные простые тени. Кружка в руке и кружка в клетке одинаковы по серебристой накладке и шапке пены. Коричневые полки и бочонок позади собраны из приглушённых цветов с более тонкой линией.

[Хозяйка таверны поднимает тот же предмет, что выпадает на поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `31eb5dcc541a39e94f80`

[Источник](https://paperclip.live.engine.io/tavern-drop/v13/)

## Хозяйка таверны запускает бонус с сундуками

*Справка*

На доске 5×5 еда, напитки и предметы таверны соседствуют с wild. Хозяйка играет роль бонусного символа, а сундуки связаны с множителями.

[Источник](https://studio.engine.io/insights/games/paperclip/tavern-drop?range=30d)

## Проверка для своего прототипа

*Гипотеза*

На входе в бонус сохрани в кадре хозяйку до появления первого сундука. Проверь, можно ли по её действию понять, почему следующей целью становится именно сундук.

[Источник](https://studio.engine.io/insights/games/paperclip/tavern-drop?range=30d)

## Публичный повтор максимального выигрыша · BASE

*Источник повтора*

На карточке Tavern Drop кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 353077 в режиме BASE, клиент v13, версия математики 2. Кнопка вернула для этого исхода максимум 10 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://paperclip.live.stake-engine.com/tavern-drop/v13/?replay=true&game=019c5a67-f239-7042-ac0f-824e3355530b&version=2&mode=BASE&event=353077&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/tavern-drop/)

## Весь выигрыш Super умножается один раз после последнего вращения

*Данные повтора*

Четыре позиции дают десять вращений Super, а три позиции внутри бонуса добавляют пять. За 15 вращений семь расчётов по полю накапливают всего 16,8×. Когда остаток доходит до нуля, игра применяет пять значений 5, 5, 5, 5 и 1. Их произведение 625 превращает 16,8× в 10 500×, из которых на выходе засчитывается 10 000×. Финал здесь меняет стоимость всей серии, поэтому накопленная база до умножения имеет самостоятельный смысл.

Итог раунда 353077 — 10 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019c5a67-f239-7042-ac0f-824e3355530b/2/BASE/353077)

[Источник](https://paperclip.live.stake-engine.com/tavern-drop/v13/?replay=true&game=019c5a67-f239-7042-ac0f-824e3355530b&version=2&mode=BASE&event=353077&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/tavern-drop/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `BASE`, версия математики 2, ID исхода 353077. В ответе Engine указан множитель выплаты 10000×. Множитель стоимости режима 1×. В списке состояния 36 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 3 | Запуск или шаг бонуса | `bonusEnter` | тип бонуса = super, позиций в списке 4 |
| 6 | Завершение расчёта | `totalWin` | — |
| 20 | Продление | `bonusRetrigger` | позиций в списке 3 |
| 36 | Завершение расчёта | `finalWin` | — |

По порядку первого появления типы событий шли так: `s` → `reveal` → `bonusEnter` → `bonusReveal` (15×) → `boardWin` (7×) → `totalWin` (7×) → `bonusRetrigger` → `finalBoardWin` → `bonusExit` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=194`

[Читать последовательность · 36 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `f41e52309117630a1ec2`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `12bebe69e6cae9d39d77`

[Открыть этот повтор в официальном клиенте](https://paperclip.live.stake-engine.com/tavern-drop/v13/?replay=true&game=019c5a67-f239-7042-ac0f-824e3355530b&version=2&mode=BASE&event=353077&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019c5a67-f239-7042-ac0f-824e3355530b/2/BASE/353077)

## Кружка объясняет жест хозяйки · иллюстрация издателя

*Обложка*

В центре таверны героиня поднимает светлую кружку с пеной; по сторонам появляются второстепенные посетители. Тёплые деревянные стены и множество маленьких предметов не заслоняют руку с напитком.

[Опубликованная иллюстрация · Engine Insights · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) · `4a4fe16908d787e20f2b`

[Источник](https://studio.engine.io/api/asset/image/01a17cb1-f07b-7250-abac-8f035ab6e470)

## Хозяйка таверны поднимает тот же предмет, что выпадает на поле

*Серия кадров*

На раннем кадре девушка наклонила голову, кружка с пеной у пояса. На следующих кадрах лицо разворачивается, рука поднимает кружку и вытягивает её в сторону правого края поля. Внутри сетки видна кружка той же формы и расцветки; у предмета в руке усиленный белый контур. На одном кадре два силуэта оказываются почти рядом. Проверь собственный жест на таком кадре: видно ли, какой из предметов является игровым символом?

[4.64–5.88 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `9c21b5b601a10ea0dede`

[7.14–8.38 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `31eb5dcc541a39e94f80`

[11.23–12.97 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `c481e5651dde4ff47f3a`

[47.81–49.12 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `7f267f3f6d87749f979a`

[Источник](https://paperclip.live.engine.io/tavern-drop/v13/)

## В портрете героиня над полем и кнопка отключения под ним

*Серия кадров*

У двух усилителей в магазине Tavern Drop изображения с портретами хозяйки, у двух покупных бонусов — сундуки. После выбора Extra Chance появляется отдельная карточка за $3. В портрете над сеткой девушка держит руки у лица, снизу справа видна бирюзовая DISABLE, а в нижней строке написано EXTRA CHANCE $3.00. Для своего режима после активации проверь три места — где видно цену, где действие отключения и где остаётся персонаж.

[71.61–72.89 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `d6d92cc381d2964e65eb`

[75.20–77.00 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `bc95224c354e1b1e50f3`

[123.88–125.75 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `173ec1015579da9d3518`

[Источник](https://paperclip.live.engine.io/tavern-drop/v13/)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 22. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 2 демораунда(ов).

[Кадр сеанса · 2.72–2.75 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `abb578c85613035e32cb`

[Кадр сеанса · 6.55–7.55 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `81f169e851e58a4b320e`

[Кадр сеанса · 13.38–15.16 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `7b1b02e0dabdacde0102`

[Кадр сеанса · 15.80–18.14 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `6c8e4a98655aba6fed97`

[Кадр сеанса · 19.31–20.59 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `e7ad8069b4ba40f45a3f`

[После ввода спина · 2.27–3.59 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `f00cd7cd293c2ea60b54`

[После ввода спина · 4.64–5.88 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `9c21b5b601a10ea0dede`

[После ввода спина · 7.14–8.38 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `31eb5dcc541a39e94f80`

[После ввода спина · 11.23–12.97 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `c481e5651dde4ff47f3a`

[Кадр сеанса · 47.81–49.12 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `7f267f3f6d87749f979a`

[Кадр сеанса · 50.19–51.52 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `95feefb57b4a419cd045`

[Кадр сеанса · 53.20–54.47 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `d9c63720907a36d1eaf2`

[Кадр сеанса · 56.72–58.00 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `2b5f786da2b05761cd40`

[Кадр сеанса · 60.28–61.59 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `a8389c1203df6be97319`

[Кадр сеанса · 71.61–72.89 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `d6d92cc381d2964e65eb`

[Кадр сеанса · 75.20–77.00 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `bc95224c354e1b1e50f3`

[После подтверждения в демо · 0.53–2.30 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `0a914961453291bbd9d6`

[После подтверждения в демо · 4.72–5.88 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `33cc457ce18f5acdf7a6`

[После подтверждения в демо · 9.50–11.27 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `c7537a219475656ad815`

[После подтверждения в демо · 14.16–15.41 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `dbb36a972b5c2f96dff0`

[После подтверждения в демо · 18.88–20.16 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `b26ab28190e7122047bf`

[После подтверждения в демо · 23.66–24.98 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `f8d9fee1a0811ef6ef30`

[Источник](https://paperclip.live.engine.io/tavern-drop/v13/)

## Компоновка интерфейса при смене ориентации

*Серия кадров*

В завершение того же демосеанса окно браузера последовательно изменено до 390×844 и 844×390. Кадры позволяют сравнить область поля, размер кнопок и положение панели в состоянии, в котором находилась игра. Ввод с сенсорного экрана в этом сеансе не проверялся.

[Портретное окно · 390×844 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `173ec1015579da9d3518`

[Альбомное окно · 844×390 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `ca07545df74a6013fb7f`

[Источник](https://paperclip.live.engine.io/tavern-drop/v13/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `s` → `reveal` → `finalWin`.
- Ответ 2, нулевая выплата. `s` → `reveal` → `finalWin`.

[Источник](https://paperclip.live.engine.io/tavern-drop/v13/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `24f482a713a11fde025e`

[Источник](https://paperclip.live.engine.io/tavern-drop/v13/)

## После подтверждения режима · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После подтверждения режима · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `403e38d5f32178c2b9a7`

[Источник](https://paperclip.live.engine.io/tavern-drop/v13/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 32 с от открытия. Действие на окне подтверждения отмечено около 81 с.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/78295e91fe0c6afd5fa9.webm)

[Источник](https://paperclip.live.engine.io/tavern-drop/v13/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 6,0 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 0,4 с от начала аудиозаписи (-23,3 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 250–1200 Гц (71% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/d6385b725e4500263d41.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `215a8c7dbf69fa052995`

[Источник](https://paperclip.live.engine.io/tavern-drop/v13/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 1.115 с | `td_sounds.ogg` | pc_shared_reel_start |
| 1.115 с | `td_sounds.ogg` | shared_click |

[Источник](https://paperclip.live.engine.io/tavern-drop/v13/assets/td_sounds.json)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v13. Адрес ведёт к фиксированному исходу 353077 в режиме BASE. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 42 · `references/replay-scenes/202/Кадры.html`

[Окно повтора · 3,92 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `2b204fe7666bd65b1ee4`

[Окно повтора · 85,22 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `a5f145e94d0f891aaae1`

[Окно повтора · 166,00 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `7791955a50ef00d91101`

[Окно повтора · 256,81 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `ccd3cbdd151975bfcb1f`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/06340234b9466da7dd8f.webm)

[Источник](https://paperclip.live.stake-engine.com/tavern-drop/v13/?replay=true&game=019c5a67-f239-7042-ac0f-824e3355530b&version=2&mode=BASE&event=353077&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Обещание в Drop Bonus читается по колонке сверху вниз

*Кадры публичного повтора*

После портретов героини со SCATTER появляются пять красных сундуков, DROP BONUS и 10 FREE SPINS. Над центральным сундуком на рисунке 100×, а текст отдельно называет минимум 5× и условие открытия — собрать все ключи этой колонки. На реальном поле ключи проступают слева направо, затем у нижнего края появляются сами сундуки. У правого края хозяйка поднимает кружку; за ней вместо светлых полок таверны видны тёмные бочки. Для своего бонуса проверь, удаётся ли связать каждый сундук с нужной колонкой до появления обычных предметов.

[Кадр повтора · 27,62 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `b85b9953c2dab83b5b9e`

[Кадр повтора · 41,41 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `03864210791ab0346f05`

[Кадр повтора · 47,94 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `187897944513e4d6b920`

[Кадр повтора · 60,88 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `a858309ade0b9d249433`

[Кадр повтора · 66,81 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `648fb898aeb004ec6987`

[Источник](https://paperclip.live.stake-engine.com/tavern-drop/v13/?replay=true&game=019c5a67-f239-7042-ac0f-824e3355530b&version=2&mode=BASE&event=353077&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Трактирная вывеска, жест и выплата читаются на разных планах

*Кадры публичного повтора*

Две золотые W с тарелками еды увеличиваются в разных частях доски. У героини справа в этот момент открытая ладонь. На следующем кадре красная полоса пересекает верхний ряд с буквами J, на дальней сцене уже выделены три бутылочки в нижней части и рядом с ними зелёные 2.00. Остальные символы затемнены, а вывеска TAVERN DROP слева сохраняет яркую надпись. После серии подсветок TOTAL WIN меняется с $0.30 на $2.40. При сравнении своих слоёв проверь, сохраняется ли видимой вся оплаченная линия, когда W выходит за пределы ячейки.

[Кадр повтора · 116,09 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `9b32795b96e79af3beb8`

[Кадр повтора · 122,66 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `42d3411018fccead2e8c`

[Кадр повтора · 129,16 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `ea1e1a02b4711b12f8b2`

[Кадр повтора · 140,44 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `09cb6f8f0c82ced5cc1e`

[Источник](https://paperclip.live.stake-engine.com/tavern-drop/v13/?replay=true&game=019c5a67-f239-7042-ac0f-824e3355530b&version=2&mode=BASE&event=353077&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Красная линия переходит на соседний ряд, девушка закрывает рот рукой

*Кадры публичного повтора*

При пяти оставшихся спинах часть ключей светится под опускающимися символами, внизу пять закрытых сундуков. Позднее на одной раскладке сначала выделена верхняя линия из пяти символов «10» и указано 1.00, затем красная полоса переходит на второй ряд с W и появляется 0.30. Девушка меняет открытую ладонь на жест у лица, банк держится на $11.50. В записи видна смена линий одного спина, до вскрытия сундуков и конца серии она не доходит.

[Кадр повтора · 225,34 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `0e0f18a77b29bb2c0764`

[Кадр повтора · 244,34 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `2da9d280d1435fec2b51`

[Кадр повтора · 256,81 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `ccd3cbdd151975bfcb1f`

[Источник](https://paperclip.live.stake-engine.com/tavern-drop/v13/?replay=true&game=019c5a67-f239-7042-ac0f-824e3355530b&version=2&mode=BASE&event=353077&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `2da9d280d1435fec2b51`

[Источник](https://paperclip.live.stake-engine.com/tavern-drop/v13/?replay=true&game=019c5a67-f239-7042-ac0f-824e3355530b&version=2&mode=BASE&event=353077&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 8, именованных клипов — 141. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| td_screens.skel · epicwin · `Анимации.html#game=194&q=td_screens.skel+epicwin` | Длительность 6,93333 с | Метки 0,03333 с — `big` / 1,43333 с — `super` / 2,86667 с — `mega` / 4,66667 с — `epic`. Кости `big_win_coin`, `big_win_coin_top`, `big_win_cup`, `fx_ray_big_win`. |
| td_reelhouse.skel · 2_bonus_enter · `Анимации.html#game=194&q=td_reelhouse.skel+2_bonus_enter` | Длительность 2,1 с | Метки 0,36667 с — `key_spawn` / 1,06667 с — `chest_spawn`. Кости `reel_bar`, `reel_light_5`, `reel_light_2`, `reel_light_1`. |
| td_character.skel · win · `Анимации.html#game=194&q=td_character.skel+win` | Длительность 6 с | Метки 0 с — `mug`. Кости `char_head7`, `character_b_forearm2`, `character_b_forearm4`, `char_body_3`. |
| td_backgrounds.skel · 0_base_enter · `Анимации.html#game=194&q=td_backgrounds.skel+0_base_enter` | Длительность 0,66667 с | Кости `radial`, `radial2`, `radial3`, `radial4`. |
| td_symbols_bonus.skel · bonus_land · `Анимации.html#game=194&q=td_symbols_bonus.skel+bonus_land` | Длительность 0,63333 с | Кости `All`, `symbols_holder`, `bonus_holder`, `bonus_holder2`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=194`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Сумма 23,40 вписана в центральную табличку. Под ней три раскрытых сундука с ×5 и два закрытых. Хозяйка таверны стоит сбоку от поля.

При Epic Win число 2925,00 становится центральным, над ним монеты, сыр и посуда. Нижняя панель и фигурки сундуков остаются видны.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/tavern-drop/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/04/Tavern-Drop-slot-feature-chest-multiplier.webp)

[Tavern Drop · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `57a547fdabf39cb025ee`

[Источник](https://bonustiime.com/slots/all-slots/tavern-drop/)

## Экран выигрыша · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/04/Tavern-Drop-slot-big-win.webp)

[Tavern Drop · экран выигрыша · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `ee0ce8461b22d46f590a`

[Источник](https://bonustiime.com/slots/all-slots/tavern-drop/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/04/Tavern-Drop-slot-bonus-buy.webp)

[Tavern Drop · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `37674d2d4ca1a97434d9`

[Источник](https://bonustiime.com/slots/all-slots/tavern-drop/)

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `td_symbols_bonus.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/tavern-drop/v13/assets/index-Btp6donA.js)

## Маскот и его реакции · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `td_character.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/tavern-drop/v13/assets/index-Btp6donA.js)

## Задний план и оформление поля · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `td_backgrounds.skel`, `td_reelhouse.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/tavern-drop/v13/assets/index-Btp6donA.js)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `td_symbols_low.skel`, `td_symbols_high.skel`, `td_symbols_wild.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/tavern-drop/v13/assets/index-Btp6donA.js)

## Звуковые сигналы · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `td_sounds.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/tavern-drop/v13/assets/index-Btp6donA.js)

## Звуки и музыка · карта клиента

*Настройки клиента*

Имена взяты из звуковой карты этой версии. Они позволяют найти дорожки остановки, расчёта или перехода. Синхронность с жестом и слышимая громкость требуют записи.

| Группа | Идентификаторы |
|---|---|
| Посадка и остановки | `pc_shared_reel_stop_0`, `pc_shared_reel_stop_1`, `pc_shared_reel_stop_2`, `pc_shared_reel_stop_3`, `pc_shared_reel_stop_4` |
| Выигрыш и счёт | `pc_shared_win_line_0`, `pc_shared_win_line_1`, `pc_shared_win_line_2`, `pc_shared_win_line_3`, `shared_totalwin_big`, `shared_totalwin_coins`, `shared_totalwin`, `tb_fs_win` |
| Ожидание | `pc_anticipation` |
| Бонус | `td_amb_bonus`, `td_bgm_bonus_l0`, `td_bgm_bonus_l1`, `td_bgm_bonus_l2`, `td_fs_intro_end`, `td_fs_intro_start`, `td_fs_start_chests`, `td_fs_start_keys` |
| scene | `td_bgm_base_l0-01`, `td_bgm_base_l1`, `td_bgm_base_l2`, `td_bgm_bonus_l0`, `td_bgm_bonus_l1`, `td_bgm_bonus_l2` |

[Источник](https://paperclip.live.engine.io/tavern-drop/v13/assets/td_sounds.json)

## Маскот и его реакции · длительности клипов

*Настройки клиента*

Риг `td_character.skel`, версия формата Spine 4.2.43, костей: 92. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| idle | 8.000 с |
| win | 6.000 с |

[Источник](https://paperclip.live.engine.io/tavern-drop/v13/assets/td_character.skel)

## Задний план и оформление поля · длительности клипов

*Настройки клиента*

Риг `td_backgrounds.skel`, версия формата Spine 4.2.43, костей: 75. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| 0_base_enter | 0.667 с |
| 0_base_idle | 20.000 с |
| 0_bonus_enter | 0.667 с |
| 0_bonus_idle | 20.000 с |
| 1_zoom_in | 1.667 с |
| 1_zoom_out | 1.667 с |
| 3_shake | 0.300 с |
| 4_mobile | 0.000 с |

[Источник](https://paperclip.live.engine.io/tavern-drop/v13/assets/td_backgrounds.skel)

## Скелетная анимация · длительности клипов

*Настройки клиента*

Риг `td_screens.skel`, версия формата Spine 4.2.43, костей: 322. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| addfs | 2.833 с |
| bigwin | 1.500 с |
| bonus_intro | 1.100 с |
| bonus_outro | 0.567 с |
| epicwin | 6.933 с |
| maxwin | 9.400 с |
| megawin | 4.800 с |
| smallwin | 1.500 с |
| superwin | 3.033 с |
| super_intro | 1.100 с |
| super_outro | 0.567 с |
| total_win_end | 1.500 с |
| total_win_idle | 3.000 с |
| total_win_start | 1.333 с |

[Источник](https://paperclip.live.engine.io/tavern-drop/v13/assets/td_screens.skel)

## Символы, эффекты и движение · длительности клипов

*Настройки клиента*

Риг `td_symbols_low.skel`, версия формата Spine 4.2.43, костей: 49. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| l1_spin | 0.000 с |
| l1_static | 0.000 с |
| l1_win | 0.667 с |
| l2_spin | 0.000 с |
| l2_static | 0.000 с |
| l2_win | 0.667 с |
| l3_spin | 0.000 с |
| l3_static | 0.000 с |
| l3_win | 0.667 с |
| l4_spin | 0.000 с |
| l4_static | 0.000 с |
| l4_win | 0.667 с |
| l5_spin | 0.000 с |
| l5_static | 0.000 с |
| l5_win | 0.667 с |

[Источник](https://paperclip.live.engine.io/tavern-drop/v13/assets/td_symbols_low.skel)

## Показатели Engine Insights

*Справка*

Оборот 2 355 122 USD · игроков 5 960 · ставок 1 365 897 · RTP 96.00% · дата релиза по данным Engine 2026-04-10.

[Источник](https://studio.engine.io/insights/games/paperclip/tavern-drop?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Отдельного разбора пока нет |
| Поле, рисовка и нижняя панель | Серия кадров · Кадры публичного повтора · Опубликованный кадр · Настройки клиента |
| Символы и их движение | Данные повтора · Серия кадров · Кадры публичного повтора · Настройки клиента |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора · Журнал демо · Кадры публичного повтора · Опубликованный кадр |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Серия кадров · Кадры демо · Опубликованный кадр |
| Вход в бонус | Кадры демо · Кадры публичного повтора · Настройки клиента |
| Бонусная игра | Справка · Данные публичного повтора · Кадры публичного повтора · Настройки клиента |
| Выход и зачисление | Настройки клиента |
| Маскот и взаимодействия | Серия кадров · Кадры публичного повтора · Настройки клиента |
| Задний план и эффекты | Кадры публичного повтора · Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Запись демо · Журнал демо · Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `766b96047566e79b27f9`

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `31eb5dcc541a39e94f80` | `references/observed/202/spin-c.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `f41e52309117630a1ec2` | `references/replays/194.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `12bebe69e6cae9d39d77` | `references/replays/194.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `4a4fe16908d787e20f2b` | `references/studio-media/202-0.jpg` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `9c21b5b601a10ea0dede` | `references/observed/202/spin-b.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `c481e5651dde4ff47f3a` | `references/observed/202/spin-d.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `7f267f3f6d87749f979a` | `references/observed/202/base-repeat-2-1.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `d6d92cc381d2964e65eb` | `references/observed/202/panel-1.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `bc95224c354e1b1e50f3` | `references/observed/202/buy-choice.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `173ec1015579da9d3518` | `references/observed/202/layout-portrait.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `abb578c85613035e32cb` | `references/observed/202/launch-initial.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `81f169e851e58a4b320e` | `references/observed/202/opening.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `7b1b02e0dabdacde0102` | `references/observed/202/entry-1.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `6c8e4a98655aba6fed97` | `references/observed/202/field.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `e7ad8069b4ba40f45a3f` | `references/observed/202/idle-b.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `f00cd7cd293c2ea60b54` | `references/observed/202/spin-a.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `95feefb57b4a419cd045` | `references/observed/202/base-repeat-2-2.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `d9c63720907a36d1eaf2` | `references/observed/202/base-repeat-2-3.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `2b5f786da2b05761cd40` | `references/observed/202/base-repeat-2-4.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `a8389c1203df6be97319` | `references/observed/202/controls-attempt.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `0a914961453291bbd9d6` | `references/observed/202/feature-1.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `33cc457ce18f5acdf7a6` | `references/observed/202/feature-2.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `c7537a219475656ad815` | `references/observed/202/feature-3.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `dbb36a972b5c2f96dff0` | `references/observed/202/feature-4.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `b26ab28190e7122047bf` | `references/observed/202/feature-5.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `f8d9fee1a0811ef6ef30` | `references/observed/202/feature-6.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `ca07545df74a6013fb7f` | `references/observed/202/layout-landscape.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `24f482a713a11fde025e` | `references/observed/202/spin-sequence.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `403e38d5f32178c2b9a7` | `references/observed/202/feature-sequence.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `78295e91fe0c6afd5fa9` | `references/observed/202/demo.webm` | [78295e91fe0c6afd5fa9.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/78295e91fe0c6afd5fa9.webm) |
| `d6385b725e4500263d41` | `references/observed/202/spin.opus` | [d6385b725e4500263d41.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/d6385b725e4500263d41.opus) |
| `215a8c7dbf69fa052995` | `references/observed/202/audio-levels.png` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `ef0508699104938da24f` | `references/replay-scenes/202/Кадры.html` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `2b204fe7666bd65b1ee4` | `references/replay-scenes/202/open-0.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `a5f145e94d0f891aaae1` | `references/replay-scenes/202/play-8.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `7791955a50ef00d91101` | `references/replay-scenes/202/play-21.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `ccd3cbdd151975bfcb1f` | `references/replay-scenes/202/play-35.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `06340234b9466da7dd8f` | `references/replay-scenes/202/replay.webm` | [06340234b9466da7dd8f.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/06340234b9466da7dd8f.webm) |
| `b85b9953c2dab83b5b9e` | `references/replay-scenes/202/open-5.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `03864210791ab0346f05` | `references/replay-scenes/202/play-1.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `187897944513e4d6b920` | `references/replay-scenes/202/play-2.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `a858309ade0b9d249433` | `references/replay-scenes/202/play-4.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `648fb898aeb004ec6987` | `references/replay-scenes/202/play-5.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `9b32795b96e79af3beb8` | `references/replay-scenes/202/play-13.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `42d3411018fccead2e8c` | `references/replay-scenes/202/play-14.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `ea1e1a02b4711b12f8b2` | `references/replay-scenes/202/play-15.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `09cb6f8f0c82ced5cc1e` | `references/replay-scenes/202/play-17.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `0e0f18a77b29bb2c0764` | `references/replay-scenes/202/play-30.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `2da9d280d1435fec2b51` | `references/replay-scenes/202/play-33.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `57a547fdabf39cb025ee` | `references/published-scenes/paperclip--tavern-drop-1.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `ee0ce8461b22d46f590a` | `references/published-scenes/paperclip--tavern-drop-2.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `37674d2d4ca1a97434d9` | `references/published-scenes/paperclip--tavern-drop-3.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `766b96047566e79b27f9` | `references/production/194-tavern-drop.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
