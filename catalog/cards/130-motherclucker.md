# Motherclucker · Terminal Games

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№130 среди слотов, №136 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/terminal-games/motherclucker?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/terminal-games/motherclucker)

## Рисовка и читаемость · Живописный фон, Объём и блики

*Опубликованный кадр*

Серые потрескавшиеся буквы повторяют цвет грозового неба и старого сарая. Золотистое яйцо, зелёные и фиолетовые рамки на клетках выглядят ярче, а белая курица в правом углу отделяется даже от светлых облаков красным гребнем.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `ba2697bc8aebfe12b21b`

[Источник](https://bonustiime.com/slots/all-slots/motherclucker/)

## Прыжок курицы изменяет яйцо

*Справка*

Курица занимает одну клетку или блок 2×2 и несёт wild-множитель ×2–×100. Прыжки оставляют яйца, а проход над уже лежащим яйцом его удваивает. Фиксированных линий на поле 5×5 — девятнадцать.

[Источник](https://studio.engine.io/insights/games/terminal-games/motherclucker?range=30d)

## Проверка для своего прототипа

*Гипотеза*

Проверь пересечение двух траекторий. На кадре после прыжка должно быть видно, какое яйцо удвоилось и какое только появилось.

[Источник](https://studio.engine.io/insights/games/terminal-games/motherclucker?range=30d)

## Публичный повтор максимального выигрыша · base

*Источник повтора*

На карточке Motherclucker кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 46874 в режиме base, клиент v53, версия математики 43. Кнопка вернула для этого исхода максимум 25 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://terminal-games.live.stake-engine.com/motherclucker/v53/?replay=true&game=019ddcd2-59cc-7045-b119-db4c5ed9edef&version=43&mode=base&event=46874&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/motherclucker/)

## Закреплённая курица приносит множитель с собой на новую клетку

*Данные повтора*

Три скаттера открывают обычную серию из восьми вращений. Одна курица с ×9 стартует на пятом барабане, переходит на четвёртый и в следующих раскрытиях продолжает движение. Позже появляется курица размера два с ×50. В последнем раскрытии отслеживаются маршруты шести куриц, хотя новых в этот момент нет. Итоговый расчёт охватывает 19 линий, и серия достигает лимита на седьмом вращении. Для сравнения анимаций полезно отслеживать одну движущуюся курицу через два соседних раскрытия.

Итог раунда 46874 — 25 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019ddcd2-59cc-7045-b119-db4c5ed9edef/43/base/46874)

[Источник](https://terminal-games.live.stake-engine.com/motherclucker/v53/?replay=true&game=019ddcd2-59cc-7045-b119-db4c5ed9edef&version=43&mode=base&event=46874&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/motherclucker/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `base`, версия математики 43, ID исхода 46874. В ответе Engine указан множитель выплаты 25000×. Множитель стоимости режима 1×. В списке состояния 32 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 4 | Запуск или шаг бонуса | `freeSpinTrigger` | назначено FS = 8 |
| 31 | Завершение расчёта | `freeSpinEnd` | уровень выплаты = 3, amount = 2500000 |
| 32 | Завершение расчёта | `finalWin` | amount = 2500000 |

По порядку первого появления типы событий шли так: `reveal` (8×) → `winInfo` (7×) → `setWin` (7×) → `freeSpinTrigger` → `updateFreeSpin` (7×) → `freeSpinEnd` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=130`

[Читать последовательность · 32 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `3729179b6a813f474fa0`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `3e711dcea5b45a207064`

[Открыть этот повтор в официальном клиенте](https://terminal-games.live.stake-engine.com/motherclucker/v53/?replay=true&game=019ddcd2-59cc-7045-b119-db4c5ed9edef&version=43&mode=base&event=46874&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019ddcd2-59cc-7045-b119-db4c5ed9edef/43/base/46874)

## Резкий образ на фоне горящей фермы · иллюстрация издателя

*Обложка*

Птица в очках занимает передний план. Жёлтый огонь заполняет левую часть баннера, а справа голые ветви выходят на более спокойное небо. Несмотря на сложную декорацию, лицо птицы остаётся главным пятном.

[Опубликованная иллюстрация · Engine Insights · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `d1682d621e173246ced1`

[Источник](https://studio.engine.io/api/asset/image/01a17c98-9673-797b-9dd0-94fb2bec6aad)

## Молния на заднем плане и две метки ×5 делят один кадр

*Серия кадров*

На одном кадре Motherclucker за гребнем петуха в правой части неба проходит белая молния. В верхнем ряду поля одновременно светятся петух и яйцо с жёлтыми ×5. На следующем кадре молнии уже нет, раскладка сохранилась, баланс изменился с $998 до $999 и внизу появился WIN $1.00. По этой паре можно сравнивать силу двух визуальных акцентов. Связь молнии с исходом спина требует отдельного наблюдения.

[44.17–44.80 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `3fc0fa64a54bac3b848a`

[51.86–52.03 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `d4e3574d8c25afa3f6e3`

[Источник](https://terminal-games.live.engine.io/motherclucker/v53/)

## Курятник и яйца подсказывают назначение двух карточек

*Серия кадров*

В меню Motherclucker у ANTE за $2.00 изображён курятник и есть кнопка ACTIVATE, у BONUS за $100.00 изображён петух между яйцами и стоит BUY. Рядом с ними показаны MAX OR ZERO и SUPER. При выборе Super открывается простое подтверждение на $300.00. В своём меню такого типа проверь сначала глаголы на кнопках, затем различимость иллюстраций при малом размере.

[59.72–60.22 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `f585029caba902d699b7`

[61.38–61.56 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `22073e7f69acd91dbe99`

[Источник](https://terminal-games.live.engine.io/motherclucker/v53/)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 22. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 2 демораунда(ов).

[Кадр сеанса · 3.14–3.16 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `2f50631faa88cbcc8886`

[Кадр сеанса · 4.12–4.16 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `aed1c4760be8c77837e1`

[Кадр сеанса · 5.73–5.77 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `9d64b53c4d5feed6c78f`

[Кадр сеанса · 7.36–7.39 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `4381da785a6cec8b7d8b`

[Кадр сеанса · 8.92–8.95 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `f321bc66ff189f3af233`

[Кадр сеанса · 10.50–10.84 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `ad3a48ecf9bbd1415703`

[Кадр сеанса · 13.86–14.45 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `8ff1c1d1338b5c9106c2`

[Кадр сеанса · 18.02–18.11 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `53db10ebbbbce0692055`

[Кадр сеанса · 19.89–20.48 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `e9b8968bbaa3b9436ce7`

[Кадр сеанса · 23.44–24.05 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `cc91706744073fce8efb`

[После ввода спина · 1.12–1.20 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `4207078a8cc0469746d4`

[После ввода спина · 2.33–2.39 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `c8f30f35ac7d9910ea85`

[После ввода спина · 4.09–4.14 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `7ec27ee40dd4a314301c`

[После ввода спина · 7.06–7.11 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `a974759d004e9567553d`

[Кадр сеанса · 36.42–36.48 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `ecf0ec77551be820dc71`

[Кадр сеанса · 37.61–37.67 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `103d0f253f658d3e452c`

[Кадр сеанса · 39.39–39.44 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `c57af01ca88af718eabe`

[Кадр сеанса · 41.91–42.42 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `d30722bdc2a3b8108737`

[Кадр сеанса · 44.17–44.80 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `3fc0fa64a54bac3b848a`

[Кадр сеанса · 51.86–52.03 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `d4e3574d8c25afa3f6e3`

[Кадр сеанса · 59.72–60.22 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `f585029caba902d699b7`

[Кадр сеанса · 61.38–61.56 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `22073e7f69acd91dbe99`

[Источник](https://terminal-games.live.engine.io/motherclucker/v53/)

## Компоновка интерфейса при смене ориентации

*Серия кадров*

В завершение того же демосеанса окно браузера последовательно изменено до 390×844 и 844×390. Кадры позволяют сравнить область поля, размер кнопок и положение панели в состоянии, в котором находилась игра. Ввод с сенсорного экрана в этом сеансе не проверялся.

[Портретное окно · 390×844 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `895f71a4c7281a7a9c0c`

[Альбомное окно · 844×390 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `bc299fcb2a7acd7335ef`

[Источник](https://terminal-games.live.engine.io/motherclucker/v53/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `reveal` → `finalWin`.
- Ответ 2, есть выплата. `reveal` → `winInfo` → `setWin` → `finalWin`.

[Источник](https://terminal-games.live.engine.io/motherclucker/v53/)

## Движение до ввода · сравнение кадров

*Серия кадров*

От окончания первого захвата до начала второго прошло 2,95 с. При делении экрана на девять зон больше всего изменившихся пикселей оказалось справа посередине. Изменения выше порога затронули около 4,1% уменьшенного кадра. Слева и посередине показаны исходные состояния, справа изменения выделены тёплым цветом. Между захватами не подавалась команда спина, наведения или нажатия. Причину движения можно уточнить по видео.

[Два состояния до спина и карта различий · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `821d2ac79a1b6268a940`

[Источник](https://terminal-games.live.engine.io/motherclucker/v53/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `b0110be96d201517355b`

[Источник](https://terminal-games.live.engine.io/motherclucker/v53/)

## Базовый спин 2 с выплатой · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Базовый спин 2 с выплатой · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `88a8d8e21710e9300fc0`

[Источник](https://terminal-games.live.engine.io/motherclucker/v53/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 27 с от открытия.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/126f782b2b1fed2c7d3c.webm)

[Источник](https://terminal-games.live.engine.io/motherclucker/v53/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.018 с | `mc_reel_start.m4a` | — |
| 2.349 с | `mc_reel_spin_loop.m4a` | — |
| 4.707 с | `mc_reel_stop_0.m4a` | — |
| 5.888 с | `mc_reel_stop_1.m4a` | — |

[Источник](https://terminal-games.live.engine.io/motherclucker/v53/)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v53. Адрес ведёт к фиксированному исходу 46874 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 48 · `references/replay-scenes/136/Кадры.html`

[Окно повтора · 4,06 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `970bc94a2e52375269d6`

[Окно повтора · 38,31 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `b19b85a2122ba95d2e18`

[Окно повтора · 63,39 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `b60a0501a2a48db9ba88`

[Окно повтора · 89,50 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `ec3000c08e9b6b0f632f`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/b059b2953c58b18643c3.webm)

[Источник](https://terminal-games.live.stake-engine.com/motherclucker/v53/?replay=true&game=019ddcd2-59cc-7045-b119-db4c5ed9edef&version=43&mode=base&event=46874&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## При смене ранга цыплёнка в яйце заменяет петух с инструментами

*Кадры публичного повтора*

На поле и крупный петух ×7 в очках, и обычные по размеру ×14, ×5, ×4 имеют собственные цифры. На тёмном фоне BIG CLUCK гладкий цыплёнок в очках появляется из расколотой скорлупы, под ним 68.53. Перед сменой ранга оранжевая вспышка поднимает перья. На ABSOLUTE CLUCKER уже взрослая птица в куртке с инструментами, яйцами и двумя цыплятами по сторонам. Крупный петух по-прежнему виден справа от приглушённого поля. Если один герой есть и на сцене, и в титре, сравни их размеры и позы в момент, когда оба одновременно попадают в кадр.

[Кадр повтора · 38,31 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `b19b85a2122ba95d2e18`

[Кадр повтора · 43,06 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `0943cf231bfb83af3005`

[Кадр повтора · 47,84 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `993c2f7c4f254a12fa2a`

[Кадр повтора · 63,39 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `b60a0501a2a48db9ba88`

[Кадр повтора · 74,53 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `2c046206badd7b5cf3dd`

[Источник](https://terminal-games.live.stake-engine.com/motherclucker/v53/?replay=true&game=019ddcd2-59cc-7045-b119-db4c5ed9edef&version=43&mode=base&event=46874&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Три горящих сарая переводят сцену от выплаты к восьми вращениям

*Кадры публичного повтора*

После ABSOLUTE CLUCKER ненадолго вновь видны доска и три сарая с надписью BONUS. У левой границы стоят яйца с ×14 и ×7, рядом крупный портрет ×7. Затем жёлтое пламя заполняет почти весь экран, поверх старой доски появляется досчатый щит с черепом и 8 FREE SPINS. Огонь вырывается то из одной трубы, то с обеих сторон, число остаётся читаемым. Запись заканчивается на этом экране до начала восьми вращений. В своём переходе проверь, различимы ли два решения подряд: подтверждение суммы предыдущего спина и отдельное объявление серии.

[Кадр повтора · 74,53 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `2c046206badd7b5cf3dd`

[Кадр повтора · 79,30 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `ae33185339a9ddece1d6`

[Кадр повтора · 84,66 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `d3fd30dff63584265e14`

[Кадр повтора · 89,50 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `ec3000c08e9b6b0f632f`

[Кадр повтора · 124,41 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `0dddfec8a352ed71fa57`

[Кадр повтора · 245,53 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `6d00700dda4a4c52b8be`

[Источник](https://terminal-games.live.stake-engine.com/motherclucker/v53/?replay=true&game=019ddcd2-59cc-7045-b119-db4c5ed9edef&version=43&mode=base&event=46874&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) · `ae33185339a9ddece1d6`

[Источник](https://terminal-games.live.stake-engine.com/motherclucker/v53/?replay=true&game=019ddcd2-59cc-7045-b119-db4c5ed9edef&version=43&mode=base&event=46874&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 6, именованных клипов — 70. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| mc_symbols.skel · chicken_egg · `Анимации.html#game=130&q=mc_symbols.skel+chicken_egg` | Длительность 2 с | Метки 0,4 с — `update_mult`. Кости `chicken`, `chickenfx`, `Chicken_Body`, `Chicken_Body2`. |
| mc_transition.skel · transition · `Анимации.html#game=130&q=mc_transition.skel+transition` | Длительность 1,93333 с | Кости `feather1`, `feather2`, `feather3`, `feather4`. |
| mc_screens.skel · bigwin_lvl1 · `Анимации.html#game=130&q=mc_screens.skel+bigwin_lvl1` | Длительность 0,5 с | Кости `1mother`, `4Big`, `5Big`, `5board`. |
| mc_character.skel · idle_01 · `Анимации.html#game=130&q=mc_character.skel+idle_01` | Длительность 8,13825 с | Кости `beard_lower`, `beard_lower2`, `beard_upper`, `beard_upper2`. |
| mc_background.skel · base · `Анимации.html#game=130&q=mc_background.skel+base` | Длительность 3,2 с | Кости `BGFX8`, `radial4`, `radial5`, `radial6`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=130`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Курица находится справа от поля на фоне фермы. Клетки с буквами перемежаются изображениями кур и оружия, жёлтый BONUS выделен в верхнем ряду.

На заставке та же ферма показана в огне. Основное правило вынесено на горизонтальную ленту, кнопка Continue находится ниже.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/motherclucker/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/05/terminal-motherclucker-slot-game-preview.webp)

[Motherclucker · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `ba2697bc8aebfe12b21b`

[Источник](https://bonustiime.com/slots/all-slots/motherclucker/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/05/terminal-motherclucker-bonus-buy.webp)

[Motherclucker · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `923a1c375e9468eaf249`

[Источник](https://bonustiime.com/slots/all-slots/motherclucker/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/05/terminal-motherclucker-intro-screen.webp)

[Motherclucker · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `7f800d698e6f9400d422`

[Источник](https://bonustiime.com/slots/all-slots/motherclucker/)

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `mc_transition.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://terminal-games.live.engine.io/motherclucker/v53/assets/index-C0ibKk9N.js)

## Маскот и его реакции · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `mc_character.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://terminal-games.live.engine.io/motherclucker/v53/assets/index-C0ibKk9N.js)

## Задний план и оформление поля · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `mc_background.skel`, `mc_reelhouse.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://terminal-games.live.engine.io/motherclucker/v53/assets/index-C0ibKk9N.js)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `mc_symbols.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://terminal-games.live.engine.io/motherclucker/v53/assets/index-C0ibKk9N.js)

## Маскот и его реакции · длительности клипов

*Настройки клиента*

Риг `mc_character.skel`, версия формата Spine 4.3.07, костей: 77. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| idle_01 | 8.138 с |

[Источник](https://terminal-games.live.engine.io/motherclucker/v53/assets/mc_character.skel)

## Задний план и оформление поля · длительности клипов

*Настройки клиента*

Риг `mc_background.skel`, версия формата Spine 4.3.07, костей: 30. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| base | 3.200 с |
| bonus | 3.167 с |
| shake | 0.233 с |
| super | 3.200 с |

[Источник](https://terminal-games.live.engine.io/motherclucker/v53/assets/mc_background.skel)

## Скелетная анимация · длительности клипов

*Настройки клиента*

Риг `mc_screens.skel`, версия формата Spine 4.3.07, костей: 227. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| bigwin_idle | 1.333 с |
| bigwin_lvl1 | 0.500 с |
| bigwin_lvl2 | 0.500 с |
| bigwin_lvl3 | 0.500 с |
| bigwin_lvl4 | 0.667 с |
| bigwin_lvl5 | 0.667 с |
| bigwin_out | 0.333 с |
| bigwin_out_lvl1 | 0.833 с |
| bigwin_out_lvl2 | 0.833 с |
| bigwin_out_lvl3 | 0.833 с |
| bigwin_out_lvl4 | 0.833 с |
| bigwin_out_lvl5 | 0.833 с |
| bigwin_static_lvl1 | 2.000 с |
| bigwin_static_lvl2 | 2.000 с |
| bigwin_static_lvl3 | 2.000 с |
| bigwin_static_lvl4 | 2.000 с |
| bigwin_static_lvl5 | 2.000 с |
| fs_epic | 0.000 с |
| fs_idle | 2.867 с |
| fs_intro | 0.800 с |
| fs_outro | 0.433 с |
| fs_super | 0.000 с |
| fs_totalwin | 8.138 с |

[Источник](https://terminal-games.live.engine.io/motherclucker/v53/assets/mc_screens.skel)

## Символы, эффекты и движение · длительности клипов

*Настройки клиента*

Риг `mc_symbols.skel`, версия формата Spine 4.3.07, костей: 118. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| bonus_land | 0.533 с |
| bonus_spin | 0.000 с |
| bonus_static | 0.000 с |
| bonus_win | 0.900 с |
| chicken_egg | 2.000 с |
| chicken_spin | 0.000 с |
| chicken_static | 1.333 с |
| chicken_win | 1.333 с |
| h1_spin | 0.000 с |
| h1_static | 0.000 с |
| h2_spin | 0.000 с |
| h2_static | 0.000 с |
| h3_spin | 0.000 с |
| h3_static | 0.000 с |
| h4_spin | 0.000 с |
| h4_static | 0.000 с |
| h5_spin | 0.000 с |
| h5_static | 0.000 с |
| l1_spin | 0.000 с |
| l1_static | 0.000 с |
| l2_spin | 0.000 с |
| l2_static | 0.000 с |
| l3_spin | 0.000 с |
| l3_static | 0.000 с |
| l4_spin | 0.000 с |
| l4_static | 0.000 с |
| l5_spin | 0.000 с |
| l5_static | 0.000 с |
| max_static | 2.000 с |
| max_win | 2.000 с |
| wild_spawn | 1.000 с |
| wild_spin | 0.000 с |
| wild_static | 0.000 с |
| win | 0.700 с |

[Источник](https://terminal-games.live.engine.io/motherclucker/v53/assets/mc_symbols.skel)

## Вход, выход и бонусная сцена · длительности клипов

*Настройки клиента*

Риг `mc_transition.skel`, версия формата Spine 4.3.07, костей: 10. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| transition | 1.933 с |

[Источник](https://terminal-games.live.engine.io/motherclucker/v53/assets/mc_transition.skel)

## Показатели Engine Insights

*Справка*

Оборот 3 951 728 USD · игроков 8 308 · ставок 1 483 401 · RTP 96.01% · дата релиза по данным Engine 2026-05-15.

[Источник](https://studio.engine.io/insights/games/terminal-games/motherclucker?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Опубликованный кадр · Серия кадров · Кадры публичного повтора · Настройки клиента |
| Символы и их движение | Данные повтора · Кадры публичного повтора · Настройки клиента |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора · Серия кадров · Журнал демо · Кадры демо · Кадры публичного повтора |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Серия кадров · Опубликованный кадр |
| Вход в бонус | Кадры публичного повтора · Настройки клиента |
| Бонусная игра | Данные публичного повтора · Кадры публичного повтора · Настройки клиента |
| Выход и зачисление | Настройки клиента |
| Маскот и взаимодействия | Серия кадров · Кадры публичного повтора · Настройки клиента |
| Задний план и эффекты | Опубликованный кадр · Серия кадров · Кадры публичного повтора · Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Журнал демо |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `5dfaabe3b724d01563c1`

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `ba2697bc8aebfe12b21b` | `references/published-scenes/terminal-games--motherclucker-1.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `3729179b6a813f474fa0` | `references/replays/130.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `3e711dcea5b45a207064` | `references/replays/130.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `d1682d621e173246ced1` | `references/studio-media/136-0.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `3fc0fa64a54bac3b848a` | `references/observed/136/panel-1.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `d4e3574d8c25afa3f6e3` | `references/observed/136/panel-2.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `f585029caba902d699b7` | `references/observed/136/panel-3.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `22073e7f69acd91dbe99` | `references/observed/136/buy-choice.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `2f50631faa88cbcc8886` | `references/observed/136/launch-initial.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `aed1c4760be8c77837e1` | `references/observed/136/opening.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `9d64b53c4d5feed6c78f` | `references/observed/136/entry-1.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `4381da785a6cec8b7d8b` | `references/observed/136/entry-2.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `f321bc66ff189f3af233` | `references/observed/136/entry-3.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `ad3a48ecf9bbd1415703` | `references/observed/136/entry-4.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `8ff1c1d1338b5c9106c2` | `references/observed/136/entry-5.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `53db10ebbbbce0692055` | `references/observed/136/entry-6.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `e9b8968bbaa3b9436ce7` | `references/observed/136/field.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `cc91706744073fce8efb` | `references/observed/136/idle-b.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `4207078a8cc0469746d4` | `references/observed/136/spin-a.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `c8f30f35ac7d9910ea85` | `references/observed/136/spin-b.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `7ec27ee40dd4a314301c` | `references/observed/136/spin-c.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `a974759d004e9567553d` | `references/observed/136/spin-d.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `ecf0ec77551be820dc71` | `references/observed/136/base-repeat-2-1.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `103d0f253f658d3e452c` | `references/observed/136/base-repeat-2-2.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `c57af01ca88af718eabe` | `references/observed/136/base-repeat-2-3.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `d30722bdc2a3b8108737` | `references/observed/136/base-repeat-2-4.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `895f71a4c7281a7a9c0c` | `references/observed/136/layout-portrait.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `bc299fcb2a7acd7335ef` | `references/observed/136/layout-landscape.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `821d2ac79a1b6268a940` | `references/observed/136/idle-motion.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `b0110be96d201517355b` | `references/observed/136/spin-sequence.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `88a8d8e21710e9300fc0` | `references/observed/136/base-repeat-2.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `126f782b2b1fed2c7d3c` | `references/observed/136/demo.webm` | [126f782b2b1fed2c7d3c.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/126f782b2b1fed2c7d3c.webm) |
| `ac85fa0225fbd3067493` | `references/replay-scenes/136/Кадры.html` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `970bc94a2e52375269d6` | `references/replay-scenes/136/open-0.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `b19b85a2122ba95d2e18` | `references/replay-scenes/136/play-2.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `b60a0501a2a48db9ba88` | `references/replay-scenes/136/play-7.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `ec3000c08e9b6b0f632f` | `references/replay-scenes/136/play-12.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `b059b2953c58b18643c3` | `references/replay-scenes/136/replay.webm` | [b059b2953c58b18643c3.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/b059b2953c58b18643c3.webm) |
| `0943cf231bfb83af3005` | `references/replay-scenes/136/play-3.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `993c2f7c4f254a12fa2a` | `references/replay-scenes/136/play-4.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `2c046206badd7b5cf3dd` | `references/replay-scenes/136/play-9.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `ae33185339a9ddece1d6` | `references/replay-scenes/136/play-10.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `d3fd30dff63584265e14` | `references/replay-scenes/136/play-11.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `0dddfec8a352ed71fa57` | `references/replay-scenes/136/play-18.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `6d00700dda4a4c52b8be` | `references/replay-scenes/136/play-41.jpg` | [atlas-files-043.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-043.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `923a1c375e9468eaf249` | `references/published-scenes/terminal-games--motherclucker-2.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `7f800d698e6f9400d422` | `references/published-scenes/terminal-games--motherclucker-3.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `5dfaabe3b724d01563c1` | `references/production/130-motherclucker.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
