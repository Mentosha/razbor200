# Hot Tub Kuck · Donut Gaming

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№157 среди слотов, №164 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/donut-gaming/hot-tub-kuck?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/donut-gaming/hot-tub-kuck)

## Рисовка и читаемость · Объём и блики, Контурная иллюстрация

*Серия кадров*

Уточка с большими глазами, полотенце и надувной фламинго отбрасывают тени на тёмную сетку, похожую на перфорированный экран. Вода и пальмы позади переданы мягкими голубыми и фиолетовыми бликами. Зелёный знак FS, напротив, окружён острым чёрным контуром-звездой.

[Тёплый круг бассейна не перекрывает тёмную сетку · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `0382d38724d0aceb9b5a`

[Источник](https://donut-gaming.live.engine.io/hot-tub-kuck/v10/)

## Рекламная перебивка объявляет бонус

*Настройки клиента*

Экран подан как прямая трансляция. Вход во фриспины оформлен под спонсорскую рекламу с названием яруса. Функция WATER превращает минимум три обычных символа в wild, PHOTO меняет все обычные символы, FEET удваивает клеточные множители до ×4096 без перемещения символов.

[Источник](https://donut-gaming.live.engine.io/hot-tub-kuck/v10/runtime/main-xB0pw9Sw.js)

## Проверка для своего прототипа

*Гипотеза*

Сравни PHOTO и FEET на одной раскладке. Для удвоения оставь силуэты на месте и меняй только цифры; для пересъёмки, наоборот, дай увидеть смену обычных символов за рамкой сохраняющихся клеток.

[Источник](https://donut-gaming.live.engine.io/hot-tub-kuck/v10/runtime/main-xB0pw9Sw.js)

## Рамка камеры превращает портрет в интерфейс · иллюстрация издателя

*Обложка*

На почти чёрно-белом изображении бассейна зелёные уголки захватывают именно лицо героини. В цвете сохранены волосы, кожа и отдельные детали купальника. Это графическое обещание темы съёмки, а длительность и поведение любой рамки в игре требуют записи.

[Опубликованная иллюстрация · Engine Insights · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `673d9b2af559b4db663e`

[Источник](https://studio.engine.io/api/asset/image/01a214ef-037b-7cc1-9270-d9e8d670bd8c)

## Плашка Super объясняет, что вы включаете повторяемый режим

*Серия кадров*

В меню Hot Tub Kuck картинка SUPER BONUS — четыре зелёных FS в сетке 2×2. После выбора похожую картинку повторяет одна центральная карточка. При $1 она показывает цену $300, десять вращений, начальное ×2 на каждой клетке и условие работы до отключения. Добавочные два вращения за три скаттера и предел +8 указаны здесь же. Кадры заканчиваются на CONFIRM, поэтому покупку и показ самой серии устанавливают отдельно.

[68.20–69.89 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `ea5b04577b210f520d51`

[19.14–20.36 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `768787f86ad2846e20c2`

[Источник](https://donut-gaming.live.engine.io/hot-tub-kuck/v10/)

## Тёплый круг бассейна не перекрывает тёмную сетку

*Серия кадров*

Справа от компактной сетки сидит персонаж в розовом надувном круге. Слева от поля размещены название и кнопка бонуса, под ними баланс. На промежуточном кадре часть клеток превратилась в вертикальные шлейфы, а фигура и круг остались резкими. После такого решения на узком экране стоит сравнить, остаётся ли видимым правый край поля на фоне светлой воды.

[22.47–23.61 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `0382d38724d0aceb9b5a`

[3.59–4.78 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `091d7da3aa1787c9a5c1`

[11.77–12.56 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `4c9fe680908134d905a8`

[Источник](https://donut-gaming.live.engine.io/hot-tub-kuck/v10/)

## У реакции персонажа есть отдельный от остановок звуковой вызов

*Журнал демо*

После последнего из пяти вызовов lured_reel_stop клиент Hot Tub Kuck через 1,992 с запустил wild_fall, затем ещё через 2,849 с — girl_laugh. Позже в том же сеансе girl_laugh зарегистрирован дважды. При проверке озвучки своего героя прослушай короткое окно после посадки wild и длинное ожидание в базе. Так можно оценить, сохраняет ли повторяющаяся реплика значение при разных соседних звуках. Журнал отмечает вызовы AudioBufferSourceNode.start по часам страницы. Для измерения слышимого начала и оценки громкости нужен звуковой сигнал.

[Журнал вызовов звуковых файлов с относительным временем · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) · `853cb017f4fb10879c85`

[Источник](https://donut-gaming.live.engine.io/hot-tub-kuck/v10/)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 25. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 1 демораунда(ов).

[Кадр сеанса · 12.78–13.02 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `49e533f06cad29281346`

[Кадр сеанса · 15.23–15.44 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `03669e965d5f2ef50143`

[Кадр сеанса · 19.91–21.09 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `794b86492351a5070789`

[Кадр сеанса · 22.47–23.61 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `0382d38724d0aceb9b5a`

[Кадр сеанса · 25.92–27.06 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `7044e4c3304e038d92b0`

[Кадр сеанса · 30.75–31.81 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `0bca55de3e880ff05e6f`

[После ввода спина · 1.62–2.86 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `b0e7a3129710eddc91e1`

[После ввода спина · 3.59–4.78 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `091d7da3aa1787c9a5c1`

[После ввода спина · 6.61–7.70 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `18c588870333f7c5e6dd`

[После ввода спина · 11.77–12.56 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `4c9fe680908134d905a8`

[Кадр сеанса · 47.45–48.67 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `7736fd05739d364343db`

[Кадр сеанса · 53.23–54.58 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `8e878c01c1f481ea1ab4`

[Кадр сеанса · 61.58–62.86 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `2424746e5a7ea76bb868`

[Кадр сеанса · 68.20–69.89 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `ea5b04577b210f520d51`

[Кадр сеанса · 73.52–74.78 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `08f4e298a63c84cb241e`

[После подтверждения в демо · 0.67–1.88 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `e7f281684efc4d6e8483`

[После подтверждения в демо · 3.61–4.83 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `c046406bccdac7fa7f8b`

[После подтверждения в демо · 7.27–8.45 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `636eeeff3fcd3ec35645`

[После подтверждения в демо · 11.27–12.05 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `062181491750bbef8504`

[После подтверждения в демо · 15.42–16.14 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `99cf966e332603b53090`

[После подтверждения в демо · 19.14–20.36 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `768787f86ad2846e20c2`

[После подтверждения в демо · 25.55–26.27 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `cf068803375b918c9d44`

[После подтверждения в демо · 30.27–30.94 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `b293e992b585a811d2ea`

[После подтверждения в демо · 35.06–36.86 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `b65b9756f943be6de911`

[После подтверждения в демо · 40.58–41.61 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `979bfda493524992ae0a`

[Источник](https://donut-gaming.live.engine.io/hot-tub-kuck/v10/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `cellMultiplierUpdate_max` → `storageUpdate_featureQueue` → `reveal` → `finalWin`.

[Источник](https://donut-gaming.live.engine.io/hot-tub-kuck/v10/)

## Движение до ввода · сравнение кадров

*Серия кадров*

От окончания первого захвата до начала второго прошло 2,31 с. При делении экрана на девять зон больше всего изменившихся пикселей оказалось внизу справа. Изменения выше порога затронули около 19,3% уменьшенного кадра. Слева и посередине показаны исходные состояния, справа изменения выделены тёплым цветом. Между захватами не подавалась команда спина, наведения или нажатия. Причину движения можно уточнить по видео.

[Два состояния до спина и карта различий · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `0fb5c2e86d85adf08324`

[Источник](https://donut-gaming.live.engine.io/hot-tub-kuck/v10/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `d6ad61dd04f24e7a0b58`

[Источник](https://donut-gaming.live.engine.io/hot-tub-kuck/v10/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 32 с от открытия. Действие на окне подтверждения отмечено около 79 с.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/b44d35205d59c9809188.webm)

[Источник](https://donut-gaming.live.engine.io/hot-tub-kuck/v10/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 5,9 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 0,0 с от начала аудиозаписи (-19,4 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 250–1200 Гц (64% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/b7b28b531b0f027935a9.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `ba40732bf7e6b81421e4`

[Источник](https://donut-gaming.live.engine.io/hot-tub-kuck/v10/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.004 с | `sfx.ogg` | — |

[Источник](https://donut-gaming.live.engine.io/hot-tub-kuck/v10/)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 22, именованных клипов — 371. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| transition.skel · transition_in · `Анимации.html#game=157&q=transition.skel+transition_in` | Длительность 1,04 с | Кости `content`, `top_slide`, `bot_slide`, `title`. |
| k_hostess.skel · character_win · `Анимации.html#game=157&q=k_hostess.skel+character_win` | Длительность 2,6 с | Кости `arm_l_upper`, `arm_l_fore`, `arm_l_hand`, `body`. |
| k_symbols.skel · H1_win · `Анимации.html#game=157&q=k_symbols.skel+H1_win` | Длительность 0,9 с | Кости `H1/main`, `H1/frame`, `H1/pupil_l`, `H1/pupil_r`. |
| background.skel · main_idle · `Анимации.html#game=157&q=background.skel+main_idle` | Длительность 16 с | Кости `main/main`. |
| k_logo.skel · logo_land · `Анимации.html#game=157&q=k_logo.skel+logo_land` | Длительность 1,08 с | Кости `h`, `donut`, `t_hot`, `t_tub`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=157`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Надувные круги, мячи и предметы для бассейна лежат на тёмном поле. Персонаж сидит справа в ванне, а панели слева напоминают сообщения.

На заставке три зоны подписаны Cheatcode Bonus, Random Features и Max Win. В меню FS-значки сгруппированы по-разному для обычного и усиленного входа.

Опубликованные изображения самой игры из галереи BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны. Текущий ранг сверяется отдельно в Engine Insights.

[Источник](https://bonustiime.com/slots/all-slots/hot-tub-kuck/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/12/donutgaming-hot-tub-kuck-slot-game-preview.webp)

[Hot Tub Kuck · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `47b1eab64a126e138b50`

[Источник](https://bonustiime.com/slots/all-slots/hot-tub-kuck/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/12/donutgaming-hot-tub-kuck-bonus-buy.webp)

[Hot Tub Kuck · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `6c00a329f0c0499635bd`

[Источник](https://bonustiime.com/slots/all-slots/hot-tub-kuck/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/12/donutgaming-hot-tub-kuck-intro-screen.webp)

[Hot Tub Kuck · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `6813d111bd7311eb8d1d`

[Источник](https://bonustiime.com/slots/all-slots/hot-tub-kuck/)

## Выигрышные экраны и счёт · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `totalWin.atlas`, `totalWin.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://donut-gaming.live.engine.io/hot-tub-kuck/v10/runtime/index-CJ9Ky9tA.js)

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `transition.atlas`, `transition.skel`, `donut-intro.mp4`, `donut-intro.ogg`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://donut-gaming.live.engine.io/hot-tub-kuck/v10/runtime/index-CJ9Ky9tA.js)

## Задний план и оформление поля · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `background.atlas`, `background.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://donut-gaming.live.engine.io/hot-tub-kuck/v10/runtime/index-CJ9Ky9tA.js)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `k_symbols.atlas`, `k_symbols.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://donut-gaming.live.engine.io/hot-tub-kuck/v10/runtime/index-CJ9Ky9tA.js)

## Символы, эффекты и движение · длительности клипов

*Настройки клиента*

Риг `k_symbols.skel`, версия формата Spine 4.2.43, костей: 137. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| H1_setup | 0.000 с |
| H1_idle | 4.200 с |
| H1_land | 0.420 с |
| H1_win | 0.900 с |
| H1_explode | 0.310 с |
| H1_burn | 0.480 с |
| H1_pop | 0.400 с |
| H2_setup | 0.000 с |
| H2_idle | 4.200 с |
| H2_land | 0.420 с |
| H2_win | 0.900 с |
| H2_explode | 0.310 с |
| H2_burn | 0.480 с |
| H2_pop | 0.400 с |
| H3_setup | 0.000 с |
| H3_idle | 4.200 с |
| H3_land | 0.420 с |
| H3_win | 0.900 с |
| H3_explode | 0.310 с |
| H3_burn | 0.480 с |
| H3_pop | 0.400 с |
| H4_setup | 0.000 с |
| H4_idle | 4.200 с |
| H4_land | 0.420 с |
| H4_win | 0.900 с |
| H4_explode | 0.310 с |
| H4_burn | 0.480 с |
| H4_pop | 0.400 с |
| L1_setup | 0.000 с |
| L1_idle | 4.200 с |
| L1_land | 0.420 с |
| L1_win | 0.900 с |
| L1_explode | 0.310 с |
| L1_burn | 0.480 с |
| L1_pop | 0.400 с |
| L2_setup | 0.000 с |
| L2_idle | 4.200 с |
| L2_land | 0.420 с |
| L2_win | 0.900 с |
| L2_explode | 0.310 с |
| L2_burn | 0.480 с |
| L2_pop | 0.400 с |
| L3_setup | 0.000 с |
| L3_idle | 4.200 с |
| L3_land | 0.420 с |
| L3_win | 0.900 с |
| L3_explode | 0.310 с |
| L3_burn | 0.480 с |
| L3_pop | 0.400 с |
| L4_setup | 0.000 с |
| L4_idle | 4.200 с |
| L4_land | 0.420 с |
| L4_win | 0.900 с |
| L4_explode | 0.310 с |
| L4_burn | 0.480 с |
| L4_pop | 0.400 с |
| W_setup | 0.000 с |
| W_idle | 4.200 с |
| W_land | 0.420 с |
| W_win | 0.900 с |
| W_explode | 0.310 с |
| W_burn | 0.480 с |
| W_pop | 0.400 с |
| SA_setup | 0.000 с |
| SA_idle | 4.200 с |
| SA_land | 0.470 с |
| SA_win | 0.900 с |
| SA_explode | 0.310 с |
| SA_burn | 0.480 с |
| SA_pop | 0.400 с |
| SA_tease | 0.600 с |
| SA_trigger | 0.570 с |
| SA_active | 1.000 с |
| SS_setup | 0.000 с |
| SS_idle | 4.200 с |
| SS_land | 0.470 с |
| SS_win | 0.900 с |
| SS_explode | 0.310 с |
| SS_burn | 0.480 с |
| SS_pop | 0.400 с |
| SS_tease | 0.600 с |
| SS_trigger | 0.570 с |
| SS_active | 1.000 с |
| H1_snap | 0.310 с |
| H2_snap | 0.310 с |
| H3_snap | 0.310 с |
| H4_snap | 0.310 с |
| L1_snap | 0.310 с |
| L2_snap | 0.310 с |
| L3_snap | 0.310 с |
| L4_snap | 0.310 с |
| W_snap | 0.310 с |
| SA_snap | 0.310 с |
| SS_snap | 0.310 с |

[Источник](https://donut-gaming.live.engine.io/hot-tub-kuck/v10/assets/families/k_symbols/k_symbols.skel)

## Задний план и оформление поля · длительности клипов

*Настройки клиента*

Риг `background.skel`, версия формата Spine 4.2.43, костей: 5. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| main_setup | 0.000 с |
| main_idle | 16.000 с |
| main_in | 1.200 с |
| main_out | 1.200 с |
| bonus_setup | 0.000 с |
| bonus_idle | 16.000 с |
| bonus_in | 1.200 с |
| bonus_out | 1.200 с |
| super_setup | 0.000 с |
| super_idle | 16.000 с |
| super_in | 1.200 с |
| super_out | 1.200 с |
| hidden_setup | 0.000 с |
| hidden_idle | 16.000 с |
| hidden_in | 1.200 с |
| hidden_out | 1.200 с |

[Источник](https://donut-gaming.live.engine.io/hot-tub-kuck/v10/assets/families/background/background.skel)

## Вход, выход и бонусная сцена · длительности клипов

*Настройки клиента*

Риг `transition.skel`, версия формата Spine 4.2.43, костей: 23. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| transition_in | 1.040 с |
| transition_idle | 4.000 с |
| transition_press | 0.300 с |
| transition_out | 0.940 с |

[Источник](https://donut-gaming.live.engine.io/hot-tub-kuck/v10/assets/families/transition/transition.skel)

## Показатели Engine Insights

*Справка*

Оборот 3 131 357 USD · игроков 10 698 · ставок 904 743 · RTP 96.70% · дата релиза по данным Engine 2026-12-03.

[Источник](https://studio.engine.io/insights/games/donut-gaming/hot-tub-kuck?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Серия кадров · Опубликованный кадр · Настройки клиента |
| Символы и их движение | Журнал демо · Настройки клиента |
| Выигрыш и крупные суммы | Журнал демо · Настройки клиента |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Серия кадров · Опубликованный кадр |
| Вход в бонус | Настройки клиента |
| Бонусная игра | Настройки клиента |
| Выход и зачисление | Настройки клиента |
| Маскот и взаимодействия | Серия кадров · Журнал демо |
| Задний план и эффекты | Серия кадров · Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Журнал демо · Запись демо |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `21349a00deab9cc3ca57`

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `0382d38724d0aceb9b5a` | `references/observed/164/field.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `673d9b2af559b4db663e` | `references/studio-media/164-0.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `ea5b04577b210f520d51` | `references/observed/164/panel-4.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `768787f86ad2846e20c2` | `references/observed/164/feature-6.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `091d7da3aa1787c9a5c1` | `references/observed/164/spin-b.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `4c9fe680908134d905a8` | `references/observed/164/spin-d.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `853cb017f4fb10879c85` | `references/studio-media/audio-calls-164.json` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `49e533f06cad29281346` | `references/observed/164/opening.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `03669e965d5f2ef50143` | `references/observed/164/entry-1.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `794b86492351a5070789` | `references/observed/164/entry-2.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `7044e4c3304e038d92b0` | `references/observed/164/idle-b.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `0bca55de3e880ff05e6f` | `references/observed/164/scene-hover.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `b0e7a3129710eddc91e1` | `references/observed/164/spin-a.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `18c588870333f7c5e6dd` | `references/observed/164/spin-c.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `7736fd05739d364343db` | `references/observed/164/panel-1.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `8e878c01c1f481ea1ab4` | `references/observed/164/panel-2.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `2424746e5a7ea76bb868` | `references/observed/164/panel-3.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `08f4e298a63c84cb241e` | `references/observed/164/buy-choice.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `e7f281684efc4d6e8483` | `references/observed/164/feature-1.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `c046406bccdac7fa7f8b` | `references/observed/164/feature-2.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `636eeeff3fcd3ec35645` | `references/observed/164/feature-3.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `062181491750bbef8504` | `references/observed/164/feature-4.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `99cf966e332603b53090` | `references/observed/164/feature-5.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `cf068803375b918c9d44` | `references/observed/164/feature-first.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `b293e992b585a811d2ea` | `references/observed/164/feature-play-1.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `b65b9756f943be6de911` | `references/observed/164/feature-play-2.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `979bfda493524992ae0a` | `references/observed/164/feature-play-3.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `0fb5c2e86d85adf08324` | `references/observed/164/idle-motion.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `d6ad61dd04f24e7a0b58` | `references/observed/164/spin-sequence.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `b44d35205d59c9809188` | `references/observed/164/demo.webm` | [b44d35205d59c9809188.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/b44d35205d59c9809188.webm) |
| `b7b28b531b0f027935a9` | `references/observed/164/spin.opus` | [b7b28b531b0f027935a9.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/b7b28b531b0f027935a9.opus) |
| `ba40732bf7e6b81421e4` | `references/observed/164/audio-levels.png` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `47b1eab64a126e138b50` | `references/published-scenes/donut-gaming--hot-tub-kuck-1.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `6c00a329f0c0499635bd` | `references/published-scenes/donut-gaming--hot-tub-kuck-2.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `6813d111bd7311eb8d1d` | `references/published-scenes/donut-gaming--hot-tub-kuck-3.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `21349a00deab9cc3ca57` | `references/production/157-hot-tub-kuck.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
