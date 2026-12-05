# Psycho Circus · Twisted Soul Studios

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№125 среди слотов, №131 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/twisted-soul-studios/psycho-circus?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/twisted-soul-studios/psycho-circus)

## Рисовка и читаемость · Живописный фон, Объём и блики

*Опубликованный кадр*

Внутри поля золотые лампочки очерчивают каждый барабан, а серебристый шатёр и круг луны связывают рамку с цирковым фоном. Камера стримера и чат вынесены в отдельную правую колонку записи, поэтому их рамки нужно отличать от оформления самой игры.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `f6ecdddca0094d29c894`

[Источник](https://x.com/twisted_slots/status/2119222341758566620)

## Исход Mystery на поле 5×3

*Справка*

Базовое поле считает 243 ways. Mystery может закончиться пустым исходом либо открыть Bonus, Super или Hidden. Это четыре разных результата одного выбора. Источник — ноябрьский срез до 26.11.2026.

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `c08a37a578a53220b650`

## Проверка для своего прототипа

*Гипотеза*

Проверь окончание пустого Mystery. Используй завершённую короткую реакцию и возврат кнопки, чтобы игрок мог понять конец события без ожидания второго экрана.

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `c08a37a578a53220b650`

## У одного сигнала ламп видны короткие пары и длинные промежутки

*Журнал демо*

После spin-start.mp3 на 2,275 с первый lights-land.mp3 появился через 81 мс. Следующие четыре вызова того же файла образуют две близкие пары — 2,876 и 2,944 с, затем 3,458 и 3,521 с. Внутри пар прошло 68 и 63 мс, между ними 514 мс. Такая запись помогает проверить, различаются ли при прослушивании отдельные вспышки или каждая пара ощущается одним акцентом.

Отметки одного демосеанса отсчитаны от команды спина. Это время вызовов Web Audio в браузере. Для измерения слышимого начала, громкости и наложения дорожек нужен звукозаписанный сигнал.

[Источник](https://twisted-soul-studios.live.engine.io/psycho-circus/v11/)

[Источник](https://twisted-soul-studios.live.engine.io/psycho-circus/v11/sound/lights-land.mp3)

[Источник](https://twisted-soul-studios.live.engine.io/psycho-circus/v11/sound/spin-start.mp3)

## Арена работает как рамка для лица · иллюстрация издателя

*Обложка*

У клоуна красные глаза и улыбка в центре, за воротником видна синяя арена с флажками и силуэтами зрителей. Золотые края колпака сохраняют границу фигуры на пёстром красно-синем фоне.

[Опубликованная иллюстрация · Engine Insights · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `8e70eec4f08d34689eb0`

[Источник](https://studio.engine.io/api/asset/image/01a15848-fb8e-7da4-859a-397694c90909)

## Маскот и огни шатра сохраняют положение во время спина

*Серия кадров*

По краям поля горят лампы, над ним натянут полосатый тент, справа на отдельной тумбе стоит клоун. Между двумя выбранными кадрами резкие знаки сменяются продольными штрихами всех пяти барабанов. Лампы и обувь клоуна остаются на исходных местах. При уменьшении окна можно проверить, что тумба с артистом не съедает край крайнего барабана.

[19.97–20.58 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `c3e1a3e405808c325dea`

[4.70–5.31 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `5beec6096b276f29aebe`

[Источник](https://twisted-soul-studios.live.engine.io/psycho-circus/v11/)

## Меню покупки различает активацию и разовую покупку

*Серия кадров*

В верхней строке BONUS MENU есть ALL, SPINS и BONUS. На четырёх видимых карточках две бирюзовые кнопки ACTIVATE и две фиолетовые BUY. Ставка и баланс перенесены в нижнюю строку; при выборе BONUS за $100 поверх затемнённого меню появляется отдельная карточка CANCEL / BUY $100. Проверяй, видно ли перед вторым нажатием, включается модификатор или покупается один раунд.

[52.61–53.27 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `5c6fac5810dbde306028`

[54.39–55.06 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `b12e67cd1b29cf3e5a90`

[Источник](https://twisted-soul-studios.live.engine.io/psycho-circus/v11/)

## Три скаттера сначала занимают клетки, затем вспыхивают вместе

*Серия кадров*

После покупки BONUS в нижнем ряду фиксируются три золотых SCATTER. На одном кадре ещё движутся правые барабаны, на следующем поле резкое, после этого фон клеток темнеет и свет собирается у трёх нижних знаков. Условие входа читается на самом поле ещё до следующей сцены. Метки относятся к последовательности съёмки этого сеанса.

[9.38–9.97 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `b2e7e6fdfde8b8513f03`

[12.34–12.97 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `e5ca7c061fa5bdf68c27`

[15.95–16.55 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `cda94f5f0addcef548db`

[Источник](https://twisted-soul-studios.live.engine.io/psycho-circus/v11/)

## Перед общим акцентом на скаттерах проходит 2,32 секунды записи

*Замер по записи*

В дубле платного BONUS за $100 при ставке $1 на 67,48 с правый барабан ещё смазан. На 67,52 с все три его знака резкие. На 69,80 с обычные символы остаются яркими, на 69,84 с они заметно темнеют, а три скаттера нижнего ряда сохраняют свет. От первой полностью читаемой доски до этого общего акцента прошло 2,32 с. Метки взяты из непрерывного WebM с шагом 0,04 с, неопределённость интервала из-за дискретизации — до одного кадра. Это время конкретной записи в браузере. В прототипе проверь, что добавляет пауза после остановки последнего барабана, если все три скаттера уже узнаваемы.

[Две границы интервала в исходной временной шкале · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) · `7a9e098906ab0b7efe7e`

[Источник](https://twisted-soul-studios.live.engine.io/psycho-circus/v11/)

## В Psycho Circus три скаттера получили общий акцент с остановкой

*Журнал демо*

В спине после выбора режима три вызова scatter-land совпали с первым, третьим и четвёртым reel-stop с точностью регистрации 1 мс. Пятая остановка отмечена отдельным вызовом, а до запуска wheel-spin после неё прошло 3,029 с. В похожей сцене отдельно проверь совпадение акцента с появлением скаттера и длину интервала до следующего действия колеса. Журнал отмечает вызовы AudioBufferSourceNode.start по часам страницы. Для измерения слышимого начала и оценки громкости нужен звуковой сигнал.

[Журнал вызовов звуковых файлов с относительным временем · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) · `a704fac4a3c5aa978201`

[Источник](https://twisted-soul-studios.live.engine.io/psycho-circus/v11/)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 19. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 2 демораунда(ов).

[Кадр сеанса · 14.53–15.12 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `2f6016f17b69e5d15a22`

[Кадр сеанса · 16.92–17.05 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `4d33b849d40fbbfb8619`

[Кадр сеанса · 17.62–18.72 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `f576d8454d64d209d3fb`

[Кадр сеанса · 19.97–20.58 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `c3e1a3e405808c325dea`

[После ввода спина · 1.06–1.69 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `c06f2e981477f6fac86f`

[После ввода спина · 2.84–3.45 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `51fa408fde9ec58b5808`

[После ввода спина · 4.70–5.31 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `5beec6096b276f29aebe`

[После ввода спина · 7.59–7.73 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `e405916090742268d1ff`

[Кадр сеанса · 34.14–34.27 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `a42c60ac5971f7ef6350`

[Кадр сеанса · 40.06–40.17 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `55ff1c0c4b17b500d6d1`

[Кадр сеанса · 45.41–46.00 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `7b2c3100985d79aa7a31`

[Кадр сеанса · 52.61–53.27 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `5c6fac5810dbde306028`

[Кадр сеанса · 54.39–55.06 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `b12e67cd1b29cf3e5a90`

[После подтверждения в демо · 0.52–1.12 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `60260f707a9d7aca5f3a`

[После подтверждения в демо · 3.44–4.03 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `61ee5103bd6775b3b49d`

[После подтверждения в демо · 6.41–7.00 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `04aced80b20dc7bed71f`

[После подтверждения в демо · 9.38–9.97 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `b2e7e6fdfde8b8513f03`

[После подтверждения в демо · 12.34–12.97 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `e5ca7c061fa5bdf68c27`

[После подтверждения в демо · 15.95–16.55 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `cda94f5f0addcef548db`

[Источник](https://twisted-soul-studios.live.engine.io/psycho-circus/v11/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `reveal` → `finalWin`.
- Ответ 2, есть выплата. `reveal` (9×) → `bonusStart` → `bonusSpin` (8×) → `horn` → `tumble` (3×) → `charge` → `win` (2×) → `bonusEnd` → `finalWin`.

[Источник](https://twisted-soul-studios.live.engine.io/psycho-circus/v11/)

## Движение до ввода · сравнение кадров

*Серия кадров*

От окончания первого захвата до начала второго прошло 1,25 с. При делении экрана на девять зон больше всего изменившихся пикселей оказалось в центре. Изменения выше порога затронули около 24,3% уменьшенного кадра. Слева и посередине показаны исходные состояния, справа изменения выделены тёплым цветом. Между захватами не подавалась команда спина, наведения или нажатия. Причину движения можно уточнить по видео.

[Два состояния до спина и карта различий · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `ebfd949d90836c3f78b7`

[Источник](https://twisted-soul-studios.live.engine.io/psycho-circus/v11/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) · `90717066e5747264a865`

[Источник](https://twisted-soul-studios.live.engine.io/psycho-circus/v11/)

## После подтверждения режима · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После подтверждения режима · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `bdd1d63c6ada9436a723`

[Источник](https://twisted-soul-studios.live.engine.io/psycho-circus/v11/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 24 с от открытия. Действие на окне подтверждения отмечено около 56 с.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/817f23f3530112b4c82c.webm)

[Источник](https://twisted-soul-studios.live.engine.io/psycho-circus/v11/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 6,0 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 5,8 с от начала аудиозаписи (-18,7 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 250–1200 Гц (63% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/d1c73ae85add6d0a4e10.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) · `eef06689639a2d1781d1`

[Источник](https://twisted-soul-studios.live.engine.io/psycho-circus/v11/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.514 с | `press.mp3` | — |
| 2.275 с | `spin-start.mp3` | — |
| 2.356 с | `lights-land.mp3` | — |
| 2.876 с | `lights-land.mp3` | — |
| 2.944 с | `lights-land.mp3` | — |
| 3.458 с | `lights-land.mp3` | — |
| 3.521 с | `lights-land.mp3` | — |

[Источник](https://twisted-soul-studios.live.engine.io/psycho-circus/v11/)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 21, именованных клипов — 61. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| wild.json · win · `Анимации.html#game=125&q=wild.json+win` | Последний ключ 1,85 с | Метки 0,1 с — `open` / 0,34 с — `letter` / 0,47 с — `letter` / … / 1,36 с — `close`. Кости `tent`, `flap_l`, `flap_r`, `flag`. |
| dog.json · win · `Анимации.html#game=125&q=dog.json+win` | Последний ключ 1,85 с | Метки 0,06 с — `swell` / 0,78 с — `full` / 1,2 с — `release`. Кости `hop`, `squash`, `body_f`, `ball`. |
| scatter.json · win · `Анимации.html#game=125&q=scatter.json+win` | Последний ключ 1,9 с | Метки 0,2 с — `spin` / 0,9 с — `peak` / 1,6 с — `stop`. Кости `wheel`, `ban_l`, `ban_m`, `ban_r`. |
| cleaver.json · win · `Анимации.html#game=125&q=cleaver.json+win` | Последний ключ 1,25 с | Метки 0,3 с — `chop` / 0,37 с — `bite` / 0,86 с — `free`. Кости `chop`, `handle`. |
| low_10.json · win · `Анимации.html#game=125&q=low_10.json+win` | Последний ключ 0,95 с | Метки 0,12 с — `light` / 0,44 с — `down` / 0,78 с — `dark`. Кости `letter`, `bulb`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=125`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Слева и над барабанами видны название шоу и навес циркового шатра. Две рыжие розетки на поле помечены SCATTER, ещё одна находится ниже справа.

Худощавый ведущий в длинном фиолетовом костюме стоит справа от поля на тумбе. При остановленном поле он не закрывает значения символов.

Над колонками горят отдельные ячейки множителей. Счётчик FREE 7 SPINS находится на тумбе справа под ведущим.

Счётчик на тумбе показывает два оставшихся вращения, а верхние множители остаются над сеткой с цирковыми лампами.

Правый счётчик показывает ноль, при этом ещё видны размытые вертикальные символы и контур подсвеченного столбца.

Сетка уступила красной сцене. Под стоящей в центре артисткой размещены ранг DAREDEVIL и отдельная строка денежной суммы.

Среди источников есть кадры записи студии с таймкодами публикации. Длительности отдельных переходов в клиенте не измерены.

[Источник](https://x.com/twisted_slots/status/2119222341758566620)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, публикация студии. [Оригинал 1](https://pbs.twimg.com/amplify_video_thumb/2119222178457554944/img/cmam5DKjaQa8PKoR.jpg)

[Psycho Circus · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `f6ecdddca0094d29c894`

[Источник](https://x.com/twisted_slots/status/2119222341758566620)

## Бонусный режим · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, студия игры. [Оригинал 1](https://x.com/twisted_slots/status/2119222341758566620) · [Оригинал 2](https://x.com/twisted_slots/status/2119222341758566620) · [Оригинал 3](https://x.com/twisted_slots/status/2119222341758566620)

[Psycho Circus · бонусный режим · 16 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `d6d68e469ce8597582d8`

[Psycho Circus · бонусный режим · 42 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `da820e34d1fa10681dbc`

[Psycho Circus · бонусный режим · 70 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `6d89085084cd9c464956`

[Источник](https://x.com/twisted_slots/status/2119222341758566620)

## Выход из бонуса · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, студия игры. [Оригинал 1](https://x.com/twisted_slots/status/2119222341758566620)

[Psycho Circus · выход из бонуса · 99 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `9c66e01645f79217bb43`

[Источник](https://x.com/twisted_slots/status/2119222341758566620)

## Материал издателя · видеозапись

*Опубликованное видео*

Студия опубликовала запись игрового эпизода с тремя скаттерами. Полная длительность публикации — 103.007 с. Время отдельной фазы нужно измерять внутри клипа.

[Открыть публикацию студии](https://x.com/twisted_slots/status/2119222341758566620)

[Источник](https://x.com/twisted_slots/status/2119222341758566620)

## Выигрышные экраны и счёт · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `max-win.mp3`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://twisted-soul-studios.live.engine.io/psycho-circus/v11/assets/index-Bn41dK-N.js)

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `scatter-land.mp3`, `bonus-trigger.mp3`, `bonus-intro.mp3`, `bonus-start.mp3`, `retrigger.mp3`, `bonus-total.mp3`, `bonus-end.mp3`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://twisted-soul-studios.live.engine.io/psycho-circus/v11/assets/index-Bn41dK-N.js)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `reel-stop.mp3`, `sym-wild.mp3`, `tumble-pop.mp3`, `tumble-land.mp3`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://twisted-soul-studios.live.engine.io/psycho-circus/v11/assets/index-Bn41dK-N.js)

## Звуковые сигналы · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `press.mp3`, `refuse.mp3`, `insufficient.mp3`, `error.mp3`, `speed-change.mp3`, `autoplay-stop.mp3`, `autoplay-start.mp3`, `spin-start.mp3`, `horn-honk.mp3`, `horn-fly.mp3`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://twisted-soul-studios.live.engine.io/psycho-circus/v11/assets/index-Bn41dK-N.js)

## Показатели Engine Insights

*Справка*

Оборот 4 054 893 USD · игроков 3 617 · ставок 337 751 · RTP 96.03% · дата релиза по данным Engine 2026-10-21.

[Источник](https://studio.engine.io/insights/games/twisted-soul-studios/psycho-circus?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Отдельного разбора пока нет |
| Поле, рисовка и нижняя панель | Опубликованный кадр · Справка · Серия кадров |
| Символы и их движение | Серия кадров · Замер по записи · Журнал демо · Настройки клиента |
| Выигрыш и крупные суммы | Журнал демо · Настройки клиента |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Серия кадров · Кадры демо · Опубликованный кадр |
| Вход в бонус | Серия кадров · Замер по записи · Кадры демо · Настройки клиента |
| Бонусная игра | Серия кадров · Замер по записи · Опубликованный кадр · Настройки клиента |
| Выход и зачисление | Опубликованный кадр · Настройки клиента |
| Маскот и взаимодействия | Серия кадров |
| Задний план и эффекты | Опубликованный кадр · Серия кадров · Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Журнал демо · Запись демо · Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `d271cd11d20e631c3c8c`

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `f6ecdddca0094d29c894` | `references/published-scenes/twisted-soul-studios--psycho-circus-1.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `c08a37a578a53220b650` | `references/sources/catalog-2026-11.csv` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `8e70eec4f08d34689eb0` | `references/studio-media/131-0.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `c3e1a3e405808c325dea` | `references/observed/131/idle-b.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `5beec6096b276f29aebe` | `references/observed/131/spin-c.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `5c6fac5810dbde306028` | `references/observed/131/panel-4.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `b12e67cd1b29cf3e5a90` | `references/observed/131/buy-choice.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `b2e7e6fdfde8b8513f03` | `references/observed/131/feature-4.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `e5ca7c061fa5bdf68c27` | `references/observed/131/feature-5.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `cda94f5f0addcef548db` | `references/observed/131/feature-6.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `7a9e098906ab0b7efe7e` | `references/studio-media/psycho-trigger.jpg` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `a704fac4a3c5aa978201` | `references/studio-media/audio-calls-131.json` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `2f6016f17b69e5d15a22` | `references/observed/131/opening.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `4d33b849d40fbbfb8619` | `references/observed/131/entry-1.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `f576d8454d64d209d3fb` | `references/observed/131/field.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `c06f2e981477f6fac86f` | `references/observed/131/spin-a.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `51fa408fde9ec58b5808` | `references/observed/131/spin-b.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `e405916090742268d1ff` | `references/observed/131/spin-d.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `a42c60ac5971f7ef6350` | `references/observed/131/panel-1.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `55ff1c0c4b17b500d6d1` | `references/observed/131/panel-2.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `7b2c3100985d79aa7a31` | `references/observed/131/panel-3.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `60260f707a9d7aca5f3a` | `references/observed/131/feature-1.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `61ee5103bd6775b3b49d` | `references/observed/131/feature-2.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `04aced80b20dc7bed71f` | `references/observed/131/feature-3.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `ebfd949d90836c3f78b7` | `references/observed/131/idle-motion.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `90717066e5747264a865` | `references/observed/131/spin-sequence.jpg` | [atlas-files-022.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-022.zip) |
| `bdd1d63c6ada9436a723` | `references/observed/131/feature-sequence.jpg` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `817f23f3530112b4c82c` | `references/observed/131/demo.webm` | [817f23f3530112b4c82c.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/817f23f3530112b4c82c.webm) |
| `d1c73ae85add6d0a4e10` | `references/observed/131/spin.opus` | [d1c73ae85add6d0a4e10.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/d1c73ae85add6d0a4e10.opus) |
| `eef06689639a2d1781d1` | `references/observed/131/audio-levels.png` | [atlas-files-021.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-021.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `d6d68e469ce8597582d8` | `references/published-scenes/twisted-soul-studios--psycho-circus-clip-016.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `da820e34d1fa10681dbc` | `references/published-scenes/twisted-soul-studios--psycho-circus-clip-042.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `6d89085084cd9c464956` | `references/published-scenes/twisted-soul-studios--psycho-circus-clip-070.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `9c66e01645f79217bb43` | `references/published-scenes/twisted-soul-studios--psycho-circus-clip-099.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `d271cd11d20e631c3c8c` | `references/production/125-psycho-circus.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
