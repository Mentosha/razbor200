# Waylanders Forge · Valkyrie

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№1 среди слотов, №1 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/valkyrie/waylanders-forge?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/valkyrie/waylanders-forge)

## Рисовка и читаемость · Живописный фон, Объём и блики

*Серия кадров*

Ночью стоянку читаешь по большим пятнам тёмной листвы и светлому полотнищу палатки. На их фоне у барабанов много мелких материальных деталей — связки на деревянных стойках, обод щита, отблески на ведре и наковальне. Фиолетовые и жёлтые буквы заметны даже рядом с этой фактурой.

[Пустая рама остаётся частью лагеря · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `528181e3f055cc185bcb`

[Источник](https://valkyrie.live.engine.io/waylanders-forge/v15/)

## Удар кузнеца и переход в бонус

*Справка*

Шесть барабанов по четыре позиции дают 4 096 способов собрать комбинацию. У платного входа и обычной игры общий потолок 80 085×. В профиле вероятность максимума описана примерно как 1 к 2 млн в базе и 1 к 276 в Fu Spin. Эти значения относятся к разным ценам участия.

[Источник](https://studio.engine.io/insights/games/valkyrie/waylanders-forge?range=30d)

## Режимы и условия

*Справка*

Ante 3×, Power Spin 75×, Bonus 100×, Bonus 2 200×, Bonus 3 1 000×, Fu Spin 2 000×.

[Источник](https://studio.engine.io/insights/games/valkyrie/waylanders-forge?range=30d)

## Проверка для своего прототипа

*Гипотеза*

Когда одно движение кузнеца может добавить wild или открыть бонус, сделайте два узнаваемых окончания замаха. В повторе без звука проверьте, может ли зритель назвать результат удара.

## Анимация выигрыша подковы · рендер рига

*Рендер рига*

Подкова сохраняет исходное положение, пока зелёный свет за ней усиливается и пробегает по квадратной раме. На 0,170 с светла нижняя часть рамки, на 0,265 с блик виден справа на металле, а на 0,500 с оформление близко к первому кадру. На соседних клетках такому символу достаточно одного направленного блика, чтобы обозначить выплату без увеличения всего предмета. Сначала проверьте читаемость на тёмных соседних символах.

Изолированный рендер шести поз клипа h1/win. Публичная сборка v15, экспорт Spine 4.2.43, официальный spine-pixi-v8 4.2.74. Камера и масштаб постоянны. Метки под позами даны во времени самого клипа. Фактический момент запуска, возможные наложения соседних эффектов и темп игры требуют отдельного кадра демо. [Атлас рига](https://valkyrie.live.engine.io/waylanders-forge/v15/assets/spines/symbol/h1/h1.atlas)

[Шесть поз · h1/win · 4.2.43 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `50fd07412ba901614f84`

[Источник](https://valkyrie.live.engine.io/waylanders-forge/v15/assets/spines/symbol/h1/h1.json)

## Реакция кузнеца с молотом · рендер рига

*Рендер рига*

Кузнец в облике forge опирается на вертикальный молот. К 0,685 с у оружия поднялся нижний край и изменилось положение рук. На 1,068 с молот снова внизу, свет и пыль обозначают удар у земли. К 1,491 с эффект уже рассеялся, руки вернулись к опоре. В своей реакции можно проверить, успевает ли зритель заметить тяжесть оружия до вспышки у точки контакта.

Изолированный рендер шести поз клипа character/win, облик forge. Публичная сборка v15, экспорт Spine 4.2.43, официальный spine-pixi-v8 4.2.74. Камера и масштаб постоянны. Метки под позами даны во времени самого клипа. Фактический момент запуска, возможные наложения соседних эффектов и темп игры требуют отдельного кадра демо. [Атлас рига](https://valkyrie.live.engine.io/waylanders-forge/v15/assets/spines/character/character.atlas)

[Шесть поз · character/win, облик forge · 4.2.43 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `a7ed87d8f3b17a2448ac`

[Источник](https://valkyrie.live.engine.io/waylanders-forge/v15/assets/spines/character/character.json)

## Публичный повтор максимального выигрыша · base

*Источник повтора*

На карточке Waylanders Forge кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 3699 в режиме base, клиент v15, версия математики 225. Кнопка вернула для этого исхода максимум 80 085×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://valkyrie.live.stake-engine.com/waylanders-forge/v15/?replay=true&game=019a9793-1d2a-7ca9-97db-004052dcea66&version=225&mode=base&event=3699&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/waylanders-forge/)

## Сетка кузницы удваивается после действия бомбы

*Данные повтора*

Перед первым раскрытием guaranteedBonus указывает три позиции. После удаления 14 символов в royalRemover игра учитывает шесть позиций триггера и назначает 10 вращений freegame4. В серии бомба действует на четыре позиции. Следующие две записи сетки показывают переход с 2 до 4 в первом столбце, затем срабатывает предел выплаты. Здесь полезно отдельно показывать действие бомбы и обновление фоновых множителей клеток.

Итог раунда 3699 — 80 085× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019a9793-1d2a-7ca9-97db-004052dcea66/225/base/3699)

[Источник](https://valkyrie.live.stake-engine.com/waylanders-forge/v15/?replay=true&game=019a9793-1d2a-7ca9-97db-004052dcea66&version=225&mode=base&event=3699&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/waylanders-forge/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `base`, версия математики 225, ID исхода 3699. В ответе Engine указан множитель выплаты 80085×. Множитель стоимости режима 1×. В списке состояния 25 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 6 | Завершение расчёта | `setTotalWin` | amount = 60 |
| 7 | Запуск или шаг бонуса | `freeSpinTrigger` | назначено FS = 10, позиций в списке 6 |
| 13 | Поле и особые события | `tumbleBoard` | — |
| 16 | Поле и особые события | `tumbleBoard` | — |
| 25 | Завершение расчёта | `finalWin` | amount = 8008500 |

По порядку первого появления типы событий шли так: `guaranteedBonus` → `reveal` (3×) → `winInfo` (4×) → `royalRemover` → `setWin` (2×) → `setTotalWin` (3×) → `freeSpinTrigger` → `updateFreeSpin` (2×) → `bomb` → `updateGrid` (2×) → `tumbleBoard` (2×) → `wincap` → `freeSpinEnd` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=001`

[Читать последовательность · 25 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `7a500bb0e7374d7cee50`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `f5abcbb45626e3ae43cd`

[Открыть этот повтор в официальном клиенте](https://valkyrie.live.stake-engine.com/waylanders-forge/v15/?replay=true&game=019a9793-1d2a-7ca9-97db-004052dcea66&version=225&mode=base&event=3699&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019a9793-1d2a-7ca9-97db-004052dcea66/225/base/3699)

## Пустая рама остаётся частью лагеря

*Серия кадров*

До спина на доске видны щиты, руны и яркие числа. В середине захваченного спина все символы ушли: сквозь раму видны канат и полог палатки. Кузнец слева, верхний логотип и щиты у правой опоры остаются на своих местах. На следующем кадре вся сетка уже заполнена. Пауза опустошает только игровое поле.

[16.47–18.23 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `528181e3f055cc185bcb`

[3.48–4.70 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `13af2f2f36f44cf3b3f3`

[10.03–11.23 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `2491c8ecbabd9089604b`

## Покупка поверх расфокусированного лагеря

*Серия кадров*

Шесть тёмных карточек собраны в три колонки и два ряда. Вверху отдельно остаётся ставка с −/+, крестик закрытия вынесен вправо. Цены под иллюстрациями остаются резкими, когда поле за меню размыто.

[31.88–33.03 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `fc9d52bb6223e9129028`

## Когда сумма достигает потолка и когда появляется MAX WIN

*Кадры публичного повтора*

При ставке $1 во втором бесплатном спине счётчик сначала показывает синее NICE WIN, в 151,00 с — 50.00. К 152,00 с возникает зелёное BIG WIN, в 156,00 с число доходит до 100.00. К 157,00 с на экране фиолетовое MEGA WIN. Число приближается к потолку постепенно: в 170,00 с — 80079.96, в 171,00 с — уже 80085.00 при прежнем заголовке. К 172,00 с появляется надпись MAX WIN, а к 174,00 с — готовая золотая композиция с молотами. Метки относятся к локальному видео этого опубликованного исхода; шаг просмотра 1 с.

[Иллюстрация к наблюдению · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `489bf91ddefdc665ce87`

[Источник](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/71800c5789ebb9c57a75.webm)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 11. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 1 демораунда(ов).

[Кадр сеанса · 7.50–9.34 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `22cb1f64ddaea896b157`

[Кадр сеанса · 14.62–15.84 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `73ae5b42cf49e821b420`

[Кадр сеанса · 16.47–18.23 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `528181e3f055cc185bcb`

[После ввода спина · 1.11–2.33 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `6aafc8a32b4bee060a7b`

[После ввода спина · 3.48–4.70 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `13af2f2f36f44cf3b3f3`

[После ввода спина · 6.45–7.66 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `46853ec295395840f821`

[После ввода спина · 10.03–11.23 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `2491c8ecbabd9089604b`

[Кадр сеанса · 31.88–33.03 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `fc9d52bb6223e9129028`

[Кадр сеанса · 34.22–35.45 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `4b24bcb5e84c9ba3e36c`

[Кадр сеанса · 36.64–37.84 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `3b5b3c5409b8f881652c`

[Кадр сеанса · 39.00–40.75 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `89de865c07a7ac8b1881`

[Источник](https://valkyrie.live.engine.io/waylanders-forge/v15/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `reveal` → `setTotalWin` → `finalWin`.

[Источник](https://valkyrie.live.engine.io/waylanders-forge/v15/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `8333b0d78290b3273309`

[Источник](https://valkyrie.live.engine.io/waylanders-forge/v15/)

## Повторный сеанс · меню и сцены режима

*Запись демо*

Повторный запуск официального демо с отдельным демонстрационным балансом. Материалы относятся к этому сеансу. Большая часть захвата посвящена выбору режима и последующим состояниям.

[Видео повторного сеанса без звуковой дорожки](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/b66f28fe55e6b993c3ea.webm)

[Звук спина из этой же версии](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/cb502f67087b4a7161fb.opus)

[Кадр повторного сеанса · 9.81–9.86 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `adeb186411885f3bb316`

[Кадр повторного сеанса · 12.20–12.30 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `ad27c89eb691542b6443`

[Кадр повторного сеанса · 12.36–12.84 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `c708767fa76d204a8dc4`

[Кадр повторного сеанса · 14.05–14.58 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `455d5dad639fc62fb5c1`

[Кадр повторного сеанса · 16.94–17.02 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `327a4afe60e1c7e97d50`

[Кадр повторного сеанса · 18.12–18.20 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `df4b548651c0a58d70bb`

[Кадр повторного сеанса · 19.45–19.95 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `74dd33c6f087be368ae1`

[Кадр повторного сеанса · 21.69–21.77 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `9f93d3cb4f3ac19984a3`

[Кадр повторного сеанса · 22.88–22.95 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `b02009e3fec634cc13ea`

[Кадр повторного сеанса · 28.89–29.41 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `56ad97422e9b2b3be121`

[Кадр повторного сеанса · 31.25–31.34 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `643f5a9690811502178e`

[Источник](https://valkyrie.live.engine.io/waylanders-forge/v15/)

## Рисовка, поле и компоновка · архив

*Архивный разбор*

Поле 6×4 занимает середину лагеря. Слева под логотипом стоит бородатый кузнец с молотом. Издали читаются разные профили бочки, подковы, молота и двух мечей, буквы лежат на отдельных тёмных плитках. В демо Engine открыты вводный экран и игровое поле.

[Архивный кадр 1 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `da8e3fe9a8beada531ae`

[Архивный кадр 2 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) · `2388edb148fdb776d94c`

[Источник](https://valkyriestudio.gg/game/waylanders-forge)

## Рисовка обложки

*Обложка*

Бородатый кузнец в рогатом шлеме, крупный план

[Источник](https://studio.engine.io/api/asset/image/019c9895-cf20-725e-8fdb-c47989b2fed3)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v15. Адрес ведёт к фиксированному исходу 3699 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 39 · `references/replay-scenes/001/Кадры.html`

[Окно повтора · 48,50 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `d493a7bc8d3be55863d7`

[Окно повтора · 78,81 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `68dcf7b46cdbefb573b3`

[Окно повтора · 127,47 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `61033b4cb21e19cea642`

[Окно повтора · 173,31 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `c1dfb81d984f0541a782`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/71800c5789ebb9c57a75.webm)

[Источник](https://valkyrie.live.stake-engine.com/waylanders-forge/v15/?replay=true&game=019a9793-1d2a-7ca9-97db-004052dcea66&version=225&mode=base&event=3699&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Шесть S переводят лагерь в кузницу

*Кадры публичного повтора*

В конце базового поля Waylander’s Forge видны шесть розовых S в золотых гнёздах. Пять стоят вдоль нижнего ряда, шестая на одну клетку выше. Затем зелёный тент и щиты у доски сменяются каменной рамой, жаром и оранжевой пещерой. Сначала рама пуста; следующий кадр уже показывает FREE SPINS 1/10, четыре красных WILD квадратом слева и 1.20 за 4 WAYS поверх символов. Кузнец с молотом остаётся по левую сторону рамы.

[Кадр повтора · 71,17 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `7003dd5cc235ed8d0abd`

[Кадр повтора · 78,81 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `68dcf7b46cdbefb573b3`

[Кадр повтора · 84,22 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `65abbace1da973c40e8c`

[Источник](https://valkyrie.live.stake-engine.com/waylanders-forge/v15/?replay=true&game=019a9793-1d2a-7ca9-97db-004052dcea66&version=225&mode=base&event=3699&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Три ступени одного счёта на втором бесплатном спине

*Кадры публичного повтора*

При FREE SPINS 2/10 за плашками видна одна и та же сетка, включая монету MAX в её левом верхнем углу. На зелёном всполохе BIG WIN счёт достиг 70.66. На фиолетовой плашке с мечами MEGA WIN уже видно 47168.89, затем золотые молоты над MAX WIN и 80085.00. Итог совпадает с $80 085, заранее объявленными панелью REPLAY при ставке $1. Нижний WIN на этих кадрах пока сохраняет $6 073.40 — сумма празднования и сумма в панели появляются в разное время.

[Кадр повтора · 48,50 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `d493a7bc8d3be55863d7`

[Кадр повтора · 148,88 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `baf9575da50fb7e10061`

[Кадр повтора · 156,56 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `9c4a4d03639ca5ea87f9`

[Кадр повтора · 173,31 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `c1dfb81d984f0541a782`

[Источник](https://valkyrie.live.stake-engine.com/waylanders-forge/v15/?replay=true&game=019a9793-1d2a-7ca9-97db-004052dcea66&version=225&mode=base&event=3699&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден итог опубликованного раунда

*Проверка воспроизведения*

На записи появился экран завершения либо полный итог опубликованного исхода. Выбранный кадр позволяет проверить, что именно увидел игрок.

[Виден итог опубликованного раунда · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `c1dfb81d984f0541a782`

[Источник](https://valkyrie.live.stake-engine.com/waylanders-forge/v15/?replay=true&game=019a9793-1d2a-7ca9-97db-004052dcea66&version=225&mode=base&event=3699&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 38, именованных клипов — 131. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| character.json · win · `Анимации.html#game=001&q=character.json+win` | Последний ключ 2,0151 с | Метки 0,7557 с — `win_sfx`. Кости `1_point`, `armor_torso3`, `armor_torso4`, `armor_leg2_copy`. |
| scatter.json · win · `Анимации.html#game=001&q=scatter.json+win` | Последний ключ 1 с | Кости `rock`, `bg`, `control`, `sweep`. |
| b.json · win · `Анимации.html#game=001&q=b.json+win` | Последний ключ 0,5 с | Кости `wild_star_shield`, `wild_star`, `wild_star_drawing`, `electric_00003`. |
| outro.json · in · `Анимации.html#game=001&q=outro.json+in` | Последний ключ 0,5 с | Кости `outro`, `total`, `win`, `congratulations`. |
| big_win_popup.json · in · `Анимации.html#game=001&q=big_win_popup.json+in` | Последний ключ 0,6667 с | Кости `nice_win_rays2`, `Rice2`, `Rice2b`, `Rice2c`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=001`

## Записи игровых трансляций

*Ссылка на запись*

Отдельные ролики в подборке Valkyrie Studio. У каждого есть собственная страница просмотра. Время в подписи относится ко всему фрагменту трансляции.

[Эпизод 1 · blackknate · 41 с](https://cliprally.com/clips/5a6b7a33-1afd-401b-9bfe-71ea576174a5)

[Эпизод 2 · zenmastereu · 30 с](https://cliprally.com/clips/63bab717-1c72-42a6-8d6a-c6767de2b0d9)

[Источник](https://cliprally.com/games/waylanders-forge)

## Маскот и его реакции · character.json

*Настройки клиента*

В риге `character.json` 125 костей. Клипы в этой сборке: `idle`, `win`. Последний ключ в файле: idle — 2.0151 с, win — 2.0151 с.

[Источник](https://valkyrie.live.engine.io/waylanders-forge/v15/assets/spines/character/character.json)

## Вход, выход и бонусная сцена · scatter.json

*Настройки клиента*

В риге `scatter.json` 23 костей. Клипы в этой сборке: `win`. Последний ключ в файле: win — 1 с.

[Источник](https://valkyrie.live.engine.io/waylanders-forge/v15/assets/spines/symbol/s/scatter.json)

## Выигрышные экраны и счёт · max_win_wild_symbol.json

*Настройки клиента*

В риге `max_win_wild_symbol.json` 21 костей. Клипы в этой сборке: `win`. Последний ключ в файле: win — 4 с.

[Источник](https://valkyrie.live.engine.io/waylanders-forge/v15/assets/spines/symbol/wx/max_win_wild_symbol.json)

## Выигрышные экраны и счёт · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `nice_win_popup.atlas`, `nice_win_popup.json`, `big_win_popup.atlas`, `big_win_popup.json`, `mega_win_popup.atlas`, `mega_win_popup.json`, `max_win_popup.atlas`, `max_win_popup.json`, `max_win_wild_symbol.atlas`, `max_win_wild_symbol.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/waylanders-forge/v15/)

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `scatter.atlas`, `scatter.json`, `retrigger.atlas`, `retrigger.json`, `retrigger_crate.atlas`, `retrigger_crate.json`, `intro.atlas`, `intro.json`, `outro.atlas`, `outro.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/waylanders-forge/v15/)

## Маскот и его реакции · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `character.atlas`, `character.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/waylanders-forge/v15/)

## Задний план и оформление поля · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `reel_frame_expand.atlas`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/waylanders-forge/v15/)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `symbols.json`, `h4.atlas`, `h4.json`, `h6.atlas`, `h6.json`, `h5.atlas`, `h5.json`, `h1.atlas`, `h1.json`, `h2.atlas`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/waylanders-forge/v15/)

## Звуки и музыка · карта клиента

*Настройки клиента*

Имена взяты из звуковой карты этой версии. Они позволяют найти дорожки остановки, расчёта или перехода. Синхронность с жестом и слышимая громкость требуют записи.

| Группа | Идентификаторы |
|---|---|
| Посадка и остановки | `sfx_reelstop_01`, `sfx_reelstop_02` |
| Выигрыш и счёт | `bgm_win_loop`, `sfx_countup_loop`, `sfx_levelup_bigwin`, `sfx_levelup_smallwin`, `sfx_levelup_megawin`, `sfx_levelup_nicewin`, `sfx_win_01`, `sfx_win_02` |
| Бонус | `sfx_bonus_end`, `sfx_bonus_start` |
| scene | `bgm_win_loop`, `bgm_basegame`, `bgm_freegame1`, `bgm_freegame2`, `bgm_freegame3`, `bgm_freegame4` |
| mechanic | `sfx_multiplier_01`, `sfx_multiplier_02`, `sfx_transform_short`, `sfx_max_wild_hit` |

[Источник](https://valkyrie.live.engine.io/waylanders-forge/v15/assets/audio/sounds.json)

## Показатели Engine Insights

*Справка*

Оборот 1 678 500 522 USD · игроков 120 569 · ставок 118 552 480 · RTP 98.00% · дата релиза по данным Engine 2026-02-26.

[Источник](https://studio.engine.io/insights/games/valkyrie/waylanders-forge?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Отдельного разбора пока нет |
| Поле, рисовка и нижняя панель | Серия кадров · Архивный разбор · Настройки клиента |
| Символы и их движение | Рендер рига · Настройки клиента |
| Выигрыш и крупные суммы | Рендер рига · Источник повтора · Данные повтора · Данные публичного повтора · Журнал демо · Настройки клиента |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка · Серия кадров · Запись демо |
| Вход в бонус | Справка · Настройки клиента |
| Бонусная игра | Справка · Данные публичного повтора · Настройки клиента |
| Выход и зачисление | Настройки клиента |
| Маскот и взаимодействия | Справка · Рендер рига · Настройки клиента |
| Задний план и эффекты | Серия кадров · Запись демо · Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `e066f6ff2d44346b663e`

[Карточка Engine Insights](https://studio.engine.io/insights/games/valkyrie/waylanders-forge)

[valkyriestudio.gg](https://valkyriestudio.gg/game/waylanders-forge)

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `528181e3f055cc185bcb` | `references/observed/001/field.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `50fd07412ba901614f84` | `references/rig-previews/waylanders-h1-win.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `a7ed87d8f3b17a2448ac` | `references/rig-previews/waylanders-character-win.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `7a500bb0e7374d7cee50` | `references/replays/001.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `f5abcbb45626e3ae43cd` | `references/replays/001.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `13af2f2f36f44cf3b3f3` | `references/observed/001/spin-b.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `2491c8ecbabd9089604b` | `references/observed/001/spin-d.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `fc9d52bb6223e9129028` | `references/observed/001/panel-1.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `489bf91ddefdc665ce87` | `references/gallery/waylanders-forge-max-replay-pts.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `71800c5789ebb9c57a75` | `references/replay-scenes/001/replay.webm` | [71800c5789ebb9c57a75.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/71800c5789ebb9c57a75.webm) |
| `22cb1f64ddaea896b157` | `references/observed/001/opening.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `73ae5b42cf49e821b420` | `references/observed/001/entry-1.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `6aafc8a32b4bee060a7b` | `references/observed/001/spin-a.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `46853ec295395840f821` | `references/observed/001/spin-c.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `4b24bcb5e84c9ba3e36c` | `references/observed/001/panel-2.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `3b5b3c5409b8f881652c` | `references/observed/001/panel-3.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `89de865c07a7ac8b1881` | `references/observed/001/panel-4.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `8333b0d78290b3273309` | `references/observed/001/spin-sequence.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `b66f28fe55e6b993c3ea` | `references/observed/001/repeat/demo.webm` | [b66f28fe55e6b993c3ea.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/b66f28fe55e6b993c3ea.webm) |
| `cb502f67087b4a7161fb` | `references/observed/001/repeat/spin.opus` | [cb502f67087b4a7161fb.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/cb502f67087b4a7161fb.opus) |
| `adeb186411885f3bb316` | `references/observed/001/repeat/opening.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `ad27c89eb691542b6443` | `references/observed/001/repeat/entry-1.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `c708767fa76d204a8dc4` | `references/observed/001/repeat/field.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `455d5dad639fc62fb5c1` | `references/observed/001/repeat/idle-b.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `327a4afe60e1c7e97d50` | `references/observed/001/repeat/spin-a.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `df4b548651c0a58d70bb` | `references/observed/001/repeat/spin-b.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `74dd33c6f087be368ae1` | `references/observed/001/repeat/spin-c.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `9f93d3cb4f3ac19984a3` | `references/observed/001/repeat/spin-d.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `b02009e3fec634cc13ea` | `references/observed/001/repeat/controls-attempt.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `56ad97422e9b2b3be121` | `references/observed/001/repeat/panel-1.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `643f5a9690811502178e` | `references/observed/001/repeat/buy-choice.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `da8e3fe9a8beada531ae` | `references/gallery/valkyrie--waylanders-forge-1.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `2388edb148fdb776d94c` | `references/gallery/valkyrie--waylanders-forge-2.jpg` | [atlas-files-006.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-006.zip) |
| `b13109569d9503dee4fa` | `references/replay-scenes/001/Кадры.html` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `d493a7bc8d3be55863d7` | `references/replay-scenes/001/open-0.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `68dcf7b46cdbefb573b3` | `references/replay-scenes/001/open-4.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `61033b4cb21e19cea642` | `references/replay-scenes/001/play-5.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `c1dfb81d984f0541a782` | `references/replay-scenes/001/play-11.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `7003dd5cc235ed8d0abd` | `references/replay-scenes/001/open-3.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `65abbace1da973c40e8c` | `references/replay-scenes/001/open-5.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `baf9575da50fb7e10061` | `references/replay-scenes/001/play-8.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `9c4a4d03639ca5ea87f9` | `references/replay-scenes/001/play-9.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `e066f6ff2d44346b663e` | `references/production/001-waylanders-forge.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
