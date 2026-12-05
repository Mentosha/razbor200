# Puffer Stacks 3 · Titan Gaming

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№95 среди слотов, №101 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/titan/puffer-stacks-3?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/titan/puffer-stacks-3)

## Рисовка и читаемость · Контурная иллюстрация, Объём и блики

*Опубликованный кадр*

В Puffer Stacks 3 все символы имеют сходный круглый силуэт; цвет, направление взгляда и мимика различают рыб внутри плотного заполнения. Синяя подводная сцена оставляет вокруг узкой сетки много открытого пространства. Кораллы внизу нарисованы более спокойными пятнами, чем лица на барабанах.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `373fac42147a8546069c`

[Источник](https://bonustiime.com/slots/all-slots/puffer-stacks-3/)

## Третья морская звезда меняет сразу два счётчика

*Справка*

На 6×9 совпадения от пяти по сторонам образуют кластер. Три и более рыбаков-wild дают по два FS за каждого. Сеть собирает гарантированную группу, раковины несут ×1–×1 000. Каждые три звезды на лестнице поднимают уровень, дают +3 FS и увеличивают множитель wild до ×10.

[Источник](https://studio.engine.io/insights/games/titan/puffer-stacks-3?range=30d)

## Режимы и условия

*Справка*

Reef Rush, Tide Surge, Puffer Charge и Ocean Frenzy начинают с разных ступеней. Boost 2×, Scatter Spins, прямые входы, Mystery и соревновательные версии. Максимум 50 000× в обычных и 100 000× в Battle.

[Источник](https://studio.engine.io/insights/games/titan/puffer-stacks-3?range=30d)

## Проверка для своего прототипа

*Гипотеза*

Покажите третью звезду до прибавки спинов и роста wild. При Battle итог соперника должен оставаться видимым даже во время этой короткой награды.

## Публичный повтор максимального выигрыша · bonus1Battle

*Источник повтора*

На карточке Puffer Stacks 3 кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 7 в режиме bonus1Battle, клиент v33, версия математики 3. Кнопка вернула для этого исхода максимум 100 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://titan.live.stake-engine.com/puffer-stacks-3/v33/?replay=true&game=019e4967-32dd-7c16-80ee-5fb67fb6d47a&version=3&mode=bonus1Battle&event=7&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/puffer-stacks-3/)

## Две лестницы дают равный итог при разных коллекторах

*Данные повтора*

В купленном Bonus Battle три позиции запускают два внутренних розыгрыша. В первом три награды лестницы продляют серию до 17 вращений, а четыре коллектора применяют ×625 к базе 13 200 внутренних единиц. Во втором два продления доводят счёт до 16, появляется сбор сетью, а шесть коллекторов применяют ×729 к базе 10 800. Расчётные сборы различаются, но после ограничения каждая сторона приносит ровно 50 000×. Верхний итог складывает эти две выплаты.

Итог раунда 7 — 100 000× базовой ставки. Стоимость режима bonus1Battle в записи — 100× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019e4967-32dd-7c16-80ee-5fb67fb6d47a/3/bonus1Battle/7)

[Источник](https://titan.live.stake-engine.com/puffer-stacks-3/v33/?replay=true&game=019e4967-32dd-7c16-80ee-5fb67fb6d47a&version=3&mode=bonus1Battle&event=7&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/puffer-stacks-3/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `bonus1Battle`, версия математики 3, ID исхода 7. В ответе Engine указан множитель выплаты 100000×. Множитель стоимости режима 100×. В списке состояния 8 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 2 | Запуск или шаг бонуса | `freeSpinTrigger` | назначено FS = 0, позиций в списке 3 |
| 3 | Запуск или шаг бонуса | `enterBonus` | — |
| 7 | Завершение расчёта | `wincap` | amount = 10000000 |
| 8 | Завершение расчёта | `finalWin` | amount = 10000000 |

По порядку первого появления типы событий шли так: `reveal` → `freeSpinTrigger` → `enterBonus` → `bonusBattle` → `battleResult` → `setWin` → `wincap` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=095`

[Читать последовательность · 8 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `d2a0c81e9979d4517430`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `c5cc8931287f535302a9`

[Открыть этот повтор в официальном клиенте](https://titan.live.stake-engine.com/puffer-stacks-3/v33/?replay=true&game=019e4967-32dd-7c16-80ee-5fb67fb6d47a&version=3&mode=bonus1Battle&event=7&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019e4967-32dd-7c16-80ee-5fb67fb6d47a/3/bonus1Battle/7)

## Одно правило показано ракушками, другое рыбаком

*Серия кадров*

На опубликованном вступлении левая памятка собирает группу из пяти разноцветных ракушек и объясняет минимум пять соединённых символов ракушек. В центре золотой рыбак обозначает Wild Bonus, три и более таких символа запускают бонусную игру. Справа отдельный экран EPIC WIN показывает 50 000 и поясняет предел ставки. Все три примера нарисованы на одинаковых подводных панелях, но используют разные предметы и подписи для группы, запуска и потолка выплаты.

[Источник](https://bonustiime.com/slots/all-slots/puffer-stacks-3/)

## Как Puffer Charge поясняет цену и стартовую ступень

*Серия кадров*

В меню Puffer Stacks 3 семь белых карточек на затемнённом море. У Reef Rush, Tide Surge, Puffer Charge и Ocean Frenzy повторяется пирамидка золотых рыбаков с ×1, ×2, ×3 и ×5. Под каждой стоят фиолетовая Bonus Buy Battle и зелёная BUY. В выбранной Puffer Charge за $500 рыбаки и ×3 увеличиваются, а подпись объясняет два бесплатных вращения за каждый выпавший wild и начало лестницы на втором уровне. В этом кадре всё ещё открыты BACK и BUY.

[34.95–35.03 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `8ea58a90c835d2d2693d`

[11.81–11.91 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `797fe0129c6a5e34aaa1`

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 33. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения.

[Кадр сеанса · 3.31–3.31 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `7dcff4453fe313686b2f`

[Кадр сеанса · 12.38–12.52 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `d54db5de8d15fa7e04fb`

[Кадр сеанса · 13.67–14.27 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `bd8e78927e993e0c67aa`

[Кадр сеанса · 15.95–16.08 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `fdfc01bc86d186d5cf38`

[После ввода спина · 0.53–0.70 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `90912cc1b1df694ceb94`

[После ввода спина · 1.70–2.38 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `66f4dfad1c414f5bbb50`

[После ввода спина · 3.64–4.20 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `188454cdc58da8b7bf1d`

[После ввода спина · 7.06–7.64 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `ea407e7a4c4904b3725b`

[Кадр сеанса · 29.00–29.08 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `e4debccd233286938add`

[Кадр сеанса · 31.48–32.03 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `e610682499e6c3e89b08`

[Кадр сеанса · 33.20–33.75 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `fdd58647bfddc7047fb4`

[Кадр сеанса · 34.95–35.03 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `8ea58a90c835d2d2693d`

[После подтверждения в демо · 0.53–0.61 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `7902a8ba660cac7e6acd`

[После подтверждения в демо · 2.92–3.00 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `0ef3c1b526b1c3fe3059`

[После подтверждения в демо · 5.91–6.05 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `e405290aff2dd8a0b942`

[После подтверждения в демо · 8.86–8.97 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `69b3e5aaa9bbe0bbba5c`

[После подтверждения в демо · 11.81–11.91 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `797fe0129c6a5e34aaa1`

[После подтверждения в демо · 14.91–15.47 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `619e004a9ec30c3417df`

[После подтверждения в демо · 19.53–19.64 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `e020663d25625452fd26`

[После подтверждения в демо · 23.14–23.69 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `c931f6d45fe53469b0c7`

[После подтверждения в демо · 27.25–27.34 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `78fa0d39760251f1e06e`

[После подтверждения в демо · 30.81–31.41 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `2308f253bd445d493cdf`

[После подтверждения в демо · 34.97–35.05 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `81d16138d2e21a411861`

[После подтверждения в демо · 39.12–39.23 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `ce237d0eee33104cc5bf`

[После подтверждения в демо · 42.73–43.28 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `591605d11ab682b6eb70`

[После подтверждения в демо · 46.88–46.98 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `c86e77bece6768fc78bb`

[После подтверждения в демо · 50.44–50.55 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `58be3b4fa3a059ede5c3`

[После подтверждения в демо · 53.97–54.05 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `74318e4588d15abe9686`

[После подтверждения в демо · 57.53–57.66 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `c9197809e3453cd96365`

[После подтверждения в демо · 61.11–61.20 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `b79f4e288dc48fbab8f5`

[После подтверждения в демо · 64.67–64.75 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `8e1317e8826a498eb4dd`

[После подтверждения в демо · 68.22–68.34 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `b562fb71e6fe23776766`

[После подтверждения в демо · 71.86–72.38 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `02d498621dbb96c1f16b`

[Источник](https://titan.live.engine.io/puffer-stacks-3/v33/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 5,7 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 5,0 с от начала аудиозаписи (-30,3 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 60–250 Гц (73% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/d03c005c8ee627993bce.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) · `aabbbfb4a66f73517b45`

[Источник](https://titan.live.engine.io/puffer-stacks-3/v33/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 2.480 с | `level_0.webm` | — |
| 2.480 с | `level_0.webm` | — |
| 2.480 с | `ambient_sound.webm` | — |
| 2.480 с | `ambient_sound.webm` | — |

[Источник](https://titan.live.engine.io/puffer-stacks-3/v33/)

## Рисовка обложки

*Обложка*

Золотая плитка с улыбающимся рыбаком и удочкой

[Источник](https://studio.engine.io/api/asset/image/019e6f0b-88f7-74b5-a87b-e60acfd10231)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v33. Адрес ведёт к фиксированному исходу 7 в режиме bonus1Battle. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 24 · `references/replay-scenes/101/Кадры.html`

[Окно повтора · 4,39 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `1c1a169e2ae57d9ea915`

[Окно повтора · 21,75 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `d1663ce196478dc0be9a`

[Окно повтора · 45,97 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `aa7c2fe7e99e06294957`

[Окно повтора · 64,98 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `6b041010e94633b7ddf0`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/e1e381f1193d192a4d64.webm)

[Источник](https://titan.live.stake-engine.com/puffer-stacks-3/v33/?replay=true&game=019e4967-32dd-7c16-80ee-5fb67fb6d47a&version=3&mode=bonus1Battle&event=7&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Одно высокое поле раздваивается перед дуэлью

*Кадры публичного повтора*

На исходной доске появляются золотые BATTLE. Памятка показывает Билли в кепке и поясняет, что игрок берёт одну из двух досок, а победителю достаются начисления обеих. Экран PICK A SLOT ставит две одинаково оформленные сетки в фиолетовых рамках рядом. В их нижних рядах уже читаются суммы 5, 50 и 100 на ракушках, а золотые портреты рыбаков отмечают другие клетки.

[Кадр повтора · 40,64 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `2d188d58bdd4f4ba4069`

[Кадр повтора · 51,34 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `6d318cf1a2640a5c74c7`

[Кадр повтора · 57,25 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `0856bfea9b08c08a9c1c`

[Кадр повтора · 64,98 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `6b041010e94633b7ddf0`

[Источник](https://titan.live.stake-engine.com/puffer-stacks-3/v33/?replay=true&game=019e4967-32dd-7c16-80ee-5fb67fb6d47a&version=3&mode=bonus1Battle&event=7&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Второй просмотр опубликованного исхода

*Кадры публичного повтора*

Запись окна официального клиента v33. Адрес ведёт к фиксированному исходу 7 в режиме bonus1Battle. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 43 · `references/replay-scenes/101-b/Кадры.html`

[Окно повтора · 7,51 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `53fb486f3c3419c67416`

[Окно повтора · 48,97 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `f42cea0e8a84ce01e8a0`

[Окно повтора · 155,84 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `ab3be1744e23a3304bf7`

[Окно повтора · 216,41 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `8a789e6f37b75e705205`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/ab02c02c98ca01aa8183.webm)

[Источник](https://titan.live.stake-engine.com/puffer-stacks-3/v33/?replay=true&game=019e4967-32dd-7c16-80ee-5fb67fb6d47a&version=3&mode=bonus1Battle&event=7&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## В морской дуэли рыбы исчезают, оставляя ракушки на рыбьих костях

*Кадры публичного повтора*

После выбора левого поля между двумя досками вспыхивает облако, из которого появляется улыбающийся Билли. Когда он уходит, его портрет остаётся у правого счётчика. Слева разноцветные рыбы уступают место серым рыбьим костям. Золотые портреты и ракушки с числами остаются видны. На следующем кадре обе стороны уже в таком состоянии: слева 8 FS и среди ракушек видны 1, 2 и 5, справа 6 FS. На верхних панелях по-прежнему 0.00. По этим полям нельзя определить победителя дуэли.

[Кадр повтора · 144,56 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `0ef929c8708b966db8d9`

[Кадр повтора · 155,84 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `ab3be1744e23a3304bf7`

[Кадр повтора · 162,38 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `9e70e416ab9e95a37d5c`

[Кадр повтора · 186,72 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `64a515f4e7ed1a30b26a`

[Кадр повтора · 203,00 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `6ad9b014881842e24a81`

[Кадр повтора · 246,09 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `dd48ab419c786638e958`

[Источник](https://titan.live.stake-engine.com/puffer-stacks-3/v33/?replay=true&game=019e4967-32dd-7c16-80ee-5fb67fb6d47a&version=3&mode=bonus1Battle&event=7&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) · `dd48ab419c786638e958`

[Источник](https://titan.live.stake-engine.com/puffer-stacks-3/v33/?replay=true&game=019e4967-32dd-7c16-80ee-5fb67fb6d47a&version=3&mode=bonus1Battle&event=7&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 22, именованных клипов — 123. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| symbol-FN.skel · activate · `Анимации.html#game=095&q=symbol-FN.skel+activate` | Длительность 1,83333 с | Метки 0,36667 с — `detach`. Кости `glow`, `net effect2`, `net effect3`, `net effect4`. |
| transition.skel · transition animation · `Анимации.html#game=095&q=transition.skel+transition+animation` | Длительность 1,5 с | Кости `bubbleBig1`, `bubbleBig2`, `bubbleBig3`, `bubbleBig4`. |
| billy.skel · win_end · `Анимации.html#game=095&q=billy.skel+win_end` | Длительность 0,5 с | Кости `head`, `eyelid_R`, `eyelid_L`, `jaw`. |
| background_0.skel · animation11 · `Анимации.html#game=095&q=background_0.skel+animation11` | Длительность 33,33334 с | Кости `Bubble2`, `Bubble5`, `Bubble8`, `Bubble11`. |
| win_popups.skel · big_in · `Анимации.html#game=095&q=win_popups.skel+big_in` | Длительность 1 с | Кости `Big`, `win`, `multi`, `glow`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=095`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Высокая узкая сетка заполнена рядами круглых рыб. Одни и те же силуэты имеют разные цвета, а под всем полем сохраняется тёмная панель управления.

На первой карте группа раковин показана как условие выплаты. На средней карте три портрета в рамках связаны со входом в бонус.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/puffer-stacks-3/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/05/titan-gaming-puffer-stacks-3-slot-game-preview.webp)

[Puffer Stacks 3 · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `373fac42147a8546069c`

[Источник](https://bonustiime.com/slots/all-slots/puffer-stacks-3/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/05/titan-gaming-puffer-stacks-3-bonus-buy.webp)

[Puffer Stacks 3 · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `6fed51f8526f00c63e72`

[Источник](https://bonustiime.com/slots/all-slots/puffer-stacks-3/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/05/titan-gaming-puffer-stacks-3-intro-screen.webp)

[Puffer Stacks 3 · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `eef4a08fb3f9d1cd7407`

[Источник](https://bonustiime.com/slots/all-slots/puffer-stacks-3/)

## Показатели Engine Insights

*Справка*

Оборот 5 225 534 USD · игроков 2 014 · ставок 204 889 · RTP 96.01% · дата релиза по данным Engine 2026-05-28.

[Источник](https://studio.engine.io/insights/games/titan/puffer-stacks-3?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Опубликованный кадр · Кадры публичного повтора |
| Символы и их движение | Отдельного разбора пока нет |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка · Серия кадров · Опубликованный кадр |
| Вход в бонус | Отдельного разбора пока нет |
| Бонусная игра | Данные публичного повтора |
| Выход и зачисление | Отдельного разбора пока нет |
| Маскот и взаимодействия | Отдельного разбора пока нет |
| Задний план и эффекты | Отдельного разбора пока нет |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Запись демо · Журнал демо |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `54bdd5237dbcfbe5d353`

[Engine Insights](https://studio.engine.io/insights/games/titan/puffer-stacks-3)

[Обложка издателя](https://studio.engine.io/api/asset/image/019e6f0b-88f7-74b5-a87b-e60acfd10231)

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `373fac42147a8546069c` | `references/published-scenes/titan--puffer-stacks-3-1.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `d2a0c81e9979d4517430` | `references/replays/095.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `c5cc8931287f535302a9` | `references/replays/095.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `8ea58a90c835d2d2693d` | `references/observed/101/buy-choice.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `797fe0129c6a5e34aaa1` | `references/observed/101/feature-5.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `7dcff4453fe313686b2f` | `references/observed/101/launch-initial.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `d54db5de8d15fa7e04fb` | `references/observed/101/opening.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `bd8e78927e993e0c67aa` | `references/observed/101/field.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `fdfc01bc86d186d5cf38` | `references/observed/101/idle-b.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `90912cc1b1df694ceb94` | `references/observed/101/spin-a.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `66f4dfad1c414f5bbb50` | `references/observed/101/spin-b.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `188454cdc58da8b7bf1d` | `references/observed/101/spin-c.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `ea407e7a4c4904b3725b` | `references/observed/101/spin-d.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `e4debccd233286938add` | `references/observed/101/action-a.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `e610682499e6c3e89b08` | `references/observed/101/action-b.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `fdd58647bfddc7047fb4` | `references/observed/101/panel-1.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `7902a8ba660cac7e6acd` | `references/observed/101/feature-1.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `0ef3c1b526b1c3fe3059` | `references/observed/101/feature-2.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `e405290aff2dd8a0b942` | `references/observed/101/feature-3.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `69b3e5aaa9bbe0bbba5c` | `references/observed/101/feature-4.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `619e004a9ec30c3417df` | `references/observed/101/feature-6.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `e020663d25625452fd26` | `references/observed/101/feature-first.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `c931f6d45fe53469b0c7` | `references/observed/101/feature-play-1.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `78fa0d39760251f1e06e` | `references/observed/101/feature-play-2.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `2308f253bd445d493cdf` | `references/observed/101/feature-play-3.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `81d16138d2e21a411861` | `references/observed/101/feature-play-4.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `ce237d0eee33104cc5bf` | `references/observed/101/feature-play-5.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `591605d11ab682b6eb70` | `references/observed/101/feature-play-6.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `c86e77bece6768fc78bb` | `references/observed/101/feature-play-7.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `58be3b4fa3a059ede5c3` | `references/observed/101/feature-play-8.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `74318e4588d15abe9686` | `references/observed/101/feature-play-9.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `c9197809e3453cd96365` | `references/observed/101/feature-play-10.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `b79f4e288dc48fbab8f5` | `references/observed/101/feature-play-11.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `8e1317e8826a498eb4dd` | `references/observed/101/feature-play-12.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `b562fb71e6fe23776766` | `references/observed/101/feature-play-13.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `02d498621dbb96c1f16b` | `references/observed/101/feature-play-14.jpg` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `d03c005c8ee627993bce` | `references/observed/101/spin.opus` | [d03c005c8ee627993bce.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/d03c005c8ee627993bce.opus) |
| `aabbbfb4a66f73517b45` | `references/observed/101/audio-levels.png` | [atlas-files-018.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-018.zip) |
| `fb533e17eb28dd6657c6` | `references/replay-scenes/101/Кадры.html` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `1c1a169e2ae57d9ea915` | `references/replay-scenes/101/open-0.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `d1663ce196478dc0be9a` | `references/replay-scenes/101/open-5.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `aa7c2fe7e99e06294957` | `references/replay-scenes/101/play-3.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `6b041010e94633b7ddf0` | `references/replay-scenes/101/play-6.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `e1e381f1193d192a4d64` | `references/replay-scenes/101/replay.webm` | [e1e381f1193d192a4d64.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/e1e381f1193d192a4d64.webm) |
| `2d188d58bdd4f4ba4069` | `references/replay-scenes/101/play-2.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `6d318cf1a2640a5c74c7` | `references/replay-scenes/101/play-4.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `0856bfea9b08c08a9c1c` | `references/replay-scenes/101/play-5.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `ca8d6b2b46ad1c83aa2d` | `references/replay-scenes/101-b/Кадры.html` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `53fb486f3c3419c67416` | `references/replay-scenes/101-b/open-0.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `f42cea0e8a84ce01e8a0` | `references/replay-scenes/101-b/play-4.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `ab3be1744e23a3304bf7` | `references/replay-scenes/101-b/play-21.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `8a789e6f37b75e705205` | `references/replay-scenes/101-b/play-31.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `ab02c02c98ca01aa8183` | `references/replay-scenes/101-b/replay.webm` | [ab02c02c98ca01aa8183.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/ab02c02c98ca01aa8183.webm) |
| `0ef929c8708b966db8d9` | `references/replay-scenes/101-b/play-19.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `9e70e416ab9e95a37d5c` | `references/replay-scenes/101-b/play-22.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `64a515f4e7ed1a30b26a` | `references/replay-scenes/101-b/play-26.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `6ad9b014881842e24a81` | `references/replay-scenes/101-b/play-29.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `dd48ab419c786638e958` | `references/replay-scenes/101-b/play-36.jpg` | [atlas-files-041.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-041.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `6fed51f8526f00c63e72` | `references/published-scenes/titan--puffer-stacks-3-2.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `eef4a08fb3f9d1cd7407` | `references/published-scenes/titan--puffer-stacks-3-3.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `54bdd5237dbcfbe5d353` | `references/production/095-puffer-stacks-3.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
