# Midas Multiplier · Valkyrie

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№28 среди слотов, №29 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/valkyrie/midas-multiplier?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/valkyrie/midas-multiplier)

## Рисовка и читаемость · Живописный фон, Объём и блики

*Опубликованный кадр*

На чёрном поле ярко выступают одинаково огранённые зелёные камни и более сложные фигурные предметы. Число 1000× читается на светлом щите с острыми выступами по контуру. Воин справа и античный храм за ним выполнены в приглушённых каменно-золотых тонах.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `c385b9402d4359f151ef`

[Источник](https://bonustiime.com/slots/all-slots/midas-multiplier/)

## Восемь совпадений в любой части поля

*Справка*

На 6×5 выплата начинается с восьми одинаковых символов, разбросанных по сетке. После удаления может сложиться новая группа. В наборе есть заменяющий wild и mystery. В профиле подробно расписаны цены входов, но порядок раскрытия mystery не указан.

[Источник](https://studio.engine.io/insights/games/valkyrie/midas-multiplier?range=30d)

## Режимы и условия

*Справка*

Ante 3×, Super Ante 10×, Trickster Spin 50×, Bonus 1 100×, Bonus 2 500×, Fu Spin 1 000× и Bonus 3 2 500×.

[Источник](https://studio.engine.io/insights/games/valkyrie/midas-multiplier?range=30d)

## Проверка для своего прототипа

*Гипотеза*

Подсветите все восемь символов одновременно до начала падения. На примере с разнесёнными по углам камнями проверьте, понятна ли сумма без нарисованной линии между ними.

## Монета ×15 помещается в одну клетку между оседающими самоцветами

*Опубликованный кадр*

Синяя монета ×15 с золотым ободком стоит во втором столбце, в одном ряду с маленькими жёлтыми ромбами. Верхние фигуры частично скрыты краем поля, нижняя половина столбцов пуста. Золотой Мидас стоит за рамой справа. Нижняя строка WIN показывает $0.00 в этот момент. По кадру можно различить отметку множителя на символе и денежный результат.

[Кадр опубликованной трансляции · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `8d29acb43911bccbbea4`

[Источник](https://jyixfasstbcxyryq.public.blob.vercel-storage.com/visual-compliance/75cb94d8-b342-45ce-b16b-31ed87a5f144/340.webp)

[Источник](https://www.circus.fyi/casinos/studio/valkyrie)

## Публичный повтор максимального выигрыша · base

*Источник повтора*

На карточке Midas Multiplier кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 111466 в режиме base, клиент v14, версия математики 20. Кнопка вернула для этого исхода максимум 25 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://valkyrie.live.stake-engine.com/midas-multiplier/v14/?replay=true&game=019c1a72-cb77-7709-b479-bd7930837a3d&version=20&mode=base&event=111466&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/midas-multiplier/)

## Два wild расчищают разное число клеток перед последним подсчётом

*Данные повтора*

После раскрытия mystery-символов пять позиций открывают 10 бесплатных вращений. В конце серии два wild последовательно затрагивают пять и восемь позиций. Затем считается отдельный множитель ×2 000. Для последнего каскада записаны 5 225 без множителя и 2 500 000 после его применения и ограничения, оба числа во внутренних единицах. Это позволяет объяснить итог через два действия — сначала освобождение клеток, затем общий множитель.

Итог раунда 111466 — 25 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019c1a72-cb77-7709-b479-bd7930837a3d/20/base/111466)

[Источник](https://valkyrie.live.stake-engine.com/midas-multiplier/v14/?replay=true&game=019c1a72-cb77-7709-b479-bd7930837a3d&version=20&mode=base&event=111466&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/midas-multiplier/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `base`, версия математики 20, ID исхода 111466. В ответе Engine указан множитель выплаты 25000×. Множитель стоимости режима 1×. В списке состояния 99 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 3 | Поле и особые события | `updateTumbleWin` | amount = 25 |
| 25 | Завершение расчёта | `setTotalWin` | amount = 1115 |
| 26 | Запуск или шаг бонуса | `freeSpinTrigger` | назначено FS = 10, позиций в списке 5 |
| 95 | Поле и особые события | `totalTumbleWin` | множитель = 2000, amount = 2500000 |
| 99 | Завершение расчёта | `finalWin` | amount = 2500000 |

По порядку первого появления типы событий шли так: `reveal` (4×) → `winInfo` (12×) → `updateTumbleWin` (12×) → `tumbleInit` (14×) → `tumbleExplode` (14×) → `tumbleDown` (14×) → `revealMystery` (6×) → `totalTumbleWin` (4×) → `setWin` (3×) → `setTotalWin` (4×) → `freeSpinTrigger` → `updateFreeSpin` (3×) → `countMultiplier` (3×) → `explodeWild` (2×) → `wincap` → `freeSpinEnd` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=028`

[Читать последовательность · 99 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `52675b6a5ffbce81b9a6`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `6e3ca47ae244407a444c`

[Открыть этот повтор в официальном клиенте](https://valkyrie.live.stake-engine.com/midas-multiplier/v14/?replay=true&game=019c1a72-cb77-7709-b479-bd7930837a3d&version=20&mode=base&event=111466&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019c1a72-cb77-7709-b479-bd7930837a3d/20/base/111466)

## Площадь медальона кодирует значение множителя

*Серия кадров*

В стартовой раскладке рядом стоят крупный медальон 1000× и меньший 10×. Лира WILD и рука SCATTER выделены собственными контурами. После спина остаются небольшие геометрические камни и подушки с предметами, а Мидас со светящейся рукой сохраняет силуэт справа. Меню открывается внутри золотой рамы. На вкладке Feature медальон 25× иллюстрирует Trickster Spin за $50.

[12.88–13.45 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `b73875cee211128ccce2`

[5.92–6.00 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `f93ef03f80efcbb8f597`

[24.77–25.31 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `dfcef9993b0f73bf1be2`

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 10. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 1 демораунда(ов).

[Кадр сеанса · 9.23–9.30 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `2f9c54570d908a95fca8`

[Кадр сеанса · 11.61–12.22 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `fdcc7805f85956652dda`

[Кадр сеанса · 12.88–13.45 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `b73875cee211128ccce2`

[Кадр сеанса · 14.66–15.23 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `e94cc3396c84cc29d728`

[После ввода спина · 1.16–1.31 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `3dbe6d7eb798eab95eeb`

[После ввода спина · 2.34–2.44 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `24cd11243e8232d2e450`

[После ввода спина · 3.69–4.17 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `1e9e0c8069bfee834518`

[После ввода спина · 5.92–6.00 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `f93ef03f80efcbb8f597`

[Кадр сеанса · 24.77–25.31 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `dfcef9993b0f73bf1be2`

[Кадр сеанса · 28.92–29.52 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `a16138c6828c6f1496aa`

[Источник](https://valkyrie.live.engine.io/midas-multiplier/v14/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `reveal` → `finalWin`.

[Источник](https://valkyrie.live.engine.io/midas-multiplier/v14/)

## Движение до ввода · сравнение кадров

*Серия кадров*

От окончания первого захвата до начала второго прошло 1,20 с. При делении экрана на девять зон больше всего изменившихся пикселей оказалось справа посередине. Изменения выше порога затронули около 3,9% уменьшенного кадра. Слева и посередине показаны исходные состояния, справа изменения выделены тёплым цветом. Между захватами не подавалась команда спина, наведения или нажатия. Причину движения можно уточнить по видео.

[Два состояния до спина и карта различий · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `9656220aea3dac0395cb`

[Источник](https://valkyrie.live.engine.io/midas-multiplier/v14/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `05f8862a8a896f62e965`

[Источник](https://valkyrie.live.engine.io/midas-multiplier/v14/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 18 с от открытия.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/48ef42c7ef6bc9de7ef7.webm)

[Источник](https://valkyrie.live.engine.io/midas-multiplier/v14/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.057 с | `sounds.ogg` | sfx_btn_bet |
| 1.784 с | `sounds.ogg` | sfx_reelstart |
| 4.170 с | `sounds.ogg` | sfx_reelstop |

[Источник](https://valkyrie.live.engine.io/midas-multiplier/v14/assets/audio/sounds.json)

## Рисовка обложки

*Обложка*

Одно золотое яблоко на зелёной подушке

[Источник](https://studio.engine.io/api/asset/image/019f2545-2951-7088-bd73-552e47074b59)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v14. Адрес ведёт к фиксированному исходу 111466 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 41 · `references/replay-scenes/029/Кадры.html`

[Окно повтора · 3,47 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) · `2a1ebeed43969ef8ea01`

[Окно повтора · 102,45 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) · `2a4aec631a2847a6ccc9`

[Окно повтора · 178,47 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) · `0b7a7a9be58187cb1225`

[Окно повтора · 265,73 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) · `9a8d3ba8b4ceec4d6de4`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/a6da218b5f62f6b7a715.webm)

[Источник](https://valkyrie.live.stake-engine.com/midas-multiplier/v14/?replay=true&game=019c1a72-cb77-7709-b479-bd7930837a3d&version=20&mode=base&event=111466&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Сундук обещан перед первым вращением сокровищницы

*Кадры публичного повтора*

По ходу каскада пять SCATTER с ладонью и монетой опускаются к нижней кромке. Верхний TUMBLE WIN растёт, слева добавляются отдельные строки по цветам камней. Заставка Midas Treasury снимает поле с экрана и прямо обещает десять вращений, минимум один сундук за спин и минимум 10× на камне-множителе.

[Кадр повтора · 33,59 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) · `68f7b69905b0ab1e2454`

[Кадр повтора · 47,83 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) · `0963f071574801700a61`

[Кадр повтора · 79,89 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) · `5a8b2ba8abce2d382430`

[Кадр повтора · 91,77 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) · `8e7d66793edcec81887e`

[Источник](https://valkyrie.live.stake-engine.com/midas-multiplier/v14/?replay=true&game=019c1a72-cb77-7709-b479-bd7930837a3d&version=20&mode=base&event=111466&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Два множителя показаны в разных местах расчёта

*Кадры публичного повтора*

В первом спине золотой круглой печатью 1000× отмечен нижний левый угол, а сундук сверху в том же столбце показывает ×3. Плашка над полем сначала выводит 0.80 × 1000, затем 2400.00. На момент этой надбавки общий WIN внизу всё ещё показывает $11.15. Поле уже стоит в светлой колоннаде, Мидас со светящейся рукой сохраняет место справа.

[Кадр повтора · 102,45 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) · `2a4aec631a2847a6ccc9`

[Кадр повтора · 114,92 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) · `b5adb9d93a1d75abc06e`

[Кадр повтора · 121,45 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) · `c57531f65ae5ebc9b864`

[Кадр повтора · 126,80 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) · `e67f7ea8b0f10eefeb18`

[Источник](https://valkyrie.live.stake-engine.com/midas-multiplier/v14/?replay=true&game=019c1a72-cb77-7709-b479-bd7930837a3d&version=20&mode=base&event=111466&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) · `fcf94073b3296073c39d`

[Источник](https://valkyrie.live.stake-engine.com/midas-multiplier/v14/?replay=true&game=019c1a72-cb77-7709-b479-bd7930837a3d&version=20&mode=base&event=111466&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 31, именованных клипов — 80. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| transition.json · transition · `Анимации.html#game=028&q=transition.json+transition` | Последний ключ 1,5 с | Метки 0,9 с — `transition`. Кости `frame1_cloud`, `frame2_cloud`, `frame3_cloud_lower`, `frame3_cloud_upper`. |
| Chest.json · multiplier_reaction · `Анимации.html#game=028&q=Chest.json+multiplier_reaction` | Последний ключ 0,6667 с | Метки 0,4667 с — `multiplier`. Кости `cloud`, `chest`, `chest5`, `chest4`. |
| Character.json · win1 · `Анимации.html#game=028&q=Character.json+win1` | Последний ключ 1,3333 с | Кости `body_main2`, `body_main3`, `body_main4`, `f2_spark_2`. |
| Scatter.json · land · `Анимации.html#game=028&q=Scatter.json+land` | Последний ключ 0,5 с | Кости `hand`, `coin`, `hand2`, `hand4`. |
| popup_big_win.json · idle · `Анимации.html#game=028&q=popup_big_win.json+idle` | Последний ключ 2,33333 с | Кости `big`, `blick5`, `decor6`, `text_total5`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=028`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

На одном игровом поле одновременно видны WILD, SCATTER, золотое 1000× и синее 10×. Слева от сетки есть отдельное тёмное окно для показателя.

Переключатели Feature и Bonus группируют предложения. На выбранной вкладке четыре иллюстрированные карточки с ценами лежат сеткой два на два.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/midas-multiplier/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/07/valkyrie-midas-multiplier-slot-game-preview.webp)

[Midas Multiplier · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `c385b9402d4359f151ef`

[Источник](https://bonustiime.com/slots/all-slots/midas-multiplier/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/07/valkyrie-midas-multiplier-bonus-buy.webp)

[Midas Multiplier · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `b910775756c3869da888`

[Источник](https://bonustiime.com/slots/all-slots/midas-multiplier/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/07/valkyrie-midas-multiplier-intro-screen.webp)

[Midas Multiplier · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `6311a89859cff48b871f`

[Источник](https://bonustiime.com/slots/all-slots/midas-multiplier/)

## Маскот и его реакции · Character.json

*Настройки клиента*

В риге `Character.json` 292 костей. Клипы в этой сборке: `idle`, `win1`, `win2`. Последний ключ в файле: idle — 2 с, win1 — 1.3333 с, win2 — 1.6667 с.

[Источник](https://valkyrie.live.engine.io/midas-multiplier/v14/assets/spines/character/Character.json)

## Символы, эффекты и движение · wild.json

*Настройки клиента*

В риге `wild.json` 30 костей. Клипы в этой сборке: `explode`, `explode_3x3`, `static`, `win`. Последний ключ в файле: explode — 1.0667 с, explode_3x3 — 1.0667 с, win — 0.9667 с.

[Источник](https://valkyrie.live.engine.io/midas-multiplier/v14/assets/spines/symbols/special/wild.json)

## Выигрышные экраны и счёт · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `popup_nice_win.atlas`, `popup_nice_win.json`, `popup_big_win.atlas`, `popup_big_win.json`, `popup_mega_win.atlas`, `popup_mega_win.json`, `popup_max_win.atlas`, `popup_max_win.json`, `total_win.atlas`, `total_win.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/midas-multiplier/v14/)

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `Scatter.atlas`, `Scatter.json`, `freespin.atlas`, `freespin.json`, `transition.atlas`, `transition.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/midas-multiplier/v14/)

## Маскот и его реакции · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `Character.atlas`, `Character.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/midas-multiplier/v14/)

## Задний план и оформление поля · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `background_main.atlas`, `background_main.json`, `background_freegame1.atlas`, `background_freegame1.json`, `background_freegame2.atlas`, `background_freegame2.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/midas-multiplier/v14/)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `symbols.json`, `wild.atlas`, `wild.json`, `mystery.atlas`, `mystery.json`, `Chest.atlas`, `Chest.json`, `Multiplier_Symbols.atlas`, `Multiplier_Symbols_green.json`, `Multiplier_Symbols_blue.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/midas-multiplier/v14/)

## Звуки и музыка · карта клиента

*Настройки клиента*

Имена взяты из звуковой карты этой версии. Они позволяют найти дорожки остановки, расчёта или перехода. Синхронность с жестом и слышимая громкость требуют записи.

| Группа | Идентификаторы |
|---|---|
| Посадка и остановки | `sfx_reelstop`, `sfx_scatter_land` |
| Выигрыш и счёт | `sfx_character_win01`, `sfx_character_win02`, `sfx_chest_win`, `sfx_countup_loop`, `sfx_popup_big_win`, `sfx_popup_insane_win`, `sfx_popup_max_win`, `sfx_popup_mega_win` |
| Бонус | `bgm_bonus1`, `bgm_bonus2`, `sfx_ambience_bonus1`, `sfx_ambience_bonus2`, `sfx_freespin_in`, `sfx_freespin_out` |
| scene | `bgm_basegame`, `bgm_bonus1`, `bgm_bonus2`, `sfx_transition` |
| mechanic | `sfx_explode`, `sfx_multiplier_x10`, `sfx_multiplier_x1000`, `sfx_multiplier_x200`, `sfx_multiplier_x3`, `sfx_multiplier_x75` |

[Источник](https://valkyrie.live.engine.io/midas-multiplier/v14/assets/audio/sounds.json)

## Показатели Engine Insights

*Справка*

Оборот 16 959 840 USD · игроков 23 030 · ставок 2 711 229 · RTP 96.70% · дата релиза по данным Engine 2026-07-03.

[Источник](https://studio.engine.io/insights/games/valkyrie/midas-multiplier?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Опубликованный кадр · Настройки клиента |
| Символы и их движение | Справка · Опубликованный кадр · Данные повтора · Кадры публичного повтора · Настройки клиента |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора · Журнал демо · Кадры публичного повтора · Настройки клиента |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка · Опубликованный кадр |
| Вход в бонус | Настройки клиента |
| Бонусная игра | Данные публичного повтора · Настройки клиента |
| Выход и зачисление | Настройки клиента |
| Маскот и взаимодействия | Настройки клиента |
| Задний план и эффекты | Опубликованный кадр · Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Журнал демо · Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `c94b9149026f89ec8240`

[Engine Insights](https://studio.engine.io/insights/games/valkyrie/midas-multiplier)

[Обложка издателя](https://studio.engine.io/api/asset/image/019f2545-2951-7088-bd73-552e47074b59)

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `c385b9402d4359f151ef` | `references/published-scenes/valkyrie--midas-multiplier-1.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `8d29acb43911bccbbea4` | `references/published-scenes/study-029-review-clips-bc-029-2.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `52675b6a5ffbce81b9a6` | `references/replays/028.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `6e3ca47ae244407a444c` | `references/replays/028.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `b73875cee211128ccce2` | `references/observed/029/field.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `f93ef03f80efcbb8f597` | `references/observed/029/spin-d.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `dfcef9993b0f73bf1be2` | `references/observed/029/panel-1.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `2f9c54570d908a95fca8` | `references/observed/029/opening.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `fdcc7805f85956652dda` | `references/observed/029/entry-1.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `e94cc3396c84cc29d728` | `references/observed/029/idle-b.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `3dbe6d7eb798eab95eeb` | `references/observed/029/spin-a.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `24cd11243e8232d2e450` | `references/observed/029/spin-b.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `1e9e0c8069bfee834518` | `references/observed/029/spin-c.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `a16138c6828c6f1496aa` | `references/observed/029/buy-choice.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `9656220aea3dac0395cb` | `references/observed/029/idle-motion.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `05f8862a8a896f62e965` | `references/observed/029/spin-sequence.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `48ef42c7ef6bc9de7ef7` | `references/observed/029/demo.webm` | [48ef42c7ef6bc9de7ef7.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/48ef42c7ef6bc9de7ef7.webm) |
| `dbae1b8b06569442fe83` | `references/replay-scenes/029/Кадры.html` | [atlas-files-036.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) |
| `2a1ebeed43969ef8ea01` | `references/replay-scenes/029/open-0.jpg` | [atlas-files-036.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) |
| `2a4aec631a2847a6ccc9` | `references/replay-scenes/029/play-10.jpg` | [atlas-files-036.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) |
| `0b7a7a9be58187cb1225` | `references/replay-scenes/029/play-22.jpg` | [atlas-files-036.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) |
| `9a8d3ba8b4ceec4d6de4` | `references/replay-scenes/029/play-35.jpg` | [atlas-files-036.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) |
| `a6da218b5f62f6b7a715` | `references/replay-scenes/029/replay.webm` | [a6da218b5f62f6b7a715.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/a6da218b5f62f6b7a715.webm) |
| `68f7b69905b0ab1e2454` | `references/replay-scenes/029/open-5.jpg` | [atlas-files-036.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) |
| `0963f071574801700a61` | `references/replay-scenes/029/play-1.jpg` | [atlas-files-036.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) |
| `5a8b2ba8abce2d382430` | `references/replay-scenes/029/play-6.jpg` | [atlas-files-036.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) |
| `8e7d66793edcec81887e` | `references/replay-scenes/029/play-8.jpg` | [atlas-files-036.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) |
| `b5adb9d93a1d75abc06e` | `references/replay-scenes/029/play-12.jpg` | [atlas-files-036.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) |
| `c57531f65ae5ebc9b864` | `references/replay-scenes/029/play-13.jpg` | [atlas-files-036.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) |
| `e67f7ea8b0f10eefeb18` | `references/replay-scenes/029/play-14.jpg` | [atlas-files-036.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) |
| `fcf94073b3296073c39d` | `references/replay-scenes/029/play-18.jpg` | [atlas-files-036.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `b910775756c3869da888` | `references/published-scenes/valkyrie--midas-multiplier-2.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `6311a89859cff48b871f` | `references/published-scenes/valkyrie--midas-multiplier-3.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `c94b9149026f89ec8240` | `references/production/028-midas-multiplier.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
