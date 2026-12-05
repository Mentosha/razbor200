# Journeys End TitanWays · Valkyrie

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№23 среди слотов, №24 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/valkyrie/journeys-end-titanways?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/valkyrie/journeys-end-titanways)

## Рисовка и читаемость · Живописный фон, Портретная иллюстрация

*Опубликованный кадр*

Рама собрана как часть светлой повозки на лугу. Внутри соседствуют карточки с тонко прорисованными персонажами и большая комета, занявшая широкую область справа. Фиолетово-синие подложки удерживают контраст на фоне белых цветов и светлого неба.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `71453b7e2a36e8215e5f`

[Источник](https://bonustiime.com/slots/all-slots/journeys-end-titanways/)

## Заклинание меняет уже показанное поле

*Справка*

На 6×6 конфигурация TitanWays меняется каждый спин и даёт до 200 704 способов. Три совпадения слева направо оплачиваются, после чего идёт каскад. Весы сравнивают два символа и превращают проигравшего в победителя. Flower и Clone также меняют сетку. В бонусе сохраняется общий множитель.

[Источник](https://studio.engine.io/insights/games/valkyrie/journeys-end-titanways?range=30d)

## Режимы и условия

*Справка*

Ante 3×, Bonus 100×, Bonus 2 500×. Tricksterspin за 500× даёт один спин с максимальными TitanWays и повышенной активностью заклинаний.

[Источник](https://studio.engine.io/insights/games/valkyrie/journeys-end-titanways?range=30d)

## Проверка для своего прототипа

*Гипотеза*

Для события весов задержите оба сравниваемых символа до превращения. При следующем падении проверьте, можно ли связать возникшую комбинацию именно с этой заменой.

## Фон, атмосфера и действие имеют три разные точки запуска

*Журнал демо*

Первым в шестисекундном окне появился bgm_basegame на 1,196 с. Через 1,710 с после него запустился sfx_ambience_basegame. Лишь затем в журнале видны sfx_ui_click_02 на 3,584 с и sfx_reelstart на 4,069 с. До sfx_reelstop прошло ещё 592 мс. Первые две отметки относятся к ресурсам фонового оформления. Их присутствие в окне спина само по себе не устанавливает длительность вращения.

Отметки одного демосеанса отсчитаны от команды спина. Это время вызовов Web Audio в браузере. Для измерения слышимого начала, громкости и наложения дорожек нужен звукозаписанный сигнал.

[Источник](https://valkyrie.live.engine.io/journeys-end-titanways/v27/assets/audio/sounds.json)

[Источник](https://valkyrie.live.engine.io/journeys-end-titanways/v27/)

## Створки раскрывают собранную за ними сцену · рендер рига

*Рендер рига*

Начальная поза — две тёмные створки с золотыми крыльями в месте стыка. На 0,171 с зазор светится, на 0,363 с между створками видна яркая широкая полоса. На 0,789 с у краёв сохраняются узкие части дверей, в конце слой исчезает. При похожем переходе проверьте, готова ли новая сцена к моменту появления центральной щели.

Публичная сборка v27, экспорт Spine 4.2.43, клип transition. Шесть поз рассчитаны официальным spine-pixi-v8 4.2.74 при постоянном масштабе. Метки относятся к локальному времени клипа. Фактический запуск в игре проверяется по записи. [Атлас рига](https://valkyrie.live.engine.io/journeys-end-titanways/v27/assets/spines/transition/door_transition.atlas)

[Шесть поз · transition · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `69ce3f43eeb138fa8cb3`

[Источник](https://valkyrie.live.engine.io/journeys-end-titanways/v27/assets/spines/transition/door_transition.json)

## Публичный повтор максимального выигрыша · base

*Источник повтора*

На карточке Journeys End TitanWays кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 9719 в режиме base, клиент v27, версия математики 13. Кнопка вернула для этого исхода максимум 25 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://valkyrie.live.stake-engine.com/journeys-end-titanways/v27/?replay=true&game=019cda31-e64e-7e3a-9473-7c7506fded18&version=13&mode=base&event=9719&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/journeys-end-titanways/)

## Чёрная дыра заменяет сразу 27 позиций в серии TitanWays

*Данные повтора*

Ещё до раскрытия прописано 200 704 способа выигрыша. Первые каскады дважды поднимают множитель, до ×3. Пять позиций затем открывают 10 бесплатных вращений с повышенным минимальным уровнем способов. Во время серии чёрная дыра удаляет 27 позиций и записывает для них 27 замен с новыми размерами символов. Сразу после замены три позиции преобразуются в L3. Количество способов, размер символа и денежный предел здесь выполняют разные роли.

Итог раунда 9719 — 25 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019cda31-e64e-7e3a-9473-7c7506fded18/13/base/9719)

[Источник](https://valkyrie.live.stake-engine.com/journeys-end-titanways/v27/?replay=true&game=019cda31-e64e-7e3a-9473-7c7506fded18&version=13&mode=base&event=9719&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/journeys-end-titanways/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `base`, версия математики 13, ID исхода 9719. В ответе Engine указан множитель выплаты 25000×. Множитель стоимости режима 1×. В списке состояния 29 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 4 | Поле и особые события | `increaseMultiplier` | — |
| 12 | Поле и особые события | `tumbleDown` | — |
| 14 | Завершение расчёта | `setTotalWin` | amount = 13830 |
| 15 | Запуск или шаг бонуса | `freeSpinTrigger` | назначено FS = 10, позиций в списке 5 |
| 29 | Завершение расчёта | `finalWin` | amount = 2500000 |

По порядку первого появления типы событий шли так: `spellMaxWays` → `reveal` (3×) → `winInfo` (3×) → `increaseMultiplier` (2×) → `tumbleInit` (2×) → `tumbleExplode` (2×) → `tumbleDown` (2×) → `setWin` → `setTotalWin` (3×) → `freeSpinTrigger` → `updateFreeSpin` (2×) → `spellIncreaseWays` → `convertSymbols` (2×) → `spellBlackHole` → `wincap` → `freeSpinEnd` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=023`

[Читать последовательность · 29 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `de00bf164141bb5bf620`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `5a195ea04f4eb5df51ea`

[Открыть этот повтор в официальном клиенте](https://valkyrie.live.stake-engine.com/journeys-end-titanways/v27/?replay=true&game=019cda31-e64e-7e3a-9473-7c7506fded18&version=13&mode=base&event=9719&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019cda31-e64e-7e3a-9473-7c7506fded18/13/base/9719)

## Размер портрета меняется вместе с числом Titanways

*Серия кадров*

Сначала красный воин занимает высокий нижний прямоугольник, над полем отдельные четыре предмета, слева Titanways 0 и Multiplier 1. После спина этот же портрет становится высоким слева и маленьким в соседних ячейках, колонки имеют разную нарезку. Titanways уже 3 600, Multiplier по-прежнему 1. Поза волшебницы справа также изменилась: нога поднимается выше, конец посоха смещён к краю.

[13.42–13.47 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `9872223aa07a8160f00f`

[6.41–6.48 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `a44e3f113f24e7922c99`

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 10. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 1 демораунда(ов).

[Кадр сеанса · 10.44–10.50 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `a5b2f113ffe518805341`

[Кадр сеанса · 12.81–12.88 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `dc532c6cb87e914dfe21`

[Кадр сеанса · 13.42–13.47 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `9872223aa07a8160f00f`

[Кадр сеанса · 14.75–15.30 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `8ac4eb1d2f3d9687c6df`

[После ввода спина · 1.08–1.16 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `0a27867334cd9d2110e9`

[После ввода спина · 2.25–2.34 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `8795768f3efb828763df`

[После ввода спина · 4.03–4.16 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `e67af10be8da36dec26b`

[После ввода спина · 6.41–6.48 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `a44e3f113f24e7922c99`

[Кадр сеанса · 25.28–25.36 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `a3b2dea865244536f9bc`

[Кадр сеанса · 25.97–26.50 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `55acbeacc5c351020dbd`

[Источник](https://valkyrie.live.engine.io/journeys-end-titanways/v27/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `reveal` → `setTotalWin` → `finalWin`.

[Источник](https://valkyrie.live.engine.io/journeys-end-titanways/v27/)

## Движение до ввода · сравнение кадров

*Серия кадров*

От окончания первого захвата до начала второго прошло 1,28 с. При делении экрана на девять зон больше всего изменившихся пикселей оказалось справа посередине. Изменения выше порога затронули около 9,8% уменьшенного кадра. Слева и посередине показаны исходные состояния, справа изменения выделены тёплым цветом. Между захватами не подавалась команда спина, наведения или нажатия. Причину движения можно уточнить по видео.

[Два состояния до спина и карта различий · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `954e08795fefad1c5105`

[Источник](https://valkyrie.live.engine.io/journeys-end-titanways/v27/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `2fdcd37ed79aef29ce28`

[Источник](https://valkyrie.live.engine.io/journeys-end-titanways/v27/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 1.196 с | `sounds.ogg` | bgm_basegame |
| 2.906 с | `sounds.ogg` | sfx_ambience_basegame |
| 3.584 с | `sounds.ogg` | sfx_ui_click_02 |
| 4.069 с | `sounds.ogg` | sfx_reelstart |
| 4.661 с | `sounds.ogg` | sfx_reelstop |

[Источник](https://valkyrie.live.engine.io/journeys-end-titanways/v27/assets/audio/sounds.json)

## Рисовка обложки

*Обложка*

Светловолосый эльф на фоне снежного леса

[Источник](https://studio.engine.io/api/asset/image/019f77ff-e974-7cff-b23f-9d0746032563)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v27. Адрес ведёт к фиксированному исходу 9719 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 42 · `references/replay-scenes/024/Кадры.html`

[Окно повтора · 3,55 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `6d2600e1d130f3bb7e53`

[Окно повтора · 81,06 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `f5027c6e244f7228e876`

[Окно повтора · 156,48 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `8630214404ca1cbd7912`

[Окно повтора · 251,61 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `25f7619dee89ce6d4c19`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/2eb947905f9a59370f8c.webm)

[Источник](https://valkyrie.live.stake-engine.com/journeys-end-titanways/v27/?replay=true&game=019cda31-e64e-7e3a-9473-7c7506fded18&version=13&mode=base&event=9719&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## 200 704 путей объявляют ещё до заполнения повозки

*Кадры публичного повтора*

В Journey’s End над пустой повозкой загорается MAX TITANWAYS, слева — TITANWAYS 200704, ниже отдельно MULTIPLIER 1. Героиня поднимает светящийся посох. В следующем состоянии титр гаснет, затем появляются четыре маленькие клетки над рамой и шесть заполненных колонок в большой раме. При 1.50 / 1 WAY на поле выделены бутылочки и тарелки, общий WIN снизу ещё $0.00.

[Кадр повтора · 29,41 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `566bde90f66f1a5a4030`

[Кадр повтора · 43,66 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `9dd1d83c7447c02352f2`

[Кадр повтора · 50,78 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `6cdcd322d258b558b2ad`

[Кадр повтора · 56,14 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `7192075dadb21fa70640`

[Источник](https://valkyrie.live.stake-engine.com/journeys-end-titanways/v27/?replay=true&game=019cda31-e64e-7e3a-9473-7c7506fded18&version=13&mode=base&event=9719&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Три отдельных значения вокруг одной и той же рамки

*Кадры публичного повтора*

В первом кадре слева MULTIPLIER 1, в центре 1.50 и 1 WAY. После изменения поля слева уже MULTIPLIER 2, а поверх подсвеченных колец и портретов — 6.40 и 8 WAYS; показатель 200704 не меняется. При MULTIPLIER 3 появляется отдельный NICE WIN с раскрытой книгой и чашей на страницах. Сумма 74.93 стоит ниже иллюстрации; рамка повозки всё ещё различима.

[Кадр повтора · 56,14 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `7192075dadb21fa70640`

[Кадр повтора · 74,53 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `9a3103eaa3d1b49d5d8d`

[Кадр повтора · 93,53 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `a2bdef0d403b72ab0a03`

[Источник](https://valkyrie.live.stake-engine.com/journeys-end-titanways/v27/?replay=true&game=019cda31-e64e-7e3a-9473-7c7506fded18&version=13&mode=base&event=9719&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Красное знамя, двери и руки голема

*Кадры публичного повтора*

Группа красных S запускает знамя MYTHIC FREE SPINS с просьбой продолжить. За распахнувшимися дверями вместо повозки появляется круглый зал. В первом из десяти вращений из краёв экрана тянутся две огромные руки, справа вспыхивает посох героини и надпись Golem Summon. Дальше книга с наградой доходит до розового INSANE WIN. Счётчик всё ещё показывает второй спин из десяти.

[Кадр повтора · 106,59 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `dac98c2cdee475650674`

[Кадр повтора · 113,86 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `ff0be1e238fae5c0a5ba`

[Кадр повтора · 132,12 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `e405614e4fab2017a785`

[Кадр повтора · 251,61 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `25f7619dee89ce6d4c19`

[Источник](https://valkyrie.live.stake-engine.com/journeys-end-titanways/v27/?replay=true&game=019cda31-e64e-7e3a-9473-7c7506fded18&version=13&mode=base&event=9719&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `25f7619dee89ce6d4c19`

[Источник](https://valkyrie.live.stake-engine.com/journeys-end-titanways/v27/?replay=true&game=019cda31-e64e-7e3a-9473-7c7506fded18&version=13&mode=base&event=9719&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 51, именованных клипов — 243. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| space_transition.json · transition · `Анимации.html#game=023&q=space_transition.json+transition` | Последний ключ 2,8333 с | Метки 1,3333 с — `transition`. Кости `star`, `star2`, `star3`, `star4`. |
| effect_flame_selector.json · animation · `Анимации.html#game=023&q=effect_flame_selector.json+animation` | Последний ключ 1,4333 с | Метки 0,9 с — `transform`. Кости `fire`, `partA_1`, `partA_2`, `partA_3`. |
| extra_symbol_flower.json · Reveal · `Анимации.html#game=023&q=extra_symbol_flower.json+Reveal` | Последний ключ 1,3333 с | Метки 0,7333 с — `transform`. Кости `flower`, `petal_5`, `petal_4`, `petal_3`. |
| character.json · blackhole_spell · `Анимации.html#game=023&q=character.json+blackhole_spell` | Последний ключ 4,3667 с | Кости `bottom_dress`, `bottom_dress2`, `bottom_dress3`, `bottom_dress4`. |
| TotalWin_PopUp.json · idle · `Анимации.html#game=023&q=TotalWin_PopUp.json+idle` | Последний ключ 2,6667 с | Кости `total_win_popup_text_sweep`, `window_frame_base_glow_02`, `window_frame_base_glow_01`, `Text_main`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=023`

## Записи игровых трансляций

*Ссылка на запись*

Отдельные ролики в подборке Valkyrie Studio. У каждого есть собственная страница просмотра. Время в подписи относится ко всему фрагменту трансляции.

[Эпизод 1 · meggambles · 60 с](https://cliprally.com/clips/f0fd2e70-839c-4cec-89f8-4468c765182c)

[Эпизод 2 · mrheriv2 · 30 с](https://cliprally.com/clips/992af308-d8b1-48b8-a936-0a149bf261fa)

[Источник](https://cliprally.com/games/journeys-end-titanways)

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Над барабанами лежит отдельный горизонтальный ряд символов. Слева от поля два деревянных указателя для TitanWays и Multiplier, поэтому оба значения читаются независимо.

Вводные карты показывают Mythic Bonus, Unique Spells и TitanWays. Надпись о расширении относится к последнему отдельному блоку.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/journeys-end-titanways/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/07/valkyrie-journeys-end-titanways-slot-game-preview.webp)

[Journeys End TitanWays · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `71453b7e2a36e8215e5f`

[Источник](https://bonustiime.com/slots/all-slots/journeys-end-titanways/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/07/valkyrie-journeys-end-titanways-bonus-buy.webp)

[Journeys End TitanWays · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `e8157daf2615a42d5e5f`

[Источник](https://bonustiime.com/slots/all-slots/journeys-end-titanways/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/07/valkyrie-journeys-end-titanways-intro-screen.webp)

[Journeys End TitanWays · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `3890ef63d77b603f70d6`

[Источник](https://bonustiime.com/slots/all-slots/journeys-end-titanways/)

## Вход, выход и бонусная сцена · extra_symbol_scatter.json

*Настройки клиента*

В риге `extra_symbol_scatter.json` 27 костей. Клипы в этой сборке: `landing/landing_1x0`, `landing/landing_1x1`, `landing/landing_1x2`, `landing/landing_1x3`, `win/win_1x0`, `win/win_1x1`, `win/win_1x2`, `win/win_1x3`. Последний ключ в файле: landing/landing_1x0 — 0.6667 с, landing/landing_1x1 — 0.6667 с, landing/landing_1x2 — 0.6667 с, landing/landing_1x3 — 0.6667 с, win/win_1x0 — 1 с, win/win_1x1 — 1 с, win/win_1x2 — 1 с, win/win_1x3 — 1 с.

[Источник](https://valkyrie.live.engine.io/journeys-end-titanways/v27/assets/spines/symbols/special/extra_symbol_scatter.json)

## Выигрышные экраны и счёт · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `BigWin-Pop-ups.atlas`, `nice_win.json`, `big_win.json`, `mega_win.json`, `max_win.json`, `max_win_flowers.json`, `TotalWin_PopUp.atlas`, `TotalWin_PopUp.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/journeys-end-titanways/v27/)

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `extra_symbol_scatter.json`, `intro_freegame1.atlas`, `intro_freegame1.json`, `intro_freegame2.atlas`, `intro_freegame2.json`, `intro_freegame3.atlas`, `intro_freegame3.json`, `door_transition.atlas`, `door_transition.json`, `snow_transition.atlas`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/journeys-end-titanways/v27/)

## Маскот и его реакции · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `character.atlas`, `character.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/journeys-end-titanways/v27/)

## Задний план и оформление поля · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `foreground_basegame.atlas`, `foreground_basegame.json`, `foreground_freegame1.atlas`, `foreground_freegame1.json`, `foreground_freegame2.atlas`, `foreground_freegame2.json`, `foreground_freegame3.atlas`, `foreground_freegame3.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/journeys-end-titanways/v27/)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `symbols.json`, `extra_symbols_all.atlas`, `extra_symbol_scale.json`, `extra_symbol_chest.json`, `extra_symbol_mimic_chest.json`, `extra_symbol_flower.json`, `extra_symbol_black_hole.json`, `effect_flame_selector.json`, `premium_symbols_all.atlas`, `premium_symbols_purple.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/journeys-end-titanways/v27/)

## Звуки и музыка · карта клиента

*Настройки клиента*

Имена взяты из звуковой карты этой версии. Они позволяют найти дорожки остановки, расчёта или перехода. Синхронность с жестом и слышимая громкость требуют записи.

| Группа | Идентификаторы |
|---|---|
| Посадка и остановки | `sfx_reelstop` |
| Выигрыш и счёт | `sfx_bigwin_in`, `sfx_bigwin_out`, `sfx_countup_loop`, `sfx_insanewin_in`, `sfx_insanewin_out`, `sfx_maxwin_in`, `sfx_maxwin_out`, `sfx_megawin_in` |
| Бонус | `bgm_bonus1`, `bgm_bonus2`, `bgm_bonus3`, `sfx_ambience_bonus1`, `sfx_ambience_bonus2`, `sfx_ambience_bonus3` |
| scene | `bgm_basegame`, `bgm_bonus1`, `bgm_bonus2`, `bgm_bonus3`, `sfx_transition_doors`, `sfx_transition_snow`, `sfx_transition_stars` |
| mechanic | `sfx_multiplier_boost`, `sfx_prem_white_appear`, `sfx_prem_white_win`, `sfx_reveal_mystery` |

[Источник](https://valkyrie.live.engine.io/journeys-end-titanways/v27/assets/audio/sounds.json)

## Показатели Engine Insights

*Справка*

Оборот 18 606 424 USD · игроков 11 154 · ставок 4 469 036 · RTP 96.70% · дата релиза по данным Engine 2026-07-19.

[Источник](https://studio.engine.io/insights/games/valkyrie/journeys-end-titanways?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Опубликованный кадр · Справка · Настройки клиента |
| Символы и их движение | Рендер рига · Настройки клиента |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора · Журнал демо · Настройки клиента |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка · Опубликованный кадр |
| Вход в бонус | Настройки клиента |
| Бонусная игра | Данные повтора · Данные публичного повтора · Настройки клиента |
| Выход и зачисление | Настройки клиента |
| Маскот и взаимодействия | Настройки клиента |
| Задний план и эффекты | Опубликованный кадр · Журнал демо · Рендер рига · Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Журнал демо · Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `35a2f2f50988763e3ef5`

[Engine Insights](https://studio.engine.io/insights/games/valkyrie/journeys-end-titanways)

[Обложка издателя](https://studio.engine.io/api/asset/image/019f77ff-e974-7cff-b23f-9d0746032563)

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `71453b7e2a36e8215e5f` | `references/published-scenes/valkyrie--journeys-end-titanways-1.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `69ce3f43eeb138fa8cb3` | `references/rig-previews/valkyrie--journeys-end-titanways.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `de00bf164141bb5bf620` | `references/replays/023.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `5a195ea04f4eb5df51ea` | `references/replays/023.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `9872223aa07a8160f00f` | `references/observed/024/field.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `a44e3f113f24e7922c99` | `references/observed/024/spin-d.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `a5b2f113ffe518805341` | `references/observed/024/opening.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `dc532c6cb87e914dfe21` | `references/observed/024/entry-1.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `8ac4eb1d2f3d9687c6df` | `references/observed/024/idle-b.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `0a27867334cd9d2110e9` | `references/observed/024/spin-a.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `8795768f3efb828763df` | `references/observed/024/spin-b.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `e67af10be8da36dec26b` | `references/observed/024/spin-c.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `a3b2dea865244536f9bc` | `references/observed/024/panel-1.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `55acbeacc5c351020dbd` | `references/observed/024/buy-choice.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `954e08795fefad1c5105` | `references/observed/024/idle-motion.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `2fdcd37ed79aef29ce28` | `references/observed/024/spin-sequence.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `b10a998756fd7d780005` | `references/replay-scenes/024/Кадры.html` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `6d2600e1d130f3bb7e53` | `references/replay-scenes/024/open-0.jpg` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `f5027c6e244f7228e876` | `references/replay-scenes/024/play-8.jpg` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `8630214404ca1cbd7912` | `references/replay-scenes/024/play-20.jpg` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `25f7619dee89ce6d4c19` | `references/replay-scenes/024/play-35.jpg` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `2eb947905f9a59370f8c` | `references/replay-scenes/024/replay.webm` | [2eb947905f9a59370f8c.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/2eb947905f9a59370f8c.webm) |
| `566bde90f66f1a5a4030` | `references/replay-scenes/024/play-0.jpg` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `9dd1d83c7447c02352f2` | `references/replay-scenes/024/play-2.jpg` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `6cdcd322d258b558b2ad` | `references/replay-scenes/024/play-3.jpg` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `7192075dadb21fa70640` | `references/replay-scenes/024/play-4.jpg` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `9a3103eaa3d1b49d5d8d` | `references/replay-scenes/024/play-7.jpg` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `a2bdef0d403b72ab0a03` | `references/replay-scenes/024/play-10.jpg` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `dac98c2cdee475650674` | `references/replay-scenes/024/play-12.jpg` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `ff0be1e238fae5c0a5ba` | `references/replay-scenes/024/play-13.jpg` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `e405614e4fab2017a785` | `references/replay-scenes/024/play-16.jpg` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `e8157daf2615a42d5e5f` | `references/published-scenes/valkyrie--journeys-end-titanways-2.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `3890ef63d77b603f70d6` | `references/published-scenes/valkyrie--journeys-end-titanways-3.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `35a2f2f50988763e3ef5` | `references/production/023-journeys-end-titanways.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
