# Candy Dash 2 · Paperclip Gaming

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№11 среди слотов, №12 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/paperclip/candy-dash-2?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/paperclip/candy-dash-2)

## Рисовка и читаемость · Плоская заливка, Объём и блики

*Опубликованный кадр*

Мелкие сладости расставлены на чёрном прямоугольнике с тонкой светлой рамой. У отдельной конфеты видны края обёртки, у коробки — полоски и бант. За полем радуга и сладкие горы нарочно мягкие и крупные по сравнению с чёткими иконками.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `766ec1a6dbb46fdf4c42`

[Источник](https://bonustiime.com/slots/all-slots/candy-dash-2/)

## Множитель сегодняшнего кластера и следующего

*Справка*

На 7×7 оплачивается связная по сторонам группа от пяти. Стоимость группы умножается на сумму коэффициентов её позиций. После выплаты пустая позиция получает ×2, старая удваивается до ×4 096. Символ с усилением при участии в группе взрывает зону 3×3.

[Источник](https://studio.engine.io/insights/games/paperclip/candy-dash-2?range=30d)

## Режимы и условия

*Справка*

Ante 3× и 6×. Special, Super, Epic, Mystery и Mystery Royale лежат в диапазоне 100–1 000×. В бесплатных играх множители закреплены.

[Источник](https://studio.engine.io/insights/games/paperclip/candy-dash-2?range=30d)

## Проверка для своего прототипа

*Гипотеза*

Разведите во времени сумму коэффициентов для текущей группы и появление новых значений. Проверьте на двух пересекающихся кластерах.

## Подарки остаются яркими, пока вся остальная доска гаснет

*Серия кадров*

На втором кадре после подтверждения режима выделяются три коробки с разноцветными лентами. За ними проявились приглушённые клетки, правая часть доски ещё пуста. Затем видна полностью заполненная сетка. На последнем кадре пять коробок увеличены поверх своих клеток, а конфеты и медвежата затемнены. Радужный фон, нижняя панель и белая стрелка не меняют цвет, поэтому акцент остаётся внутри сетки.

[Три коробки, полная сетка и пять выделенных подарков · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `cbf87acb5246709e7618`

[Источник](https://paperclip.live.engine.io/candy-dash-2/v8/)

## Публичный повтор максимального выигрыша · BASE

*Источник повтора*

На карточке Candy Dash 2 кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 278437 в режиме BASE, клиент v8, версия математики 1. Кнопка вернула для этого исхода максимум 50 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://paperclip.live.stake-engine.com/candy-dash-2/v8/?replay=true&game=019ff3c7-70ac-7201-948e-335b5e39c10d&version=1&mode=BASE&event=278437&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/candy-dash-2/)

## Пять добавочных вращений доводят Epic-серию до пятнадцати

*Данные повтора*

Шесть стартовых позиций дают 10 вращений Epic. На первом бонусном поле уже записаны множители для 49 клеток и два усилителя. Например, кластер из пяти символов c превращает базовые 0,15 в 144 при множителе 960. Три позиции в середине добавляют пять вращений. На последнем каскаде до ограничения посчитано 121 536, но bonusExit фиксирует 15 сыгранных вращений и 50 000 общей выплаты.

Итог раунда 278437 — 50 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019ff3c7-70ac-7201-948e-335b5e39c10d/1/BASE/278437)

[Источник](https://paperclip.live.stake-engine.com/candy-dash-2/v8/?replay=true&game=019ff3c7-70ac-7201-948e-335b5e39c10d&version=1&mode=BASE&event=278437&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/candy-dash-2/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `BASE`, версия математики 1, ID исхода 278437. В ответе Engine указан множитель выплаты 50000×. Множитель стоимости режима 1×. В списке состояния 72 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 3 | Запуск или шаг бонуса | `bonusEnter` | тип бонуса = epic, позиций в списке 6 |
| 5 | Поле и особые события | `tumbleWin` | — |
| 8 | Завершение расчёта | `totalWin` | — |
| 34 | Продление | `bonusRetrigger` | позиций в списке 3 |
| 69 | Поле и особые события | `cumulativeTumbleWin` | — |
| 72 | Завершение расчёта | `finalWin` | — |

По порядку первого появления типы событий шли так: `s` → `reveal` → `bonusEnter` → `bonusReveal` (15×) → `tumbleWin` (13×) → `tumbleBoard` (13×) → `cumulativeTumbleWin` (10×) → `totalWin` (15×) → `bonusRetrigger` → `bonusExit` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=011`

[Читать последовательность · 72 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `ba727952e3a01e068150`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `4cae025b106e3fb0a66a`

[Открыть этот повтор в официальном клиенте](https://paperclip.live.stake-engine.com/candy-dash-2/v8/?replay=true&game=019ff3c7-70ac-7201-948e-335b5e39c10d&version=1&mode=BASE&event=278437&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019ff3c7-70ac-7201-948e-335b5e39c10d/1/BASE/278437)

## От пустой клетки до полного поля

*Серия кадров*

Слева за маленькой доской видна радуга, справа снег и конфетные деревья. На исходной раскладке есть обёрнутые коробки и цветные сладости. В спине доска полностью освобождается, но тонкие линии клеток остаются, затем появляется другой набор символов. Большая кнопка справа в той же плоскости, что и узкая строка ставки.

[7.11–7.61 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `10fdd997e167943cac50`

[2.22–2.27 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `98fc5c402fe1b71072cb`

[5.78–5.84 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `e5e102accdcb5d004033`

## Подарки отмечают выигранную фичу

*Серия кадров*

В меню семь вариантов: верхние карты подписаны Extra Chance, Super Chance, Sugar Blast и Sugar Storm, ниже Candy Bonus, Mystery Bonus и Mystery Royal. В захваченном состоянии фичи всё поле приглушено, пять светлых подарков остаются яркими и выходят выше своих клеток. Над ними ещё нет итоговой карточки с числом FS.

[14.67–14.77 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `1c3833f44a7499fc5dd6`

[10.50–10.53 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `4da3bc138ea939c8b287`

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 14. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 2 демораунда(ов).

[Кадр сеанса · 4.91–4.95 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `8b294052cf8594acec55`

[Кадр сеанса · 6.97–7.02 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `7f6e56ff493411d973d2`

[Кадр сеанса · 7.11–7.61 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `10fdd997e167943cac50`

[После ввода спина · 1.03–1.08 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `600410408587ce90d8f4`

[После ввода спина · 2.22–2.27 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `98fc5c402fe1b71072cb`

[После ввода спина · 3.53–4.00 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `070f9562f801ea74917b`

[После ввода спина · 5.78–5.84 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `e5e102accdcb5d004033`

[Кадр сеанса · 14.67–14.77 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `1c3833f44a7499fc5dd6`

[Кадр сеанса · 15.88–15.97 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `960d41298776a5ae23e4`

[После подтверждения в демо · 0.50–0.98 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `d0af306f4bc421030238`

[После подтверждения в демо · 2.77–2.81 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `ca1a6884fbbd9717f2af`

[После подтверждения в демо · 4.67–5.19 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `df8c9aaea58e23d07b0a`

[После подтверждения в демо · 7.52–7.58 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `884f5abaf4f4d4912355`

[После подтверждения в демо · 10.50–10.53 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `4da3bc138ea939c8b287`

[Источник](https://paperclip.live.engine.io/candy-dash-2/v8/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `s` → `reveal` → `finalWin`.
- Ответ 2, есть выплата. `s` → `reveal` → `bonusEnter` → `bonusReveal` → `tumbleWin` → `tumbleBoard` → `cumulativeTumbleWin` → `totalWin` → `bonusExit` → `finalWin`.

[Источник](https://paperclip.live.engine.io/candy-dash-2/v8/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `5f7dedb28db623902a81`

[Источник](https://paperclip.live.engine.io/candy-dash-2/v8/)

## После подтверждения режима · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После подтверждения режима · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `cbf87acb5246709e7618`

[Источник](https://paperclip.live.engine.io/candy-dash-2/v8/)

## Рисовка обложки

*Обложка*

Группа мармеладных мишек вокруг одного большого

[Источник](https://studio.engine.io/api/asset/image/019ff3c8-dd7d-72de-ace5-0481101f3e7f)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v8. Адрес ведёт к фиксированному исходу 278437 в режиме BASE. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 47 · `references/replay-scenes/012/Кадры.html`

[Окно повтора · 3,95 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) · `feb6d6b7bdf75a008778`

[Окно повтора · 81,02 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) · `058f5385d6582fe7fd69`

[Окно повтора · 158,80 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) · `b52260a73796c3ee0d0c`

[Окно повтора · 254,39 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) · `3394705c72cc3f97181b`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/67da8feaf2084b684e9a.webm)

[Источник](https://paperclip.live.stake-engine.com/candy-dash-2/v8/?replay=true&game=019ff3c7-70ac-7201-948e-335b5e39c10d&version=1&mode=BASE&event=278437&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Шесть маленьких подарков становятся одной коробкой с десятью спинами

*Кадры публичного повтора*

В Candy Dash 2 на сетке 7×7 шесть полосатых коробок с золотыми бантами, включая одну в правом нижнем углу. Затем поле исчезает, а в центре тёмной сцены остаётся одна крупная красная коробка. Когда крышка оказывается рядом, из коробки поднимается 10 между YOU WON и EPIC FREE SPINS. После подтверждения пёстрая доска и нижняя панель возвращаются, справа внизу виден счётчик оставшихся спинов.

[Кадр повтора · 16,98 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) · `e15c98158e1c5f4c5f1b`

[Кадр повтора · 21,77 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) · `e87b69f942db3d170e92`

[Кадр повтора · 25,86 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) · `5e8cd4770ff111ac0ccd`

[Кадр повтора · 37,69 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) · `15a9df22cffbb1e2c61f`

[Источник](https://paperclip.live.stake-engine.com/candy-dash-2/v8/?replay=true&game=019ff3c7-70ac-7201-948e-335b5e39c10d&version=1&mode=BASE&event=278437&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Два кластера считают параллельно при пяти оставшихся спинах

*Кадры публичного повтора*

На затемнённом поле две отдельные группы обведены тонким цветным контуром: вверху справа — бело-голубые сладости, внизу — группа лаймов. Множители наложены прямо на клетки, включая 1024× на правом краю. После очистки поверх тех же двух областей видны бирюзовые суммы 2,465.96 и 20.59. В крайней правой клетке уже 2048×. Нижние надписи отдельно показывают текущий WIN $3 484.80, TOTAL WIN $144.00 и FREE SPINS 5.

[Кадр повтора · 120,20 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) · `8723f01ecee2e9a2618b`

[Кадр повтора · 125,55 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) · `4cd3391503288ec9a28c`

[Источник](https://paperclip.live.stake-engine.com/candy-dash-2/v8/?replay=true&game=019ff3c7-70ac-7201-948e-335b5e39c10d&version=1&mode=BASE&event=278437&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Для каждой ступени выплаты меняются сладости вокруг цифр

*Кадры публичного повтора*

Во время отчёта о предыдущем выигрыше голубая надпись BIG WIN сопровождается рассыпающимися светлыми рулетами. На зелёной SUPER WIN появляется число 23.88. У фиолетовой MEGA WIN при 46.03 вокруг надписи видны бело-розовые зефирки, у красной EPIC WIN при 54.42 — кусочки торта. Сетка остаётся различима за цветным слоем; число и название занимают одно и то же место.

[Кадр повтора · 60,23 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) · `18695f89639be5ed1d95`

[Кадр повтора · 70,34 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) · `7d4535497a19fc491eb0`

[Кадр повтора · 86,48 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) · `cc6d88a1886f684bcd19`

[Кадр повтора · 92,33 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) · `2d6d01b59e95ea8a4353`

[Источник](https://paperclip.live.stake-engine.com/candy-dash-2/v8/?replay=true&game=019ff3c7-70ac-7201-948e-335b5e39c10d&version=1&mode=BASE&event=278437&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) · `4cd3391503288ec9a28c`

[Источник](https://paperclip.live.stake-engine.com/candy-dash-2/v8/?replay=true&game=019ff3c7-70ac-7201-948e-335b5e39c10d&version=1&mode=BASE&event=278437&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 4, именованных клипов — 78. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| cr_screens.skel · epicwin · `Анимации.html#game=011&q=cr_screens.skel+epicwin` | Длительность 7,26667 с | Метки 0,93333 с — `big` / 2,43333 с — `super` / 3,9 с — `mega` / 5,66667 с — `epic`. Кости `bigwin`, `bonusp_13`, `bonusp_14`, `bonusp_15`. |
| cr_symbols.skel · bonus_land · `Анимации.html#game=011&q=cr_symbols.skel+bonus_land` | Длительность 0,7 с | Кости `bonus`, `bonus2`, `bonus3`, `bonus4`. |
| cr_background.skel · bonus_enter_intro · `Анимации.html#game=011&q=cr_background.skel+bonus_enter_intro` | Длительность 1,16667 с | Кости `bg_cont`. |
| cr_reelhouse.skel · bonus_enter_intro · `Анимации.html#game=011&q=cr_reelhouse.skel+bonus_enter_intro` | Длительность 0,3 с | Кости `reelhouse`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=011`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Центральная область конфетной сетки обведена золотой границей, внутри видно значение ×16. Знаки подарка остаются в отдельных угловых клетках.

Семь режимов собраны в два ряда над размытой сеткой. Последняя карточка снизу подписана Royal, а цена и действие остаются под иллюстрацией.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/candy-dash-2/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/08/paperclip-candy-dash-2-slot-game-preview.webp)

[Candy Dash 2 · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `766ec1a6dbb46fdf4c42`

[Источник](https://bonustiime.com/slots/all-slots/candy-dash-2/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/08/paperclip-candy-dash-2-bonus-buy.webp)

[Candy Dash 2 · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `c66508f1a0bc8d671275`

[Источник](https://bonustiime.com/slots/all-slots/candy-dash-2/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/08/paperclip-candy-dash-2-intro-screen.webp)

[Candy Dash 2 · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `2c104f2651a245bf5737`

[Источник](https://bonustiime.com/slots/all-slots/candy-dash-2/)

## Задний план и оформление поля · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `cr_reelhouse.skel`, `cr_reelhouse.atlas`, `cr_background.skel`, `cr_background.atlas`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/candy-dash-2/v8/assets/index-Bn_Sx2sd.js)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `cr_symbols.skel`, `cr_symbols.atlas`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/candy-dash-2/v8/assets/index-Bn_Sx2sd.js)

## Звуки и музыка · карта клиента

*Настройки клиента*

Имена взяты из звуковой карты этой версии. Они позволяют найти дорожки остановки, расчёта или перехода. Синхронность с жестом и слышимая громкость требуют записи.

| Группа | Идентификаторы |
|---|---|
| Посадка и остановки | `cada2_reel_stop_0`, `cada2_reel_stop_1`, `cada2_reel_stop_2`, `cada2_reel_stop_3`, `cada2_reel_stop_4`, `cada2_reel_stop_5`, `cada2_reel_stop_6` |
| Выигрыш и счёт | `cada2_backer_win`, `cada2_fs_win`, `cada2_totalwin_end`, `cada2_totalwin_start`, `cada2_wincap_bigwin`, `cada2_wincap_end`, `cada2_wincap_epicwin`, `cada2_wincap_maxwin` |
| Ожидание | `p_anticipation` |
| Бонус | `cada2_bgm_bonus_l0`, `cada2_bgm_bonus_l1`, `cada2_bgm_bonus_l2`, `cada2_fs_intro_end`, `cada2_fs_intro_start` |
| scene | `cada2_bgm_base_l0`, `cada2_bgm_base_l1`, `cada2_bgm_base_l2`, `cada2_bgm_bonus_l0`, `cada2_bgm_bonus_l1`, `cada2_bgm_bonus_l2`, `cada2_bgm_fanfare` |
| mechanic | `cada2_backer_multiple_2x`, `cada2_backer_multiple_4x`, `cada2_backer_multiple_8x`, `cada2_backer_multiple_royal` |

[Источник](https://paperclip.live.engine.io/candy-dash-2/v8/assets/cd2_sounds.json)

## Скелетная анимация · длительности клипов

*Настройки клиента*

Риг `cr_screens.skel`, версия формата Spine 4.3.23, костей: 37. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| addfs | 2.167 с |
| bigwin | 2.333 с |
| bonus_enter_idle | 2.367 с |
| bonus_enter_intro | 1.167 с |
| bonus_enter_outro | 0.400 с |
| bonus_epic | 0.000 с |
| bonus_exit_idle | 2.367 с |
| bonus_exit_intro | 1.167 с |
| bonus_exit_outro | 0.400 с |
| bonus_royal | 0.000 с |
| bonus_super | 0.000 с |
| epicwin | 7.267 с |
| maxwin | 10.533 с |
| megawin | 5.400 с |
| smallwin | 2.000 с |
| superwin | 4.100 с |

[Источник](https://paperclip.live.engine.io/candy-dash-2/v8/assets/cr_screens.skel)

## Задний план и оформление поля · длительности клипов

*Настройки клиента*

Риг `cr_background.skel`, версия формата Spine 4.3.23, костей: 20. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| bonus | 0.000 с |
| bonus_enter_idle | 0.000 с |
| bonus_enter_intro | 1.167 с |
| bonus_enter_outro | 0.767 с |
| bonus_exit_idle | 0.000 с |
| bonus_exit_intro | 1.167 с |
| bonus_exit_outro | 0.767 с |
| candy_idle | 85.800 с |
| idle | 6.100 с |
| idle_clouds | 0.000 с |
| shake | 0.267 с |

[Источник](https://paperclip.live.engine.io/candy-dash-2/v8/assets/cr_background.skel)

## Символы, эффекты и движение · длительности клипов

*Настройки клиента*

Риг `cr_symbols.skel`, версия формата Spine 4.3.23, костей: 68. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| bonus_land | 0.700 с |
| bonus_static | 0.000 с |
| bonus_win | 1.333 с |
| dissolve | 0.400 с |
| h1_land | 1.000 с |
| h1_static | 0.000 с |
| h1_win | 0.667 с |
| h2_land | 0.700 с |
| h2_static | 0.000 с |
| h2_win | 0.667 с |
| h3_land | 0.700 с |
| h3_static | 0.000 с |
| h3_win | 0.667 с |
| l1_land | 0.700 с |
| l1_static | 0.000 с |
| l1_win | 0.667 с |
| l2_land | 0.700 с |
| l2_static | 0.000 с |
| l2_win | 0.667 с |
| l3_land | 0.700 с |
| l3_static | 0.000 с |
| l3_win | 0.667 с |
| l4_land | 0.700 с |
| l4_static | 0.000 с |
| l4_win | 0.667 с |
| powerup | 1.000 с |
| powerup_rainbow | 1.000 с |
| powerup_rainbow_idle | 1.833 с |
| spawn_x2 | 0.300 с |
| spawn_x4 | 0.300 с |
| spawn_x8 | 0.300 с |
| spawn_x16 | 0.500 с |
| spawn_x32 | 0.500 с |
| spawn_x64 | 0.500 с |
| spawn_x128 | 0.500 с |
| spawn_x256 | 0.500 с |
| spawn_x512 | 0.500 с |
| spawn_x1024 | 0.567 с |
| spawn_x2048 | 0.567 с |
| spawn_x4096 | 0.567 с |

[Источник](https://paperclip.live.engine.io/candy-dash-2/v8/assets/cr_symbols.skel)

## Показатели Engine Insights

*Справка*

Оборот 26 195 880 USD · игроков 28 063 · ставок 7 854 548 · RTP 96.00% · дата релиза по данным Engine 2026-08-27.

[Источник](https://studio.engine.io/insights/games/paperclip/candy-dash-2?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Опубликованный кадр · Настройки клиента |
| Символы и их движение | Данные повтора · Серия кадров · Настройки клиента |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора · Журнал демо · Кадры публичного повтора |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка · Кадры демо · Опубликованный кадр |
| Вход в бонус | Серия кадров · Кадры демо |
| Бонусная игра | Серия кадров · Данные публичного повтора |
| Выход и зачисление | Отдельного разбора пока нет |
| Маскот и взаимодействия | Отдельного разбора пока нет |
| Задний план и эффекты | Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `92330d56999c0fde5b75`

[Engine Insights](https://studio.engine.io/insights/games/paperclip/candy-dash-2)

[Обложка издателя](https://studio.engine.io/api/asset/image/019ff3c8-dd7d-72de-ace5-0481101f3e7f)

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `766ec1a6dbb46fdf4c42` | `references/published-scenes/paperclip--candy-dash-2-1.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `cbf87acb5246709e7618` | `references/observed/012/feature-sequence.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `ba727952e3a01e068150` | `references/replays/011.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `4cae025b106e3fb0a66a` | `references/replays/011.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `10fdd997e167943cac50` | `references/observed/012/field.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `98fc5c402fe1b71072cb` | `references/observed/012/spin-b.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `e5e102accdcb5d004033` | `references/observed/012/spin-d.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `1c3833f44a7499fc5dd6` | `references/observed/012/panel-1.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `4da3bc138ea939c8b287` | `references/observed/012/feature-5.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `8b294052cf8594acec55` | `references/observed/012/opening.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `7f6e56ff493411d973d2` | `references/observed/012/entry-1.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `600410408587ce90d8f4` | `references/observed/012/spin-a.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `070f9562f801ea74917b` | `references/observed/012/spin-c.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `960d41298776a5ae23e4` | `references/observed/012/buy-choice.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `d0af306f4bc421030238` | `references/observed/012/feature-1.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `ca1a6884fbbd9717f2af` | `references/observed/012/feature-2.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `df8c9aaea58e23d07b0a` | `references/observed/012/feature-3.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `884f5abaf4f4d4912355` | `references/observed/012/feature-4.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `5f7dedb28db623902a81` | `references/observed/012/spin-sequence.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `b64999ecd6c00788e8d4` | `references/replay-scenes/012/Кадры.html` | [atlas-files-034.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) |
| `feb6d6b7bdf75a008778` | `references/replay-scenes/012/open-0.jpg` | [atlas-files-034.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) |
| `058f5385d6582fe7fd69` | `references/replay-scenes/012/play-9.jpg` | [atlas-files-034.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) |
| `b52260a73796c3ee0d0c` | `references/replay-scenes/012/play-23.jpg` | [atlas-files-034.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) |
| `3394705c72cc3f97181b` | `references/replay-scenes/012/play-40.jpg` | [atlas-files-034.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) |
| `67da8feaf2084b684e9a` | `references/replay-scenes/012/replay.webm` | [67da8feaf2084b684e9a.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/67da8feaf2084b684e9a.webm) |
| `e15c98158e1c5f4c5f1b` | `references/replay-scenes/012/open-3.jpg` | [atlas-files-034.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) |
| `e87b69f942db3d170e92` | `references/replay-scenes/012/open-4.jpg` | [atlas-files-034.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) |
| `5e8cd4770ff111ac0ccd` | `references/replay-scenes/012/open-5.jpg` | [atlas-files-034.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) |
| `15a9df22cffbb1e2c61f` | `references/replay-scenes/012/play-1.jpg` | [atlas-files-034.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) |
| `8723f01ecee2e9a2618b` | `references/replay-scenes/012/play-16.jpg` | [atlas-files-034.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) |
| `4cd3391503288ec9a28c` | `references/replay-scenes/012/play-17.jpg` | [atlas-files-034.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) |
| `18695f89639be5ed1d95` | `references/replay-scenes/012/play-5.jpg` | [atlas-files-034.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) |
| `7d4535497a19fc491eb0` | `references/replay-scenes/012/play-7.jpg` | [atlas-files-034.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) |
| `cc6d88a1886f684bcd19` | `references/replay-scenes/012/play-10.jpg` | [atlas-files-034.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) |
| `2d6d01b59e95ea8a4353` | `references/replay-scenes/012/play-11.jpg` | [atlas-files-034.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `c66508f1a0bc8d671275` | `references/published-scenes/paperclip--candy-dash-2-2.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `2c104f2651a245bf5737` | `references/published-scenes/paperclip--candy-dash-2-3.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `92330d56999c0fde5b75` | `references/production/011-candy-dash-2.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
