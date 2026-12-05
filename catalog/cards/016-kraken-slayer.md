# Kraken Slayer · Paperclip Gaming

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№16 среди слотов, №17 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/paperclip/kraken-slayer?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/paperclip/kraken-slayer)

## Рисовка и читаемость · Контурная иллюстрация, Плоская заливка

*Опубликованный кадр*

У пирата, рыбьей пасти и извивающегося вокруг рамы щупальца общий чёткий контур. Зелёная палитра фона переходит на поле, зато фиолетовое щупальце и розовый FS заметны на обоих планах. Верх поля заканчивается костяными черепами по углам.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `8764ea29635fb8e2e4d4`

[Источник](https://bonustiime.com/slots/all-slots/kraken-slayer/)

## Победа над Кракеном фиксирует достигнутую ступень

*Справка*

Восемь одинаковых символов запускают выплату и падение. Внутри серии каскадов растёт общий множитель. Во фриспинах у него есть нижний предел, в Epic он начинается с ×8. Специальный спин стартует с ×256, победа над Кракеном даёт респин с достигнутым множителем.

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `c08a37a578a53220b650`

## Режимы и условия

*Справка*

В архиве меню зафиксированы Ante, Super, Epic, отдельный спин на Кракена и несколько Mystery с раскрытыми шансами.

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `c08a37a578a53220b650`

## Проверка для своего прототипа

*Гипотеза*

По итогам атаки перенесите достигнутое число в постоянный индикатор минимума. После нового спина зритель должен отличить сохранённый предел от текущей ступени каскада.

## Кнопка и начало вращения разделены одной миллисекундой

*Журнал демо*

Клиент вызвал p_shared_click через 55 мс после команды. Через 56 мс он уже вызвал p_krsl_reel_start и два запуска p_krsl_reel_spin_loop. Три остановки отмечены на 2,359, 2,948 и 4,124 с. Каждой соответствует свой фрагмент приземления символа в ту же миллисекунду. Через 1,254 с после третьей пары отдельным вызовом идёт p_krsl_char_anim_laugh_2. В этом раунде у кнопки, остановок и персонажа есть собственные метки.

Отметки одного демосеанса отсчитаны от команды спина. Это время вызовов Web Audio в браузере. Для измерения слышимого начала, громкости и наложения дорожек нужен звукозаписанный сигнал.

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/assets/ks_sounds.json)

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/)

## Пират отводит гарпун, когда поле заполняется

*Серия кадров*

На промежуточном кадре заполнены две левые колонки из шести. Пират справа согнул колени и направил гарпун в сторону пустого поля. На позднем кадре стоят все шесть колонок, герой выпрямился и держит гарпун над плечом. Верхняя табличка показывает ×1 в обоих состояниях, поэтому изменение позы можно читать независимо от роста множителя.

[2.33–2.47 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `247257b957e03b168647`

[6.47–6.59 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `a31cb0d78aa99330486f`

## Вероятности видны непосредственно на карточках

*Серия кадров*

При выборе NORMAL в меню видны пять положений волатильности и шесть карточек с ценами, молниями и таблицами исходов. В показанном состоянии у Mystery Bonus перечислены 49% No feature, 40% Super, 10% Epic и 1% Kraken Slayer Bonus. При балансе $999 карта Leviathan Spin $1 000 погашена, а Super Bonus $300 доступна. Эти числа привязаны к выбранному пресету.

[32.45–33.03 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `de5399053b9c663c6cf9`

## Как в бонусе показать новый минимум множителя

*Серия кадров*

В ноябрьском плейтесте бросок гарпуна оставлял световой след. Вода закрывала сетку, затем появлялся Кракен, а сообщение SLAIN! ×16 фиксировало новый минимум множителя. При крупной выплате цвет и предмет менялись вокруг растущего числа: синий череп, фиолетовый сундук, красный Кракен на золоте.

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `84b290285e6d1a22a425`

## Две правые колонки погружаются в воду при двух метках FS

*Серия кадров*

В повторной записи выбран Ante $3. Крайняя левая кнопка меняется на DISABLE, внизу отображается ANTE $3. На позднем кадре большая часть доски затемнена, два знака FS остаются насыщенно-розовыми, две правые колонки закрыты ярко-голубыми струями. Пират с гарпуном стоит снаружи светлой зоны, а множитель сверху всё ещё ×1. Так выглядит конкретное состояние ожидания следующего символа.

[Иллюстрация к наблюдению · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `196cfef806badbc8c393`

[Иллюстрация к наблюдению · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `5fbb6be882c18ed7a74e`

[Иллюстрация к наблюдению · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `f306cea7995be39a1d9b`

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 12. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 1 демораунда(ов).

[Кадр сеанса · 7.50–7.64 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `986decb08e5705e1bde0`

[Кадр сеанса · 11.06–11.66 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `264b52ef7e04fd083aa1`

[Кадр сеанса · 14.03–14.17 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `3e5f959dd012255e8171`

[Кадр сеанса · 16.41–16.53 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `4f6e77922ba314015005`

[Кадр сеанса · 19.41–19.48 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `c5b05072c417973b4552`

[Кадр сеанса · 22.34–22.42 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `3b334444a22a055caed4`

[Кадр сеанса · 22.98–23.53 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `df15d4f34c9bcb39175b`

[После ввода спина · 1.12–1.22 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `6bd57c227e40a4a56ae1`

[После ввода спина · 2.33–2.47 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `247257b957e03b168647`

[После ввода спина · 4.09–4.20 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `9efc148830cef4d9eca1`

[После ввода спина · 6.47–6.59 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `a31cb0d78aa99330486f`

[Кадр сеанса · 32.45–33.03 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `de5399053b9c663c6cf9`

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `s` → `reveal` → `finalWin`.

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `a04d3186ff9fb0e99a39`

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.055 с | `ks_sounds.ogg` | p_shared_click |
| 0.056 с | `ks_sounds.ogg` | p_krsl_reel_start |
| 0.056 с | `ks_sounds.ogg` | p_krsl_reel_spin_loop |
| 0.056 с | `ks_sounds.ogg` | p_krsl_reel_spin_loop |
| 2.359 с | `ks_sounds.ogg` | p_krsl_reel_stop_0 |
| 2.359 с | `ks_sounds.ogg` | p_shared_symbols_land_3 |
| 2.948 с | `ks_sounds.ogg` | p_krsl_reel_stop_1 |
| 2.948 с | `ks_sounds.ogg` | p_shared_symbols_land_0 |
| 4.124 с | `ks_sounds.ogg` | p_krsl_reel_stop_2 |
| 4.124 с | `ks_sounds.ogg` | p_shared_symbols_land_6 |
| 5.378 с | `ks_sounds.ogg` | p_krsl_char_anim_laugh_2 |

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/assets/ks_sounds.json)

## Повторный сеанс · меню и сцены режима

*Запись демо*

Повторный запуск официального демо с отдельным демонстрационным балансом. Материалы относятся к этому сеансу. Большая часть захвата посвящена выбору режима и последующим состояниям.

[Видео повторного сеанса без звуковой дорожки](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/b210facb4b0f2201bf8b.webm)

[Звук спина из этой же версии](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/0fda8388b07077429d3c.opus)

[Кадр повторного сеанса · 17.55–17.58 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `395755891c54460c9bf4`

[Кадр повторного сеанса · 19.20–19.23 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `201976389d1e0cd5b1d0`

[Кадр повторного сеанса · 20.80–20.83 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `c15e249c02f9b5caa844`

[Кадр повторного сеанса · 22.38–22.41 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `a6bf9e0fb6d2b00e0d9e`

[Кадр повторного сеанса · 24.11–24.30 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `e9599a5d4bd07bba694c`

[Кадр повторного сеанса · 27.11–27.80 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `e6f9665786294c5317c3`

[Кадр повторного сеанса · 30.05–30.23 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `8f18f0b0d7f6bdb3db45`

[Кадр повторного сеанса · 33.02–33.19 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `842c133f0dacc2ae4f77`

[Кадр повторного сеанса · 36.00–36.58 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `fb91613049f7bac9a83a`

[Кадр повторного сеанса · 38.95–39.12 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `0613995891d83ae34e87`

[Кадр повторного сеанса · 39.72–40.31 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `bf1c192f452754ce0c48`

[Кадр повторного сеанса · 41.94–42.11 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `5e255dcc9367f6c69378`

[Кадр повторного сеанса · 45.55–46.16 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `d882df9235556d7eea41`

[Кадр повторного сеанса · 47.27–47.42 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `834d98508782983759df`

[Кадр повторного сеанса · 49.05–49.22 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `eaf6b5bdb6d20533b2b8`

[Кадр повторного сеанса · 51.42–51.58 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `173793444ae01b2e556d`

[Кадр повторного сеанса · 53.20–53.86 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `ae25ff25436e1d747ee3`

[Кадр повторного сеанса · 58.72–59.77 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `a3548b04603ef77f3d9b`

[Кадр повторного сеанса · 63.38–63.97 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `196cfef806badbc8c393`

[Кадр повторного сеанса · 66.97–67.61 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `2c0e69a44dfd352884d0`

[Кадр повторного сеанса · 69.39–69.98 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `56d4f6a6db26b91ac61b`

[Кадр повторного сеанса · 72.91–73.41 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `5fbb6be882c18ed7a74e`

[Кадр повторного сеанса · 75.80–75.95 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `6d9e3eb033aa515918e2`

[Кадр повторного сеанса · 78.73–78.89 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `9aabb0d0edc696040963`

[Кадр повторного сеанса · 81.86–82.42 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `f306cea7995be39a1d9b`

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/)

## Рисовка обложки

*Обложка*

Моряк и крупные щупальца за его плечом

[Источник](https://studio.engine.io/api/asset/image/01a1514d-21b3-7c6b-90c7-a6a61665cd7e)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 8, именованных клипов — 84. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| ks_screens.skel · epicwin · `Анимации.html#game=016&q=ks_screens.skel+epicwin` | Длительность 7,73333 с | Метки 0,33333 с — `big` / 1,73333 с — `super` / 3,5 с — `mega` / 5,36667 с — `epic`. Кости `all_bubble2`, `all_bubble3`, `big_win2`, `big_win3`. |
| ks_transition.skel · transition · `Анимации.html#game=016&q=ks_transition.skel+transition` | Длительность 7,03333 с | Метки 3,66667 с — `transition`. Кости `Bubble05`, `Bubble08`, `Bubble011`, `Bubble014`. |
| ks_character.skel · win · `Анимации.html#game=016&q=ks_character.skel+win` | Длительность 6,46667 с | Кости `body5`, `body5.1`, `character_arrow`, `character_body2`. |
| ks_reelhouse.skel · 1_splash_intro · `Анимации.html#game=016&q=ks_reelhouse.skel+1_splash_intro` | Длительность 1,83333 с | Кости `Bubble022`, `Bubble023`, `Bubble024`, `Bubble025`. |
| ks_sub_object.skel · win · `Анимации.html#game=016&q=ks_sub_object.skel+win` | Длительность 4,56667 с | Кости `Bubble05`, `Bubble06`, `Bubble07`, `Bubble08`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=016`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Розовое X1 закреплено над полем. Два крупных FS вписаны в сетку, а щупальца проходят по краю рамы рядом с пиратом.

Средняя карточка Slay the Kraken показывает рост X2–X4–X8. Отдельная карточка Epic Kraken даёт условие входа через FS.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/kraken-slayer/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/11/paperclip-kraken-slayer-slot-game-preview.webp)

[Kraken Slayer · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `8764ea29635fb8e2e4d4`

[Источник](https://bonustiime.com/slots/all-slots/kraken-slayer/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/11/paperclip-kraken-slayer-bonus-buy.webp)

[Kraken Slayer · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `9abca2b86dcb71f71975`

[Источник](https://bonustiime.com/slots/all-slots/kraken-slayer/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/11/paperclip-kraken-slayer-intro-screen.webp)

[Kraken Slayer · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `5f7af7255cb997d8ebfd`

[Источник](https://bonustiime.com/slots/all-slots/kraken-slayer/)

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `ks_transition.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/assets/index-CmQ0EaxC.js)

## Маскот и его реакции · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `ks_character.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/assets/index-CmQ0EaxC.js)

## Задний план и оформление поля · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `ks_reelhouse.skel`, `ks_backgrounds.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/assets/index-CmQ0EaxC.js)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `ks_symbols.skel`, `ks_reel_antic.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/assets/index-CmQ0EaxC.js)

## Звуки и музыка · карта клиента

*Настройки клиента*

Имена взяты из звуковой карты этой версии. Они позволяют найти дорожки остановки, расчёта или перехода. Синхронность с жестом и слышимая громкость требуют записи.

| Группа | Идентификаторы |
|---|---|
| Посадка и остановки | `p_krsl_reel_stop_0`, `p_krsl_reel_stop_1`, `p_krsl_reel_stop_2`, `p_krsl_reel_stop_3`, `p_krsl_reel_stop_4`, `p_krsl_reel_stop_5`, `p_shared_symbols_land_0`, `p_shared_symbols_land_1` |
| Выигрыш и счёт | `p_shared_cluster_win_0`, `p_shared_cluster_win_1`, `p_shared_cluster_win_2`, `p_shared_cluster_win_3`, `p_shared_cluster_win_4`, `p_shared_fs_win`, `p_shared_totalwin_big`, `p_shared_totalwin_intro` |
| Ожидание | `p_krsl_anticipation_start_0`, `p_krsl_anticipation_start_1`, `p_krsl_anticipation_start_2`, `p_krsl_anticipation_start_3`, `p_krsl_anticipation` |
| Бонус | `p_krsl_amb_god_bonus_loop`, `p_krsl_amb_kraken_bonus_loop`, `p_krsl_bgm_god_bonus_fanfare`, `p_krsl_bgm_god_bonus_l0`, `p_krsl_bgm_god_bonus_l1`, `p_krsl_bgm_god_bonus_l2`, `p_krsl_bgm_kraken_bonus_fanfare`, `p_krsl_bgm_kraken_bonus_l0` |
| scene | `p_krsl_bgm_base_l0`, `p_krsl_bgm_base_l1`, `p_krsl_bgm_base_l2`, `p_krsl_bgm_god_bonus_fanfare`, `p_krsl_bgm_god_bonus_l0`, `p_krsl_bgm_god_bonus_l1`, `p_krsl_bgm_god_bonus_l2`, `p_krsl_bgm_kraken_bonus_fanfare` |

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/assets/ks_sounds.json)

## Маскот и его реакции · длительности клипов

*Настройки клиента*

Риг `ks_character.skel`, версия формата Spine 4.3.26, костей: 148. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| idle | 14.000 с |
| win | 6.467 с |

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/assets/ks_character.skel)

## Скелетная анимация · длительности клипов

*Настройки клиента*

Риг `ks_screens.skel`, версия формата Spine 4.3.26, костей: 456. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| bigwin | 2.000 с |
| epicwin | 7.733 с |
| epic_kraken_bonus_intro | 1.067 с |
| epic_kraken_bonus_outro | 0.833 с |
| kraken_bonus_intro | 1.000 с |
| kraken_bonus_outro | 0.833 с |
| kraken_super_intro | 1.000 с |
| kraken_super_outro | 0.833 с |
| maxwin | 10.100 с |
| megawin | 5.667 с |
| smallwin | 2.000 с |
| superwin | 3.733 с |
| total_win_end | 0.967 с |
| total_win_idle | 2.000 с |
| total_win_start | 2.000 с |

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/assets/ks_screens.skel)

## Задний план и оформление поля · длительности клипов

*Настройки клиента*

Риг `ks_backgrounds.skel`, версия формата Spine 4.3.26, костей: 210. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| 0_base_idle | 20.000 с |
| 0_bonus_idle | 20.000 с |
| 0_epic_idle | 20.000 с |
| 1_zoom_in | 1.667 с |
| 1_zoom_out | 1.667 с |
| 2_from_base_bonus_enter | 0.667 с |
| 2_from_base_epic_enter | 0.667 с |
| 2_from_bonus_base_enter | 0.667 с |
| 2_from_bonus_epic_enter | 0.667 с |
| 2_from_epic_base_enter | 0.667 с |
| 2_from_epic_bonus_enter | 0.667 с |
| 3_shake | 0.333 с |

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/assets/ks_backgrounds.skel)

## Символы, эффекты и движение · длительности клипов

*Настройки клиента*

Риг `ks_symbols.skel`, версия формата Spine 4.3.26, костей: 180. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| dissolve | 0.967 с |
| fs_land | 0.667 с |
| fs_static | 2.000 с |
| fs_win | 1.333 с |
| fs_win_+1 | 1.333 с |
| h1_land | 0.633 с |
| h1_static | 2.000 с |
| h1_win | 0.833 с |
| h2_land | 0.600 с |
| h2_static | 0.000 с |
| h2_win | 0.833 с |
| h3_land | 0.567 с |
| h3_static | 0.000 с |
| h3_win | 0.833 с |
| h4_land | 0.467 с |
| h4_static | 0.000 с |
| h4_win | 0.833 с |
| l1_land | 0.400 с |
| l1_static | 0.000 с |
| l1_win | 0.833 с |
| l2_land | 0.400 с |
| l2_static | 0.000 с |
| l2_win | 0.833 с |
| l3_land | 0.400 с |
| l3_static | 0.000 с |
| l3_win | 0.833 с |
| l4_land | 0.400 с |
| l4_static | 0.000 с |
| l4_win | 0.833 с |
| l5_land | 0.400 с |
| l5_static | 0.000 с |
| l5_win | 0.833 с |

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/assets/ks_symbols.skel)

## Символы, эффекты и движение · длительности клипов

*Настройки клиента*

Риг `ks_reel_antic.skel`, версия формата Spine 4.3.26, костей: 102. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| end | 1.000 с |
| idle | 4.000 с |
| start | 2.000 с |

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/assets/ks_reel_antic.skel)

## Вход, выход и бонусная сцена · длительности клипов

*Настройки клиента*

Риг `ks_transition.skel`, версия формата Spine 4.3.26, костей: 154. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| transition | 7.033 с |

[Источник](https://paperclip.live.engine.io/kraken-slayer/v1/assets/ks_transition.skel)

## Показатели Engine Insights

*Справка*

Оборот 20 042 438 USD · игроков 49 417 · ставок 16 605 853 · RTP 96.70% · дата релиза по данным Engine 2026-11-09.

[Источник](https://studio.engine.io/insights/games/paperclip/kraken-slayer?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Опубликованный кадр · Серия кадров · Настройки клиента |
| Символы и их движение | Журнал демо · Настройки клиента |
| Выигрыш и крупные суммы | Журнал демо |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка · Серия кадров · Запись демо · Опубликованный кадр |
| Вход в бонус | Настройки клиента |
| Бонусная игра | Серия кадров · Настройки клиента |
| Выход и зачисление | Настройки клиента |
| Маскот и взаимодействия | Настройки клиента |
| Задний план и эффекты | Запись демо · Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Журнал демо · Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `017faf850230f2a1a052`

[Engine Insights](https://studio.engine.io/insights/games/paperclip/kraken-slayer)

[Обложка издателя](https://studio.engine.io/api/asset/image/01a1514d-21b3-7c6b-90c7-a6a61665cd7e)

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `8764ea29635fb8e2e4d4` | `references/published-scenes/paperclip--kraken-slayer-1.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `c08a37a578a53220b650` | `references/sources/catalog-2026-11.csv` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `247257b957e03b168647` | `references/observed/017/spin-b.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `a31cb0d78aa99330486f` | `references/observed/017/spin-d.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `de5399053b9c663c6cf9` | `references/observed/017/panel-1.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `84b290285e6d1a22a425` | `references/sources/historical-playtest.md` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `196cfef806badbc8c393` | `references/observed/017/repeat/buy-choice.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `5fbb6be882c18ed7a74e` | `references/observed/017/repeat/feature-3.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `f306cea7995be39a1d9b` | `references/observed/017/repeat/feature-6.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `986decb08e5705e1bde0` | `references/observed/017/opening.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `264b52ef7e04fd083aa1` | `references/observed/017/entry-1.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `3e5f959dd012255e8171` | `references/observed/017/entry-2.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `4f6e77922ba314015005` | `references/observed/017/entry-3.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `c5b05072c417973b4552` | `references/observed/017/entry-4.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `3b334444a22a055caed4` | `references/observed/017/entry-5.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `df15d4f34c9bcb39175b` | `references/observed/017/field.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `6bd57c227e40a4a56ae1` | `references/observed/017/spin-a.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `9efc148830cef4d9eca1` | `references/observed/017/spin-c.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `a04d3186ff9fb0e99a39` | `references/observed/017/spin-sequence.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `b210facb4b0f2201bf8b` | `references/observed/017/repeat/demo.webm` | [b210facb4b0f2201bf8b.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/b210facb4b0f2201bf8b.webm) |
| `0fda8388b07077429d3c` | `references/observed/017/repeat/spin.opus` | [0fda8388b07077429d3c.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/0fda8388b07077429d3c.opus) |
| `395755891c54460c9bf4` | `references/observed/017/repeat/opening.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `201976389d1e0cd5b1d0` | `references/observed/017/repeat/entry-1.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `c15e249c02f9b5caa844` | `references/observed/017/repeat/entry-2.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `a6bf9e0fb6d2b00e0d9e` | `references/observed/017/repeat/entry-3.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `e9599a5d4bd07bba694c` | `references/observed/017/repeat/entry-4.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `e6f9665786294c5317c3` | `references/observed/017/repeat/entry-5.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `8f18f0b0d7f6bdb3db45` | `references/observed/017/repeat/entry-6.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `842c133f0dacc2ae4f77` | `references/observed/017/repeat/entry-7.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `fb91613049f7bac9a83a` | `references/observed/017/repeat/entry-8.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `0613995891d83ae34e87` | `references/observed/017/repeat/entry-9.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `bf1c192f452754ce0c48` | `references/observed/017/repeat/field.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `5e255dcc9367f6c69378` | `references/observed/017/repeat/idle-b.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `d882df9235556d7eea41` | `references/observed/017/repeat/spin-a.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `834d98508782983759df` | `references/observed/017/repeat/spin-b.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `eaf6b5bdb6d20533b2b8` | `references/observed/017/repeat/spin-c.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `173793444ae01b2e556d` | `references/observed/017/repeat/spin-d.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `ae25ff25436e1d747ee3` | `references/observed/017/repeat/controls-attempt.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `a3548b04603ef77f3d9b` | `references/observed/017/repeat/panel-1.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `2c0e69a44dfd352884d0` | `references/observed/017/repeat/feature-1.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `56d4f6a6db26b91ac61b` | `references/observed/017/repeat/feature-2.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `6d9e3eb033aa515918e2` | `references/observed/017/repeat/feature-4.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `9aabb0d0edc696040963` | `references/observed/017/repeat/feature-5.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `9abca2b86dcb71f71975` | `references/published-scenes/paperclip--kraken-slayer-2.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `5f7af7255cb997d8ebfd` | `references/published-scenes/paperclip--kraken-slayer-3.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `017faf850230f2a1a052` | `references/production/016-kraken-slayer.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
