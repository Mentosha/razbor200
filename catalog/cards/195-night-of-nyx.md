# Night of Nyx · Valkyrie

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№195 среди слотов, №203 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/valkyrie/night-of-nyx?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/valkyrie/night-of-nyx)

## Рисовка и читаемость · Живописный фон, Неоновый свет

*Серия кадров*

Платье Никс, небо и колонны выполнены в близких холодных синих и лиловых тонах, а белые свечи резко светятся над тёмной кистью. Тонкий месяц повторяется в верхнем украшении поля и логотипе. Подставка скаттера резко выделена золотой рамкой и тёплым оранжевым пламенем.

[Пять свечей над ладонью меняют положение при неподвижной доске · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `b3f6290adf1934833291`

[Источник](https://valkyrie.live.engine.io/night-of-nyx/v11/)

## Пять свечей изменяют средние барабаны

*Справка*

Зажжённые свечи Никс переключают наборы символов на трёх средних барабанах. Кровавая луна зажигает все свечи, темнота раскрывает скаттеры. Значения wild ×2–×99 складываются. У Mystery Spin за 250× предусмотрено от одного до пяти скаттеров. Источник — ноябрьский срез до 26.11.2026.

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `c08a37a578a53220b650`

## Проверка для своего прототипа

*Гипотеза*

Сравни центральные барабаны до и после зажигания. Следующая раскладка должна ясно показывать, к какой части поля относится свеча, даже если итог спина нулевой.

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `c08a37a578a53220b650`

## Три огня выделяются из группы из пяти свечей · рендер рига

*Рендер рига*

На исходной позе видны пять ледяных свечей. Перед огнями вся группа немного опускается. На 0,972 с различим вертикальный свет у свечи слева, на 1,357 с пятна света заметны внизу и справа. В конце три огня остаются в группе. Имеет смысл проверять, читается ли новое количество и без пурпурной дымки позади предметов.

Публичная сборка v11, экспорт Spine 4.2.43, клип candle_appear_0_3. Шесть поз рассчитаны официальным spine-pixi-v8 4.2.74 при постоянном масштабе. Метки относятся к локальному времени клипа. Фактический запуск в игре проверяется по записи. [Атлас рига](https://valkyrie.live.engine.io/night-of-nyx/v11/assets/spines/character/character.atlas)

[Шесть поз · candle_appear_0_3 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `61dba9427e58fc98a107`

[Источник](https://valkyrie.live.engine.io/night-of-nyx/v11/assets/spines/character/candles.skel)

## Публичный повтор максимального выигрыша · base

*Источник повтора*

На карточке Night of Nyx кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 11993 в режиме base, клиент v11, версия математики 10. Кнопка вернула для этого исхода максимум 24 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://valkyrie.live.stake-engine.com/night-of-nyx/v11/?replay=true&game=019cf929-2e56-79df-824c-8167e1ef4937&version=10&mode=base&event=11993&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/night-of-nyx/)

## Свечи пополняются и убывают, а выплата использует множители символов

*Данные повтора*

Вход в freegame1 отмечает одну позицию и назначает десять вращений. В ходе серии журнал четырежды меняет свечи. На среднем барабане прибавка четырёх доводит значение до пяти, позднее справа одно значение убывает с пяти до четырёх. Отдельный расчёт L4 сочетает 64 способа собрать комбинацию и множитель символа 14, превращая базовые 3 200 в 44 800 внутренних единиц. Глобальный множитель при этом равен единице. Финальный расчёт добирает лимит после очередного восстановления свечи.

Итог раунда 11993 — 24 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019cf929-2e56-79df-824c-8167e1ef4937/10/base/11993)

[Источник](https://valkyrie.live.stake-engine.com/night-of-nyx/v11/?replay=true&game=019cf929-2e56-79df-824c-8167e1ef4937&version=10&mode=base&event=11993&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/night-of-nyx/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `base`, версия математики 10, ID исхода 11993. В ответе Engine указан множитель выплаты 24000×. Множитель стоимости режима 1×. В списке состояния 44 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 4 | Завершение расчёта | `setTotalWin` | amount = 40 |
| 5 | Запуск или шаг бонуса | `freeSpinTrigger` | назначено FS = 10, позиций в списке 1 |
| 44 | Завершение расчёта | `finalWin` | amount = 2400000 |

По порядку первого появления типы событий шли так: `reveal` (8×) → `winInfo` (7×) → `setWin` (6×) → `setTotalWin` (8×) → `freeSpinTrigger` → `updateFreeSpin` (7×) → `changeCandle` (4×) → `wincap` → `freeSpinEnd` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=195`

[Читать последовательность · 44 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `4253cd0eac5cc55dbc4a`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `a85a517bdb39dc3b0af6`

[Открыть этот повтор в официальном клиенте](https://valkyrie.live.stake-engine.com/night-of-nyx/v11/?replay=true&game=019cf929-2e56-79df-824c-8167e1ef4937&version=10&mode=base&event=11993&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019cf929-2e56-79df-824c-8167e1ef4937/10/base/11993)

## Лунная дуга окружает тёмный силуэт Никс · иллюстрация издателя

*Обложка*

Слева полумесяц, а за спиной героини проходит ещё одна широкая светлая дуга. Кисти и концы волос хорошо видны именно на синем фоне. Композиция выделяет силуэт без яркой одежды.

[Опубликованная иллюстрация · Engine Insights · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) · `45e7002859cb7bf7c53e`

[Источник](https://studio.engine.io/api/asset/image/01a1643b-0a46-7099-9a0d-c39ac3cab051)

## Пять свечей над ладонью меняют положение при неподвижной доске

*Серия кадров*

В базовом кадре Night of Nyx пять бледных свечей висят над раскрытой ладонью героини справа. На следующем кадре символы поля, ставка и WIN те же, но нижние концы свечей и кисть сместились по высоте. Белые точки и тонкий след вверху неба также меняют положение между снимками одной раскладки. Это эталон небольшого фонового движения, который можно сопоставить с отдельной раскадровкой рига. Чтобы проверить интерактивную реакцию в своём слоте, сначала запиши такое состояние в покое.

[20.03–21.23 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `b3f6290adf1934833291`

[25.52–26.50 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `2820a870f0112aa2b731`

[5.91–6.59 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `8f950babc6d90ccd10ad`

[10.05–10.67 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `fe43cf5f22856dfbd183`

[Источник](https://valkyrie.live.engine.io/night-of-nyx/v11/)

## Две иконки свечи несут разное обещание даже с одинаковым ACTIVATE

*Серия кадров*

Магазин Night of Nyx при ставке $1 показывает ANTE за $3 и MYSTERY SPIN за $250. На обеих карточках тот же скаттер со свечой. Слева поверх него знак процента с плюсом и фиолетовая кнопка, справа цифры 1–5 и охристая кнопка. В широком телефонном виде две цены видны рядом, в портрете цена второй карточки лежит за нижней границей видимого списка. Сравни, хватает ли отличия самих значков, пока вторая цена ещё вне кадра.

[100.73–102.20 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `be07cea4c49a90d12538`

[121.03–122.14 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `8611a6dc4f61ce0bd32e`

[119.19–119.84 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `4d1df92f5e6b87dd7df6`

[Источник](https://valkyrie.live.engine.io/night-of-nyx/v11/)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 26. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 4 демораунда(ов). В этом сеансе браузер приостанавливался по загрузке компьютера. Интервалы подходят только для навигации по снимкам.

[Кадр сеанса · 2.73–2.73 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `555cfa32d47c6946bde6`

[Кадр сеанса · 12.84–13.45 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `dfdf20a8df1b0429c9f3`

[Кадр сеанса · 17.03–17.12 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `167ec1aa6c00ad79ba26`

[Кадр сеанса · 20.03–21.23 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `b3f6290adf1934833291`

[Кадр сеанса · 25.52–26.50 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `2820a870f0112aa2b731`

[После ввода спина · 1.17–2.34 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `668a29b182e22de18055`

[После ввода спина · 3.56–4.25 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `582107626c663407da55`

[После ввода спина · 5.91–6.59 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `8f950babc6d90ccd10ad`

[После ввода спина · 10.05–10.67 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `fe43cf5f22856dfbd183`

[Кадр сеанса · 45.52–45.64 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `041eccc98af72e213cdc`

[Кадр сеанса · 46.73–47.91 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `6c3110c59e30538cd524`

[Кадр сеанса · 49.67–50.30 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `e9ef2bd5eb66eabc7f6e`

[Кадр сеанса · 53.22–53.94 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `5104bfb375e63e41fa76`

[Кадр сеанса · 56.19–56.81 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `1af8de88e05a83e6e799`

[Кадр сеанса · 57.97–58.66 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `ee264576631bd3f4d70f`

[Кадр сеанса · 60.36–61.02 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `4a3809ccb160a6f27c10`

[Кадр сеанса · 63.94–64.62 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `b701c9c9d67497cd9719`

[Кадр сеанса · 67.47–68.16 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `11021a6719b865592371`

[Кадр сеанса · 69.30–69.98 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `2a1b03dab9233dbd0ed6`

[Кадр сеанса · 71.66–72.33 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `f5fb9d3dd9712d180144`

[Кадр сеанса · 75.19–75.31 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `0075b216e5eb037c2f2b`

[Кадр сеанса · 78.16–78.86 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `ce69b688e4d0e828860e`

[Кадр сеанса · 89.56–90.72 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `f92ad845973ad3e0606a`

[Кадр сеанса · 94.28–95.41 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `0299908b5d20101a4645`

[Кадр сеанса · 100.73–102.20 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `be07cea4c49a90d12538`

[Кадр сеанса · 106.72–107.39 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `8cd6eea0cfe2b74d970b`

[Источник](https://valkyrie.live.engine.io/night-of-nyx/v11/)

## Компоновка интерфейса при смене ориентации

*Серия кадров*

В завершение того же демосеанса окно браузера последовательно изменено до 390×844 и 844×390. Кадры позволяют сравнить область поля, размер кнопок и положение панели в состоянии, в котором находилась игра. Ввод с сенсорного экрана в этом сеансе не проверялся.

[Портретное окно · 390×844 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `4d1df92f5e6b87dd7df6`

[Альбомное окно · 844×390 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `8611a6dc4f61ce0bd32e`

[Источник](https://valkyrie.live.engine.io/night-of-nyx/v11/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `reveal` → `setTotalWin` → `finalWin`.
- Ответ 2, нулевая выплата. `reveal` → `setTotalWin` → `finalWin`.
- Ответ 3, нулевая выплата. `reveal` → `setTotalWin` → `finalWin`.
- Ответ 4, нулевая выплата. `reveal` → `setTotalWin` → `finalWin`.

[Источник](https://valkyrie.live.engine.io/night-of-nyx/v11/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 32 с от открытия. Во время записи была техническая пауза по нагрузке компьютера.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/fe4b8a5a59762de6ffca.webm)

[Источник](https://valkyrie.live.engine.io/night-of-nyx/v11/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 6,0 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 5,5 с от начала аудиозаписи (-19,6 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 60–250 Гц (78% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/57397ad074dec7edf9ee.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) · `07915b6a5f549f24656a`

[Источник](https://valkyrie.live.engine.io/night-of-nyx/v11/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.071 с | `sounds.ogg` | sfx_btn_general |
| 2.381 с | `sounds.ogg` | sfx_reelstart |
| 4.136 с | `sounds.ogg` | sfx_reelstop |

[Источник](https://valkyrie.live.engine.io/night-of-nyx/v11/assets/audio/sounds.json)

## Рисовка обложки

*Обложка*

Фиолетовая женская фигура над изогнутым светящимся серпом

[Источник](https://studio.engine.io/api/asset/image/01a18079-6c91-7786-812b-3bdaa20d2bb6)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v11. Адрес ведёт к фиксированному исходу 11993 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 38 · `references/replay-scenes/203/Кадры.html`

[Окно повтора · 13,14 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `7d686f2a69bfaf047fae`

[Окно повтора · 69,39 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `15b6c4a30d910afbd483`

[Окно повтора · 77,42 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `13887cba0543ab49dc14`

[Окно повтора · 85,11 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `5bf7e47912531966e1fb`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/a9cf085a2f697c24051b.webm)

[Источник](https://valkyrie.live.stake-engine.com/night-of-nyx/v11/?replay=true&game=019cf929-2e56-79df-824c-8167e1ef4937&version=10&mode=base&event=11993&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Повтор остановился на предварительной сводке за логотипом Valkyrie

*Кадры публичного повтора*

После эмблемы студии появилась карточка REPLAY. В ней указаны Base, ставка $1.00 и заявленный результат $24,000.00. Даже на последнем кадре кнопка внизу подписана LOADING. В этой попытке увидеть спин, показ выигрыша и возврат управления не удалось. Игровое поле и свечи у героини доступны в отдельной секции контрольного демосеанса.

[Кадр повтора · 80,36 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `89f0db0f329bfe08e46c`

[Кадр повтора · 98,42 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `b1e74f91f17dfd6172b3`

[Кадр повтора · 132,61 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `ff8992c045d35f2d009d`

[Источник](https://valkyrie.live.stake-engine.com/night-of-nyx/v11/?replay=true&game=019cf929-2e56-79df-824c-8167e1ef4937&version=10&mode=base&event=11993&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Игровое изображение недоступно

*Проверка воспроизведения*

В официальном просмотрщике не удалось увидеть игровое действие. Пошаговые данные этого же исхода доступны локально.

[Игровое изображение недоступно · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `ff8992c045d35f2d009d`

[Источник](https://valkyrie.live.stake-engine.com/night-of-nyx/v11/?replay=true&game=019cf929-2e56-79df-824c-8167e1ef4937&version=10&mode=base&event=11993&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 27, именованных клипов — 116. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| transition.skel · transition · `Анимации.html#game=195&q=transition.skel+transition` | Длительность 3,26667 с | Метки 0,66667 с — `sfx` / 1,66667 с — `transition`. Кости `transition_fx`, `Nyx`, `hand_top_l_01`, `hand_l_01`. |
| wild.json · win · `Анимации.html#game=195&q=wild.json+win` | Последний ключ 1 с | Кости `special_symbols_wild_star`, `special_symbols_wild_star_text`, `special_symbols_wild_bg_star1`, `special_symbols_wild_bg_star2`. |
| candles.skel · win_l · `Анимации.html#game=195&q=candles.skel+win_l` | Длительность 4,13333 с | Кости `main_char6`, `Hand_top_L`, `Hand_palm_L`, `main_char9`. |
| character.skel · win_l · `Анимации.html#game=195&q=character.skel+win_l` | Длительность 4,13333 с | Кости `main_char6`, `Hand_top_L`, `Hand_palm_L`, `main_char9`. |
| popup_bigwin.skel · idle · `Анимации.html#game=195&q=popup_bigwin.skel+idle` | Длительность 4 с | Кости `head`, `text_sparkle1`, `text_sparkle2`, `text_sparkle3`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=195`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

По клеткам проходят тонкие линии и затемнённые участки. Два SCATTER лежат в разных рядах, а персонаж вынесен вправо за край сетки.

На двух вводных табличках отдельно указаны пять бонусов и максимум 24 000×, оба блока остаются на фоне одной ночной сцены.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/night-of-nyx/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/10/valkyrie-night-of-nyx-slot-game-preview.webp)

[Night of Nyx · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `3c5d43fc8cb7476a379e`

[Источник](https://bonustiime.com/slots/all-slots/night-of-nyx/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/10/valkyrie-night-of-nyx-bonus-buy.webp)

[Night of Nyx · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `37b99ad4e26a454fd806`

[Источник](https://bonustiime.com/slots/all-slots/night-of-nyx/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/10/valkyrie-night-of-nyx-intro-screen.webp)

[Night of Nyx · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `946e0de050717921f8f3`

[Источник](https://bonustiime.com/slots/all-slots/night-of-nyx/)

## Символы, эффекты и движение · wild.json

*Настройки клиента*

В риге `wild.json` 40 костей. Клипы в этой сборке: `land`, `remove`, `win`. Последний ключ в файле: land — 0.5 с, remove — 0.5 с, win — 1 с.

[Источник](https://valkyrie.live.engine.io/night-of-nyx/v11/assets/spines/symbols/special/wild.json)

## Выигрышные экраны и счёт · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `popup_nicewin.atlas`, `popup_nicewin.skel`, `popup_bigwin.atlas`, `popup_bigwin.skel`, `popup_megawin.atlas`, `popup_megawin.skel`, `popup_insanewin.atlas`, `popup_insanewin.skel`, `popup_maxwin.atlas`, `popup_maxwin.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/night-of-nyx/v11/)

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `scatter.json`, `outro.atlas`, `outro.skel`, `outro2.atlas`, `outro2.skel`, `intro.atlas`, `intro.skel`, `transition.atlas`, `transition.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/night-of-nyx/v11/)

## Маскот и его реакции · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `character.atlas`, `character.skel`, `candles.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/night-of-nyx/v11/)

## Задний план и оформление поля · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `background.atlas`, `background_basegame.skel`, `background_freegame.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/night-of-nyx/v11/)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `symbols.json`, `high_symbols.atlas`, `feather.json`, `lantern.json`, `eye.json`, `owl.json`, `low_symbols.atlas`, `10.json`, `j.json`, `q.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/night-of-nyx/v11/)

## Звуковые сигналы · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `sounds.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/night-of-nyx/v11/)

## Звуки и музыка · карта клиента

*Настройки клиента*

Имена взяты из звуковой карты этой версии. Они позволяют найти дорожки остановки, расчёта или перехода. Синхронность с жестом и слышимая громкость требуют записи.

| Группа | Идентификаторы |
|---|---|
| Посадка и остановки | `sfx_reelstop`, `sfx_scatter_land` |
| Выигрыш и счёт | `sfx_bloodmoon_win`, `sfx_char_win_l`, `sfx_char_win_w`, `sfx_countup_loop`, `sfx_moon_win`, `sfx_multiplier_win`, `sfx_popup_bigwin_in`, `sfx_popup_bigwin_out` |
| scene | `ambient_basegame`, `ambient_freegame`, `bgm_basegame`, `bgm_freegame` |
| mechanic | `sfx_multiplier_land`, `sfx_multiplier_win` |

[Источник](https://valkyrie.live.engine.io/night-of-nyx/v11/assets/audio/sounds.json)

## Задний план и оформление поля · длительности клипов

*Настройки клиента*

Риг `background_basegame.skel`, версия формата Spine 4.2.43, костей: 65. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| idle | 13.333 с |

[Источник](https://valkyrie.live.engine.io/night-of-nyx/v11/assets/spines/foreground/background_basegame.skel)

## Вход, выход и бонусная сцена · длительности клипов

*Настройки клиента*

Риг `outro.skel`, версия формата Spine 4.2.43, костей: 217. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| idle | 8.000 с |
| in | 2.000 с |
| out | 1.333 с |

[Источник](https://valkyrie.live.engine.io/night-of-nyx/v11/assets/spines/intro_outro/outro.skel)

## Выигрышные экраны и счёт · длительности клипов

*Настройки клиента*

Риг `popup_bigwin.skel`, версия формата Spine 4.2.43, костей: 356. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| idle | 4.000 с |
| idle_long | 16.667 с |
| in | 2.000 с |
| out | 2.000 с |

[Источник](https://valkyrie.live.engine.io/night-of-nyx/v11/assets/spines/win_popups/popup_bigwin.skel)

## Показатели Engine Insights

*Справка*

Оборот 2 340 969 USD · игроков 12 714 · ставок 10 159 782 · RTP 96.70% · дата релиза по данным Engine 2026-10-28.

[Источник](https://studio.engine.io/insights/games/valkyrie/night-of-nyx?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Серия кадров · Справка · Рендер рига · Опубликованный кадр · Настройки клиента |
| Символы и их движение | Справка · Рендер рига · Данные повтора · Кадры публичного повтора · Настройки клиента |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора · Журнал демо · Настройки клиента |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Серия кадров · Опубликованный кадр |
| Вход в бонус | Настройки клиента |
| Бонусная игра | Данные публичного повтора · Настройки клиента |
| Выход и зачисление | Настройки клиента |
| Маскот и взаимодействия | Серия кадров · Настройки клиента |
| Задний план и эффекты | Серия кадров · Рендер рига · Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Запись демо · Журнал демо · Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `cb87969bb2743c99a9f0`

[Engine Insights](https://studio.engine.io/insights/games/valkyrie/night-of-nyx)

[Обложка издателя](https://studio.engine.io/api/asset/image/01a18079-6c91-7786-812b-3bdaa20d2bb6)

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `b3f6290adf1934833291` | `references/observed/203/field.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `c08a37a578a53220b650` | `references/sources/catalog-2026-11.csv` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `61dba9427e58fc98a107` | `references/rig-previews/valkyrie--night-of-nyx.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `4253cd0eac5cc55dbc4a` | `references/replays/195.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `a85a517bdb39dc3b0af6` | `references/replays/195.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `45e7002859cb7bf7c53e` | `references/studio-media/203-0.jpg` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `2820a870f0112aa2b731` | `references/observed/203/idle-b.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `8f950babc6d90ccd10ad` | `references/observed/203/spin-c.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `fe43cf5f22856dfbd183` | `references/observed/203/spin-d.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `be07cea4c49a90d12538` | `references/observed/203/panel-3.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `8611a6dc4f61ce0bd32e` | `references/observed/203/layout-landscape.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `4d1df92f5e6b87dd7df6` | `references/observed/203/layout-portrait.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `555cfa32d47c6946bde6` | `references/observed/203/launch-initial.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `dfdf20a8df1b0429c9f3` | `references/observed/203/opening.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `167ec1aa6c00ad79ba26` | `references/observed/203/entry-1.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `668a29b182e22de18055` | `references/observed/203/spin-a.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `582107626c663407da55` | `references/observed/203/spin-b.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `041eccc98af72e213cdc` | `references/observed/203/base-repeat-2-1.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `6c3110c59e30538cd524` | `references/observed/203/base-repeat-2-2.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `e9ef2bd5eb66eabc7f6e` | `references/observed/203/base-repeat-2-3.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `5104bfb375e63e41fa76` | `references/observed/203/base-repeat-2-4.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `1af8de88e05a83e6e799` | `references/observed/203/base-repeat-3-1.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `ee264576631bd3f4d70f` | `references/observed/203/base-repeat-3-2.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `4a3809ccb160a6f27c10` | `references/observed/203/base-repeat-3-3.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `b701c9c9d67497cd9719` | `references/observed/203/base-repeat-3-4.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `11021a6719b865592371` | `references/observed/203/base-repeat-4-1.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `2a1b03dab9233dbd0ed6` | `references/observed/203/base-repeat-4-2.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `f5fb9d3dd9712d180144` | `references/observed/203/base-repeat-4-3.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `0075b216e5eb037c2f2b` | `references/observed/203/base-repeat-4-4.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `ce69b688e4d0e828860e` | `references/observed/203/controls-attempt.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `f92ad845973ad3e0606a` | `references/observed/203/panel-1.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `0299908b5d20101a4645` | `references/observed/203/panel-2.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `8cd6eea0cfe2b74d970b` | `references/observed/203/panel-4.jpg` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `fe4b8a5a59762de6ffca` | `references/observed/203/demo.webm` | [fe4b8a5a59762de6ffca.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/fe4b8a5a59762de6ffca.webm) |
| `57397ad074dec7edf9ee` | `references/observed/203/spin.opus` | [57397ad074dec7edf9ee.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/57397ad074dec7edf9ee.opus) |
| `07915b6a5f549f24656a` | `references/observed/203/audio-levels.png` | [atlas-files-030.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-030.zip) |
| `392df7f3bddf82a0a618` | `references/replay-scenes/203/Кадры.html` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `7d686f2a69bfaf047fae` | `references/replay-scenes/203/open-0.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `15b6c4a30d910afbd483` | `references/replay-scenes/203/play-16.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `13887cba0543ab49dc14` | `references/replay-scenes/203/play-19.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `5bf7e47912531966e1fb` | `references/replay-scenes/203/play-21.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `a9cf085a2f697c24051b` | `references/replay-scenes/203/replay.webm` | [a9cf085a2f697c24051b.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/a9cf085a2f697c24051b.webm) |
| `89f0db0f329bfe08e46c` | `references/replay-scenes/203/play-20.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `b1e74f91f17dfd6172b3` | `references/replay-scenes/203/play-24.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `ff8992c045d35f2d009d` | `references/replay-scenes/203/play-31.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `3c5d43fc8cb7476a379e` | `references/published-scenes/valkyrie--night-of-nyx-1.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `37b99ad4e26a454fd806` | `references/published-scenes/valkyrie--night-of-nyx-2.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `946e0de050717921f8f3` | `references/published-scenes/valkyrie--night-of-nyx-3.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `cb87969bb2743c99a9f0` | `references/production/195-night-of-nyx.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
