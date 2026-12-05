# Dragonspire · Paperclip Gaming

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№74 среди слотов, №79 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/paperclip/dragonspire?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/paperclip/dragonspire)

## Рисовка и читаемость · Контурная иллюстрация, Объём и блики

*Опубликованный кадр*

У Dragonspire чёрные колонки обведены тонкой фигурной золотой рамой. Сокровища и каменные стены пещеры заполняют края, а в поле контраст строится на одиночных цветных камнях и свитках. Голова красного дракона поверх большого 7× занимает сразу несколько клеток и меняет обычный масштаб иконок.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `5b0ef13f74f764d8a98d`

[Источник](https://bonustiime.com/slots/all-slots/dragonspire/)

## Шкала связывает кластеры с расширенным драконом

*Справка*

На 5×5 совпадение от четырёх запускает взрыв и падение. Множитель на wild усиливает выигрыш. Один тип усиления очищает младшие символы, другой ставит wild в случайные клетки. Шкала ведёт к FS, где возможен расширенный wild с собственным коэффициентом.

[Источник](https://studio.engine.io/insights/games/paperclip/dragonspire?range=30d)

## Режимы и условия

*Справка*

Ante 3×, Bonus 100×, Special 250×, Super 500×.

[Источник](https://studio.engine.io/insights/games/paperclip/dragonspire?range=30d)

## Проверка для своего прототипа

*Гипотеза*

После удаления младших символов удержите опустевшие позиции до нового падения. В случае случайных wild, напротив, выделите появившиеся клетки до расчёта цепочки.

## Публичный повтор максимального выигрыша · BASE

*Источник повтора*

На карточке Dragonspire кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 235151 в режиме BASE, клиент v19, версия математики 1. Кнопка вернула для этого исхода максимум 10 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://paperclip.live.stake-engine.com/dragonspire/v19/?replay=true&game=019a9556-1e9f-71ed-929a-1cfd2ddf5b0d&version=1&mode=BASE&event=235151&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/dragonspire/)

## Шесть назначенных вращений и отдельное раскрытие Super

*Данные повтора*

До бонуса серия каскадов даёт 9,7×. Вход записан со шкалой 45 и шестью вращениями. Внутри серии Wild получают отдельные множители. Затем появляется событие Super ×100. Следующее раскрытие помечено как Super уже при нуле оставшихся вращений. В одной из последних комбинаций база 0,3× под множителем 100 даёт 30×. При этом выход из режима всё ещё указывает шесть вращений. Для счётчика это пример особой заключительной фазы.

Итог раунда 235151 — 10 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019a9556-1e9f-71ed-929a-1cfd2ddf5b0d/1/BASE/235151)

[Источник](https://paperclip.live.stake-engine.com/dragonspire/v19/?replay=true&game=019a9556-1e9f-71ed-929a-1cfd2ddf5b0d&version=1&mode=BASE&event=235151&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/dragonspire/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `BASE`, версия математики 1, ID исхода 235151. В ответе Engine указан множитель выплаты 10000×. Множитель стоимости режима 1×. В списке состояния 73 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 3 | Поле и особые события | `tumbleWin` | — |
| 11 | Завершение расчёта | `totalWin` | — |
| 12 | Запуск или шаг бонуса | `bonusEnter` | тип бонуса = bonus |
| 70 | Поле и особые события | `cumulativeTumbleWin` | — |
| 73 | Завершение расчёта | `finalWin` | — |

По порядку первого появления типы событий шли так: `s` → `reveal` → `tumbleWin` (19×) → `tumbleBoard` (23×) → `cumulativeTumbleWin` (8×) → `totalWin` (8×) → `bonusEnter` → `bonusReveal` (7×) → `spawnWilds` (2×) → `superActivate` → `bonusExit` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=074`

[Читать последовательность · 73 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `2f0147a29eab245945b7`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `2099bcf63587574d8cbb`

[Открыть этот повтор в официальном клиенте](https://paperclip.live.stake-engine.com/dragonspire/v19/?replay=true&game=019a9556-1e9f-71ed-929a-1cfd2ddf5b0d&version=1&mode=BASE&event=235151&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019a9556-1e9f-71ed-929a-1cfd2ddf5b0d/1/BASE/235151)

## Большой дракон и миниатюрная карта одновременно объясняют разные клетки

*Серия кадров*

В базовой сцене дракон с 100× занимает несколько клеток сразу. Когда поле освобождается, красная фигура остаётся различимой на чёрном фоне, за короной справа видны W и X. Те же две буквы отмечены на маленькой схеме слева, круг над ней показывает 0/35. После включения Extra Chance внизу видно $3 и жёлтую DISABLE. У родственной Dragonspire MatchWin на соответствующем круге предел 60 — одинаковое оформление счётчиков требует отдельной сверки правил.

[22.45–23.11 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `78519f320a7d7a97a1b6`

[7.66–7.83 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `9987c591125b63338e67`

[17.27–18.41 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `7f3e73de6737ddb7e57a`

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 23. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 2 демораунда(ов).

[Кадр сеанса · 5.81–5.84 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `9d004d4fd67bd661ec3c`

[Кадр сеанса · 12.36–13.16 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `764a92f05b89a44f2f88`

[Кадр сеанса · 17.70–18.39 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `21ddf30fa55e6171027d`

[Кадр сеанса · 21.27–21.94 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `d5e90360c435ae8f5823`

[Кадр сеанса · 22.45–23.11 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `78519f320a7d7a97a1b6`

[Кадр сеанса · 24.23–24.94 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `4f227665d2e0cdbf65fc`

[После ввода спина · 1.70–2.30 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `e6261d495a7337b7e7cd`

[После ввода спина · 3.03–3.66 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `58fc988a12fbf9423265`

[После ввода спина · 5.27–5.98 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `33de97d696127727b54e`

[После ввода спина · 7.66–7.83 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `9987c591125b63338e67`

[Кадр сеанса · 41.45–42.19 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `bd82ceb2b622661c3d27`

[Кадр сеанса · 43.25–43.94 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `18279b36d841af195331`

[Кадр сеанса · 45.62–46.39 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `3558cdc7ac81f0b61dbd`

[Кадр сеанса · 48.58–49.27 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `96476bb931240207ee76`

[Кадр сеанса · 50.36–51.00 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `6dd84cfbcd2e8fee3485`

[Кадр сеанса · 55.28–56.50 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `a3cb3ed5ef5c8b5a04d0`

[Кадр сеанса · 57.58–58.25 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `613bbf5e9bc7175f45d3`

[После подтверждения в демо · 0.52–1.22 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `a2dddde0ca8732d5c3e6`

[После подтверждения в демо · 2.88–3.56 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `aa70b8b57e64c44d1ae3`

[После подтверждения в демо · 6.62–7.72 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `fc7fc0b93282c0742e93`

[После подтверждения в демо · 10.59–11.30 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `b74b333e56a07bdc139c`

[После подтверждения в демо · 14.16–14.75 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `9a81a3a589001cfea69b`

[После подтверждения в демо · 17.27–18.41 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `7f3e73de6737ddb7e57a`

[Источник](https://paperclip.live.engine.io/dragonspire/v19/)

## Компоновка интерфейса при смене ориентации

*Серия кадров*

В завершение того же демосеанса окно браузера последовательно изменено до 390×844 и 844×390. Кадры позволяют сравнить область поля, размер кнопок и положение панели в состоянии, в котором находилась игра. Ввод с сенсорного экрана в этом сеансе не проверялся.

[Портретное окно · 390×844 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `daf168b05675a851c069`

[Альбомное окно · 844×390 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `234e39e928da64c4f908`

[Источник](https://paperclip.live.engine.io/dragonspire/v19/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `s` → `reveal` → `finalWin`.
- Ответ 2, нулевая выплата. `s` → `reveal` → `finalWin`.

[Источник](https://paperclip.live.engine.io/dragonspire/v19/)

## Движение до ввода · сравнение кадров

*Серия кадров*

От окончания первого захвата до начала второго прошло 1,12 с. При делении экрана на девять зон больше всего изменившихся пикселей оказалось внизу слева. Изменения выше порога затронули около 4,2% уменьшенного кадра. Слева и посередине показаны исходные состояния, справа изменения выделены тёплым цветом. Между захватами не подавалась команда спина, наведения или нажатия. Причину движения можно уточнить по видео.

[Два состояния до спина и карта различий · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `8b7b86d8d47c9cd28381`

[Источник](https://paperclip.live.engine.io/dragonspire/v19/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `7c9e7f1870eab50e6ddc`

[Источник](https://paperclip.live.engine.io/dragonspire/v19/)

## После подтверждения режима · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После подтверждения режима · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `3dc4aa16d98f26da2610`

[Источник](https://paperclip.live.engine.io/dragonspire/v19/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 32 с от открытия. Действие на окне подтверждения отмечено около 60 с.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/3f467002533f4311f834.webm)

[Источник](https://paperclip.live.engine.io/dragonspire/v19/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 6,2 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 0,9 с от начала аудиозаписи (-28,7 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 60–250 Гц (72% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/ffc1b5146e26be4b8de0.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) · `dc1f818726e27b27408d`

[Источник](https://paperclip.live.engine.io/dragonspire/v19/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.563 с | `ds_sounds.ogg` | ds_spin_start |
| 3.081 с | `ds_sounds.ogg` | ds_powerup_appear |
| 4.208 с | `ds_sounds.ogg` | ds_powerup_appear |

[Источник](https://paperclip.live.engine.io/dragonspire/v19/assets/ds_sounds.json)

## Рисовка обложки

*Обложка*

Оранжевый дракон внутри золотой рамки

[Источник](https://studio.engine.io/api/asset/image/019b2729-24e9-72b1-adee-0382d34c6afc)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v19. Адрес ведёт к фиксированному исходу 235151 в режиме BASE. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 40 · `references/replay-scenes/079/Кадры.html`

[Окно повтора · 3,81 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `2d4fe83c5b5463e225fb`

[Окно повтора · 67,19 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `0d37af41fba222be37be`

[Окно повтора · 165,81 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `ed4f132150ab1d2a7ddd`

[Окно повтора · 254,84 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `92f0f6b7b37ae2419739`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/be87d93ac22474ec7495.webm)

[Источник](https://paperclip.live.stake-engine.com/dragonspire/v19/?replay=true&game=019a9556-1e9f-71ed-929a-1cfd2ddf5b0d&version=1&mode=BASE&event=235151&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Дракон на шкале отмечает продвижение каскада

*Кадры публичного повтора*

В начале под золотой рамой лежит ряд из четырёх корон, а сумма 0.50 выделяет именно группу фиолетовых завитков над ними. Пока освобождаются клетки, золотая голова дракона обходит правую часть круглой шкалы слева. Там уже 15/35, в нижней панели WIN $4.60. На миниатюре рядом W и крестик продолжают обозначать конкретные позиции большого поля.

[Кадр повтора · 54,12 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `17387a8a34ba7293452f`

[Кадр повтора · 73,72 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `979b3f7b328ba2533b33`

[Кадр повтора · 107,69 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `e64d42d32b39fc7e69a7`

[Источник](https://paperclip.live.stake-engine.com/dragonspire/v19/?replay=true&game=019a9556-1e9f-71ed-929a-1cfd2ddf5b0d&version=1&mode=BASE&event=235151&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Золото остаётся на месте ушедшего символа

*Кадры публичного повтора*

Голубые капли внизу справа и вертикальная группа свитков получают свои суммы по очереди. После них через поле движутся золотые искры. Когда столбцы почти пусты, в четвёртом остаётся чёткий золотой крест, а вверху второго проступает W. На соседней миниатюре те же метки сохраняют координаты, по ним можно следить за накоплением, пока новые рисунки ещё падают.

[Кадр повтора · 158,62 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `d9a38593dd53d1be03c2`

[Кадр повтора · 171,70 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `ce3ed3d2101352d183aa`

[Кадр повтора · 185,36 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `f76f48a471a5ea350e11`

[Кадр повтора · 210,88 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `8c9869842fc709231727`

[Источник](https://paperclip.live.stake-engine.com/dragonspire/v19/?replay=true&game=019a9556-1e9f-71ed-929a-1cfd2ddf5b0d&version=1&mode=BASE&event=235151&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) · `dd71098416f03eb327a2`

[Источник](https://paperclip.live.stake-engine.com/dragonspire/v19/?replay=true&game=019a9556-1e9f-71ed-929a-1cfd2ddf5b0d&version=1&mode=BASE&event=235151&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 4, именованных клипов — 157. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| ds_screens.skel · epicwin · `Анимации.html#game=074&q=ds_screens.skel+epicwin` | Длительность 6,2 с | Метки 0,43333 с — `big` / 1,6 с — `super` / 2,93333 с — `mega` / 4,26667 с — `epic`. Кости `big_win_text`, `big_win_coin`, `big_win_holder`, `big_win_coin_1`. |
| ds_reelhouse.skel · 27_super_multiplier · `Анимации.html#game=074&q=ds_reelhouse.skel+27_super_multiplier` | Длительность 11,5 с | Метки 1 с — `update_multiplier` / 1,36667 с — `update_multiplier` / 1,93333 с — `update_multiplier` / … / 9,93333 с — `shake`. Кости `ui_side_dragon_circle`, `slot_meter_text`, `Layer 57 copy`, `radial4`. |
| ds_background.skel · 0_base_enter · `Анимации.html#game=074&q=ds_background.skel+0_base_enter` | Длительность 0,66667 с | Кости `bone6`, `bone8`, `bone5`, `leaf`. |
| ds_symbols.skel · h1_land · `Анимации.html#game=074&q=ds_symbols.skel+h1_land` | Длительность 0,5 с | Кости `p3`, `p4`, `p5`, `p6`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=074`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Дракон в центре перекрывает сразу несколько ячеек и несёт 100×. Круглый индикатор 0/35 стоит отдельно слева от поля.

Три карты объясняют три разных объекта: Bonus Meter, большой символ Dragon’s Call и Powerups на маленькой схеме доски.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/dragonspire/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/01/Dragonspire-slot-feature-dragons-call-1.webp)

[Dragonspire · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `5b0ef13f74f764d8a98d`

[Источник](https://bonustiime.com/slots/all-slots/dragonspire/)

## База · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/01/Dragonspire-slot-game-preview.webp)

[Dragonspire · база · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `64098b82b3ae3d7e55cb`

[Источник](https://bonustiime.com/slots/all-slots/dragonspire/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/01/Dragonspire-slot-intro-screen.webp)

[Dragonspire · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `d90196c5a0337e9d2792`

[Источник](https://bonustiime.com/slots/all-slots/dragonspire/)

## Задний план и оформление поля · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `ds_reelhouse.skel`, `ds_reelhouse.atlas`, `ds_background.skel`, `ds_background.atlas`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/dragonspire/v19/assets/index-BqeuDcc5.js)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `ds_symbols.skel`, `ds_symbols.atlas`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/dragonspire/v19/assets/index-BqeuDcc5.js)

## Звуки и музыка · карта клиента

*Настройки клиента*

Имена взяты из звуковой карты этой версии. Они позволяют найти дорожки остановки, расчёта или перехода. Синхронность с жестом и слышимая громкость требуют записи.

| Группа | Идентификаторы |
|---|---|
| Посадка и остановки | `ds_reel_stop_1`, `ds_reel_stop_2`, `ds_reel_stop_3`, `ds_reel_stop_4`, `ds_reel_stop_5` |
| Выигрыш и счёт | `ds_bigwin`, `ds_bonus_win`, `ds_epicwin`, `ds_high_symbol_win`, `ds_low_symbol_win`, `ds_maxwin`, `ds_megawin`, `ds_superwin` |
| Бонус | `ds_bonus_bgm`, `ds_bonus_win`, `ds_fs_bonus_intro`, `ds_fs_outro` |
| scene | `ds_base_bgm`, `ds_bonus_bgm`, `ds_super_bgm` |
| mechanic | `ds_multiplier_reveal_start`, `ds_multiplier_reveal_tick` |

[Источник](https://paperclip.live.engine.io/dragonspire/v19/assets/ds_sounds.json)

## Скелетная анимация · длительности клипов

*Настройки клиента*

Риг `ds_screens.skel`, версия формата Spine 4.2.43, костей: 205. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| 5fs | 0.000 с |
| 6fs | 0.000 с |
| bigwin | 2.167 с |
| bonus_intro | 1.100 с |
| bonus_outro | 0.567 с |
| epicwin | 6.200 с |
| maxwin | 8.067 с |
| megawin | 5.100 с |
| smallwin | 1.767 с |
| superwin | 3.533 с |
| total_win_end | 1.900 с |
| total_win_idle | 2.000 с |
| total_win_start | 0.967 с |

[Источник](https://paperclip.live.engine.io/dragonspire/v19/assets/ds_screens.skel)

## Задний план и оформление поля · длительности клипов

*Настройки клиента*

Риг `ds_background.skel`, версия формата Spine 4.2.43, костей: 117. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| 0_base_enter | 0.667 с |
| 0_base_idle | 20.000 с |
| 0_bonus_enter | 0.667 с |
| 0_bonus_idle | 20.000 с |
| 1_zoom_in | 1.667 с |
| 1_zoom_out | 1.667 с |
| 3_shake | 0.333 с |

[Источник](https://paperclip.live.engine.io/dragonspire/v19/assets/ds_background.skel)

## Символы, эффекты и движение · длительности клипов

*Настройки клиента*

Риг `ds_symbols.skel`, версия формата Spine 4.2.43, костей: 153. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| 0_0 | 0.000 с |
| 0_1 | 0.000 с |
| 0_2 | 0.000 с |
| 0_3 | 0.000 с |
| 0_4 | 0.000 с |
| 1_0 | 0.000 с |
| 1_1 | 0.000 с |
| 1_2 | 0.000 с |
| 1_3 | 0.000 с |
| 1_4 | 0.000 с |
| 2_0 | 0.000 с |
| 2_1 | 0.000 с |
| 2_2 | 0.000 с |
| 2_3 | 0.000 с |
| 2_4 | 0.000 с |
| 3_0 | 0.000 с |
| 3_1 | 0.000 с |
| 3_2 | 0.000 с |
| 3_3 | 0.000 с |
| 3_4 | 0.000 с |
| 4_0 | 0.000 с |
| 4_1 | 0.000 с |
| 4_2 | 0.000 с |
| 4_3 | 0.000 с |
| 4_4 | 0.000 с |
| dissolve | 0.533 с |
| h1_land | 0.500 с |
| h1_static | 0.000 с |
| h1_win | 0.667 с |
| h2_static | 0.000 с |
| h2_win | 0.667 с |
| h3_static | 0.000 с |
| h3_win | 0.667 с |
| h4_static | 0.000 с |
| h4_win | 0.667 с |
| l1_static | 0.000 с |
| l1_win | 0.667 с |
| l2_static | 0.000 с |
| l2_win | 0.667 с |
| l3_static | 0.000 с |
| l3_win | 0.667 с |
| l4_static | 0.000 с |
| l4_win | 0.667 с |
| mobile_0_0 | 0.000 с |
| mobile_0_1 | 0.000 с |
| mobile_0_2 | 0.000 с |
| mobile_0_3 | 0.000 с |
| mobile_0_4 | 0.000 с |
| mobile_1_0 | 0.000 с |
| mobile_1_1 | 0.000 с |
| mobile_1_2 | 0.000 с |
| mobile_1_3 | 0.000 с |
| mobile_1_4 | 0.000 с |
| mobile_2_0 | 0.000 с |
| mobile_2_1 | 0.000 с |
| mobile_2_2 | 0.000 с |
| mobile_2_3 | 0.000 с |
| mobile_2_4 | 0.000 с |
| mobile_3_0 | 0.000 с |
| mobile_3_1 | 0.000 с |
| mobile_3_2 | 0.000 с |
| mobile_3_3 | 0.000 с |
| mobile_3_4 | 0.000 с |
| mobile_4_0 | 0.000 с |
| mobile_4_1 | 0.000 с |
| mobile_4_2 | 0.000 с |
| mobile_4_3 | 0.000 с |
| mobile_4_4 | 0.000 с |
| wild_expanded | 0.000 с |
| wild_land | 0.533 с |
| wild_spawn | 1.233 с |
| wild_static | 0.000 с |
| wild_win | 1.467 с |

[Источник](https://paperclip.live.engine.io/dragonspire/v19/assets/ds_symbols.skel)

## Показатели Engine Insights

*Справка*

Оборот 7 334 265 USD · игроков 17 390 · ставок 8 123 672 · RTP 96.00% · дата релиза по данным Engine 2025-12-28.

[Источник](https://studio.engine.io/insights/games/paperclip/dragonspire?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Опубликованный кадр · Серия кадров · Настройки клиента |
| Символы и их движение | Данные повтора · Серия кадров · Кадры публичного повтора · Настройки клиента |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора · Журнал демо |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка · Кадры демо · Опубликованный кадр |
| Вход в бонус | Кадры демо |
| Бонусная игра | Данные публичного повтора |
| Выход и зачисление | Отдельного разбора пока нет |
| Маскот и взаимодействия | Отдельного разбора пока нет |
| Задний план и эффекты | Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Запись демо · Журнал демо · Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `062d501a9992ec12e1b0`

[Engine Insights](https://studio.engine.io/insights/games/paperclip/dragonspire)

[Обложка издателя](https://studio.engine.io/api/asset/image/019b2729-24e9-72b1-adee-0382d34c6afc)

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `5b0ef13f74f764d8a98d` | `references/published-scenes/paperclip--dragonspire-1.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `2f0147a29eab245945b7` | `references/replays/074.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `2099bcf63587574d8cbb` | `references/replays/074.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `78519f320a7d7a97a1b6` | `references/observed/079/field.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `9987c591125b63338e67` | `references/observed/079/spin-d.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `7f3e73de6737ddb7e57a` | `references/observed/079/feature-6.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `9d004d4fd67bd661ec3c` | `references/observed/079/launch-initial.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `764a92f05b89a44f2f88` | `references/observed/079/opening.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `21ddf30fa55e6171027d` | `references/observed/079/entry-1.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `d5e90360c435ae8f5823` | `references/observed/079/entry-2.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `4f227665d2e0cdbf65fc` | `references/observed/079/idle-b.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `e6261d495a7337b7e7cd` | `references/observed/079/spin-a.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `58fc988a12fbf9423265` | `references/observed/079/spin-b.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `33de97d696127727b54e` | `references/observed/079/spin-c.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `bd82ceb2b622661c3d27` | `references/observed/079/base-repeat-2-1.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `18279b36d841af195331` | `references/observed/079/base-repeat-2-2.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `3558cdc7ac81f0b61dbd` | `references/observed/079/base-repeat-2-3.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `96476bb931240207ee76` | `references/observed/079/base-repeat-2-4.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `6dd84cfbcd2e8fee3485` | `references/observed/079/controls-attempt.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `a3cb3ed5ef5c8b5a04d0` | `references/observed/079/panel-1.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `613bbf5e9bc7175f45d3` | `references/observed/079/buy-choice.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `a2dddde0ca8732d5c3e6` | `references/observed/079/feature-1.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `aa70b8b57e64c44d1ae3` | `references/observed/079/feature-2.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `fc7fc0b93282c0742e93` | `references/observed/079/feature-3.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `b74b333e56a07bdc139c` | `references/observed/079/feature-4.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `9a81a3a589001cfea69b` | `references/observed/079/feature-5.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `daf168b05675a851c069` | `references/observed/079/layout-portrait.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `234e39e928da64c4f908` | `references/observed/079/layout-landscape.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `8b7b86d8d47c9cd28381` | `references/observed/079/idle-motion.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `7c9e7f1870eab50e6ddc` | `references/observed/079/spin-sequence.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `3dc4aa16d98f26da2610` | `references/observed/079/feature-sequence.jpg` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `3f467002533f4311f834` | `references/observed/079/demo.webm` | [3f467002533f4311f834.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/3f467002533f4311f834.webm) |
| `ffc1b5146e26be4b8de0` | `references/observed/079/spin.opus` | [ffc1b5146e26be4b8de0.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/ffc1b5146e26be4b8de0.opus) |
| `dc1f818726e27b27408d` | `references/observed/079/audio-levels.png` | [atlas-files-015.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-015.zip) |
| `9b8840608da8157e8f94` | `references/replay-scenes/079/Кадры.html` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `2d4fe83c5b5463e225fb` | `references/replay-scenes/079/open-0.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `0d37af41fba222be37be` | `references/replay-scenes/079/play-5.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `ed4f132150ab1d2a7ddd` | `references/replay-scenes/079/play-19.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `92f0f6b7b37ae2419739` | `references/replay-scenes/079/play-33.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `be87d93ac22474ec7495` | `references/replay-scenes/079/replay.webm` | [be87d93ac22474ec7495.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/be87d93ac22474ec7495.webm) |
| `17387a8a34ba7293452f` | `references/replay-scenes/079/play-3.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `979b3f7b328ba2533b33` | `references/replay-scenes/079/play-6.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `e64d42d32b39fc7e69a7` | `references/replay-scenes/079/play-11.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `d9a38593dd53d1be03c2` | `references/replay-scenes/079/play-18.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `ce3ed3d2101352d183aa` | `references/replay-scenes/079/play-20.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `f76f48a471a5ea350e11` | `references/replay-scenes/079/play-22.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `8c9869842fc709231727` | `references/replay-scenes/079/play-26.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `dd71098416f03eb327a2` | `references/replay-scenes/079/play-27.jpg` | [atlas-files-040.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-040.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `64098b82b3ae3d7e55cb` | `references/published-scenes/paperclip--dragonspire-2.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `d90196c5a0337e9d2792` | `references/published-scenes/paperclip--dragonspire-3.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `062d501a9992ec12e1b0` | `references/production/074-dragonspire.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
