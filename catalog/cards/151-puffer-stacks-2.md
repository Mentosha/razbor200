# Puffer Stacks 2 · Titan Gaming

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№151 среди слотов, №158 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/titan/puffer-stacks-2?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/titan/puffer-stacks-2)

## Рисовка и читаемость · Объём и блики, Портретная иллюстрация

*Серия кадров*

Рыбки-шары отличаются не только цветом. Красная хмурится, у синей опущены веки, оранжевая улыбается. Щёки, белки глаз и жёлтые животы освещены сверху, а на одинаковом тёмно-синем фоне клеток видны отдельные колючки.

[Кадры контрольного сеанса · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `77bdb4d0adccbf709295`

[Источник](https://titan.live.engine.io/puffer-stacks-2/v12/)

## Растущий wild на высоком поле

*Справка*

В Puffer Stacks 2 поле 6×9, выигрыши считаются кластерами с каскадами. В особых функциях участвуют растущие wild, рыболовные сети и Shark Strike. Высота поля делает вертикальную область действия особенно важной.

[Источник](https://studio.engine.io/insights/games/titan/puffer-stacks-2?range=30d)

## Проверка для своего прототипа

*Гипотеза*

Сними срабатывание сети и рост wild на телефоне. Оба края активной области должны оставаться видны одновременно, в том числе у верхнего ряда.

[Источник](https://studio.engine.io/insights/games/titan/puffer-stacks-2?range=30d)

## Публичный повтор максимального выигрыша · bonus1Battle

*Источник повтора*

На карточке Puffer Stacks 2 кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 100021 в режиме bonus1Battle, клиент v12, версия математики 2. Кнопка вернула для этого исхода максимум 50 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://titan.live.stake-engine.com/puffer-stacks-2/v12/?replay=true&game=019b45a2-16ad-72ec-8c73-de77fbf01f8f&version=2&mode=bonus1Battle&event=100021&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/puffer-stacks-2/)

## Морская звезда и сеть дают разную структуру двух сборов

*Данные повтора*

Купленный Bonus Battle запускает две серии по трём отмеченным позициям. В первой морская звезда с призовым значением 1 000 затрагивает четыре Wild-множителя. Позднее сеть переносит шесть элементов, итоговый сбор получает ×81. Во второй у звезды значение 100 и три Wild-множителя, а итоговый сбор получает ×64. Первая серия успевает получить два продления, вторая — пять. После отдельных ограничений обе вносят по 25 000× в общий результат.

Итог раунда 100021 — 50 000× базовой ставки. Стоимость режима bonus1Battle в записи — 100× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019b45a2-16ad-72ec-8c73-de77fbf01f8f/2/bonus1Battle/100021)

[Источник](https://titan.live.stake-engine.com/puffer-stacks-2/v12/?replay=true&game=019b45a2-16ad-72ec-8c73-de77fbf01f8f&version=2&mode=bonus1Battle&event=100021&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/puffer-stacks-2/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `bonus1Battle`, версия математики 2, ID исхода 100021. В ответе Engine указан множитель выплаты 50000×. Множитель стоимости режима 100×. В списке состояния 8 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 2 | Запуск или шаг бонуса | `freeSpinTrigger` | назначено FS = 0, позиций в списке 3 |
| 3 | Запуск или шаг бонуса | `enterBonus` | — |
| 7 | Завершение расчёта | `wincap` | amount = 5000000 |
| 8 | Завершение расчёта | `finalWin` | amount = 5000000 |

По порядку первого появления типы событий шли так: `reveal` → `freeSpinTrigger` → `enterBonus` → `bonusBattle` → `battleResult` → `setWin` → `wincap` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=151`

[Читать последовательность · 8 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `5ff5e7366defc4bb2cfc`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `16c877bc04aa70352ae7`

[Открыть этот повтор в официальном клиенте](https://titan.live.stake-engine.com/puffer-stacks-2/v12/?replay=true&game=019b45a2-16ad-72ec-8c73-de77fbf01f8f&version=2&mode=bonus1Battle&event=100021&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019b45a2-16ad-72ec-8c73-de77fbf01f8f/2/bonus1Battle/100021)

## Герой смотрит из центра стаи · иллюстрация издателя

*Обложка*

Жёлтый персонаж в каске расположен между синими рыбами и воздушными пузырями. Каска и трезубец дают силуэту конкретную роль, а тёмно-синий фон оставляет лицу больше яркости, чем окружению.

[Опубликованная иллюстрация · Engine Insights · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `5d5e404858c52e57902d`

[Источник](https://studio.engine.io/api/asset/image/01a17bda-7f32-7c06-a1be-b506344a22a6)

## Морская звезда отличает усиление от одиночного wild

*Иллюстрация в правилах*

Первый рисунок режима — золотой рыбак WILD. Во втором за рыбаком видна красная звезда с ×2, в третьем вместо обоих появляется крупная голубая пасть акулы. Число и цвет звезды можно прочитать, даже когда передний wild перекрывает нижнюю часть. Для своей линейки выбери подпись, которая разъясняет, что именно усилила звезда.

[Рыбак WILD · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) · `1c784683fea3f4771cf8`

[Звезда ×2 за рыбаком · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) · `09912fbfc6401ef0df4c`

[Акула · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) · `f8616e181c3b070a9fab`

[Источник](https://titan.live.engine.io/puffer-stacks-2/v12/gamerules/gamerulesconfig.json)

## Результаты двух полей сравнивают по коротким полоскам

*Иллюстрация в правилах*

В иллюстрации выбора две целые доски сдвинуты по диагонали. В иллюстрации результата от них остаются две полосы: 8,000 и 10 FS в красной рамке рядом с портретом, 10,000 и 10 FS в жёлтой. Для похожего парного режима проверь, различимы ли участники при одинаковом количестве вращений и близких суммах.

[Две доски на выборе · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) · `ad11d1193759176da196`

[Две итоговые полосы · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) · `8ad97d71ddadfe440d54`

[Источник](https://titan.live.engine.io/puffer-stacks-2/v12/gamerules/gamerulesconfig.json)

## Шесть колонок по девять рыбок опознаются прежде всего по цвету

*Серия кадров*

В Puffer Stacks 2 на высокой доске 54 почти одинаковых круглых рыбы. Цвет кожи и живота меняется, у всех остаются глаза и короткие шипы. На фоне видны только тёмно-синие скалы и пузырьки. Позже среди рыбок появляются квадратный золотой WILD и ракушки: они отличаются и цветом, и формой. Для такой плотности проверь, узнаются ли особые предметы на телефоне даже без подписи.

[31.33–32.39 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `2c53884d927f68e469e1`

[8.27–8.98 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `21a05a0e5fae5a9f93e2`

[Источник](https://titan.live.engine.io/puffer-stacks-2/v12/)

## Значок WILD ×3 в подтверждении обозначает усиление шанса

*Серия кадров*

На подтверждении BONUS BOOST крупно показаны WILD ×3 и цена $2.00. Строка под ними разъясняет, что втрое увеличивается вероятность открытия бонусного раунда. Внизу разные по цвету BACK и ACTIVATE. Если одно число легко принять за множитель выплаты, сверь его соседство с пояснением об изменяемой вероятности.

[62.12–63.22 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `a476f7a7eb13dd71f731`

[Источник](https://titan.live.engine.io/puffer-stacks-2/v12/)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 24. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 2 демораунда(ов).

[Кадр сеанса · 3.17–3.19 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `726d38fc40fbe16a84cd`

[Кадр сеанса · 12.77–13.44 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `2f8a2a9c3f8c86cb378a`

[Кадр сеанса · 16.91–16.98 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `d44864cc00c4ee667108`

[Кадр сеанса · 19.31–19.89 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `426154c1cf3b1faa949b`

[Кадр сеанса · 24.62–25.25 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `e18acecd7795d0b3c190`

[Кадр сеанса · 29.39–30.02 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `6e0808fb4e50aa4a6188`

[Кадр сеанса · 31.33–32.39 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `2c53884d927f68e469e1`

[Кадр сеанса · 34.12–34.28 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `84e8a1fa170061f08c98`

[После ввода спина · 1.19–2.33 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `1adc789dfb4699b37bb6`

[После ввода спина · 3.06–4.16 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `8eff0b5de02c7b7c9aad`

[После ввода спина · 5.42–6.03 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `34f09637abcb742dd425`

[После ввода спина · 8.28–8.95 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `77bdb4d0adccbf709295`

[Кадр сеанса · 50.75–51.45 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `ef96d82ce322438c5692`

[Кадр сеанса · 52.53–53.22 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `aaeecadf31fc352dfbfd`

[Кадр сеанса · 54.91–55.58 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `362aba08ad088a068d9e`

[Кадр сеанса · 57.89–58.50 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `53d4c7b7d6140f648b7a`

[Кадр сеанса · 59.73–60.33 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `0e29676eae8128d9f090`

[Кадр сеанса · 62.12–63.22 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `a476f7a7eb13dd71f731`

[После подтверждения в демо · 0.52–1.19 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `422a2ca4cbb85f2b7fb2`

[После подтверждения в демо · 4.08–4.78 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `11e82231335051cc3b36`

[После подтверждения в демо · 8.27–8.98 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `21a05a0e5fae5a9f93e2`

[После подтверждения в демо · 11.81–12.45 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `e8af8c60d21c578744e8`

[После подтверждения в демо · 15.94–16.56 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `017511fae2930f2c2967`

[После подтверждения в демо · 20.69–21.31 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `bea0a6bdb175eb31ab91`

[Источник](https://titan.live.engine.io/puffer-stacks-2/v12/)

## Компоновка интерфейса при смене ориентации

*Серия кадров*

В завершение того же демосеанса окно браузера последовательно изменено до 390×844 и 844×390. Кадры позволяют сравнить область поля, размер кнопок и положение панели в состоянии, в котором находилась игра. Ввод с сенсорного экрана в этом сеансе не проверялся.

[Портретное окно · 390×844 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `9f91a854704f2431f98e`

[Альбомное окно · 844×390 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `bd0e604ceca19f9b61bd`

[Источник](https://titan.live.engine.io/puffer-stacks-2/v12/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `reveal` → `finalWin`.
- Ответ 2, нулевая выплата. `reveal` → `finalWin`.

[Источник](https://titan.live.engine.io/puffer-stacks-2/v12/)

## Движение до ввода · сравнение кадров

*Серия кадров*

От окончания первого захвата до начала второго прошло 1,73 с. При делении экрана на девять зон больше всего изменившихся пикселей оказалось внизу слева. Изменения выше порога затронули около 1,1% уменьшенного кадра. Слева и посередине показаны исходные состояния, справа изменения выделены тёплым цветом. Между захватами не подавалась команда спина, наведения или нажатия. Причину движения можно уточнить по видео.

[Два состояния до спина и карта различий · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `dbdc598ec1cd9ea975fd`

[Источник](https://titan.live.engine.io/puffer-stacks-2/v12/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `189b0287a4220b0815ba`

[Источник](https://titan.live.engine.io/puffer-stacks-2/v12/)

## После подтверждения режима · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После подтверждения режима · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `e2e9899bc5929a02fc15`

[Источник](https://titan.live.engine.io/puffer-stacks-2/v12/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 40 с от открытия. Действие на окне подтверждения отмечено около 66 с.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/95d5f0c1aeb0a552fa6a.webm)

[Источник](https://titan.live.engine.io/puffer-stacks-2/v12/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 6,2 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 2,2 с от начала аудиозаписи (-21,6 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 60–250 Гц (81% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/922813cc77b8361bc8bf.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) · `f55571a213721aa1384f`

[Источник](https://titan.live.engine.io/puffer-stacks-2/v12/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.581 с | `spin_button.webm` | — |
| 0.759 с | `reel_spin.webm` | — |
| 0.759 с | `reel_spin.webm` | — |
| 4.134 с | `reel_stop.webm` | — |

[Источник](https://titan.live.engine.io/puffer-stacks-2/v12/)

## Рисовка обложки

*Обложка*

Золотая плитка с рыбаком и удочкой на синем фоне

[Источник](https://studio.engine.io/api/asset/image/019b4a8b-e50d-758f-9423-3498fa339aa8)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v12. Адрес ведёт к фиксированному исходу 100021 в режиме bonus1Battle. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 27 · `references/replay-scenes/158/Кадры.html`

[Окно повтора · 4,33 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `bc30b1ac8d5b4de408e9`

[Окно повтора · 32,95 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `98b4614d0e507ad3a6ba`

[Окно повтора · 54,92 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `5241e4f2cc0b0745e01c`

[Окно повтора · 78,09 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `f4aba1372397e221d80d`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/1aaeeacc0bda0051b786.webm)

[Источник](https://titan.live.stake-engine.com/puffer-stacks-2/v12/?replay=true&game=019b45a2-16ad-72ec-8c73-de77fbf01f8f&version=2&mode=bonus1Battle&event=100021&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Три ярких портрета превращают высокое поле в два подводных экрана

*Кадры публичного повтора*

На высокой доске 6×9 вместо иглобрюхов видны три фигурки Billy в золотых прямоугольниках. Рыбы темнеют, лица остаются яркими. Правила на трёх раскрытых раковинах объясняют выбор доски и зачисление выплат обеих сторон при победе. Следующий экран показывает две одинаковые раскладки с синими монетами 50, жёлтыми 100 и красными морскими звёздами ×2. Между досками остаётся виден фиолетовый фон с кораллами, под ними одна инструкция PICK A SLOT. На этом выборе заканчивается первая запись, дальнейшие спины не видны.

[Кадр повтора · 38,30 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `d6eafff5be05f9ad761d`

[Кадр повтора · 48,98 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `4f630b12eb41e27e0e2c`

[Кадр повтора · 66,27 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `20d95a77b773cea8bc82`

[Кадр повтора · 78,09 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `f4aba1372397e221d80d`

[Кадр повтора · 142,83 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `9a50f0bed5eefe5b6194`

[Источник](https://titan.live.stake-engine.com/puffer-stacks-2/v12/?replay=true&game=019b45a2-16ad-72ec-8c73-de77fbf01f8f&version=2&mode=bonus1Battle&event=100021&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Второй просмотр опубликованного исхода

*Кадры публичного повтора*

Запись окна официального клиента v12. Адрес ведёт к фиксированному исходу 100021 в режиме bonus1Battle. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 46 · `references/replay-scenes/158-b/Кадры.html`

[Окно повтора · 4,00 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `ff7b12b034eeb8a0e70c`

[Окно повтора · 60,30 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `26086e65cc7bc78de39e`

[Окно повтора · 148,75 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `3658669ca7c31971c630`

[Окно повтора · 244,95 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `2285d9adcc734ecac71b`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/11e67572375abc70c24f.webm)

[Источник](https://titan.live.stake-engine.com/puffer-stacks-2/v12/?replay=true&game=019b45a2-16ad-72ec-8c73-de77fbf01f8f&version=2&mode=bonus1Battle&event=100021&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## После выбора Билли появляется между досками через красную вспышку

*Кадры публичного повтора*

После двух одинаковых сеток с голубым PICK A SLOT слева вновь стоят три маленьких карточки BATTLE, справа уже другой набор рыб. Наверху обоих полей заново показаны 0.00 и 0 FS. Между досками появляется красное свечение, затем облако с огненным ободком и крупная фигура Билли. Сначала его рот закрыт, после он широко улыбается. Лица рыб остаются видны по краям, верхние счётчики — над его головой. При переносе такой реакции проверь, сколько важных значений останется читаемым в самой широкой позе маскота.

[Кадр повтора · 124,44 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `e154e1e0307d0a271cde`

[Кадр повтора · 138,06 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `f9dcd53e17ecdd0fae5c`

[Кадр повтора · 148,75 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `3658669ca7c31971c630`

[Кадр повтора · 167,17 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `d75a22872d01c994b32b`

[Источник](https://titan.live.stake-engine.com/puffer-stacks-2/v12/?replay=true&game=019b45a2-16ad-72ec-8c73-de77fbf01f8f&version=2&mode=bonus1Battle&event=100021&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Крупный герой сжимается до медальона, который обозначает его доску

*Кадры публичного повтора*

Сначала улыбающийся Билли занимает середину обеих сеток, затем красное кольцо охватывает его фигуру. После этого между досками виден уже небольшой портрет в кольце, а на следующем кадре он прикреплён к верхнему левому углу правой доски рядом с её 0.00. Смысл перехода можно проверить, попросив назвать сторону Билли по одному кадру после того, как крупный персонаж исчезнет. Это особенно важно у двух досок с одинаковыми рыбами и рамками.

[Кадр повтора · 167,17 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `d75a22872d01c994b32b`

[Кадр повтора · 179,05 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `b1c6af5302ce38708085`

[Кадр повтора · 184,97 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `c4a7fe49fc8f973526b6`

[Кадр повтора · 196,38 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `747152530976cd58e3e1`

[Источник](https://titan.live.stake-engine.com/puffer-stacks-2/v12/?replay=true&game=019b45a2-16ad-72ec-8c73-de77fbf01f8f&version=2&mode=bonus1Battle&event=100021&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Меняется первая доска, Билли и раскладка соперника остаются на месте

*Кадры публичного повтора*

Сразу после появления круглого портрета в левой сетке видны три Билли BATTLE, на правой — только рыбы. В конце записи слева уже три золотых WILD с читаемой подписью, а рисунок рыб у соперника вплоть до последнего ряда и положение его медальона остались прежними. Обе панели всё ещё показывают 0.00 и 0 FS. Следовательно, заметное изменение клеток здесь предшествует появлению первого ненулевого счётчика; исхода состязания этот дубль ещё не показывает.

[Кадр повтора · 202,22 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `22c4447e13877e8ea78c`

[Кадр повтора · 218,22 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `4fa4bcea6d56cb1e1f74`

[Кадр повтора · 227,74 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `d2330ee578a6063b46cf`

[Кадр повтора · 244,95 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `2285d9adcc734ecac71b`

[Источник](https://titan.live.stake-engine.com/puffer-stacks-2/v12/?replay=true&game=019b45a2-16ad-72ec-8c73-de77fbf01f8f&version=2&mode=bonus1Battle&event=100021&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) · `2285d9adcc734ecac71b`

[Источник](https://titan.live.stake-engine.com/puffer-stacks-2/v12/?replay=true&game=019b45a2-16ad-72ec-8c73-de77fbf01f8f&version=2&mode=bonus1Battle&event=100021&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 26, именованных клипов — 150. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| symbol-FN.skel · activate · `Анимации.html#game=151&q=symbol-FN.skel+activate` | Длительность 2 с | Метки 0,53333 с — `detach`. Кости `ring base`, `net2`, `net1`, `ring front`. |
| transition.json · animation · `Анимации.html#game=151&q=transition.json+animation` | Последний ключ 2 с | Метки 1 с — `swap`. Кости `bone2`, `bone4`, `bone6`, `bone8`. |
| multi.skel · update · `Анимации.html#game=151&q=multi.skel+update` | Длительность 1 с | Метки 0,66667 с — `update`. Кости `body`, `T Fin2`, `R Fin2`, `R Fin3`. |
| background_base.skel · animation · `Анимации.html#game=151&q=background_base.skel+animation` | Длительность 33,33334 с | Кости `light rays1 2`, `light rays1 1`, `light rays2 1`, `light rays2 2`. |
| win_popups.skel · big_in · `Анимации.html#game=151&q=win_popups.skel+big_in` | Длительность 1,66667 с | Кости `BW_Sand`, `BW_Shell 3`, `BW_Starfish 1`, `BW_Shell 1`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=151`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Рыбы разных цветов выстраиваются в высокую решётку на открытом синем фоне. Панель со ставкой и большой стрелкой зафиксирована у нижней кромки.

На показанном экране серии обычная раскладка затемнена. Раковины собираются группами, рыба в очках находится справа, Total Win указан под полем.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/puffer-stacks-2/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/01/Puffer-Stacks-2-slot-bonus-buy-1.webp)

[Puffer Stacks 2 · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `3b18f7ed57f0785990cd`

[Источник](https://bonustiime.com/slots/all-slots/puffer-stacks-2/)

## Бонусный режим · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/01/Puffer-Stacks-2-slot-feature-star-symbol-1.webp)

[Puffer Stacks 2 · бонусный режим · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `5d93d5588cf5d8832a49`

[Источник](https://bonustiime.com/slots/all-slots/puffer-stacks-2/)

## База · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/01/Puffer-Stacks-2-slot-game-preview-1.webp)

[Puffer Stacks 2 · база · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `dc7b123fa1be6655f561`

[Источник](https://bonustiime.com/slots/all-slots/puffer-stacks-2/)

## Показатели Engine Insights

*Справка*

Оборот 3 309 887 USD · игроков 1 565 · ставок 247 662 · RTP 96.34% · дата релиза по данным Engine 2025-12-22.

[Источник](https://studio.engine.io/insights/games/titan/puffer-stacks-2?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Отдельного разбора пока нет |
| Поле, рисовка и нижняя панель | Серия кадров · Справка · Иллюстрация в правилах · Кадры публичного повтора |
| Символы и их движение | Справка · Иллюстрация в правилах · Серия кадров · Кадры публичного повтора |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора · Иллюстрация в правилах · Журнал демо · Кадры публичного повтора |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Иллюстрация в правилах · Серия кадров · Кадры демо · Кадры публичного повтора · Опубликованный кадр |
| Вход в бонус | Серия кадров · Кадры демо · Кадры публичного повтора |
| Бонусная игра | Данные публичного повтора · Иллюстрация в правилах · Кадры публичного повтора · Опубликованный кадр |
| Выход и зачисление | Иллюстрация в правилах |
| Маскот и взаимодействия | Кадры публичного повтора |
| Задний план и эффекты | Серия кадров · Кадры публичного повтора |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Запись демо · Журнал демо |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `1f97a3f7618ba985eec1`

[Engine Insights](https://studio.engine.io/insights/games/titan/puffer-stacks-2)

[Обложка издателя](https://studio.engine.io/api/asset/image/019b4a8b-e50d-758f-9423-3498fa339aa8)

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `77bdb4d0adccbf709295` | `references/observed/158/spin-d.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `5ff5e7366defc4bb2cfc` | `references/replays/151.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `16c877bc04aa70352ae7` | `references/replays/151.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `5d5e404858c52e57902d` | `references/studio-media/158-0.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `1c784683fea3f4771cf8` | `references/studio-media/rules-158-1.jpg` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `09912fbfc6401ef0df4c` | `references/studio-media/rules-158-2.jpg` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `f8616e181c3b070a9fab` | `references/studio-media/rules-158-3.jpg` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `ad11d1193759176da196` | `references/studio-media/rules-158-6.jpg` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `8ad97d71ddadfe440d54` | `references/studio-media/rules-158-7.jpg` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `2c53884d927f68e469e1` | `references/observed/158/field.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `21a05a0e5fae5a9f93e2` | `references/observed/158/feature-3.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `a476f7a7eb13dd71f731` | `references/observed/158/buy-choice.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `726d38fc40fbe16a84cd` | `references/observed/158/launch-initial.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `2f8a2a9c3f8c86cb378a` | `references/observed/158/opening.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `d44864cc00c4ee667108` | `references/observed/158/entry-1.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `426154c1cf3b1faa949b` | `references/observed/158/entry-2.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `e18acecd7795d0b3c190` | `references/observed/158/entry-3.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `6e0808fb4e50aa4a6188` | `references/observed/158/entry-4.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `84e8a1fa170061f08c98` | `references/observed/158/idle-b.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `1adc789dfb4699b37bb6` | `references/observed/158/spin-a.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `8eff0b5de02c7b7c9aad` | `references/observed/158/spin-b.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `34f09637abcb742dd425` | `references/observed/158/spin-c.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `ef96d82ce322438c5692` | `references/observed/158/base-repeat-2-1.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `aaeecadf31fc352dfbfd` | `references/observed/158/base-repeat-2-2.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `362aba08ad088a068d9e` | `references/observed/158/base-repeat-2-3.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `53d4c7b7d6140f648b7a` | `references/observed/158/base-repeat-2-4.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `0e29676eae8128d9f090` | `references/observed/158/panel-1.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `422a2ca4cbb85f2b7fb2` | `references/observed/158/feature-1.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `11e82231335051cc3b36` | `references/observed/158/feature-2.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `e8af8c60d21c578744e8` | `references/observed/158/feature-4.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `017511fae2930f2c2967` | `references/observed/158/feature-5.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `bea0a6bdb175eb31ab91` | `references/observed/158/feature-6.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `9f91a854704f2431f98e` | `references/observed/158/layout-portrait.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `bd0e604ceca19f9b61bd` | `references/observed/158/layout-landscape.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `dbdc598ec1cd9ea975fd` | `references/observed/158/idle-motion.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `189b0287a4220b0815ba` | `references/observed/158/spin-sequence.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `e2e9899bc5929a02fc15` | `references/observed/158/feature-sequence.jpg` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `95d5f0c1aeb0a552fa6a` | `references/observed/158/demo.webm` | [95d5f0c1aeb0a552fa6a.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/95d5f0c1aeb0a552fa6a.webm) |
| `922813cc77b8361bc8bf` | `references/observed/158/spin.opus` | [922813cc77b8361bc8bf.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/922813cc77b8361bc8bf.opus) |
| `f55571a213721aa1384f` | `references/observed/158/audio-levels.png` | [atlas-files-025.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-025.zip) |
| `1ad3a9beb047a5735d6e` | `references/replay-scenes/158/Кадры.html` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `bc30b1ac8d5b4de408e9` | `references/replay-scenes/158/open-0.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `98b4614d0e507ad3a6ba` | `references/replay-scenes/158/play-1.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `5241e4f2cc0b0745e01c` | `references/replay-scenes/158/play-5.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `f4aba1372397e221d80d` | `references/replay-scenes/158/play-9.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `1aaeeacc0bda0051b786` | `references/replay-scenes/158/replay.webm` | [1aaeeacc0bda0051b786.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/1aaeeacc0bda0051b786.webm) |
| `d6eafff5be05f9ad761d` | `references/replay-scenes/158/play-2.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `4f630b12eb41e27e0e2c` | `references/replay-scenes/158/play-4.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `20d95a77b773cea8bc82` | `references/replay-scenes/158/play-7.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `9a50f0bed5eefe5b6194` | `references/replay-scenes/158/play-20.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `42d9d8bf50377572491f` | `references/replay-scenes/158-b/Кадры.html` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `ff7b12b034eeb8a0e70c` | `references/replay-scenes/158-b/open-0.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `26086e65cc7bc78de39e` | `references/replay-scenes/158-b/play-7.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `3658669ca7c31971c630` | `references/replay-scenes/158-b/play-22.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `2285d9adcc734ecac71b` | `references/replay-scenes/158-b/play-39.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `11e67572375abc70c24f` | `references/replay-scenes/158-b/replay.webm` | [11e67572375abc70c24f.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/11e67572375abc70c24f.webm) |
| `e154e1e0307d0a271cde` | `references/replay-scenes/158-b/play-18.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `f9dcd53e17ecdd0fae5c` | `references/replay-scenes/158-b/play-20.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `d75a22872d01c994b32b` | `references/replay-scenes/158-b/play-25.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `b1c6af5302ce38708085` | `references/replay-scenes/158-b/play-27.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `c4a7fe49fc8f973526b6` | `references/replay-scenes/158-b/play-28.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `747152530976cd58e3e1` | `references/replay-scenes/158-b/play-30.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `22c4447e13877e8ea78c` | `references/replay-scenes/158-b/play-31.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `4fa4bcea6d56cb1e1f74` | `references/replay-scenes/158-b/play-34.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `d2330ee578a6063b46cf` | `references/replay-scenes/158-b/play-36.jpg` | [atlas-files-044.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-044.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `3b18f7ed57f0785990cd` | `references/published-scenes/titan--puffer-stacks-2-1.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `5d93d5588cf5d8832a49` | `references/published-scenes/titan--puffer-stacks-2-2.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `dc7b123fa1be6655f561` | `references/published-scenes/titan--puffer-stacks-2-3.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `1f97a3f7618ba985eec1` | `references/production/151-puffer-stacks-2.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
