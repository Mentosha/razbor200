# Retro Gangster · Valkyrie

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№17 среди слотов, №18 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/valkyrie/retro-gangster?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/valkyrie/retro-gangster)

## Рисовка и читаемость · Монохром, Портретная иллюстрация

*Опубликованный кадр*

Персонаж в белом костюме, настольная лампа и большая часть клеток выдержаны в серой шкале. Розовый контур выделяет целую вертикальную полосу с закатным городом и ×100, рядом несколько отдельных клеток окрашены голубым. Цвет здесь позволяет отличить группы символов ещё до чтения значков.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `011b1d91dddb8f35728f`

[Источник](https://bonustiime.com/slots/all-slots/retro-gangster/)

## Три качества липкого wild

*Справка*

На пяти барабанах и 20 линиях три scatter дают десять вращений с сохраняющимися wild. Четыре дают столько же спинов, но минимальный множитель ×10. Пять открывают Mythic, где на первом спине гарантирован wild на одном из первых четырёх барабанов.

[Источник](https://studio.engine.io/insights/games/valkyrie/retro-gangster?range=30d)

## Режимы и условия

*Справка*

Ante 3×, Trickster Spin 50×, Bonus 100×, Fu Spin, Mystery Spin и Super Bonus по 500×.

[Источник](https://studio.engine.io/insights/games/valkyrie/retro-gangster?range=30d)

## Проверка для своего прототипа

*Гипотеза*

Выделите момент появления первого гарантированного wild в Mythic. Затем сравните его позицию при следующем вращении, чтобы постоянство было видно без текста правил.

## Щелчок предшествует запуску барабана на 1,185 с

*Журнал демо*

У кнопки и барабана два разных фрагмента одного аудиоспрайта. sfx_btn_general вызван на 0,049 с, sfx_reelstart — на 1,234 с. Ещё через 1,155 с пришёл первый sfx_reelstop. Следующие отметки остановок — 2,974, 3,562 и 4,175 с, причём на 2,974 с один и тот же фрагмент вызван дважды. Такой разбор показывает, какую часть ритма в одном сеансе занимает интервал между подтверждением команды и звуком начала движения.

Отметки одного демосеанса отсчитаны от команды спина. Это время вызовов Web Audio в браузере. Для измерения слышимого начала, громкости и наложения дорожек нужен звукозаписанный сигнал.

[Источник](https://valkyrie.live.engine.io/retro-gangster/v9/assets/audio/sounds.json)

[Источник](https://valkyrie.live.engine.io/retro-gangster/v9/)

## Публичный повтор максимального выигрыша · base

*Источник повтора*

На карточке Retro Gangster кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 107 в режиме base, клиент v9, версия математики 14. Кнопка вернула для этого исхода максимум 25 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://valkyrie.live.stake-engine.com/retro-gangster/v9/?replay=true&game=019f22df-cf9f-7db0-8561-36d8d869825e&version=14&mode=base&event=107&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/retro-gangster/)

## Дикие символы расширяются на барабаны с собственными коэффициентами

*Данные повтора*

Пять позиций открывают 10 вращений freegame3. В серии четыре события расширения барабанов. Первое назначает wild на первом барабане ×15, позднее расширяется второй барабан с ×25. Между этими результатами есть отдельная команда ожидания расширения. Множитель записан у конкретного барабана, а не у всей сетки. Расчёт завершается ограничением общей выплаты.

Итог раунда 107 — 25 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019f22df-cf9f-7db0-8561-36d8d869825e/14/base/107)

[Источник](https://valkyrie.live.stake-engine.com/retro-gangster/v9/?replay=true&game=019f22df-cf9f-7db0-8561-36d8d869825e&version=14&mode=base&event=107&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/retro-gangster/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `base`, версия математики 14, ID исхода 107. В ответе Engine указан множитель выплаты 25000×. Множитель стоимости режима 1×. В списке состояния 53 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 2 | Завершение расчёта | `setTotalWin` | amount = 0 |
| 3 | Запуск или шаг бонуса | `freeSpinTrigger` | назначено FS = 10, позиций в списке 5 |
| 6 | Поле и особые события | `expandReels` | — |
| 43 | Поле и особые события | `expandReels` | — |
| 53 | Завершение расчёта | `finalWin` | amount = 2500000 |

По порядку первого появления типы событий шли так: `reveal` (10×) → `setTotalWin` (10×) → `freeSpinTrigger` → `updateFreeSpin` (9×) → `expandReels` (4×) → `winInfo` (8×) → `setWin` (7×) → `expandAnticipation` → `wincap` → `freeSpinEnd` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=017`

[Читать последовательность · 53 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `f05bcbaac9297401aa03`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `b1ffd595152e28c8c800`

[Открыть этот повтор в официальном клиенте](https://valkyrie.live.stake-engine.com/retro-gangster/v9/?replay=true&game=019f22df-cf9f-7db0-8561-36d8d869825e&version=14&mode=base&event=107&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019f22df-cf9f-7db0-8561-36d8d869825e/14/base/107)

## Цвет уходит с поля вместе с высоким множителем

*Серия кадров*

До спина на центральной колонке вытянутый неоновый пейзаж с ×100, соседние правые ячейки частично окрашены. После остановки колонка снова разделена на маленькие предметы. Чёрно-белый мужчина справа остаётся на месте. В отдельном окне Mystery Spin иконки и шансы расположены над единственной кнопкой Activate за $500.

[18.30–18.36 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `c6481cb6116636de7918`

[5.88–5.95 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `cac8f05cc0ffa80c4747`

[27.83–28.38 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `59f5e9f88c1395acd162`

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 9. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 1 демораунда(ов).

[Кадр сеанса · 14.67–14.75 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `e4490a78927519ac6108`

[Кадр сеанса · 17.64–17.72 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `e7de981b14f6ef311fa1`

[Кадр сеанса · 18.30–18.36 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `c6481cb6116636de7918`

[После ввода спина · 0.53–0.62 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `5f7b7059dac124e3baa4`

[После ввода спина · 1.72–1.80 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `72c21087ade89253b897`

[После ввода спина · 3.50–3.58 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `632e48c116ed8dd09f44`

[После ввода спина · 5.88–5.95 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `cac8f05cc0ffa80c4747`

[Кадр сеанса · 26.62–27.16 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `3e1b03757359cf920960`

[Кадр сеанса · 27.83–28.38 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `59f5e9f88c1395acd162`

[Источник](https://valkyrie.live.engine.io/retro-gangster/v9/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `reveal` → `setTotalWin` → `finalWin`.

[Источник](https://valkyrie.live.engine.io/retro-gangster/v9/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) · `8f5f5d6b0526c39a4d36`

[Источник](https://valkyrie.live.engine.io/retro-gangster/v9/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.049 с | `sounds.ogg` | sfx_btn_general |
| 1.234 с | `sounds.ogg` | sfx_reelstart |
| 2.389 с | `sounds.ogg` | sfx_reelstop |
| 2.974 с | `sounds.ogg` | sfx_reelstop |
| 2.974 с | `sounds.ogg` | sfx_reelstop |
| 3.562 с | `sounds.ogg` | sfx_reelstop |
| 4.175 с | `sounds.ogg` | sfx_reelstop |

[Источник](https://valkyrie.live.engine.io/retro-gangster/v9/assets/audio/sounds.json)

## Рисовка обложки

*Обложка*

Монохромный гангстер с сигаретой на розовом фоне с пальмами

[Источник](https://studio.engine.io/api/asset/image/01a054fa-dc5f-7c6e-915a-627f7c86512b)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v9. Адрес ведёт к фиксированному исходу 107 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 39 · `references/replay-scenes/018/Кадры.html`

[Окно повтора · 3,58 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `fa36616139bee1fb7c99`

[Окно повтора · 79,30 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `7649ca29c3490f3a94da`

[Окно повтора · 151,75 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `b47eeea3827f32d31b48`

[Окно повтора · 271,11 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `a74e1c8110f34bee0f63`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/30dab6fd60cebd20c746.webm)

[Источник](https://valkyrie.live.stake-engine.com/retro-gangster/v9/?replay=true&game=019f22df-cf9f-7db0-8561-36d8d869825e&version=14&mode=base&event=107&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Полноцветный бассейн отмечает переход в десять спинов

*Кадры публичного повтора*

В исходной сцене Retro Gangster кабинет, лампа и герой на кресле почти чёрно-белые. После появления значков в бирюзовых рамках поверх поля загорается вывеска с 10 FREE SPINS. Она обещает закреплённые wild-барабаны, минимум 10× и wild на первом спине. На следующем игровом экране за доской — яркая бирюзовая вода и розовый закат. Герой всё ещё чёрно-белый, но теперь он сидит на розовом надувном кресле, рядом стоят бокалы.

[Кадр повтора · 31,80 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `82c4ad7917cf9d033886`

[Кадр повтора · 40,11 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `336dc3ded9fed7874b12`

[Кадр повтора · 54,95 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `2c91d2d1e67673bdc7ad`

[Кадр повтора · 66,84 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `81dbd03eca5a8fcf576e`

[Источник](https://valkyrie.live.stake-engine.com/retro-gangster/v9/?replay=true&game=019f22df-cf9f-7db0-8561-36d8d869825e&version=14&mode=base&event=107&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Закреплённая колонка выглядит как цельный городской пейзаж

*Кадры публичного повтора*

Первая высокая полоска ×15 в Retro Gangster показывает фиолетовое здание с пальмой, а обычные символы рядом остаются отдельными фотографиями на булавках. В следующем спине полоска остаётся на месте, и в четвёртой колонке появляется второй длинный пейзаж — оранжевый берег с ×25. Разные иллюстрации и подписи внизу дают проследить, какая колонка сохранилась и какая только раскрылась. Нижняя панель уже показывает 3/10.

[Кадр повтора · 79,30 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `7649ca29c3490f3a94da`

[Кадр повтора · 86,42 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `2dcc669c19b0b5a361cd`

[Кадр повтора · 94,14 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `2f7427a6396092335d1c`

[Источник](https://valkyrie.live.stake-engine.com/retro-gangster/v9/?replay=true&game=019f22df-cf9f-7db0-8561-36d8d869825e&version=14&mode=base&event=107&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Автомобиль выходит за границы карточки выигрыша

*Кадры публичного повтора*

На третьем бесплатном спине Retro Gangster над сеткой повторно использует прямоугольную форму карточки. В NICE WIN на зелёных диагоналях помещён раскрытый чемодан с купюрами и револьверами, внизу — 464.94. В MEGA WIN чёрно-белый автомобиль выступает колёсами и крыльями за края фиолетовой карты. При этом 4257.50 остаётся в той же отдельной чёрной строке. Герой и сцена у бассейна различимы за затемнением.

[Кадр повтора · 123,23 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `e533f88d86c8fd977b53`

[Кадр повтора · 137,48 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `e720d2480a5a630b0910`

[Источник](https://valkyrie.live.stake-engine.com/retro-gangster/v9/?replay=true&game=019f22df-cf9f-7db0-8561-36d8d869825e&version=14&mode=base&event=107&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `e720d2480a5a630b0910`

[Источник](https://valkyrie.live.stake-engine.com/retro-gangster/v9/?replay=true&game=019f22df-cf9f-7db0-8561-36d8d869825e&version=14&mode=base&event=107&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 28, именованных клипов — 77. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| character_desktop.json · character/feature_trigger · `Анимации.html#game=017&q=character_desktop.json+character%2Ffeature_trigger` | Последний ключ 5,2333 с | Кости `breathing`, `body`, `neck`, `jacket_l`. |
| smoke_feature.json · feature_trigger · `Анимации.html#game=017&q=smoke_feature.json+feature_trigger` | Последний ключ 3,8333 с | Кости `smoke_men`, `3Smoke00`, `3Smoke01`, `3Smoke02`. |
| intro_freegame1.json · intro · `Анимации.html#game=017&q=intro_freegame1.json+intro` | Последний ключ 1,3333 с | Кости `frame`, `neon`, `palm_l`, `palm_r`. |
| Scatter.json · landing · `Анимации.html#game=017&q=Scatter.json+landing` | Последний ключ 0,6 с | Кости `GANGSTER6`, `SPINE`, `GANGSTER`, `HEAD`. |
| big_win.json · intro · `Анимации.html#game=017&q=big_win.json+intro` | Последний ключ 1,3333 с | Кости `lower_case`, `gun_r`, `gun_l`, `upper_case3`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=017`

## Записи игровых трансляций

*Ссылка на запись*

Отдельные ролики в подборке Valkyrie Studio. У каждого есть собственная страница просмотра. Время в подписи относится ко всему фрагменту трансляции.

[Эпизод 1 · zenmastereu · 30 с](https://cliprally.com/clips/975aa3fa-95d7-4b02-afe2-024c9408aa51)

[Эпизод 2 · zenmastereu · 60 с](https://cliprally.com/clips/75480824-3c5f-4f50-be04-b159d533f900)

[Источник](https://cliprally.com/games/retro-gangster)

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Большая часть поля и персонаж чёрно-белые. Одна вертикальная колонка подсвечена цветным закатом с ×100 у основания, несколько соседних тайлов тоже выделены цветом.

Две вводные карты показывают разные графические схемы: веер игровых карт в Mythic и ряд цветных барабанов в Max Win.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/retro-gangster/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/08/valkyrie-retro-gangster-slot-game-preview.webp)

[Retro Gangster · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `011b1d91dddb8f35728f`

[Источник](https://bonustiime.com/slots/all-slots/retro-gangster/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/08/valkyrie-retro-gangster-bonus-buy.webp)

[Retro Gangster · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `a88f0dd5b3750a0abc10`

[Источник](https://bonustiime.com/slots/all-slots/retro-gangster/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/08/valkyrie-retro-gangster-intro-screen.webp)

[Retro Gangster · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `b9e333cc584963ee1c60`

[Источник](https://bonustiime.com/slots/all-slots/retro-gangster/)

## Скрытая игровая механика

*Справка*

Пять скаттеров. В первом вращении Mythic Hidden Bonus гарантирован Wild на одном из первых четырёх барабанов. описано в официальной карточке Engine Insights

[Источник](https://studio.engine.io/insights/games/valkyrie/retro-gangster?range=30d)

## Маскот и его реакции · character_desktop.json

*Настройки клиента*

В риге `character_desktop.json` 120 костей. Клипы в этой сборке: `character/action_1`, `character/action_2`, `character/break`, `character/feature_trigger`, `character/idle`, `on_chair/action_1`, `on_chair/action_2`, `on_chair/break`, `on_chair/feature_trigger`, `on_chair/idle`, `on_flamingo/action_1`, `on_flamingo/action_2`, `on_flamingo/break`, `on_flamingo/feature_trigger`, `on_flamingo/idle`. Последний ключ в файле: character/action_1 — 5.2667 с, character/action_2 — 5.7 с, character/break — 2.6 с, character/feature_trigger — 5.2333 с, character/idle — 7.5 с, on_chair/action_1 — 5.2667 с, on_chair/action_2 — 5.7 с, on_chair/break — 2.6 с, on_chair/feature_trigger — 5.2333 с, on_chair/idle — 7.5 с, on_flamingo/action_1 — 5.2667 с, on_flamingo/action_2 — 5.7 с, on_flamingo/break — 2.6 с, on_flamingo/feature_trigger — 5.2333 с, on_flamingo/idle — 10.1333 с.

[Источник](https://valkyrie.live.engine.io/retro-gangster/v9/assets/spines/character/character_desktop.json)

## Маскот и его реакции · character_mobile.json

*Настройки клиента*

В риге `character_mobile.json` 126 костей. Клипы в этой сборке: `action_1`, `action_2`, `break`, `feature_trigger`, `idle`. Последний ключ в файле: action_1 — 5.2667 с, action_2 — 5.7 с, break — 2.6 с, feature_trigger — 5.2667 с, idle — 7.5 с.

[Источник](https://valkyrie.live.engine.io/retro-gangster/v9/assets/spines/character/character_mobile.json)

## Выигрышные экраны и счёт · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `nice_win.atlas`, `nice_win.json`, `big_win.atlas`, `big_win.json`, `mega_win.atlas`, `mega_win.json`, `insane_win.atlas`, `insane_win.json`, `max_win.atlas`, `max_win.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/retro-gangster/v9/)

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `Scatter.atlas`, `Scatter.json`, `outro.atlas`, `outro.json`, `intro.atlas`, `intro_freegame1.json`, `intro_freegame2.json`, `intro_freegame3.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/retro-gangster/v9/)

## Маскот и его реакции · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `character.atlas`, `character_desktop.json`, `character_mobile.json`, `smoke_feature.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/retro-gangster/v9/)

## Задний план и оформление поля · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `background_basegame.atlas`, `background_basegame.json`, `foreground_basegame.json`, `background_freegame1.atlas`, `background_freegame1.json`, `background_freegame2.atlas`, `background_freegame2.json`, `background_freegame3.atlas`, `background_freegame3.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/retro-gangster/v9/)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `symbols.json`, `High_Symbols.atlas`, `High_Symbol_Gun.json`, `High_Symbol_Cocain.json`, `High_Symbol_Suitcase.json`, `High_Symbol_Car.json`, `Low_Symbols.atlas`, `Low_Symbol_Cross.json`, `Low_Symbol_Money.json`, `Low_Symbol_Bottle.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/retro-gangster/v9/)

## Звуки и музыка · карта клиента

*Настройки клиента*

Имена взяты из звуковой карты этой версии. Они позволяют найти дорожки остановки, расчёта или перехода. Синхронность с жестом и слышимая громкость требуют записи.

| Группа | Идентификаторы |
|---|---|
| Посадка и остановки | `sfx_reelstop`, `sfx_scatter_landing`, `sfx_wild_landing` |
| Выигрыш и счёт | `sfx_countup_loop`, `sfx_popup_bigwin`, `sfx_popup_maxwin`, `sfx_popup_megawin`, `sfx_popup_nicewin`, `sfx_win_car`, `sfx_win_gun`, `sfx_win_low` |
| Ожидание | `sfx_anticipation` |
| scene | `bgm_basegame`, `bgm_freegame1`, `bgm_freegame2`, `bgm_freegame3` |

[Источник](https://valkyrie.live.engine.io/retro-gangster/v9/assets/audio/sounds.json)

## Показатели Engine Insights

*Справка*

Оборот 19 676 411 USD · игроков 20 832 · ставок 7 143 780 · RTP 96.70% · дата релиза по данным Engine 2026-08-30.

[Источник](https://studio.engine.io/insights/games/valkyrie/retro-gangster?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Опубликованный кадр · Журнал демо · Данные повтора · Настройки клиента |
| Символы и их движение | Справка · Журнал демо · Данные повтора · Настройки клиента |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора · Журнал демо · Кадры публичного повтора · Настройки клиента |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка · Кадры публичного повтора · Опубликованный кадр |
| Вход в бонус | Настройки клиента |
| Бонусная игра | Данные публичного повтора · Настройки клиента |
| Выход и зачисление | Кадры публичного повтора · Настройки клиента |
| Маскот и взаимодействия | Настройки клиента |
| Задний план и эффекты | Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Журнал демо · Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `f53eaab78dd30442da86`

[Engine Insights](https://studio.engine.io/insights/games/valkyrie/retro-gangster)

[Обложка издателя](https://studio.engine.io/api/asset/image/01a054fa-dc5f-7c6e-915a-627f7c86512b)

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `011b1d91dddb8f35728f` | `references/published-scenes/valkyrie--retro-gangster-1.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `f05bcbaac9297401aa03` | `references/replays/017.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `b1ffd595152e28c8c800` | `references/replays/017.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `c6481cb6116636de7918` | `references/observed/018/field.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `cac8f05cc0ffa80c4747` | `references/observed/018/spin-d.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `59f5e9f88c1395acd162` | `references/observed/018/buy-choice.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `e4490a78927519ac6108` | `references/observed/018/opening.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `e7de981b14f6ef311fa1` | `references/observed/018/entry-1.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `5f7b7059dac124e3baa4` | `references/observed/018/spin-a.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `72c21087ade89253b897` | `references/observed/018/spin-b.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `632e48c116ed8dd09f44` | `references/observed/018/spin-c.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `3e1b03757359cf920960` | `references/observed/018/panel-1.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `8f5f5d6b0526c39a4d36` | `references/observed/018/spin-sequence.jpg` | [atlas-files-008.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-008.zip) |
| `9f5e1469f7414983cca8` | `references/replay-scenes/018/Кадры.html` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `fa36616139bee1fb7c99` | `references/replay-scenes/018/open-0.jpg` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `7649ca29c3490f3a94da` | `references/replay-scenes/018/play-6.jpg` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `b47eeea3827f32d31b48` | `references/replay-scenes/018/play-16.jpg` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `a74e1c8110f34bee0f63` | `references/replay-scenes/018/play-32.jpg` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `30dab6fd60cebd20c746` | `references/replay-scenes/018/replay.webm` | [30dab6fd60cebd20c746.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/30dab6fd60cebd20c746.webm) |
| `82c4ad7917cf9d033886` | `references/replay-scenes/018/open-5.jpg` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `336dc3ded9fed7874b12` | `references/replay-scenes/018/play-0.jpg` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `2c91d2d1e67673bdc7ad` | `references/replay-scenes/018/play-2.jpg` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `81dbd03eca5a8fcf576e` | `references/replay-scenes/018/play-4.jpg` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `2dcc669c19b0b5a361cd` | `references/replay-scenes/018/play-7.jpg` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `2f7427a6396092335d1c` | `references/replay-scenes/018/play-8.jpg` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `e533f88d86c8fd977b53` | `references/replay-scenes/018/play-12.jpg` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `e720d2480a5a630b0910` | `references/replay-scenes/018/play-14.jpg` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `a88f0dd5b3750a0abc10` | `references/published-scenes/valkyrie--retro-gangster-2.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `b9e333cc584963ee1c60` | `references/published-scenes/valkyrie--retro-gangster-3.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `f53eaab78dd30442da86` | `references/production/017-retro-gangster.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
