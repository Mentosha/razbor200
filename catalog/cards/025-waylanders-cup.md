# Waylanders Cup · Valkyrie

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№25 среди слотов, №26 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/valkyrie/waylanders-cup?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/valkyrie/waylanders-cup)

## Рисовка и читаемость · Контурная иллюстрация, Объём и блики

*Опубликованный кадр*

Вместо нейтрального кабинета у поля стадион с красными трибунами. По краям стоят бородатый игрок в красной форме и большой шлем, а внутри встречаются бутсы, перчатки и судейский свисток. Чёрно-белая клетчатая полоса особенно хорошо видна среди небольших цветных предметов.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `c0cf6c587f1b6b5562ad`

[Источник](https://bonustiime.com/slots/all-slots/waylanders-cup/)

## Поле сохраняет историю матча

*Справка*

Кластеры от пяти на 7×7 удаляются по цепочке. Множители позиций удваиваются при повторной победе на них и переходят во фриспины. Три scatter открывают серию. Флаг разворачивается вниз в символ или wild, а футболист может добавить scatter ещё в базе.

[Источник](https://studio.engine.io/insights/games/valkyrie/waylanders-cup?range=30d)

## Режимы и условия

*Справка*

Ante 3×, Trickster Spin 75×, Bonus 1 (120×), Bonus 2 (500×), Fu Spin 1 000×, Penalty Spin 10 000×.

[Источник](https://studio.engine.io/insights/games/valkyrie/waylanders-cup?range=30d)

## Проверка для своего прототипа

*Гипотеза*

На первой бонусной раскладке оставьте подсветку клеток, усиленных в базе. При раскрытии флага покажите его нижнюю границу, чтобы было видно, какие позиции он затронул.

## Болельщик поднимает кружку и возвращает её без смены стойки · рендер рига

*Рендер рига*

В облике Argentina герой держит кружку двумя руками у груди. На 0,453 с она у бороды, с 0,707 до 0,987 с наклонена перед лицом, к 1,333 с обе руки вернулись в исходную позу. Стопы сохраняют опору. Такой жест можно помещать сбоку доски как фоновой эпизод и проверить, не закрывает ли кружка важную информацию в маленьком окне.

Публичная сборка v20, экспорт Spine 4.2.43, клип drink, облик Argentina. Шесть поз рассчитаны официальным spine-pixi-v8 4.2.74 при постоянном масштабе. Метки относятся к локальному времени клипа. Фактический запуск в игре проверяется по записи. [Атлас рига](https://valkyrie.live.engine.io/waylanders-cup/v20/assets/spines/character/character.atlas)

[Шесть поз · drink, облик Argentina · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `944eec05d74ea920240d`

[Источник](https://valkyrie.live.engine.io/waylanders-cup/v20/assets/spines/character/character.json)

## Публичный повтор максимального выигрыша · base

*Источник повтора*

На карточке Waylanders Cup кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 1759 в режиме base, клиент v20, версия математики 16. Кнопка вернула для этого исхода максимум 100 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://valkyrie.live.stake-engine.com/waylanders-cup/v20/?replay=true&game=019e83a3-0736-7c0e-8511-c48450d10bb9&version=16&mode=base&event=1759&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/waylanders-cup/)

## Mystery раскрывается на уже усиленной сетке

*Данные повтора*

Шесть позиций триггера дают 20 бесплатных вращений. Бонус отдельно задаёт сетку множителей, первый столбец начинается с двоек. После очередного усиления два mystery-символа получают собственные области расширения. Для первого журнал указывает пять позиций, и именно на этих местах следующим событием раскрывается H3. В позднем обновлении первого столбца отдельные клетки достигают ×64, после чего общий итог ограничен 100 000×.

Итог раунда 1759 — 100 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019e83a3-0736-7c0e-8511-c48450d10bb9/16/base/1759)

[Источник](https://valkyrie.live.stake-engine.com/waylanders-cup/v20/?replay=true&game=019e83a3-0736-7c0e-8511-c48450d10bb9&version=16&mode=base&event=1759&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/waylanders-cup/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `base`, версия математики 16, ID исхода 1759. В ответе Engine указан множитель выплаты 100000×. Множитель стоимости режима 1×. В списке состояния 207 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 3 | Поле и особые события | `tumbleInit` | — |
| 13 | Завершение расчёта | `setTotalWin` | amount = 310 |
| 14 | Запуск или шаг бонуса | `freeSpinTrigger` | назначено FS = 20, позиций в списке 6 |
| 198 | Поле и особые события | `tumbleDown` | — |
| 207 | Завершение расчёта | `finalWin` | amount = 10000000 |

По порядку первого появления типы событий шли так: `reveal` (18×) → `winInfo` (27×) → `tumbleInit` (26×) → `tumbleExplode` (26×) → `updateGrid` (26×) → `tumbleDown` (26×) → `setWin` (15×) → `setTotalWin` (18×) → `freeSpinTrigger` → `setGrid` → `updateFreeSpin` (17×) → `boostGrid` → `expandMystery` → `revealMystery` → `wincap` → `freeSpinEnd` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=025`

[Читать последовательность · 207 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `f37122135454c0f41d6f`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `12714d600f5d6594648b`

[Открыть этот повтор в официальном клиенте](https://valkyrie.live.stake-engine.com/waylanders-cup/v20/?replay=true&game=019e83a3-0736-7c0e-8511-c48450d10bb9&version=16&mode=base&event=1759&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019e83a3-0736-7c0e-8511-c48450d10bb9/16/base/1759)

## Мяч и кубок выполняют разные роли на стадионе

*Серия кадров*

В промежуточной раскладке видны мяч WILD, отдельный мяч ×5, золотой кубок S и длинная шашечная полоса. Пустые участки открывают трибуны сквозь затемнённые колонки. Персонаж с кружкой стоит снаружи слева, большая бочка — справа. На позднем кадре поле заполнено, в нижней панели уже написано SUPER BONUS $500 и есть крестик отмены. Этот кадр показывает выбранный режим перед следующим нажатием.

[2.28–2.34 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `38fe4bd31f6490e980ad`

[5.86–5.91 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `8ab35a3c794fb91f4a17`

[64.11–64.17 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `73fc48c02d4346345e40`

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 32. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 1 демораунда(ов).

[Кадр сеанса · 9.22–9.28 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `681fe311311369874dd4`

[Кадр сеанса · 11.59–11.66 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `722237a6ead0a98325b3`

[Кадр сеанса · 12.23–12.30 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `197036b64918aa84784b`

[Кадр сеанса · 13.97–14.05 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `4c20bcbfc110c7792540`

[Кадр сеанса · 14.72–15.23 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `1541f829b4c7af75edd2`

[После ввода спина · 1.09–1.19 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `6506b006659b25b163a9`

[После ввода спина · 2.28–2.34 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `38fe4bd31f6490e980ad`

[После ввода спина · 3.61–4.08 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `54acde2138f7b5379f1f`

[После ввода спина · 5.86–5.91 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `8ab35a3c794fb91f4a17`

[Кадр сеанса · 22.31–22.39 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `48c722c73e380977fedd`

[Кадр сеанса · 24.66–24.75 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `89b174a09b6c81222b35`

[После подтверждения в демо · 0.55–0.62 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `d9483d59e269c241ddb3`

[После подтверждения в демо · 2.33–2.41 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `885d473d30f2b140f969`

[После подтверждения в демо · 4.73–4.80 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `f53a62cbb42cf7b98a1f`

[После подтверждения в демо · 7.67–7.75 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `ff7fc8ce72b14d86f29b`

[После подтверждения в демо · 10.05–10.11 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `96e3f3084df2f6bfeab3`

[После подтверждения в демо · 13.02–13.09 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `41292b0c42e479be48fe`

[После подтверждения в демо · 17.17–17.23 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `ea114acdd6377c8d5306`

[После подтверждения в демо · 20.73–20.80 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `a79e0ecf1867f448c12c`

[После подтверждения в демо · 23.75–23.80 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `bd5c567fcf06579c6268`

[После подтверждения в демо · 27.27–27.33 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `a4ba07241788502b3915`

[После подтверждения в демо · 30.27–30.31 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `5eaa020fe088bab0756c`

[После подтверждения в демо · 33.80–33.88 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `9959528a784d38c82c59`

[После подтверждения в демо · 37.36–37.44 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `31e2994a8ed52ad4a960`

[После подтверждения в демо · 40.92–41.00 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `c01170e38facc28ae92c`

[После подтверждения в демо · 44.48–44.56 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `5c170f10ee52e7943f58`

[После подтверждения в демо · 48.05–48.11 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `31d94fa53811ec786237`

[После подтверждения в демо · 51.62–51.67 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `f6c9e7db28b5c3220b73`

[После подтверждения в демо · 54.58–54.64 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `e113cc100ee45a0723ae`

[После подтверждения в демо · 57.58–57.64 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `f8b2d8cb69d38400bd3d`

[После подтверждения в демо · 61.11–61.19 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `48f228df44048e957b5d`

[После подтверждения в демо · 64.11–64.17 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `73fc48c02d4346345e40`

[Источник](https://valkyrie.live.engine.io/waylanders-cup/v20/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `reveal` → `setTotalWin` → `finalWin`.

[Источник](https://valkyrie.live.engine.io/waylanders-cup/v20/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `7f4f0b5fac89d764a83a`

[Источник](https://valkyrie.live.engine.io/waylanders-cup/v20/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.035 с | `sounds.ogg` | sfx_btn_bet |
| 2.883 с | `sounds.ogg` | — |
| 3.479 с | `sounds.ogg` | — |
| 3.479 с | `sounds.ogg` | — |
| 3.480 с | `sounds.ogg` | sfx_scatter_land |
| 3.480 с | `sounds.ogg` | — |
| 3.480 с | `sounds.ogg` | — |
| 3.480 с | `sounds.ogg` | sfx_scatter_land |

[Источник](https://valkyrie.live.engine.io/waylanders-cup/v20/assets/audio/sounds.json)

## Рисовка обложки

*Обложка*

Бородатый герой в спортивном шарфе и шапке

[Источник](https://studio.engine.io/api/asset/image/019ecf92-034c-786d-b426-1f371195e056)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v20. Адрес ведёт к фиксированному исходу 1759 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 43 · `references/replay-scenes/026/Кадры.html`

[Окно повтора · 3,45 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `42670bc81d7140a11f93`

[Окно повтора · 78,09 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) · `5984da000e431fb9bfef`

[Окно повтора · 169,55 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) · `231b1125f27e33d243bc`

[Окно повтора · 254,45 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) · `f5699991474f627a2ade`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/30e62ee67834e6371979.webm)

[Источник](https://valkyrie.live.stake-engine.com/waylanders-cup/v20/?replay=true&game=019e83a3-0736-7c0e-8511-c48450d10bb9&version=16&mode=base&event=1759&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Кубки перед ночным матчем

*Кадры публичного повтора*

На дневном поле стоят шесть трофеев с буквой S и мяч 3×. MYTHIC BONUS объявляет 20 вращений на фоне сетки с воротами. Поле возвращается уже под ночным небом. Кот в шарфе с кружкой по-прежнему слева, табличка с перечнем выигравших символов по-прежнему на боку бочки справа.

[Кадр повтора · 46,16 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) · `2cd886b3aec9aaf01aa3`

[Кадр повтора · 52,56 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) · `de9921f49a763f31314f`

[Кадр повтора · 59,09 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) · `35f07b4c0b2698018289`

[Кадр повтора · 70,97 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) · `92bcfb71adeac28a3495`

[Источник](https://valkyrie.live.stake-engine.com/waylanders-cup/v20/?replay=true&game=019e83a3-0736-7c0e-8511-c48450d10bb9&version=16&mode=base&event=1759&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Что остаётся под свистками и бутсами

*Кадры публичного повтора*

На первом фриспине после исчезновения части рисунков на их местах видны пыль и серые таблички 2×. На третьем вращении поле на мгновение полностью освобождается от символов. На краях сетки видны серые 2× и 4×, ближе к центру — зелёные 8× и 16×. Следующий мяч WILD 3× выделен золотым свечением поверх этой карты.

[Кадр повтора · 70,97 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) · `92bcfb71adeac28a3495`

[Кадр повтора · 97,69 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `7a1db90a7ec47673f790`

[Кадр повтора · 103,62 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) · `2440f01bd715daba05d2`

[Источник](https://valkyrie.live.stake-engine.com/waylanders-cup/v20/?replay=true&game=019e83a3-0736-7c0e-8511-c48450d10bb9&version=16&mode=base&event=1759&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) · `f5699991474f627a2ade`

[Источник](https://valkyrie.live.stake-engine.com/waylanders-cup/v20/?replay=true&game=019e83a3-0736-7c0e-8511-c48450d10bb9&version=16&mode=base&event=1759&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 18, именованных клипов — 86. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| intro.json · intro · `Анимации.html#game=025&q=intro.json+intro` | Последний ключ 1 с | Кости `ball`, `free_spins_txt`, `fs_amount`, `inro_txt`. |
| retrigger.json · intro · `Анимации.html#game=025&q=retrigger.json+intro` | Последний ключ 1 с | Кости `ball`, `free_spins_txt`, `fs_amount`, `inro_txt`. |
| scatter.json · win · `Анимации.html#game=025&q=scatter.json+win` | Последний ключ 1 с | Кости `control`, `lightsweep`, `scatter_main`, `sparkle`. |
| popups.json · big_intro · `Анимации.html#game=025&q=popups.json+big_intro` | Последний ключ 1,16667 с | Кости `BIG WIN`, `BIG WIN FLAG`, `BIG WIN FLAG6`, `BIG WIN Ray 1`. |
| character.json · drink · `Анимации.html#game=025&q=character.json+drink` | Последний ключ 1,3333 с | Кости `hip`, `chest`, `l_shoulder`, `r_shoulder`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=025`

## Записи игровых трансляций

*Ссылка на запись*

Отдельные ролики в подборке Valkyrie Studio. У каждого есть собственная страница просмотра. Время в подписи относится ко всему фрагменту трансляции.

[Эпизод 1 · tokyogambling · 60 с](https://cliprally.com/clips/5ebb7880-1ab8-41a8-bde6-ea22f60ed535)

[Эпизод 2 · tokyogambling · 60 с](https://cliprally.com/clips/c6ab5746-498d-499f-aa31-4a0267450677)

[Источник](https://cliprally.com/games/waylanders-cup)

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

По одному из центральных барабанов проходит чёрно-белая клетчатая полоса. Рядом стоят WILD и множитель 5×. Судья и барабан вынесены по сторонам поля.

Penalty Spin выделен в верхнем ряду покупок своей картинкой. Обычная и усиленная покупки бонуса находятся ниже.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/waylanders-cup/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/06/valkyrie-waylanders-cup-slot-game-preview.webp)

[Waylanders Cup · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `c0cf6c587f1b6b5562ad`

[Источник](https://bonustiime.com/slots/all-slots/waylanders-cup/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/06/valkyrie-waylanders-cup-bonus-buy.webp)

[Waylanders Cup · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `a2b4687c26cbafd84b3c`

[Источник](https://bonustiime.com/slots/all-slots/waylanders-cup/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/06/valkyrie-waylanders-cup-intro-screen.webp)

[Waylanders Cup · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `51514414106ff0c7eb2e`

[Источник](https://bonustiime.com/slots/all-slots/waylanders-cup/)

## Маскот и его реакции · character.json

*Настройки клиента*

В риге `character.json` 112 костей. Клипы в этой сборке: `drink`, `idle`, `wave_end`, `wave_loop`, `wave_start`. Последний ключ в файле: drink — 1.3333 с, idle — 2 с, wave_end — 1 с, wave_loop — 1.3333 с, wave_start — 1 с.

[Источник](https://valkyrie.live.engine.io/waylanders-cup/v20/assets/spines/character/character.json)

## Символы, эффекты и движение · expanding_wild.json

*Настройки клиента*

В риге `expanding_wild.json` 14 костей. Клипы в этой сборке: `expandind_x2`, `expandind_x3`, `expandind_x4`, `expandind_x5`, `expandind_x6`, `expandind_x7`, `expandind_x7_old`, `vanish_x1`, `vanish_x2`, `vanish_x3`, `vanish_x4`, `vanish_x5`, `vanish_x6`, `vanish_x7`, `win_x1`, `win_x2`, `win_x3`, `win_x4`, `win_x5`, `win_x6`, `win_x7`. Последний ключ в файле: expandind_x2 — 0.733333 с, expandind_x3 — 0.733333 с, expandind_x4 — 0.733333 с, expandind_x5 — 0.733333 с, expandind_x6 — 0.733333 с, expandind_x7 — 0.733333 с, expandind_x7_old — 0.733333 с, vanish_x1 — 1 с, vanish_x2 — 1 с, vanish_x3 — 1 с, vanish_x4 — 1 с, vanish_x5 — 1 с, vanish_x6 — 1 с, vanish_x7 — 1 с, win_x1 — 1 с, win_x2 — 1 с, win_x3 — 1 с, win_x4 — 1 с, win_x5 — 1 с, win_x6 — 1 с, win_x7 — 1 с.

[Источник](https://valkyrie.live.engine.io/waylanders-cup/v20/assets/spines/symbols/special/expanding_wild.json)

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `scatter.atlas`, `scatter.json`, `transition.atlas`, `transition.json`, `intro.atlas`, `intro.json`, `retrigger.atlas`, `retrigger.json`, `outro.atlas`, `outro.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/waylanders-cup/v20/)

## Маскот и его реакции · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `character.atlas`, `character.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/waylanders-cup/v20/)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `symbols.json`, `symbols.atlas`, `shoe.json`, `gloves.json`, `beer.json`, `jersey.json`, `jersey_2.json`, `whistle_green.json`, `whistle_blue.json`, `whistle_magenta.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://valkyrie.live.engine.io/waylanders-cup/v20/)

## Звуки и музыка · карта клиента

*Настройки клиента*

Имена взяты из звуковой карты этой версии. Они позволяют найти дорожки остановки, расчёта или перехода. Синхронность с жестом и слышимая громкость требуют записи.

| Группа | Идентификаторы |
|---|---|
| Посадка и остановки | `sfx_reelstop`, `sfx_reelstop_02`, `sfx_scatter_land` |
| Выигрыш и счёт | `sfx_countup_loop`, `sfx_popup_big_win`, `sfx_popup_insane_win`, `sfx_popup_max_win`, `sfx_popup_meg_win`, `sfx_popup_nice_win`, `sfx_scatter_win`, `sfx_wild_win` |
| Бонус | `bgm_bonus` |
| scene | `bgm_base`, `bgm_bonus`, `sfx_transition` |
| mechanic | `sfx_multi_x2_hit`, `sfx_multi_x3_hit`, `sfx_multi_x5_hit` |

[Источник](https://valkyrie.live.engine.io/waylanders-cup/v20/assets/audio/sounds.json)

## Показатели Engine Insights

*Справка*

Оборот 17 783 967 USD · игроков 9 997 · ставок 5 402 701 · RTP 96.70% · дата релиза по данным Engine 2026-06-17.

[Источник](https://studio.engine.io/insights/games/valkyrie/waylanders-cup?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Опубликованный кадр · Справка · Рендер рига |
| Символы и их движение | Рендер рига · Настройки клиента |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора · Журнал демо |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка · Опубликованный кадр |
| Вход в бонус | Настройки клиента |
| Бонусная игра | Данные публичного повтора · Настройки клиента |
| Выход и зачисление | Рендер рига · Настройки клиента |
| Маскот и взаимодействия | Рендер рига · Настройки клиента |
| Задний план и эффекты | Рендер рига · Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Журнал демо · Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `008ffad2fa8c95384047`

[Engine Insights](https://studio.engine.io/insights/games/valkyrie/waylanders-cup)

[Обложка издателя](https://studio.engine.io/api/asset/image/019ecf92-034c-786d-b426-1f371195e056)

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `c0cf6c587f1b6b5562ad` | `references/published-scenes/valkyrie--waylanders-cup-1.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `944eec05d74ea920240d` | `references/rig-previews/valkyrie--waylanders-cup.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `f37122135454c0f41d6f` | `references/replays/025.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `12714d600f5d6594648b` | `references/replays/025.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `38fe4bd31f6490e980ad` | `references/observed/026/spin-b.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `8ab35a3c794fb91f4a17` | `references/observed/026/spin-d.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `73fc48c02d4346345e40` | `references/observed/026/feature-play-14.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `681fe311311369874dd4` | `references/observed/026/opening.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `722237a6ead0a98325b3` | `references/observed/026/entry-1.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `197036b64918aa84784b` | `references/observed/026/field.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `4c20bcbfc110c7792540` | `references/observed/026/idle-b.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `1541f829b4c7af75edd2` | `references/observed/026/scene-hover.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `6506b006659b25b163a9` | `references/observed/026/spin-a.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `54acde2138f7b5379f1f` | `references/observed/026/spin-c.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `48c722c73e380977fedd` | `references/observed/026/panel-1.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `89b174a09b6c81222b35` | `references/observed/026/buy-choice.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `d9483d59e269c241ddb3` | `references/observed/026/feature-1.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `885d473d30f2b140f969` | `references/observed/026/feature-2.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `f53a62cbb42cf7b98a1f` | `references/observed/026/feature-3.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `ff7fc8ce72b14d86f29b` | `references/observed/026/feature-4.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `96e3f3084df2f6bfeab3` | `references/observed/026/feature-5.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `41292b0c42e479be48fe` | `references/observed/026/feature-6.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `ea114acdd6377c8d5306` | `references/observed/026/feature-first.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `a79e0ecf1867f448c12c` | `references/observed/026/feature-play-1.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `bd5c567fcf06579c6268` | `references/observed/026/feature-play-2.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `a4ba07241788502b3915` | `references/observed/026/feature-play-3.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `5eaa020fe088bab0756c` | `references/observed/026/feature-play-4.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `9959528a784d38c82c59` | `references/observed/026/feature-play-5.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `31e2994a8ed52ad4a960` | `references/observed/026/feature-play-6.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `c01170e38facc28ae92c` | `references/observed/026/feature-play-7.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `5c170f10ee52e7943f58` | `references/observed/026/feature-play-8.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `31d94fa53811ec786237` | `references/observed/026/feature-play-9.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `f6c9e7db28b5c3220b73` | `references/observed/026/feature-play-10.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `e113cc100ee45a0723ae` | `references/observed/026/feature-play-11.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `f8b2d8cb69d38400bd3d` | `references/observed/026/feature-play-12.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `48f228df44048e957b5d` | `references/observed/026/feature-play-13.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `7f4f0b5fac89d764a83a` | `references/observed/026/spin-sequence.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `0805800e833d2f574dd4` | `references/replay-scenes/026/Кадры.html` | [atlas-files-036.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) |
| `42670bc81d7140a11f93` | `references/replay-scenes/026/open-0.jpg` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `5984da000e431fb9bfef` | `references/replay-scenes/026/play-7.jpg` | [atlas-files-036.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) |
| `231b1125f27e33d243bc` | `references/replay-scenes/026/play-22.jpg` | [atlas-files-036.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) |
| `f5699991474f627a2ade` | `references/replay-scenes/026/play-36.jpg` | [atlas-files-036.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) |
| `30e62ee67834e6371979` | `references/replay-scenes/026/replay.webm` | [30e62ee67834e6371979.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/30e62ee67834e6371979.webm) |
| `2cd886b3aec9aaf01aa3` | `references/replay-scenes/026/play-2.jpg` | [atlas-files-036.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) |
| `de9921f49a763f31314f` | `references/replay-scenes/026/play-3.jpg` | [atlas-files-036.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) |
| `35f07b4c0b2698018289` | `references/replay-scenes/026/play-4.jpg` | [atlas-files-036.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) |
| `92bcfb71adeac28a3495` | `references/replay-scenes/026/play-6.jpg` | [atlas-files-036.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-036.zip) |
| `7a1db90a7ec47673f790` | `references/replay-scenes/026/play-10.jpg` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `2440f01bd715daba05d2` | `references/replay-scenes/026/play-11.jpg` | [atlas-files-035.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-035.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `a2b4687c26cbafd84b3c` | `references/published-scenes/valkyrie--waylanders-cup-2.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `51514414106ff0c7eb2e` | `references/published-scenes/valkyrie--waylanders-cup-3.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `008ffad2fa8c95384047` | `references/production/025-waylanders-cup.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
