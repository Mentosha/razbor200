# Fat Stacks · JUNKIE STUDIOS

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№79 среди слотов, №84 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/junkie-studios/fat-stacks?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/junkie-studios/fat-stacks)

## Рисовка и читаемость · Контурная иллюстрация, Плоская заливка

*Серия кадров*

У Fat Stacks поле и кнопки выглядят как детали уличной вывески. Изображения бургеров и картошки встречаются как небольшие символы внутри, так и как крупные фигуры снаружи. Толстый контур и большие участки сплошного цвета позволяют различить масштабы объектов даже на ярком голубом фоне.

[Два бургера отмечают ожидание третьего · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `8322893e8c7270295f11`

[Источник](https://junkie-studios.live.engine.io/fat-stacks/v11/)

## Сумма меток превращается в коэффициент барабана

*Справка*

При VS барабан становится wild, равным сумме меток под ним. Скрытый бонус имеет шесть стадий; на шестой младший символ еды становится wild на весь оставшийся раунд. Между спинами нажатие на персонажа меняет его внешность.

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `c08a37a578a53220b650`

## Режимы и условия

*Справка*

В архиве описаны стадии Hidden, но не весь перечень прямых покупок.

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `c08a37a578a53220b650`

## Проверка для своего прототипа

*Гипотеза*

Сначала подсветите только метки под раскрывающимся VS, затем перенесите сумму в колонку. Изменение облика героя по нажатию полезно тестировать отдельно от расчётных событий.

## Ожидание запускается вместе со вторым сигналом бонусного символа

*Журнал демо*

На 3,532, 3,592 и 3,652 с зарегистрированы три вызова с одинаковым шагом 60 мс — две разные остановки, затем fat_stacks_bonus_land_01. Через 497 мс появляется fat_stacks_bonus_land_02. Спустя ещё 1 мс вызывается fat_stacks_anticipation. Имена и порядок показывают, к какому из двух бонусных акцентов в этом раунде присоединяется ожидание.

Отметки одного демосеанса отсчитаны от команды спина. Это время вызовов Web Audio в браузере. Для измерения слышимого начала, громкости и наложения дорожек нужен звукозаписанный сигнал.

[Источник](https://junkie-studios.live.engine.io/fat-stacks/v11/)

## Два бургера отмечают ожидание третьего

*Серия кадров*

Над сеткой отдельная горизонтальная лента с едой, под ней цветной циферблат, справа мужчина в костюме. В промежуточном состоянии первые две колонки уже заполнены. Среди них яркими остаются два бургера SCATTER, а обычные овощи, улица и верхняя лента темнеют. Затем появляется часть третьей колонки, выглядят ярче фон и еда, обе правые колонки пока пусты. На таких кадрах хорошо различимы граница остановки и две уже собранные метки.

[12.80–13.45 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `8322893e8c7270295f11`

[6.50–6.64 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `08892df5802922f6160f`

[25.86–26.41 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `eb65868306c5dd73a907`

## Сколько кадр удерживает два SCATTER

*Серия кадров*

В 22,20 с передние колонки ещё заполняются. К 22,72 с видны оба бургера SCATTER, один вверху первого столбца, второй ниже во втором. В 23,20–25,72 с оба остаются яркими, улица и обычные символы затемнены. В 26,20 с появляется размытый символ в третьем столбце, к 26,72 с третий столбец читается и фон снова светлый. К 29,20 с правая колонка ещё в движении. Шаг выборки 0,50 с. В этом спине свет указывает на два уже выпавших бургера, а обычная яркость возвращается до остановки всего поля.

[Иллюстрация к наблюдению · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-005.zip) · `b3f7b24b0a4bf513f3de`

[Источник](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/69219c594bacfaf1c88b.webm)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 12. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 1 демораунда(ов).

[Кадр сеанса · 8.55–9.16 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `2cac082a1234e524a1d7`

[Кадр сеанса · 12.09–12.72 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `3bd425cccf95f3efbff1`

[Кадр сеанса · 12.80–13.45 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `8322893e8c7270295f11`

[Кадр сеанса · 14.61–15.14 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `feb3f1b0833872979d2d`

[После ввода спина · 1.16–1.28 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `afa47d8e12cdea948c7b`

[После ввода спина · 2.34–2.47 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `4082057776f04cd7a932`

[После ввода спина · 4.12–4.25 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `3072b2beaafa81c66744`

[После ввода спина · 6.50–6.64 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `08892df5802922f6160f`

[Кадр сеанса · 25.86–26.41 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `eb65868306c5dd73a907`

[Кадр сеанса · 29.39–29.92 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `0f6ed32ad583546e5dc6`

[Кадр сеанса · 34.06–34.16 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `f815394179fe422f75d1`

[Кадр сеанса · 38.81–38.89 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `fe81f76d0db7e629ef17`

[Источник](https://junkie-studios.live.engine.io/fat-stacks/v11/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `reveal` → `setTotalWin` → `finalWin`.

[Источник](https://junkie-studios.live.engine.io/fat-stacks/v11/)

## Движение до ввода · сравнение кадров

*Серия кадров*

От окончания первого захвата до начала второго прошло 1,16 с. При делении экрана на девять зон больше всего изменившихся пикселей оказалось внизу справа. Изменения выше порога затронули около 0,8% уменьшенного кадра. Слева и посередине показаны исходные состояния, справа изменения выделены тёплым цветом. Между захватами не подавалась команда спина, наведения или нажатия. Причину движения можно уточнить по видео.

[Два состояния до спина и карта различий · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `b5feba6663a6904a2104`

[Источник](https://junkie-studios.live.engine.io/fat-stacks/v11/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `a2f9d2a07ece5da43b9f`

[Источник](https://junkie-studios.live.engine.io/fat-stacks/v11/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 18 с от открытия.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/69219c594bacfaf1c88b.webm)

[Источник](https://junkie-studios.live.engine.io/fat-stacks/v11/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 6,2 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 3,2 с от начала аудиозаписи (-15,2 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 250–1200 Гц (31% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/296ebaea82975939ce76.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) · `9c555df73e3c871be4b3`

[Источник](https://junkie-studios.live.engine.io/fat-stacks/v11/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.065 с | `fat_stacks_spin_button.m4a` | — |
| 3.532 с | `fat_stacks_reel_stop_01.m4a` | — |
| 3.592 с | `fat_stacks_reel_stop_02.m4a` | — |
| 3.652 с | `fat_stacks_bonus_land_01.m4a` | — |
| 4.149 с | `fat_stacks_bonus_land_02.m4a` | — |
| 4.150 с | `fat_stacks_anticipation.m4a` | — |

[Источник](https://junkie-studios.live.engine.io/fat-stacks/v11/)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 6, именованных клипов — 111. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| char_fatman.json · stage1/char_win · `Анимации.html#game=079&q=char_fatman.json+stage1%2Fchar_win` | Последний ключ 1,46667 с | Кости `char_fx1_1`, `char_fx1_2`, `char_fx1_3`, `char_fx1_4`. |
| char_faxuty.json · stage1/char_win · `Анимации.html#game=079&q=char_faxuty.json+stage1%2Fchar_win` | Последний ключ 1,46667 с | Кости `char_fx1_1`, `char_fx1_2`, `char_fx1_3`, `char_fx1_4`. |
| item_w_2_3.json · w2_Vertical transition · `Анимации.html#game=079&q=item_w_2_3.json+w2_Vertical+transition` | Последний ключ 2,66667 с | Кости `fx_juice`, `w3_expand_1`, `w3_expand_1_1`, `w3_expand_1_2`. |
| symb.json · s_trigger · `Анимации.html#game=079&q=symb.json+s_trigger` | Последний ключ 1,33333 с | Кости `bot`, `bot2`, `bot3`, `bot4`. |
| logo.json · logo_idle · `Анимации.html#game=079&q=logo.json+logo_idle` | Последний ключ 2 с | Кости `logo_ff`, `logo_ketchup`, `logo_scale`, `logo_text_fat`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=079`

## Материал издателя · иллюстрация к релизу

*Обложка*

Анонс Junkie Studios о релизе Fat Stacks у Rainbet.

[Открыть публикацию студии](https://x.com/JunkieXStudios/status/2123164368921849911)

[Источник](https://x.com/JunkieXStudios/status/2123164368921849911)

## Показатели Engine Insights

*Справка*

Оборот 6 551 342 USD · игроков 13 652 · ставок 1 255 560 · RTP 96.50% · дата релиза по данным Engine 2026-11-17.

[Источник](https://studio.engine.io/insights/games/junkie-studios/fat-stacks?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Отдельного разбора пока нет |
| Поле, рисовка и нижняя панель | Серия кадров · Справка |
| Символы и их движение | Справка · Журнал демо |
| Выигрыш и крупные суммы | Журнал демо |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка |
| Вход в бонус | Отдельного разбора пока нет |
| Бонусная игра | Журнал демо |
| Выход и зачисление | Отдельного разбора пока нет |
| Маскот и взаимодействия | Отдельного разбора пока нет |
| Задний план и эффекты | Отдельного разбора пока нет |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Журнал демо · Запись демо |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `653e6462017b7d11c95a`

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `8322893e8c7270295f11` | `references/observed/084/field.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `c08a37a578a53220b650` | `references/sources/catalog-2026-11.csv` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `08892df5802922f6160f` | `references/observed/084/spin-d.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `eb65868306c5dd73a907` | `references/observed/084/panel-1.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `b3f7b24b0a4bf513f3de` | `references/gallery/fat-stacks-two-scatters-pts.jpg` | [atlas-files-005.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-005.zip) |
| `69219c594bacfaf1c88b` | `references/observed/084/demo.webm` | [69219c594bacfaf1c88b.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/69219c594bacfaf1c88b.webm) |
| `2cac082a1234e524a1d7` | `references/observed/084/opening.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `3bd425cccf95f3efbff1` | `references/observed/084/entry-1.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `feb3f1b0833872979d2d` | `references/observed/084/idle-b.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `afa47d8e12cdea948c7b` | `references/observed/084/spin-a.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `4082057776f04cd7a932` | `references/observed/084/spin-b.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `3072b2beaafa81c66744` | `references/observed/084/spin-c.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `0f6ed32ad583546e5dc6` | `references/observed/084/panel-2.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `f815394179fe422f75d1` | `references/observed/084/panel-3.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `fe81f76d0db7e629ef17` | `references/observed/084/panel-4.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `b5feba6663a6904a2104` | `references/observed/084/idle-motion.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `a2f9d2a07ece5da43b9f` | `references/observed/084/spin-sequence.jpg` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `296ebaea82975939ce76` | `references/observed/084/spin.opus` | [296ebaea82975939ce76.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/296ebaea82975939ce76.opus) |
| `9c555df73e3c871be4b3` | `references/observed/084/audio-levels.png` | [atlas-files-016.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-016.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `653e6462017b7d11c95a` | `references/production/079-fat-stacks.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
