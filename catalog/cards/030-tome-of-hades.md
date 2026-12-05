# Tome Of Hades · Valkyrie

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№30 среди слотов, №31 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/valkyrie/tome-of-hades?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/valkyrie/tome-of-hades)

## Рисовка и читаемость · Живописный фон, Портретная иллюстрация

*Опубликованный кадр*

У верхней кромки поля огонь и тёплая металлическая рамка, под ними — синие камни и глубокие тени. Большое крылатое существо внутри сетки по масштабу спорит с одиночным символом; фигура Аида с косой вынесена вправо за раму. У обеих фигур лицо светлее силуэта.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `3b624b0cff411fe59dd4`

[Источник](https://bonustiime.com/slots/all-slots/tome-of-hades/)

## Шкала Аида и область Цербера

*Справка*

На поле 5×5 оплачиваются соединённые группы. Шкала Аида имеет отметки 10, 20, 35 и 50. На интро колесо Цербера размечено значениями 150–500, крупный Цербер со знаком множителя занимает несколько клеток. В описанном примере на нём ×5.

[Источник](https://studio.engine.io/insights/games/valkyrie/tome-of-hades?range=30d)

## Режимы и условия

*Справка*

Два входа: обычная игра 1× и Power Spin 50×.

[Источник](https://studio.engine.io/insights/games/valkyrie/tome-of-hades?range=30d)

## Проверка для своего прототипа

*Гипотеза*

Сделайте различимыми три числа — прогресс шкалы, результат колеса и коэффициент самого Цербера. Для проверки заморозьте кадр до исчезновения большой фигуры.

## Сброс счётчика отмечен почти одновременно с началом вращения

*Журнал демо*

После sfx_btn_bet на 0,060 с проходит 1,721 с до отдельного sfx_counter_reset. Всего через 1 мс запускается sfx_reelstart. Первый зарегистрированный sfx_reelstop следует на 3,546 с. Этот раунд показывает три различимых назначения звука — ввод игрока, сброс значения и начало движения. На слух два последних сигнала могли совпасть.

Отметки одного демосеанса отсчитаны от команды спина. Это время вызовов Web Audio в браузере. Для измерения слышимого начала, громкости и наложения дорожек нужен звукозаписанный сигнал.

[Источник](https://valkyrie.live.engine.io/tome-of-hades/v11/assets/audio/sounds.json)

[Источник](https://valkyrie.live.engine.io/tome-of-hades/v11/)

## Публичный повтор максимального выигрыша · base

*Источник повтора*

На карточке Tome Of Hades кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 17127 в режиме base, клиент v11, версия математики 17. Кнопка вернула для этого исхода максимум 33 333×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://valkyrie.live.stake-engine.com/tome-of-hades/v11/?replay=true&game=019bcce7-d471-7b0e-b5a0-eb788b3dcf1d&version=17&mode=base&event=17127&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/tome-of-hades/)

## Рост опыта открывает семь умений и добирается до книг-wild

*Данные повтора*

В начале раунда поле получает 10 опыта и множитель доски 10. Умения затем отмечаются последовательно с первого по седьмое. По ходу расчёта очищаются семь книг и появляется отдельное разрешение входа в бесплатную игру. Перед концом требуемый порог уже равен нулю, уровень Cerberus — 5, множитель доски — 2 500. Седьмое умение размещает десять символов wild с признаком книги. Последний расчёт выигрыша достигает предела.

Итог раунда 17127 — 33 333× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019bcce7-d471-7b0e-b5a0-eb788b3dcf1d/17/base/17127)

[Источник](https://valkyrie.live.stake-engine.com/tome-of-hades/v11/?replay=true&game=019bcce7-d471-7b0e-b5a0-eb788b3dcf1d&version=17&mode=base&event=17127&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/tome-of-hades/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `base`, версия математики 17, ID исхода 17127. В ответе Engine указан множитель выплаты 33333×. Множитель стоимости режима 1×. В списке состояния 138 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 4 | Поле и особые события | `tumbleInit` | — |
| 129 | Поле и особые события | `tumble` | — |
| 136 | Завершение расчёта | `wincap` | amount = 3333300 |
| 138 | Завершение расчёта | `finalWin` | amount = 3333300 |

По порядку первого появления типы событий шли так: `reveal` → `winInfo` (16×) → `updateXP` (17×) → `tumbleInit` (15×) → `tumbleExplode` (15×) → `updateGrid` (15×) → `updateBoardMulti` (18×) → `tumble` (15×) → `useFeature` (7×) → `spawnSymbols` (4×) → `completedFeature` (7×) → `clearBooks` → `freeSpinEntryGranted` → `featureUpdateGrid` (3×) → `wincap` → `setTotalWin` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=030`

[Читать последовательность · 138 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `ddf63167925391e92bb5`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `a8f6504c6242d6a30a47`

[Открыть этот повтор в официальном клиенте](https://valkyrie.live.stake-engine.com/tome-of-hades/v11/?replay=true&game=019bcce7-d471-7b0e-b5a0-eb788b3dcf1d&version=17&mode=base&event=17127&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019bcce7-d471-7b0e-b5a0-eb788b3dcf1d/17/base/17127)

## Цербер занимает квадрат и меняет подсветку раньше смены раскладки

*Серия кадров*

Трёхголовый пёс перекрывает четыре клетки справа. На первом кадре вокруг него розовая окантовка, пасти раскрыты. На следующем контур бирюзовый, центральная голова поднялась, а соседние монеты и клинки на месте. После спина все ячейки снова одного размера. В меню у Arise один череп 5–25, подпись Medium-High и цена $50 при ставке $1.

[12.28–12.38 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `49066d69f94d2195c391`

[2.34–2.42 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `5f1907420b253ab978f4`

[6.52–6.62 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `1395c85e05466c7097ec`

[25.36–25.94 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `c42f8ffa1436cb20575b`

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 12. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 1 демораунда(ов).

[Кадр сеанса · 8.72–8.80 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `3b3cd7be3b98f49871ed`

[Кадр сеанса · 11.09–11.23 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `b3427f3a1cf70e1095e7`

[Кадр сеанса · 12.28–12.38 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `49066d69f94d2195c391`

[Кадр сеанса · 13.58–14.14 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `2178e115de065c3f14b5`

[После ввода спина · 1.16–1.28 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `efb1382c50fa2506e38d`

[После ввода спина · 2.34–2.42 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `5f1907420b253ab978f4`

[После ввода спина · 3.67–4.25 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `5641f5d22ed0a1ce2a35`

[После ввода спина · 6.52–6.62 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `1395c85e05466c7097ec`

[Кадр сеанса · 25.36–25.94 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `c42f8ffa1436cb20575b`

[Кадр сеанса · 28.42–28.95 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `1cf52169ea186b1cc8ad`

[Кадр сеанса · 33.08–33.17 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `164b97ee10cdad7a1860`

[Кадр сеанса · 36.64–36.75 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `70d23f7c6eba1ecff275`

[Источник](https://valkyrie.live.engine.io/tome-of-hades/v11/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `reveal` → `setTotalWin` → `finalWin`.

[Источник](https://valkyrie.live.engine.io/tome-of-hades/v11/)

## Движение до ввода · сравнение кадров

*Серия кадров*

От окончания первого захвата до начала второго прошло 1,20 с. При делении экрана на девять зон больше всего изменившихся пикселей оказалось в центре. Изменения выше порога затронули около 5,6% уменьшенного кадра. Слева и посередине показаны исходные состояния, справа изменения выделены тёплым цветом. Между захватами не подавалась команда спина, наведения или нажатия. Причину движения можно уточнить по видео.

[Два состояния до спина и карта различий · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `69ab47dcc4a84aa95b92`

[Источник](https://valkyrie.live.engine.io/tome-of-hades/v11/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `dd0887035a93839934fa`

[Источник](https://valkyrie.live.engine.io/tome-of-hades/v11/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 17 с от открытия.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/d5961ea515c50af448f6.webm)

[Источник](https://valkyrie.live.engine.io/tome-of-hades/v11/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 6,1 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 3,2 с от начала аудиозаписи (-37,9 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 60–250 Гц (48% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/c754112aaa48df9c39a7.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `e81ce0b28939572014d8`

[Источник](https://valkyrie.live.engine.io/tome-of-hades/v11/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.060 с | `sounds.ogg` | sfx_btn_bet |
| 1.781 с | `sounds.ogg` | sfx_counter_reset |
| 1.782 с | `sounds.ogg` | sfx_reelstart |
| 3.546 с | `sounds.ogg` | sfx_reelstop |

[Источник](https://valkyrie.live.engine.io/tome-of-hades/v11/assets/audio/sounds.json)

## Рисовка обложки

*Обложка*

Закрытая книга с оранжевым светящимся знаком

[Источник](https://studio.engine.io/api/asset/image/019e8cc0-d861-72a8-bd1c-5a4e10e02176)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v11. Адрес ведёт к фиксированному исходу 17127 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. В этом сеансе были технические паузы из-за нагрузки компьютера. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 39 · `references/replay-scenes/031/Кадры.html`

[Окно повтора · 3,72 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) · `e8e199bda62be05b5eba`

[Окно повтора · 76,30 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `eda33468105e2ac46431`

[Окно повтора · 160,62 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) · `8dbb74c78757b9ee0280`

[Окно повтора · 237,80 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `a5f0b455d85daee8edad`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/b2e8f7a67c6ac402e1bd.webm)

[Источник](https://valkyrie.live.stake-engine.com/tome-of-hades/v11/?replay=true&game=019bcce7-d471-7b0e-b5a0-eb788b3dcf1d&version=17&mode=base&event=17127&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Персонаж у поля участвует в появлении книги

*Кадры публичного повтора*

Пока в левой круглой шкале горит 29, у Аида поднимается свободная рука и от ног завивается фиолетовый дым. Затем фиолетовые облачка появляются в двух клетках поля, а в нижней части среднего столбца становится виден переплёт книги. Соседние камни и колонка прошлых выплат остаются читаемыми. Статичную стойку, короткий жест и ответ поля можно сравнить на трёх последовательных снимках.

[Кадр повтора · 82,89 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `2b66fd38a8f94bb88450`

[Кадр повтора · 89,95 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `1bce86bb5bfc419abb0f`

[Кадр повтора · 96,48 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `3873e1b6b1a10a5781a1`

[Источник](https://valkyrie.live.stake-engine.com/tome-of-hades/v11/?replay=true&game=019bcce7-d471-7b0e-b5a0-eb788b3dcf1d&version=17&mode=base&event=17127&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Книги раскрываются поверх нижней рамки

*Кадры публичного повтора*

При синей шкале 47 видны семь закрытых томов. В следующем кадре три соседних тома внизу распахнуты, левый столбец залит розовым лучом, а на круглой шкале красное 53. После вспышки читаются множители ×1–×4 в освободившихся клетках и три закрытых тома в фиолетовых ореолах. Событие меняет форму предмета в самой клетке и ненадолго перекрывает ближайшие символы.

[Кадр повтора · 152,89 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) · `a1c73c258800545a226b`

[Кадр повтора · 160,62 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) · `8dbb74c78757b9ee0280`

[Кадр повтора · 174,86 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) · `9c9a4bfe288f2a4df621`

[Источник](https://valkyrie.live.stake-engine.com/tome-of-hades/v11/?replay=true&game=019bcce7-d471-7b0e-b5a0-eb788b3dcf1d&version=17&mode=base&event=17127&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) · `8dbb74c78757b9ee0280`

[Источник](https://valkyrie.live.stake-engine.com/tome-of-hades/v11/?replay=true&game=019bcce7-d471-7b0e-b5a0-eb788b3dcf1d&version=17&mode=base&event=17127&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 25, именованных клипов — 90. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| cerberus_transition.json · appear_transition · `Анимации.html#game=030&q=cerberus_transition.json+appear_transition` | Последний ключ 0,6667 с | Метки 0,4 с — `move`. Кости `chain3_11`, `chain4_15`, `chains2_22`, `Swirl`. |
| Character.json · win1 · `Анимации.html#game=030&q=Character.json+win1` | Последний ключ 1,3333 с | Кости `char_pelvis`, `char_coat23`, `char_coat13`, `char_body2`. |
| Counters.json · Eye_anim/eye_win · `Анимации.html#game=030&q=Counters.json+Eye_anim%2Feye_win` | Последний ключ 0,5 с | Кости `Counter_glow`, `Counter_glow_add`, `eyelash`, `eyelash_low`. |
| Chalice.json · on_hit · `Анимации.html#game=030&q=Chalice.json+on_hit` | Последний ключ 1 с | Кости `main`, `chalice2`, `chalice12`, `chalice13`. |
| foreground_basegame.json · idle · `Анимации.html#game=030&q=foreground_basegame.json+idle` | Последний ключ 5,3333 с | Кости `smoke_2_all`, `smoke_2_all11`, `smoke_2_all10`, `smoke_2_all9`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=030`

## Записи игровых трансляций

*Ссылка на запись*

Отдельные ролики в подборке Valkyrie Studio. У каждого есть собственная страница просмотра. Время в подписи относится ко всему фрагменту трансляции.

[Эпизод 1 · mrheriv2 · 60 с](https://cliprally.com/clips/b9524822-cd2f-4624-833b-b3ddc1bcda06)

[Эпизод 2 · meggambles · 30 с](https://cliprally.com/clips/b4bed45a-70e3-4592-b5d3-e216fc09f6b8)

[Источник](https://cliprally.com/games/tome-of-hades)

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Крупный образ существа занимает несколько соседних позиций в середине поля. Круглый прибор и тёмная панель вынесены влево, персонаж с капюшоном — вправо.

На вводной сцене колесо с номиналами и крупный монстр расположены рядом. Максимум выигрыша написан отдельной строкой ниже обоих образов.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/tome-of-hades/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/05/valkyrie-tome-of-hades-slot-game-preview.webp)

[Tome Of Hades · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `3b624b0cff411fe59dd4`

[Источник](https://bonustiime.com/slots/all-slots/tome-of-hades/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/05/valkyrie-tome-of-hades-bonus-buy.webp)

[Tome Of Hades · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `1828d913e151ad3f14e4`

[Источник](https://bonustiime.com/slots/all-slots/tome-of-hades/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/05/valkyrie-tome-of-hades-intro-screen.webp)

[Tome Of Hades · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `cf60954a76c07bded38b`

[Источник](https://bonustiime.com/slots/all-slots/tome-of-hades/)

## Маскот и его реакции · Character.json

*Настройки клиента*

В риге `Character.json` 196 костей. Клипы в этой сборке: `bait`, `idle`, `win1`, `win2`, `win3`. Последний ключ в файле: bait — 1.1667 с, idle — 2 с, win1 — 1.3333 с, win2 — 1.3333 с, win3 — 1.3333 с.

[Источник](https://valkyrie.live.engine.io/tome-of-hades/v11/assets/spines/character/Character.json)

## Выигрышные экраны и счёт · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `popup_nice.atlas`, `popup_nice.json`, `popup_mega.atlas`, `popup_mega.json`, `popup_insane.atlas`, `popup_insane.json`, `popup_max.atlas`, `popup_max.json`, `popup_big.atlas`, `popup_big.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/tome-of-hades/v11/)

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `FreeSpin.atlas`, `FreeSpin.json`, `outro.atlas`, `outro.json`, `transition.atlas`, `transition.json`, `cerberus_transition.atlas`, `cerberus_transition.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/tome-of-hades/v11/)

## Маскот и его реакции · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `Character.atlas`, `Character.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/tome-of-hades/v11/)

## Задний план и оформление поля · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `foreground_basegame.atlas`, `foreground_basegame.json`, `foreground_freegame.atlas`, `foreground_freegame.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/tome-of-hades/v11/)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `High_Symbols.atlas`, `Potion.json`, `Sword.json`, `Chalice.json`, `Coin.json`, `low_symbols.atlas`, `blue.json`, `green.json`, `orange.json`, `red.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/tome-of-hades/v11/)

## Звуки и музыка · карта клиента

*Настройки клиента*

Имена взяты из звуковой карты этой версии. Они позволяют найти дорожки остановки, расчёта или перехода. Синхронность с жестом и слышимая громкость требуют записи.

| Группа | Идентификаторы |
|---|---|
| Посадка и остановки | `sfx_reelstop` |
| Выигрыш и счёт | `sfx_book_win`, `sfx_cerberus_win`, `sfx_countup_loop`, `sfx_hades_win_01`, `sfx_hades_win_02`, `sfx_hades_win_03`, `sfx_popup_bigwin`, `sfx_popup_bigwin_out` |
| scene | `bgm_basegame`, `bgm_freegame`, `bgm_freegame2`, `sfx_transition` |

[Источник](https://valkyrie.live.engine.io/tome-of-hades/v11/assets/audio/sounds.json)

## Показатели Engine Insights

*Справка*

Оборот 15 650 540 USD · игроков 14 141 · ставок 5 655 635 · RTP 97.70% · дата релиза по данным Engine 2026-05-01.

[Источник](https://studio.engine.io/insights/games/valkyrie/tome-of-hades?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Опубликованный кадр · Серия кадров · Настройки клиента |
| Символы и их движение | Журнал демо · Данные повтора · Настройки клиента |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора · Журнал демо · Настройки клиента |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка · Опубликованный кадр |
| Вход в бонус | Настройки клиента |
| Бонусная игра | Данные публичного повтора · Настройки клиента |
| Выход и зачисление | Настройки клиента |
| Маскот и взаимодействия | Кадры публичного повтора · Настройки клиента |
| Задний план и эффекты | Опубликованный кадр · Серия кадров · Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Журнал демо · Запись демо · Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `1740cd495a115e225f68`

[Engine Insights](https://studio.engine.io/insights/games/valkyrie/tome-of-hades)

[Обложка издателя](https://studio.engine.io/api/asset/image/019e8cc0-d861-72a8-bd1c-5a4e10e02176)

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `3b624b0cff411fe59dd4` | `references/published-scenes/valkyrie--tome-of-hades-1.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `ddf63167925391e92bb5` | `references/replays/030.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `a8f6504c6242d6a30a47` | `references/replays/030.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `49066d69f94d2195c391` | `references/observed/031/field.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `5f1907420b253ab978f4` | `references/observed/031/spin-b.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `1395c85e05466c7097ec` | `references/observed/031/spin-d.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `c42f8ffa1436cb20575b` | `references/observed/031/panel-1.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `3b3cd7be3b98f49871ed` | `references/observed/031/opening.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `b3427f3a1cf70e1095e7` | `references/observed/031/entry-1.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `2178e115de065c3f14b5` | `references/observed/031/idle-b.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `efb1382c50fa2506e38d` | `references/observed/031/spin-a.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `5641f5d22ed0a1ce2a35` | `references/observed/031/spin-c.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `1cf52169ea186b1cc8ad` | `references/observed/031/panel-2.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `164b97ee10cdad7a1860` | `references/observed/031/panel-3.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `70d23f7c6eba1ecff275` | `references/observed/031/panel-4.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `69ab47dcc4a84aa95b92` | `references/observed/031/idle-motion.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `dd0887035a93839934fa` | `references/observed/031/spin-sequence.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `d5961ea515c50af448f6` | `references/observed/031/demo.webm` | [d5961ea515c50af448f6.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/d5961ea515c50af448f6.webm) |
| `c754112aaa48df9c39a7` | `references/observed/031/spin.opus` | [c754112aaa48df9c39a7.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/c754112aaa48df9c39a7.opus) |
| `e81ce0b28939572014d8` | `references/observed/031/audio-levels.png` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `294f0691d9b5e4738a4b` | `references/replay-scenes/031/Кадры.html` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `e8e199bda62be05b5eba` | `references/replay-scenes/031/open-0.jpg` | [atlas-files-036.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) |
| `eda33468105e2ac46431` | `references/replay-scenes/031/play-6.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `8dbb74c78757b9ee0280` | `references/replay-scenes/031/play-18.jpg` | [atlas-files-036.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) |
| `a5f0b455d85daee8edad` | `references/replay-scenes/031/play-29.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `b2e8f7a67c6ac402e1bd` | `references/replay-scenes/031/replay.webm` | [b2e8f7a67c6ac402e1bd.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/b2e8f7a67c6ac402e1bd.webm) |
| `2b66fd38a8f94bb88450` | `references/replay-scenes/031/play-7.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `1bce86bb5bfc419abb0f` | `references/replay-scenes/031/play-8.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `3873e1b6b1a10a5781a1` | `references/replay-scenes/031/play-9.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `a1c73c258800545a226b` | `references/replay-scenes/031/play-17.jpg` | [atlas-files-036.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) |
| `9c9a4bfe288f2a4df621` | `references/replay-scenes/031/play-20.jpg` | [atlas-files-036.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `1828d913e151ad3f14e4` | `references/published-scenes/valkyrie--tome-of-hades-2.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `cf60954a76c07bded38b` | `references/published-scenes/valkyrie--tome-of-hades-3.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `1740cd495a115e225f68` | `references/production/030-tome-of-hades.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
