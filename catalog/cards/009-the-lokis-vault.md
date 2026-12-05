# Lokis Vault · Valkyrie

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№9 среди слотов, №10 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/valkyrie/the-lokis-vault?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/valkyrie/the-lokis-vault)

## Рисовка и читаемость · Живописный фон, Объём и блики

*Опубликованный кадр*

Чёрная каменная рама продолжает отвесные скалы пейзажа, а светлые вершины по краям оставляют центр темнее. Символы лежат на длинных металлических полосах. Красные руны плоские по сравнению с выпуклыми золотыми монетами.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `951a743a43dd58812159`

[Источник](https://bonustiime.com/slots/all-slots/lokis-vault/)

## Второй шанс и золотой scatter

*Справка*

На 5×4 и 20 линиях wild несёт ×2–×200. Golden Wild может превратить случайные символы в wild. Два scatter вызывают Second Chance, три и более запускают до 20 Loki Spins с сохранением множителей. Golden Scatter открывает Secret Vault Spins с прибавкой +5 к множителю каждого выигрышного спина.

[Источник](https://studio.engine.io/insights/games/valkyrie/the-lokis-vault?range=30d)

## Режимы и условия

*Справка*

Ante 3×, Power Spin 75×, три бонусных входа 100×, 250× и 1 000×, Fu Spin 2 500×.

[Источник](https://studio.engine.io/insights/games/valkyrie/the-lokis-vault?range=30d)

## Проверка для своего прототипа

*Гипотеза*

Для двух scatter покажите, какой барабан получил повтор, а подтверждение фриспинов оставьте на третью посадку. Сопоставьте успешный повтор с пустым.

## Публичный повтор максимального выигрыша · base

*Источник повтора*

На карточке Lokis Vault кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 741 в режиме base, клиент v74, версия математики 789. Кнопка вернула для этого исхода максимум 15 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://valkyrie.live.stake-engine.com/the-lokis-vault/v74/?replay=true&game=01975fb6-e1e5-7741-8ebc-f1ef9e46c2d9&version=789&mode=base&event=741&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/lokis-vault/)

## Второй шанс и два продления доводят общий множитель до ×63

*Данные повтора*

В первом раскладе видны два S. Событие secondChance меняет пять позиций, затем уже пять позиций дают 20 бесплатных вращений. Два повторных входа прибавляют по два, так что счётчик достигает 24. В конце очередное прибавление даёт общий ×58, сбор множителя ×5 повышает его до ×63, а три позиции L2 преобразуются в wild. Именно общий накопитель и расширение серии поясняют рост результата.

Итог раунда 741 — 15 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/01975fb6-e1e5-7741-8ebc-f1ef9e46c2d9/789/base/741)

[Источник](https://valkyrie.live.stake-engine.com/the-lokis-vault/v74/?replay=true&game=01975fb6-e1e5-7741-8ebc-f1ef9e46c2d9&version=789&mode=base&event=741&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/lokis-vault/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `base`, версия математики 789, ID исхода 741. В ответе Engine указан множитель выплаты 15000×. Множитель стоимости режима 1×. В списке состояния 133 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 2 | Завершение расчёта | `setTotalWin` | amount = 0 |
| 5 | Запуск или шаг бонуса | `freeSpinTrigger` | назначено FS = 20, позиций в списке 5 |
| 14 | Поле и особые события | `collectMultis` | — |
| 68 | Продление | `freeSpinRetrigger` | назначено FS = 22, позиций в списке 2 |
| 125 | Продление | `freeSpinRetrigger` | назначено FS = 24, позиций в списке 2 |
| 128 | Поле и особые события | `symbolsUpgrade` | позиций в списке 3 |
| 133 | Завершение расчёта | `finalWin` | amount = 1500000 |

По порядку первого появления типы событий шли так: `reveal` (20×) → `setTotalWin` (21×) → `secondChance` → `freeSpinTrigger` → `updateFreeSpin` (19×) → `addMulti` (19×) → `revealMultis` (9×) → `collectMultis` (9×) → `symbolsUpgrade` (8×) → `winInfo` (11×) → `setWin` (10×) → `freeSpinRetrigger` (2×) → `wincap` → `freeSpinEnd` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=009`

[Читать последовательность · 133 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `fa352af16b6233dff027`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `af61c7ad4dfdbd395a3d`

[Открыть этот повтор в официальном клиенте](https://valkyrie.live.stake-engine.com/the-lokis-vault/v74/?replay=true&game=01975fb6-e1e5-7741-8ebc-f1ef9e46c2d9&version=789&mode=base&event=741&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/01975fb6-e1e5-7741-8ebc-f1ef9e46c2d9/789/base/741)

## Символы исчезают за створками хранилища

*Серия кадров*

Вместо отдельного актёра справа всю сцену занимает высеченная в камне дверь на фоне заснеженных гор. В поле пять узких тёмных колонок, где огненный W и цветные медальоны выделяются среди букв. В среднем кадре спина видны закрытые створки с аркой, затем на их фоне появляется полностью новая раскладка.

[9.83–9.89 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `bc206e96d8e8be796675`

[12.80–12.86 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `aced71b5475a93773019`

[2.25–2.31 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `a6127ddbcd480dd1e50e`

[5.81–5.88 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `39f5884b1386355b82b8`

## Loki Spins объясняет гарантию до активации

*Серия кадров*

В этом демо меню показывает четыре карты и ставку $1. На выбранной Loki Spins за $100 отдельно написано, что гарантированы минимум три scatter, снизу золотая ACTIVATE. На общем слое видны, в частности, Trickster Spin $50 и Fu Spins $1 000. Цены показанной сборки отличаются от опубликованного профиля Loki’s Vault.

[19.92–20.00 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `951913d50e8cb70e3f51`

[21.23–21.73 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `1f12147f411ed9a7a441`

## Само хранилище объясняет правило бонуса

*Серия кадров*

После покупки Loki Spins за $100 сетка видна между каменными колоннами, затем её закрывают створки. На створках появляется надпись STICKY MULTIPLIER с пояснением: множитель сохраняется на протяжении бонуса, каждый спин добавляет +1. Над аркой уже есть отметка 1×. Внизу появляется PRESS TO CONTINUE — игрок сам определяет, сколько читать правило перед продолжением.

[Иллюстрация к наблюдению · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `e9067f6a722d2ed5519b`

[Иллюстрация к наблюдению · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `4dd3e54d37e0d2ebe350`

[Иллюстрация к наблюдению · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `5083b801d5aca67d810c`

[Иллюстрация к наблюдению · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `83f84bb96ffa8910f8fa`

[Источник](https://valkyrie.live.engine.io/the-lokis-vault/v74/)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 9. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 1 демораунда(ов).

[Кадр сеанса · 9.83–9.89 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `bc206e96d8e8be796675`

[Кадр сеанса · 12.20–12.30 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `3e5aa7ea38cbe74deea1`

[Кадр сеанса · 12.80–12.86 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `aced71b5475a93773019`

[После ввода спина · 1.08–1.12 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `c6bb4e2ff083ad3d2127`

[После ввода спина · 2.25–2.31 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `a6127ddbcd480dd1e50e`

[После ввода спина · 3.56–4.03 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `caba2ba70d1e0caeedbb`

[После ввода спина · 5.81–5.88 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `39f5884b1386355b82b8`

[Кадр сеанса · 19.92–20.00 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `951913d50e8cb70e3f51`

[Кадр сеанса · 21.23–21.73 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `1f12147f411ed9a7a441`

[Источник](https://valkyrie.live.engine.io/the-lokis-vault/v74/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `reveal` → `setTotalWin` → `finalWin`.

[Источник](https://valkyrie.live.engine.io/the-lokis-vault/v74/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `1e95b1c88ac0656504d0`

[Источник](https://valkyrie.live.engine.io/the-lokis-vault/v74/)

## Повторный сеанс · меню и сцены режима

*Запись демо*

Повторный запуск официального демо с отдельным демонстрационным балансом. Материалы относятся к этому сеансу. Большая часть захвата посвящена выбору режима и последующим состояниям.

[Видео повторного сеанса без звуковой дорожки](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/170095be833cc17117f2.webm)

[Звук спина из этой же версии](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/38be9701fec8e937c41f.opus)

[Кадр повторного сеанса · 9.72–9.84 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `2cdbde2ad3797aa611a1`

[Кадр повторного сеанса · 12.09–12.19 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `e5acff2c483c27f6f927`

[Кадр повторного сеанса · 12.84–13.33 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `ee191abda3eaa23f8984`

[Кадр повторного сеанса · 14.48–14.70 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `d225e7aa41f3444d0af1`

[Кадр повторного сеанса · 16.89–17.00 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `3ecfa8bc0fec6cb5bc9d`

[Кадр повторного сеанса · 18.03–18.14 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `ddbc4a119e4f9983aa55`

[Кадр повторного сеанса · 19.41–19.88 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `ef5d0cbc7dad05ffc240`

[Кадр повторного сеанса · 21.59–21.75 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `fca3a7f385bb6d707dde`

[Кадр повторного сеанса · 22.80–22.89 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `a7c1c50ee96290073d7c`

[Кадр повторного сеанса · 27.06–27.14 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `0578aaa484eb9e4ba24d`

[Кадр повторного сеанса · 28.88–29.34 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `e9067f6a722d2ed5519b`

[Кадр повторного сеанса · 30.62–30.70 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `4dd3e54d37e0d2ebe350`

[Кадр повторного сеанса · 32.88–32.97 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `0660fceb7a5cddb7ec3f`

[Кадр повторного сеанса · 35.34–35.41 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `5083b801d5aca67d810c`

[Кадр повторного сеанса · 38.22–38.33 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `fc7fefe405daffc60104`

[Кадр повторного сеанса · 40.59–40.73 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `e24f4fe2e2f87770257d`

[Кадр повторного сеанса · 43.70–44.25 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) · `83f84bb96ffa8910f8fa`

[Источник](https://valkyrie.live.engine.io/the-lokis-vault/v74/)

## Рисовка обложки

*Обложка*

Золотой рогатый шлем над холодным горным пейзажем

[Источник](https://studio.engine.io/api/asset/image/019facb1-e068-78c6-90f0-ce8d5b947440)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v74. Адрес ведёт к фиксированному исходу 741 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 45 · `references/replay-scenes/010/Кадры.html`

[Окно повтора · 3,61 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) · `7ca26e508a71c78da54d`

[Окно повтора · 75,73 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) · `413f46aa7b90746e1f5b`

[Окно повтора · 166,69 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) · `8c21f94e242a6c7b7939`

[Окно повтора · 237,23 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) · `f77ab52fc2da59b1c0d7`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/493e771aee701af9900f.webm)

[Источник](https://valkyrie.live.stake-engine.com/the-lokis-vault/v74/?replay=true&game=01975fb6-e1e5-7741-8ebc-f1ef9e46c2d9&version=789&mode=base&event=741&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Синяя сфера отдаёт 3× в верхний счётчик, золотая добавляет W

*Кадры публичного повтора*

В Loki’s Vault на втором из двадцати бесплатных вращений верхний знак показывает 2×, а синяя сфера в третьей колонке — 3×. Следующий кадр сохраняет то же окружение, но верхнее значение уже 5×, а в синей сфере теперь W. Под ней ещё горит золотой шар. Затем две золотые W появляются в верхнем ряду, ещё одна W занимает место шара внизу. На всём отрезке счётчик остаётся 2/20, что позволяет проследить изменения одного исхода.

[Кадр повтора · 47,84 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) · `f385d397606580e956dc`

[Кадр повтора · 53,20 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) · `f08ff81fdfddb88b7d47`

[Кадр повтора · 63,86 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) · `3671c817abe89708abdb`

[Кадр повтора · 70,39 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) · `6c32312280428317fb2b`

[Источник](https://valkyrie.live.stake-engine.com/the-lokis-vault/v74/?replay=true&game=01975fb6-e1e5-7741-8ebc-f1ef9e46c2d9&version=789&mode=base&event=741&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Одна и та же панель разделяет общий множитель, ставку и выплату путей

*Кадры публичного повтора*

При FREE SPINS 3/20 над каменной рамой виден общий 5×, под ней слева WIN $130.00 и справа ставка $1. На 5/20 верхний индикатор уже 15×. Вся первая колонка заполнена золотыми W, три голубые J в соседних колонках светятся, а 22.50 выписано поверх их ряда. В момент этой подписи нижний накопительный WIN ещё показывает $132.80.

[Кадр повтора · 94,16 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) · `e4a0232612016c968ea5`

[Кадр повтора · 123,83 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) · `1b9de114eb6d64909967`

[Источник](https://valkyrie.live.stake-engine.com/the-lokis-vault/v74/?replay=true&game=01975fb6-e1e5-7741-8ebc-f1ef9e46c2d9&version=789&mode=base&event=741&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) · `1b9de114eb6d64909967`

[Источник](https://valkyrie.live.stake-engine.com/the-lokis-vault/v74/?replay=true&game=01975fb6-e1e5-7741-8ebc-f1ef9e46c2d9&version=789&mode=base&event=741&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 21, именованных клипов — 72. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| h1.json · explode · `Анимации.html#game=009&q=h1.json+explode` | Последний ключ 0,5333 с | Метки 0,5 с — `explode`. Кости `shild`, `glow_fx`, `bone`, `exe`. |
| global_multiplier.json · increase · `Анимации.html#game=009&q=global_multiplier.json+increase` | Последний ключ 0,7333 с | Метки 0,2667 с — `increase`. Кости `glow_multiplier`, `multiplier_numb`. |
| bonus_outro.json · outro/idle_outro · `Анимации.html#game=009&q=bonus_outro.json+outro%2Fidle_outro` | Последний ключ 2 с | Кости `ray1`, `ray2`, `ray3`, `ray4`. |
| popups.json · Big_win/In · `Анимации.html#game=009&q=popups.json+Big_win%2FIn` | Последний ключ 1,3333 с | Кости `Logo`, `Logo_text`, `ribbon2`, `ribbon20`. |
| h2.json · explode · `Анимации.html#game=009&q=h2.json+explode` | Последний ключ 0,5333 с | Метки 0,5333 с — `explode`. Кости `sword_mv`, `shield`, `bone`, `glow_fx`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=009`

## Записи игровых трансляций

*Ссылка на запись*

Отдельные ролики в подборке Valkyrie Studio. У каждого есть собственная страница просмотра. Время в подписи относится ко всему фрагменту трансляции.

[Эпизод 1 · blackknate · 62 с](https://cliprally.com/clips/62375d74-87d7-4b38-a29e-ca4a9417df30)

[Эпизод 2 · tokyogambling · 30 с](https://cliprally.com/clips/2f8e61c2-626d-4a15-b4af-8c9cf8d88f1c)

[Источник](https://cliprally.com/games/lokis-vault)

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Монеты W заключены в золотые кольца, как и часть круглых символов на поле. Внизу справа есть отдельный счётчик Free Spins 2/10.

Покупка раскрывает четыре вертикальные карточки поверх затемнённого храма. Цена каждой остаётся внутри соответствующей карточки над нижней кнопкой.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/lokis-vault/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2025/11/Lokis-Vault-slot-feature-red-dragon.webp)

[Lokis Vault · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `951a743a43dd58812159`

[Источник](https://bonustiime.com/slots/all-slots/lokis-vault/)

## База · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2025/11/Lokis-Vault-slot-game-preview.webp)

[Lokis Vault · база · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `ea07ecea29e6d9abd66f`

[Источник](https://bonustiime.com/slots/all-slots/lokis-vault/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2025/11/Lokis-Vault-slot-bonus-buy.webp)

[Lokis Vault · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `c3ceecd07e7d55cf2660`

[Источник](https://bonustiime.com/slots/all-slots/lokis-vault/)

## Скрытая игровая механика

*Справка*

Выпадение Golden Scatter. В Secret Vault Spins каждый выигрышный спин получает добавку +5 к множителю. описано в официальной карточке Engine Insights

[Источник](https://studio.engine.io/insights/games/valkyrie/the-lokis-vault?range=30d)

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `bonusupgrade.atlas`, `retrigger.atlas`, `bonus_intro.atlas`, `bonus_outro.atlas`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/the-lokis-vault/v74/)

## Задний план и оформление поля · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `bg.atlas`, `bg_foreground.atlas`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/the-lokis-vault/v74/)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `symbols_static.json`, `explosion.atlas`, `h1.atlas`, `h2.atlas`, `h3.atlas`, `h4.atlas`, `h5.atlas`, `l1.atlas`, `l2.atlas`, `l3.atlas`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/the-lokis-vault/v74/)

## Звуки и музыка · карта клиента

*Настройки клиента*

Имена взяты из звуковой карты этой версии. Они позволяют найти дорожки остановки, расчёта или перехода. Синхронность с жестом и слышимая громкость требуют записи.

| Группа | Идентификаторы |
|---|---|
| Посадка и остановки | `sfx_reelstop_01`, `sfx_scatter_land_01`, `sfx_scatter_land_02`, `sfx_symbol_land_01`, `sfx_symbol_land_02` |
| Выигрыш и счёт | `sfx_countup_loop`, `sfx_levelup_bigwin`, `sfx_levelup_smallwin`, `sfx_levelup_megawin`, `sfx_levelup_nicewin`, `sfx_win_01`, `sfx_win_02`, `bgm_win_loop` |
| Бонус | `sfx_bonus_end`, `sfx_bonus_start` |
| scene | `bgm_basegame`, `bgm_freegame`, `bgm_superfreegame`, `bgm_win_loop` |
| mechanic | `sfx_explode_01`, `sfx_explode_02`, `sfx_mystery_reveal_01` |

[Источник](https://valkyrie.live.engine.io/the-lokis-vault/v74/audio/sounds.json)

## Показатели Engine Insights

*Справка*

Оборот 28 727 907 USD · игроков 4 774 · ставок 16 585 563 · RTP 98.00% · дата релиза по данным Engine 2025-11-27.

[Источник](https://studio.engine.io/insights/games/valkyrie/the-lokis-vault?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Отдельного разбора пока нет |
| Поле, рисовка и нижняя панель | Опубликованный кадр · Кадры публичного повтора · Настройки клиента |
| Символы и их движение | Серия кадров · Настройки клиента |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора · Журнал демо · Кадры публичного повтора |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка · Серия кадров · Запись демо · Опубликованный кадр |
| Вход в бонус | Настройки клиента |
| Бонусная игра | Данные публичного повтора · Серия кадров · Настройки клиента |
| Выход и зачисление | Настройки клиента |
| Маскот и взаимодействия | Отдельного разбора пока нет |
| Задний план и эффекты | Опубликованный кадр · Запись демо · Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `65c74aed0b65eeeb9615`

[Engine Insights](https://studio.engine.io/insights/games/valkyrie/the-lokis-vault)

[Обложка издателя](https://studio.engine.io/api/asset/image/019facb1-e068-78c6-90f0-ce8d5b947440)

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `951a743a43dd58812159` | `references/published-scenes/valkyrie--the-lokis-vault-1.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `fa352af16b6233dff027` | `references/replays/009.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `af61c7ad4dfdbd395a3d` | `references/replays/009.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `bc206e96d8e8be796675` | `references/observed/010/opening.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `aced71b5475a93773019` | `references/observed/010/field.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `a6127ddbcd480dd1e50e` | `references/observed/010/spin-b.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `39f5884b1386355b82b8` | `references/observed/010/spin-d.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `951913d50e8cb70e3f51` | `references/observed/010/panel-1.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `1f12147f411ed9a7a441` | `references/observed/010/buy-choice.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `e9067f6a722d2ed5519b` | `references/observed/010/repeat/buy-choice.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `4dd3e54d37e0d2ebe350` | `references/observed/010/repeat/feature-1.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `5083b801d5aca67d810c` | `references/observed/010/repeat/feature-3.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `83f84bb96ffa8910f8fa` | `references/observed/010/repeat/feature-6.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `3e5aa7ea38cbe74deea1` | `references/observed/010/entry-1.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `c6bb4e2ff083ad3d2127` | `references/observed/010/spin-a.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `caba2ba70d1e0caeedbb` | `references/observed/010/spin-c.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `1e95b1c88ac0656504d0` | `references/observed/010/spin-sequence.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `170095be833cc17117f2` | `references/observed/010/repeat/demo.webm` | [170095be833cc17117f2.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/170095be833cc17117f2.webm) |
| `38be9701fec8e937c41f` | `references/observed/010/repeat/spin.opus` | [38be9701fec8e937c41f.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/38be9701fec8e937c41f.opus) |
| `2cdbde2ad3797aa611a1` | `references/observed/010/repeat/opening.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `e5acff2c483c27f6f927` | `references/observed/010/repeat/entry-1.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `ee191abda3eaa23f8984` | `references/observed/010/repeat/field.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `d225e7aa41f3444d0af1` | `references/observed/010/repeat/idle-b.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `3ecfa8bc0fec6cb5bc9d` | `references/observed/010/repeat/spin-a.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `ddbc4a119e4f9983aa55` | `references/observed/010/repeat/spin-b.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `ef5d0cbc7dad05ffc240` | `references/observed/010/repeat/spin-c.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `fca3a7f385bb6d707dde` | `references/observed/010/repeat/spin-d.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `a7c1c50ee96290073d7c` | `references/observed/010/repeat/controls-attempt.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `0578aaa484eb9e4ba24d` | `references/observed/010/repeat/panel-1.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `0660fceb7a5cddb7ec3f` | `references/observed/010/repeat/feature-2.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `fc7fefe405daffc60104` | `references/observed/010/repeat/feature-4.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `e24f4fe2e2f87770257d` | `references/observed/010/repeat/feature-5.jpg` | [atlas-files-007.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-007.zip) |
| `a2a9a6c3ee6d289b10db` | `references/replay-scenes/010/Кадры.html` | [atlas-files-034.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) |
| `7ca26e508a71c78da54d` | `references/replay-scenes/010/open-0.jpg` | [atlas-files-034.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) |
| `413f46aa7b90746e1f5b` | `references/replay-scenes/010/play-8.jpg` | [atlas-files-034.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) |
| `8c21f94e242a6c7b7939` | `references/replay-scenes/010/play-23.jpg` | [atlas-files-034.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) |
| `f77ab52fc2da59b1c0d7` | `references/replay-scenes/010/play-35.jpg` | [atlas-files-034.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) |
| `493e771aee701af9900f` | `references/replay-scenes/010/replay.webm` | [493e771aee701af9900f.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/493e771aee701af9900f.webm) |
| `f385d397606580e956dc` | `references/replay-scenes/010/play-3.jpg` | [atlas-files-034.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) |
| `f08ff81fdfddb88b7d47` | `references/replay-scenes/010/play-4.jpg` | [atlas-files-034.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) |
| `3671c817abe89708abdb` | `references/replay-scenes/010/play-6.jpg` | [atlas-files-034.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) |
| `6c32312280428317fb2b` | `references/replay-scenes/010/play-7.jpg` | [atlas-files-034.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) |
| `e4a0232612016c968ea5` | `references/replay-scenes/010/play-11.jpg` | [atlas-files-034.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) |
| `1b9de114eb6d64909967` | `references/replay-scenes/010/play-16.jpg` | [atlas-files-034.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-034.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `ea07ecea29e6d9abd66f` | `references/published-scenes/valkyrie--the-lokis-vault-2.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `c3ceecd07e7d55cf2660` | `references/published-scenes/valkyrie--the-lokis-vault-3.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `65c74aed0b65eeeb9615` | `references/production/009-the-lokis-vault.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
