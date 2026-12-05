# Sieged · Meta Gaming

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№34 среди слотов, №36 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/meta-gaming/sieged?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/meta-gaming/sieged)

## Рисовка и читаемость · Контурная иллюстрация, Портретная иллюстрация

*Опубликованный кадр*

Клетки похожи на набор маленьких портретных жетонов: массивные лбы и скулы заключены в одинаковые квадратные рамки разных цветов. Корпус вокруг сетки шире этих рамок, с нарисованными болтами и зелёными лампами. Камни и горы на дальнем плане собраны из более крупных граней.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `8feaac8452889914d27e`

[Источник](https://bonustiime.com/slots/all-slots/sieged/)

## Осадное орудие переписывает ряд

*Справка*

Пять соседних монстров на сетке 6×6 дают кластер, уничтоженные монстры оставляют множители клеток. Инженер-гном выступает wild. Четыре осадных орудия срабатывают при посадке, например таран превращает в wild весь свой ряд. Отдельно разыгрывается вторжение орды.

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `c08a37a578a53220b650`

## Режимы и условия

*Справка*

В выписке указаны Trigger Boost 2×, Feature 5×, варианты с четырьмя или пятью scatter, гарантированный вход по пяти и Max Mode.

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `c08a37a578a53220b650`

## Проверка для своего прототипа

*Гипотеза*

Покажите направление удара тарана вдоль ряда и сохраните контур клеток, под которыми уже остались множители. В тесте должно быть различимо, какой эффект создало орудие.

## У первой остановки есть свой акцент, ещё пять вызовов сгруппированы

*Журнал демо*

На 0,514 с вызван spin-button.ogg, через 1 мс — spin-loop.ogg. На 2,387 с в одной миллисекунде зарегистрированы stop-1.ogg и trigger-1.ogg. Через 516 мс на одной отметке 2,903 с стоят все пять разных файлов от stop-2.ogg до stop-6.ogg. Такой журнал позволяет проверить, какие акценты игра отправила вместе. Число различимых на слух ударов отдельно не измерялось.

Отметки одного демосеанса отсчитаны от команды спина. Это время вызовов Web Audio в браузере. Для измерения слышимого начала, громкости и наложения дорожек нужен звукозаписанный сигнал.

[Источник](https://meta-gaming.live.engine.io/sieged/v16/)

[Источник](https://meta-gaming.live.engine.io/sieged/v16/sounds/bonus/trigger-1.ogg)

[Источник](https://meta-gaming.live.engine.io/sieged/v16/sounds/reel/spin-loop.ogg)

[Источник](https://meta-gaming.live.engine.io/sieged/v16/sounds/reel/stop-1.ogg)

[Источник](https://meta-gaming.live.engine.io/sieged/v16/sounds/reel/stop-2.ogg)

[Источник](https://meta-gaming.live.engine.io/sieged/v16/sounds/reel/stop-3.ogg)

[Источник](https://meta-gaming.live.engine.io/sieged/v16/sounds/reel/stop-4.ogg)

[Источник](https://meta-gaming.live.engine.io/sieged/v16/sounds/reel/stop-5.ogg)

[Источник](https://meta-gaming.live.engine.io/sieged/v16/sounds/reel/stop-6.ogg)

[Источник](https://meta-gaming.live.engine.io/sieged/v16/sounds/ui/spin-button.ogg)

## Две осадные машины держат управление по краям квадрата

*Серия кадров*

Квадрат 6 × 6 заполнен портретами существ, среди них два сундука BONUS и оранжевый W. На промежуточном кадре все клетки пусты, в устройстве справа стрелки сменились белым квадратом. Слева в кнопке BONUS появляется лицо героя. Меню предлагает варианты переключателями внутри карт. У Extra Bonus Chance цена $3 при ставке $1, а отдельное подтверждение раскрывает смысл нарисованного ×5: пятикратный шанс попадания в свободные вращения.

[17.06–17.20 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `daf3eb310c6390ac39a1`

[2.30–2.41 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `00a8d19ca06c79f7ecf2`

[7.05–7.17 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `c0776ac1363079c0aec8`

[46.75–46.88 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `8c6282db6e6b30d9665b`

[52.08–52.20 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `5e82663db36521779452`

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 14. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 1 демораунда(ов).

[Кадр сеанса · 8.73–8.78 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `5c4d197da2c91720dae8`

[Кадр сеанса · 10.36–11.33 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `da4ed34af94bd1baab84`

[Кадр сеанса · 13.48–13.55 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `4c3f7b09e6f815072f00`

[Кадр сеанса · 15.27–15.41 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `027e9cb1512b74f9375d`

[Кадр сеанса · 17.06–17.20 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `daf3eb310c6390ac39a1`

[Кадр сеанса · 19.42–19.52 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `42fcfd76bacf96392571`

[После ввода спина · 1.11–1.22 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `853c8a6e9c9ddff75195`

[После ввода спина · 2.30–2.41 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `00a8d19ca06c79f7ecf2`

[После ввода спина · 4.08–4.67 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `41664428efc0b1dee32e`

[После ввода спина · 7.05–7.17 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `c0776ac1363079c0aec8`

[Кадр сеанса · 31.92–32.48 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `8e0b653c719c3c574875`

[Кадр сеанса · 39.06–39.61 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `f7df07b87bdbbed6df41`

[Кадр сеанса · 46.75–46.88 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `8c6282db6e6b30d9665b`

[Кадр сеанса · 52.08–52.20 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `5e82663db36521779452`

[Источник](https://meta-gaming.live.engine.io/sieged/v16/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `reveal` → `finalWin`.

[Источник](https://meta-gaming.live.engine.io/sieged/v16/)

## Движение до ввода · сравнение кадров

*Серия кадров*

От окончания первого захвата до начала второго прошло 2,22 с. При делении экрана на девять зон больше всего изменившихся пикселей оказалось вверху справа. Изменения выше порога затронули около 4,0% уменьшенного кадра. Слева и посередине показаны исходные состояния, справа изменения выделены тёплым цветом. Между захватами не подавалась команда спина, наведения или нажатия. Причину движения можно уточнить по видео.

[Два состояния до спина и карта различий · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `336abf32b9cb7829c017`

[Источник](https://meta-gaming.live.engine.io/sieged/v16/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `d56e0cd446a99ce1c152`

[Источник](https://meta-gaming.live.engine.io/sieged/v16/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 22 с от открытия.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/56d304a766ba4e69b467.webm)

[Источник](https://meta-gaming.live.engine.io/sieged/v16/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 6,0 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 1,9 с от начала аудиозаписи (-14,5 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 60–250 Гц (77% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/65d99153c34009f03226.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `7c121e64c5d66522b9ec`

[Источник](https://meta-gaming.live.engine.io/sieged/v16/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.514 с | `spin-button.ogg` | — |
| 0.515 с | `spin-loop.ogg` | — |
| 2.387 с | `stop-1.ogg` | — |
| 2.387 с | `trigger-1.ogg` | — |
| 2.903 с | `stop-2.ogg` | — |
| 2.903 с | `stop-3.ogg` | — |
| 2.903 с | `stop-4.ogg` | — |
| 2.903 с | `stop-5.ogg` | — |
| 2.903 с | `stop-6.ogg` | — |

[Источник](https://meta-gaming.live.engine.io/sieged/v16/)

## Рисовка обложки

*Обложка*

Рыжебородый механик в очках

[Источник](https://studio.engine.io/api/asset/image/01a1ef14-feb8-76a0-bd7e-95c7330ac3b5)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 14, именованных клипов — 38. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| IMPACT.json · trebuchet · `Анимации.html#game=034&q=IMPACT.json+trebuchet` | Последний ключ 0,73333 с | Метки 0,2 с — `hit`. Кости `fx-bolt-trail_00`, `fx-bolt-trail_01`, `fx-bolt-trail_02`, `fx-explode_00`. |
| TRANSITION.json · animation · `Анимации.html#game=034&q=TRANSITION.json+animation` | Последний ключ 1,1 с | Метки 0,56667 с — `transition`. Кости `fireball`, `fireball2`. |
| SYMBOL.json · land · `Анимации.html#game=034&q=SYMBOL.json+land` | Последний ключ 0,66667 с | Кости `bal_anchorA`, `bal_anchorB`, `bal_dot1`, `bal_dot2`. |
| BG.json · transition · `Анимации.html#game=034&q=BG.json+transition` | Последний ключ 1,06667 с | Кости `fireball`, `fireball2`, `fireball3`. |
| WEAPON.json · bonus · `Анимации.html#game=034&q=WEAPON.json+bonus` | Последний ключ 2 с | Метки 1 с — `fall`. Кости `bn-fx-dot5`, `bn-fx-dot6`, `bn-fx-dot7`, `bn-fx-dot8`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=034`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

У сетки деревянная крепостная рама; портреты бойцов и цветные знаки имеют собственные обводки. По сторонам поля стоят фигурки с осадным снаряжением.

На первой иллюстрации пушка связана с добавлением фортификаций. На средней карте показан символ Edge, на правой — скаттеры для входа в серию.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/sieged/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/12/metagaming-sieged-slot-game-preview.webp)

[Sieged · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `8feaac8452889914d27e`

[Источник](https://bonustiime.com/slots/all-slots/sieged/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/12/metagaming-sieged-bonus-buy.webp)

[Sieged · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `1745cdfde8d79ae1192b`

[Источник](https://bonustiime.com/slots/all-slots/sieged/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/12/metagaming-sieged-intro-screen.webp)

[Sieged · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `09c3f6d51a285cee57fa`

[Источник](https://bonustiime.com/slots/all-slots/sieged/)

## Показатели Engine Insights

*Справка*

Оборот 13 766 155 USD · игроков 18 144 · ставок 3 412 476 · RTP 96.70% · дата релиза по данным Engine 2026-11-18.

[Источник](https://studio.engine.io/insights/games/meta-gaming/sieged?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Опубликованный кадр · Серия кадров |
| Символы и их движение | Журнал демо |
| Выигрыш и крупные суммы | Журнал демо |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка · Опубликованный кадр |
| Вход в бонус | Отдельного разбора пока нет |
| Бонусная игра | Отдельного разбора пока нет |
| Выход и зачисление | Отдельного разбора пока нет |
| Маскот и взаимодействия | Отдельного разбора пока нет |
| Задний план и эффекты | Отдельного разбора пока нет |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Журнал демо · Запись демо |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `dcf5a014916cccbeab04`

[Engine Insights](https://studio.engine.io/insights/games/meta-gaming/sieged)

[Обложка издателя](https://studio.engine.io/api/asset/image/01a1ef14-feb8-76a0-bd7e-95c7330ac3b5)

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `8feaac8452889914d27e` | `references/published-scenes/meta-gaming--sieged-1.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `c08a37a578a53220b650` | `references/sources/catalog-2026-11.csv` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `daf3eb310c6390ac39a1` | `references/observed/036/field.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `00a8d19ca06c79f7ecf2` | `references/observed/036/spin-b.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `c0776ac1363079c0aec8` | `references/observed/036/spin-d.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `8c6282db6e6b30d9665b` | `references/observed/036/panel-3.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `5e82663db36521779452` | `references/observed/036/buy-choice.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `5c4d197da2c91720dae8` | `references/observed/036/opening.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `da4ed34af94bd1baab84` | `references/observed/036/entry-1.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `4c3f7b09e6f815072f00` | `references/observed/036/entry-2.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `027e9cb1512b74f9375d` | `references/observed/036/entry-3.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `42fcfd76bacf96392571` | `references/observed/036/idle-b.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `853c8a6e9c9ddff75195` | `references/observed/036/spin-a.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `41664428efc0b1dee32e` | `references/observed/036/spin-c.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `8e0b653c719c3c574875` | `references/observed/036/panel-1.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `f7df07b87bdbbed6df41` | `references/observed/036/panel-2.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `336abf32b9cb7829c017` | `references/observed/036/idle-motion.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `d56e0cd446a99ce1c152` | `references/observed/036/spin-sequence.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `56d304a766ba4e69b467` | `references/observed/036/demo.webm` | [56d304a766ba4e69b467.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/56d304a766ba4e69b467.webm) |
| `65d99153c34009f03226` | `references/observed/036/spin.opus` | [65d99153c34009f03226.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/65d99153c34009f03226.opus) |
| `7c121e64c5d66522b9ec` | `references/observed/036/audio-levels.png` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `1745cdfde8d79ae1192b` | `references/published-scenes/meta-gaming--sieged-2.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `09c3f6d51a285cee57fa` | `references/published-scenes/meta-gaming--sieged-3.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `dcf5a014916cccbeab04` | `references/production/034-sieged.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
