# Pots of Greed · Meta Gaming

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№121 среди слотов, №127 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/meta-gaming/pots-of-greed?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/meta-gaming/pots-of-greed)

## Рисовка и читаемость · Объём и блики, Живописный фон

*Опубликованный кадр*

Изогнутые металлические лица и ряды черепов образуют саму рамку барабанов. Красные ленты выходят в дымчатый серый фон; несколько фиолетовых сосудов и зелёная метка на почти чёрной сетке оставляют место для отдельных цветовых акцентов.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `a7e18fa86877894afc76`

[Источник](https://bonustiime.com/slots/all-slots/pots-of-greed/)

## Три персонажа и раскрытие горшка

*Справка*

На поле 6×4 у героев Twist, Wild и Splitty разные роли. В списке режимов есть Ante 3×, Super Spins 10×, обычный бонус 100×, Super 250× и дорогая разовая функция 1000×. Для Mystery указан триггер из пяти скаттеров. Источник — ноябрьский срез до 26.11.2026.

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `c08a37a578a53220b650`

## Проверка для своего прототипа

*Гипотеза*

Укажи хозяина сработавшего эффекта вниманием к конкретному герою. Сравни вход в покупку за 1000× и итог одноразовой функции — слово «бонус» само по себе не раскрывает длительность награды.

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `c08a37a578a53220b650`

## Лицо собрано из горшка · иллюстрация издателя

*Обложка*

У круглого зелёного сосуда жёлтые клыки, красный язык и широкая чёрная полость рта. Завитки за ним расходятся от края к краю. В такой композиции эмоцию можно читать без отдельной человеческой фигуры.

[Опубликованная иллюстрация · Engine Insights · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `61a88cd9abe2ed9d519a`

[Источник](https://studio.engine.io/api/asset/image/01a0fbc9-19f9-7441-8be6-86567fc3cf4f)

## Множители остаются на местах после исчезновения символов

*Серия кадров*

В Pots of Greed несколько 2× появляются на опустевших клетках в левой половине доски. После того как новые предметы заняли эти места, маленькие числа сохранились в нижней части клеток. Общий WIN $1.00 в это время остаётся в нижней панели. Если метка принадлежит клетке и переживает падение, проверь, насколько ясно это видно при заполнении высоким предметом.

[116.05–116.84 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `9a2c09202cf27bf3cd38`

[130.31–131.09 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `bdaf2454c09d99e259cb`

[Источник](https://meta-gaming.live.engine.io/pots-of-greed/v19/)

## У покупки Super Bonus на первом плане число скаттеров

*Серия кадров*

В общем меню SUPER BONUS стоит $250.00 при ставке $1.00. На подтверждении поверх размытого ряда повторены четыре BONUS и формулировка о гарантированной серии с четырьмя скаттерами. В портрете это же окно сохраняет крупную CONFIRM, а исходная цена остаётся на задней карточке. Если цена важна для решения, проверь, читается ли она непосредственно рядом с последней кнопкой.

[145.22–147.02 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `14ef43e93df0d638094e`

[155.86–157.81 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `440cc6951a4eac5123b9`

[174.91–175.48 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `6fa10e08dcfb99728d47`

[Источник](https://meta-gaming.live.engine.io/pots-of-greed/v19/)

## Три последних звука остановки запущены за восемь миллисекунд

*Журнал демо*

В первом обычном спине после вызова spin-button.ogg первый stop.ogg запущен через 4,072 с, второй ещё через 0,697 с. Три последних вызова уместились в 0,008 с. Во втором спине последний stop.ogg, напротив, отделён от предыдущего на 1,742 с. Два спина одной записи дают разный ритм при одинаковом числе вызовов. В своём тесте сначала сравни число остановок в журнале, затем послушай, не сливаются ли близкие акценты на выбранном устройстве. Журнал отмечает вызовы AudioBufferSourceNode.start по часам страницы. Для измерения слышимого начала и оценки громкости нужен звуковой сигнал.

[Журнал вызовов звуковых файлов с относительным временем · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) · `d93c64ceeedfa60144c1`

[Источник](https://meta-gaming.live.engine.io/pots-of-greed/v19/)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 27. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 4 демораунда(ов).

[Кадр сеанса · 2.98–3.02 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `c3b72938e9254f7aaa02`

[Кадр сеанса · 12.73–12.81 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `57bb3935305426c541f5`

[Кадр сеанса · 16.89–17.06 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `4850c5444968cde42f0c`

[Кадр сеанса · 18.67–21.81 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `6219b2b3d5d25350abcc`

[Кадр сеанса · 30.58–32.33 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `486ab168b9044bf77277`

[Кадр сеанса · 34.78–36.48 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `45664615fb76c3df5da3`

[Кадр сеанса · 39.53–40.73 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `55e3ed9793bd0341774c`

[После ввода спина · 2.28–3.00 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `de5250530396dfe00a88`

[После ввода спина · 4.03–5.39 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `b3eac117ada099564cf3`

[После ввода спина · 7.00–8.78 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `fb56ca32e73a8fe30253`

[После ввода спина · 11.80–13.16 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `24f1f436ebc6c3b7a07e`

[Кадр сеанса · 69.17–69.94 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `b3ca352f3545191ce45b`

[Кадр сеанса · 71.52–72.27 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `f7694f493229bc42aa09`

[Кадр сеанса · 73.97–76.27 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `3923083a766a0f0a6100`

[Кадр сеанса · 79.83–81.05 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `147d8de1c9a346f1ed01`

[Кадр сеанса · 84.58–85.83 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `8a85e68c4eb2834738e1`

[Кадр сеанса · 87.56–88.84 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `20e333cc84ce37fa1975`

[Кадр сеанса · 90.55–91.73 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `0bf0d57c00d4aeb06e5a`

[Кадр сеанса · 95.88–97.19 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `0efde94ec761b0ae4547`

[Кадр сеанса · 100.64–101.88 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `878c9a02e22aa4620fc2`

[Кадр сеанса · 102.98–103.77 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `cce06281a8749ad69560`

[Кадр сеанса · 105.47–106.70 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `a0b1a1773f3334916796`

[Кадр сеанса · 109.52–110.84 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `fb2688991f5d6436c0fb`

[Кадр сеанса · 116.05–116.84 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `9a2c09202cf27bf3cd38`

[Кадр сеанса · 130.31–131.09 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `bdaf2454c09d99e259cb`

[Кадр сеанса · 145.22–147.02 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `14ef43e93df0d638094e`

[Кадр сеанса · 155.86–157.81 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `440cc6951a4eac5123b9`

[Источник](https://meta-gaming.live.engine.io/pots-of-greed/v19/)

## Компоновка интерфейса при смене ориентации

*Серия кадров*

В завершение того же демосеанса окно браузера последовательно изменено до 390×844 и 844×390. Кадры позволяют сравнить область поля, размер кнопок и положение панели в состоянии, в котором находилась игра. Ввод с сенсорного экрана в этом сеансе не проверялся.

[Портретное окно · 390×844 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `6fa10e08dcfb99728d47`

[Альбомное окно · 844×390 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `f05d6e5912499dc367aa`

[Источник](https://meta-gaming.live.engine.io/pots-of-greed/v19/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `reveal` → `finalWin`.
- Ответ 2, нулевая выплата. `reveal` → `finalWin`.
- Ответ 3, нулевая выплата. `reveal` → `finalWin`.
- Ответ 4, есть выплата. `reveal` → `finalWin`.

[Источник](https://meta-gaming.live.engine.io/pots-of-greed/v19/)

## Движение до ввода · сравнение кадров

*Серия кадров*

От окончания первого захвата до начала второго прошло 3,05 с. При делении экрана на девять зон больше всего изменившихся пикселей оказалось вверху справа. Изменения выше порога затронули около 8,0% уменьшенного кадра. Слева и посередине показаны исходные состояния, справа изменения выделены тёплым цветом. Между захватами не подавалась команда спина, наведения или нажатия. Причину движения можно уточнить по видео.

[Два состояния до спина и карта различий · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `3065e22af6ee51a73061`

[Источник](https://meta-gaming.live.engine.io/pots-of-greed/v19/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `e38affa046f4d65fa66d`

[Источник](https://meta-gaming.live.engine.io/pots-of-greed/v19/)

## Базовый спин 2 без выплаты · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Базовый спин 2 без выплаты · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `8b9a3bd4034eed611ef7`

[Источник](https://meta-gaming.live.engine.io/pots-of-greed/v19/)

## Базовый спин 3 без выплаты · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Базовый спин 3 без выплаты · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `4cb0291626b50b0e8b5e`

[Источник](https://meta-gaming.live.engine.io/pots-of-greed/v19/)

## Базовый спин 4 с выплатой · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Базовый спин 4 с выплатой · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `37ef666d37810bceafca`

[Источник](https://meta-gaming.live.engine.io/pots-of-greed/v19/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 50 с от открытия.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/397c338c958016e81163.webm)

[Источник](https://meta-gaming.live.engine.io/pots-of-greed/v19/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 6,0 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 4,1 с от начала аудиозаписи (-10,8 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 60–250 Гц (77% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/eaaf775cd63c0e2abeee.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `7efb63caea6b2e429962`

[Источник](https://meta-gaming.live.engine.io/pots-of-greed/v19/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.624 с | `spin-button.ogg` | — |
| 4.696 с | `stop.ogg` | — |
| 4.732 с | `trigger-1.ogg` | — |
| 5.393 с | `stop.ogg` | — |

[Источник](https://meta-gaming.live.engine.io/pots-of-greed/v19/)

## Рисовка обложки

*Обложка*

Открытая пасть зелёного великана

[Источник](https://studio.engine.io/api/asset/image/01a0fbc9-9463-7b9a-bad5-8a2ed6520f36)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 12, именованных клипов — 22. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| transition.json · transition · `Анимации.html#game=121&q=transition.json+transition` | Последний ключ 2 с | Кости `transition_head5`, `transition_head2`, `transition_head_ALL`, `transition_head3`. |
| symbols.json · land · `Анимации.html#game=121&q=symbols.json+land` | Последний ключ 0,6667 с | Кости `dragon_fx_text_01`, `dragon_fx_text_02`, `dragon_fx_text_03`, `dragon_fx_ink_legend`. |
| bigwin.json · appear · `Анимации.html#game=121&q=bigwin.json+appear` | Последний ключ 0,6667 с | Кости `max_max`, `max_win`, `text_maxwin`, `bw_win`. |
| MetaGaming.json · animation · `Анимации.html#game=121&q=MetaGaming.json+animation` | Последний ключ 4,3667 с | Кости `bar1`, `bone5`, `building`, `core`. |
| background.json · animation · `Анимации.html#game=121&q=background.json+animation` | Последний ключ 5,3333 с | Кости `nor_cage2`, `nor_cage5`, `nor_cage6`, `nor_flag2`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=121`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Ряды небольших черепов находятся над сеткой и под ней. Внутри одновременно видны горшки с содержимым и отдельные надписи BONUS/WILD.

На трёх заставочных святилищах отдельные изображения горшков привязаны к wild, скаттерам и предельной выплате.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/pots-of-greed/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/12/metagaming-pots-of-greed-slot-game-preview.webp)

[Pots of Greed · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `a7e18fa86877894afc76`

[Источник](https://bonustiime.com/slots/all-slots/pots-of-greed/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/12/metagaming-pots-of-greed-bonus-buy.webp)

[Pots of Greed · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `1db734cb3aef98e52c4c`

[Источник](https://bonustiime.com/slots/all-slots/pots-of-greed/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/12/metagaming-pots-of-greed-intro-screen.webp)

[Pots of Greed · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `e16198b7bdcfb06336b0`

[Источник](https://bonustiime.com/slots/all-slots/pots-of-greed/)

## Показатели Engine Insights

*Справка*

Оборот 4 175 368 USD · игроков 8 709 · ставок 1 175 794 · RTP 96.70% · дата релиза по данным Engine 2026-10-02.

[Источник](https://studio.engine.io/insights/games/meta-gaming/pots-of-greed?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Опубликованный кадр · Серия кадров |
| Символы и их движение | Серия кадров · Журнал демо |
| Выигрыш и крупные суммы | Серия кадров · Журнал демо · Кадры демо |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Серия кадров · Опубликованный кадр |
| Вход в бонус | Отдельного разбора пока нет |
| Бонусная игра | Отдельного разбора пока нет |
| Выход и зачисление | Отдельного разбора пока нет |
| Маскот и взаимодействия | Справка |
| Задний план и эффекты | Опубликованный кадр · Серия кадров |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Журнал демо · Запись демо |

[Engine Insights](https://studio.engine.io/insights/games/meta-gaming/pots-of-greed)

[Обложка издателя](https://studio.engine.io/api/asset/image/01a0fbc9-9463-7b9a-bad5-8a2ed6520f36)

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `a7e18fa86877894afc76` | `references/published-scenes/meta-gaming--pots-of-greed-1.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `c08a37a578a53220b650` | `references/sources/catalog-2026-11.csv` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `61a88cd9abe2ed9d519a` | `references/studio-media/127-0.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `9a2c09202cf27bf3cd38` | `references/observed/127/panel-1.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `bdaf2454c09d99e259cb` | `references/observed/127/panel-2.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `14ef43e93df0d638094e` | `references/observed/127/panel-3.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `440cc6951a4eac5123b9` | `references/observed/127/buy-choice.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `6fa10e08dcfb99728d47` | `references/observed/127/layout-portrait.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `d93c64ceeedfa60144c1` | `references/studio-media/audio-calls-127.json` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `c3b72938e9254f7aaa02` | `references/observed/127/launch-initial.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `57bb3935305426c541f5` | `references/observed/127/opening.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `4850c5444968cde42f0c` | `references/observed/127/entry-1.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `6219b2b3d5d25350abcc` | `references/observed/127/entry-2.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `486ab168b9044bf77277` | `references/observed/127/entry-3.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `45664615fb76c3df5da3` | `references/observed/127/field.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `55e3ed9793bd0341774c` | `references/observed/127/idle-b.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `de5250530396dfe00a88` | `references/observed/127/spin-a.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `b3eac117ada099564cf3` | `references/observed/127/spin-b.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `fb56ca32e73a8fe30253` | `references/observed/127/spin-c.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `24f1f436ebc6c3b7a07e` | `references/observed/127/spin-d.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `b3ca352f3545191ce45b` | `references/observed/127/base-repeat-2-1.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `f7694f493229bc42aa09` | `references/observed/127/base-repeat-2-2.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `3923083a766a0f0a6100` | `references/observed/127/base-repeat-2-3.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `147d8de1c9a346f1ed01` | `references/observed/127/base-repeat-2-4.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `8a85e68c4eb2834738e1` | `references/observed/127/base-repeat-3-1.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `20e333cc84ce37fa1975` | `references/observed/127/base-repeat-3-2.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `0bf0d57c00d4aeb06e5a` | `references/observed/127/base-repeat-3-3.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `0efde94ec761b0ae4547` | `references/observed/127/base-repeat-3-4.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `878c9a02e22aa4620fc2` | `references/observed/127/base-repeat-4-1.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `cce06281a8749ad69560` | `references/observed/127/base-repeat-4-2.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `a0b1a1773f3334916796` | `references/observed/127/base-repeat-4-3.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `fb2688991f5d6436c0fb` | `references/observed/127/base-repeat-4-4.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `f05d6e5912499dc367aa` | `references/observed/127/layout-landscape.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `3065e22af6ee51a73061` | `references/observed/127/idle-motion.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `e38affa046f4d65fa66d` | `references/observed/127/spin-sequence.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `8b9a3bd4034eed611ef7` | `references/observed/127/base-repeat-2.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `4cb0291626b50b0e8b5e` | `references/observed/127/base-repeat-3.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `37ef666d37810bceafca` | `references/observed/127/base-repeat-4.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `397c338c958016e81163` | `references/observed/127/demo.webm` | [397c338c958016e81163.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/397c338c958016e81163.webm) |
| `eaaf775cd63c0e2abeee` | `references/observed/127/spin.opus` | [eaaf775cd63c0e2abeee.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/eaaf775cd63c0e2abeee.opus) |
| `7efb63caea6b2e429962` | `references/observed/127/audio-levels.png` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `1db734cb3aef98e52c4c` | `references/published-scenes/meta-gaming--pots-of-greed-2.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `e16198b7bdcfb06336b0` | `references/published-scenes/meta-gaming--pots-of-greed-3.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
