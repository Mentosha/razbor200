# Dojo Duel 2 · Titan Gaming

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№164 среди слотов, №171 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/titan/dojo-duel-2?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/titan/dojo-duel-2)

## Рисовка и читаемость · Контурная иллюстрация, Плоская заливка

*Серия кадров*

На тёмно-зелёной доске внешний силуэт жёлтой рыбы с загнутым хвостом заметно отличается от розового веера и угловатых букв. Вокруг поля золотистые стебли бамбука, выше тянутся рубленые ветви с редкими лепестками. Дальние горы разделены на лиловые плоскости под тёплым закатом.

[Кадры контрольного сеанса · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `357ca49d3d2dc8435924`

[Источник](https://titan.live.engine.io/dojo-duel-2/v23/)

## Символ VS внутри рамки додзё

*Справка*

На сетке 6×4 рамка выделяет область боя. VS раскрывается внутри неё и запускает дуэль. Разные условия бонусной игры могут изменять поведение рамки.

[Источник](https://studio.engine.io/insights/games/titan/dojo-duel-2?range=30d)

## Проверка для своего прототипа

*Гипотеза*

Проверь один VS внутри рамки и другой рядом с краем. Ещё до раскрытия игрок должен видеть, почему активировался конкретный символ.

[Источник](https://studio.engine.io/insights/games/titan/dojo-duel-2?range=30d)

## Публичный повтор максимального выигрыша · bonus1Battle

*Источник повтора*

На карточке Dojo Duel 2 кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 15032 в режиме bonus1Battle, клиент v23, версия математики 32. Кнопка вернула для этого исхода максимум 100 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://titan.live.stake-engine.com/dojo-duel-2/v23/?replay=true&game=019ed06e-4586-71fa-802a-1cba409d323d&version=32&mode=bonus1Battle&event=15032&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/dojo-duel-2/)

## Рост рамки задаёт разный маршрут двум бойцам

*Данные повтора*

Три позиции при покупке Bonus Battle открывают десять вращений. Первая сторона достигает второго уровня лестницы, получает два продления и заканчивает с рамкой шириной пять барабанов. Вторая достигает третьего уровня и получает три продления, в том числе последние +3 до 16. Её заключительная рамка охватывает все шесть барабанов. В последнем расчёте одной стороны по 16 линиям проходит ×20, у одной из линий другой стороны — ×25. По результату сравнения в общую выплату вошло по 50 000× с каждой стороны.

Итог раунда 15032 — 100 000× базовой ставки. Стоимость режима bonus1Battle в записи — 150× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019ed06e-4586-71fa-802a-1cba409d323d/32/bonus1Battle/15032)

[Источник](https://titan.live.stake-engine.com/dojo-duel-2/v23/?replay=true&game=019ed06e-4586-71fa-802a-1cba409d323d&version=32&mode=bonus1Battle&event=15032&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/dojo-duel-2/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `bonus1Battle`, версия математики 32, ID исхода 15032. В ответе Engine указан множитель выплаты 100000×. Множитель стоимости режима 150×. В списке состояния 8 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 2 | Запуск или шаг бонуса | `freeSpinTrigger` | назначено FS = 10, позиций в списке 3 |
| 3 | Запуск или шаг бонуса | `enterBonus` | — |
| 7 | Завершение расчёта | `wincap` | amount = 10000000 |
| 8 | Завершение расчёта | `finalWin` | amount = 10000000 |

По порядку первого появления типы событий шли так: `reveal` → `freeSpinTrigger` → `enterBonus` → `bonusBattle` → `battleResult` → `setWin` → `wincap` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=164`

[Читать последовательность · 8 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `5dcf37d40347d5f944d7`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `a1b9ce165349e3f65e1b`

[Открыть этот повтор в официальном клиенте](https://titan.live.stake-engine.com/dojo-duel-2/v23/?replay=true&game=019ed06e-4586-71fa-802a-1cba409d323d&version=32&mode=bonus1Battle&event=15032&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019ed06e-4586-71fa-802a-1cba409d323d/32/bonus1Battle/15032)

## Поле включено в панораму додзё · иллюстрация издателя

*Обложка*

В середине узкой полосы видны пять цветных игровых обозначений рядом с буквами и рыбами, слева — увеличенный золотой кои. Вокруг участка поля остаются крыши и цветущая растительность. По полосе нельзя восстановить полное число рядов или рабочий HUD.

[Опубликованная иллюстрация · Engine Insights · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `a2ecab607fe6d2c8ebae`

[Источник](https://studio.engine.io/api/asset/image/01a17bda-c108-7bda-b6b5-91237aa90553)

## Длинная полоса поединка остаётся над полем

*Иллюстрация в правилах*

На рисунке выбора две доски стоят одна за другой. У обеих непосредственно под суммой проходит тонкая линейка значков, а число бесплатных вращений отделено в правом краю верхней планки. На итоговой иллюстрации колонки поля исчезают и остаются горизонтальные полосы суммы и количества. Для собственного экрана сравнения проверь, узнаются ли две стороны после исчезновения досок.

[Две доски с верхней линейкой · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) · `2f33ff3de82faa7a8cdb`

[Планки с итогом · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) · `b74ea1d605f8c7b291b4`

[Источник](https://titan.live.engine.io/dojo-duel-2/v23/gamerules/gamerulesconfig.json)

## Девять режимов различены по третьей кнопке Battle

*Серия кадров*

В меню Dojo Duel 2 у четырёх модификаторов сверху жёлтая ACTIVATE. У четырёх именованных серий DUEL рядом с зелёной BUY есть фиолетовая BONUS BUY BATTLE, у Mystery осталась одна BUY. На снимке при балансе $1,000 и ставке $1 кнопки Ultimate Duel с ценой $2,000 бледнее соседних. Для своего меню проверь различимость доступности и способа покупки при уменьшении окна.

[41.98–42.11 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `354a0d09f4ebc9a6619a`

[Источник](https://titan.live.engine.io/dojo-duel-2/v23/)

## Четыре знака инь-ян повторяются на подтверждении Rising Duel

*Серия кадров*

Карточка Rising Duel за $300 показывает четыре BONUS, расположенных квадратом. Те же четыре знака и цена повторены на подтверждении. Здесь расшифровано, что серия даёт десять FS с закреплённым барабаном 1×4, а три символа запускают поединок и расширяют его. Экран остаётся на BACK / BUY. Само прохождение серии этот дубль не показывает.

[41.98–42.11 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `354a0d09f4ebc9a6619a`

[6.44–6.58 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `d6c938c6ff36d06f33f5`

[Источник](https://titan.live.engine.io/dojo-duel-2/v23/)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 35. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения.

[Кадр сеанса · 3.94–3.95 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `936deb4156ce76c8e548`

[Кадр сеанса · 13.47–13.67 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `441dc8f33c50f2af6860`

[Кадр сеанса · 16.44–16.52 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `77fc8068e5e7011c3313`

[Кадр сеанса · 18.81–19.03 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `334744126f394b2f4264`

[Кадр сеанса · 20.25–20.67 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `7c3f179f02c57ce3c110`

[Кадр сеанса · 22.59–22.64 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `4f89e29d1f10ff449495`

[После ввода спина · 0.28–0.73 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `3719e2c7436b51e7bff1`

[После ввода спина · 1.47–1.91 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `c0ac064e422cf6a035d2`

[После ввода спина · 3.22–3.70 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `f01abd1e1ede940e5cbc`

[После ввода спина · 5.98–6.19 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `357ca49d3d2dc8435924`

[Кадр сеанса · 32.47–32.66 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `7015fd4b380d73282609`

[Кадр сеанса · 35.06–35.47 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `e1305c9c54c376262dcb`

[Кадр сеанса · 36.09–36.27 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `6bc76e65a4cb66911e63`

[Кадр сеанса · 41.98–42.11 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `354a0d09f4ebc9a6619a`

[После подтверждения в демо · 0.50–0.58 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `3133e1a6bff7b652499c`

[После подтверждения в демо · 2.83–2.95 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `c562bac12df01d263d2a`

[После подтверждения в демо · 6.44–6.58 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `d6c938c6ff36d06f33f5`

[После подтверждения в демо · 9.34–9.53 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `c34a0644a53c73ad3629`

[После подтверждения в демо · 12.31–12.52 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `721f37db3320834d0bd6`

[После подтверждения в демо · 15.33–15.52 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `427a55ddd3c5453889f0`

[После подтверждения в демо · 18.84–19.02 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `0d3ecd197fbb5d3c147e`

[После подтверждения в демо · 22.41–22.66 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `d394075b16444a3ee901`

[После подтверждения в демо · 26.17–26.77 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `481b5e42e41051ecb452`

[После подтверждения в демо · 30.25–30.72 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `6458168119d7ec94ab86`

[После подтверждения в демо · 34.36–34.53 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `86aba46058058c9bd320`

[После подтверждения в демо · 37.92–38.02 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `d2b1962220c90af61bac`

[После подтверждения в демо · 42.00–42.11 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `59337014b66127a58edf`

[После подтверждения в демо · 45.70–45.81 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `4fdcd20799e9db38e421`

[После подтверждения в демо · 49.81–49.95 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `4742cd3709c5e3bdc1b7`

[После подтверждения в демо · 53.42–53.55 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `bc318c5acdc9ce377424`

[После подтверждения в демо · 56.88–56.95 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `e1b49e5217749aa19f8a`

[После подтверждения в демо · 61.00–61.14 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `9f4ea53eb81211d7a7b3`

[После подтверждения в демо · 64.56–64.72 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `cb1083162c3deb4dac7a`

[После подтверждения в демо · 68.27–68.34 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `8e36c930508e95309260`

[После подтверждения в демо · 72.28–72.45 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `4d8f1243b6d91b64e90c`

[Источник](https://titan.live.engine.io/dojo-duel-2/v23/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 6,5 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 5,4 с от начала аудиозаписи (-29,6 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 60–250 Гц (74% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/4090bde7445f00a81e08.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `f4439ec0f93292c3c0ab`

[Источник](https://titan.live.engine.io/dojo-duel-2/v23/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 1.355 с | `level_0.webm` | — |
| 1.356 с | `level_0.webm` | — |

[Источник](https://titan.live.engine.io/dojo-duel-2/v23/)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v23. Адрес ведёт к фиксированному исходу 15032 в режиме bonus1Battle. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. На экране выбора для этого просмотра выбрана левая доска. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 51 · `references/replay-scenes/171/Кадры.html`

[Окно повтора · 4,51 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `c37a0da3d4ad89fe104d`

[Окно повтора · 52,52 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `5cef2eaa9afcd66ff3a6`

[Окно повтора · 129,70 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `ad614d1c7ea5e95b1c6f`

[Окно повтора · 240,73 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `236c59d0d88dd9c88c5a`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/96438961f3dc414e027a.webm)

[Источник](https://titan.live.stake-engine.com/dojo-duel-2/v23/?replay=true&game=019ed06e-4586-71fa-802a-1cba409d323d&version=32&mode=bonus1Battle&event=15032&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Соперник выходит между двумя досками и остаётся на правом счётчике

*Кадры публичного повтора*

В памятке Dojo Duel 2 победа выбранного чемпиона активирует его множитель. Над двумя полями есть отдельные свободные вращения и шкалы 5×, 10×, 25×, 100×. После выбора в центре вспыхивает красный свет и крупно появляется Billy; позже его круглый портрет стоит у правого счётчика. Когда у левой стороны уже 8 FS, у правой ещё 9. Дай зрителю стоп-кадр после исчезновения большой фигуры и попроси показать экран соперника и оставшиеся ходы каждой стороны.

[Кадр повтора · 30,09 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `cec4f2cf68b55c4f5b74`

[Кадр повтора · 35,89 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `f6cf7d82f3d84a88444a`

[Кадр повтора · 41,36 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `e3f55b06de27546f66c1`

[Кадр повтора · 47,17 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `45e829948b530b8a0177`

[Кадр повтора · 66,17 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `10ca600c00f7df3af2ae`

[Источник](https://titan.live.stake-engine.com/dojo-duel-2/v23/?replay=true&game=019ed06e-4586-71fa-802a-1cba409d323d&version=32&mode=bonus1Battle&event=15032&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## За ширмой в левой доске разворачивается отдельный поединок

*Кадры публичного повтора*

Бумажная ширма с золотым инь-ян закрывает центральную часть одной доски. После открытия у белого бойца под ногами ×2, у чёрного ×3. Позже остался стоять чёрный с поднятым кулаком и ×3, над левой доской уже 40.50. В следующем поединке тот же силуэт стоит с ×6, а боковой счётчик правой доски показывает собственные 0.20. На последнем кадре у двух сторон ещё 4 и 6 FS. Когда на одной сцене два вида состязания, проверь, различает ли зритель победителя локальной схватки и текущий счёт между досками.

[Кадр повтора · 86,95 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `c86c8cb21c49057f205b`

[Кадр повтора · 91,70 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `4606c6161b7d876bf401`

[Кадр повтора · 106,55 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `8f78e6cd825683cd26b1`

[Кадр повтора · 153,58 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `020be188b1b9487f3168`

[Кадр повтора · 245,48 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `5c888cd16637066cd660`

[Источник](https://titan.live.stake-engine.com/dojo-duel-2/v23/?replay=true&game=019ed06e-4586-71fa-802a-1cba409d323d&version=32&mode=bonus1Battle&event=15032&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) · `5c888cd16637066cd660`

[Источник](https://titan.live.stake-engine.com/dojo-duel-2/v23/?replay=true&game=019ed06e-4586-71fa-802a-1cba409d323d&version=32&mode=bonus1Battle&event=15032&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 25, именованных клипов — 146. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| p1_fighter.skel · win1 · `Анимации.html#game=164&q=p1_fighter.skel+win1` | Длительность 1,33333 с | Метки 0,26667 с — `rumble` / 0,86667 с — `camera`. Кости `leg_L`, `shin_L`, `core`, `leg_R`. |
| transition-vs.skel · activate1 · `Анимации.html#game=164&q=transition-vs.skel+activate1` | Длительность 1 с | Метки 0,4 с — `transition`. Кости `door_l`, `door_r`, `yin_yang_center`, `rays`. |
| symbol-H2.skel · activate · `Анимации.html#game=164&q=symbol-H2.skel+activate` | Длительность 1 с | Кости `scroll`, `scrollUp`, `scrollDown`, `starGlowUp`. |
| background_0.skel · animation · `Анимации.html#game=164&q=background_0.skel+animation` | Длительность 30 с | Кости `pettle_move_4`, `pettle_rotate_4`, `pettle_move_5`, `pettle_rotate_5`. |
| win_popups.skel · big_in · `Анимации.html#game=164&q=win_popups.skel+big_in` | Длительность 0,8 с | Кости `plate 1`, `basis2`, `star_12`, `star_1_2`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=164`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

На базовом поле расположены рыбы, веера, буквы и фиолетовые монеты, фон со склонами продолжается за рамой. Маркировка Bonus Buy Battle находится рядом с логотипом.

У вводной карты VS есть подпись о расширении символов и дуэли. Карта с инь-ян отдельно объясняет вход по Bonus.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/dojo-duel-2/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/07/titan-gaming-dojo-duel-2-slot-game-preview.webp)

[Dojo Duel 2 · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `e79298047ac3597e5d60`

[Источник](https://bonustiime.com/slots/all-slots/dojo-duel-2/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/07/titan-gaming-dojo-duel-2-bonus-buy.webp)

[Dojo Duel 2 · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `72a943301d04517c261a`

[Источник](https://bonustiime.com/slots/all-slots/dojo-duel-2/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/07/titan-gaming-dojo-duel-2-intro-screen.webp)

[Dojo Duel 2 · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `631c7ce03fa6c9649ef7`

[Источник](https://bonustiime.com/slots/all-slots/dojo-duel-2/)

## Показатели Engine Insights

*Справка*

Оборот 2 880 290 USD · игроков 5 374 · ставок 766 158 · RTP 96.01% · дата релиза по данным Engine 2026-07-21.

[Источник](https://studio.engine.io/insights/games/titan/dojo-duel-2?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Серия кадров · Иллюстрация в правилах · Опубликованный кадр |
| Символы и их движение | Справка · Кадры публичного повтора |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора · Кадры публичного повтора |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Серия кадров · Кадры публичного повтора · Опубликованный кадр |
| Вход в бонус | Серия кадров · Кадры публичного повтора |
| Бонусная игра | Данные публичного повтора · Иллюстрация в правилах · Серия кадров · Кадры публичного повтора |
| Выход и зачисление | Иллюстрация в правилах · Кадры публичного повтора |
| Маскот и взаимодействия | Кадры публичного повтора |
| Задний план и эффекты | Отдельного разбора пока нет |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Запись демо · Журнал демо |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `0a67f6b9ff4fb2f937dd`

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `357ca49d3d2dc8435924` | `references/observed/171/spin-d.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `5dcf37d40347d5f944d7` | `references/replays/164.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `a1b9ce165349e3f65e1b` | `references/replays/164.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `a2ecab607fe6d2c8ebae` | `references/studio-media/171-0.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `2f33ff3de82faa7a8cdb` | `references/studio-media/rules-171-6.jpg` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `b74ea1d605f8c7b291b4` | `references/studio-media/rules-171-8.jpg` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `354a0d09f4ebc9a6619a` | `references/observed/171/buy-choice.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `d6c938c6ff36d06f33f5` | `references/observed/171/feature-3.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `936deb4156ce76c8e548` | `references/observed/171/launch-initial.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `441dc8f33c50f2af6860` | `references/observed/171/opening.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `77fc8068e5e7011c3313` | `references/observed/171/entry-1.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `334744126f394b2f4264` | `references/observed/171/entry-2.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `7c3f179f02c57ce3c110` | `references/observed/171/field.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `4f89e29d1f10ff449495` | `references/observed/171/idle-b.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `3719e2c7436b51e7bff1` | `references/observed/171/spin-a.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `c0ac064e422cf6a035d2` | `references/observed/171/spin-b.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `f01abd1e1ede940e5cbc` | `references/observed/171/spin-c.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `7015fd4b380d73282609` | `references/observed/171/action-a.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `e1305c9c54c376262dcb` | `references/observed/171/action-b.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `6bc76e65a4cb66911e63` | `references/observed/171/panel-1.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `3133e1a6bff7b652499c` | `references/observed/171/feature-1.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `c562bac12df01d263d2a` | `references/observed/171/feature-2.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `c34a0644a53c73ad3629` | `references/observed/171/feature-4.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `721f37db3320834d0bd6` | `references/observed/171/feature-5.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `427a55ddd3c5453889f0` | `references/observed/171/feature-6.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `0d3ecd197fbb5d3c147e` | `references/observed/171/feature-first.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `d394075b16444a3ee901` | `references/observed/171/feature-play-1.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `481b5e42e41051ecb452` | `references/observed/171/feature-play-2.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `6458168119d7ec94ab86` | `references/observed/171/feature-play-3.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `86aba46058058c9bd320` | `references/observed/171/feature-play-4.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `d2b1962220c90af61bac` | `references/observed/171/feature-play-5.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `59337014b66127a58edf` | `references/observed/171/feature-play-6.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `4fdcd20799e9db38e421` | `references/observed/171/feature-play-7.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `4742cd3709c5e3bdc1b7` | `references/observed/171/feature-play-8.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `bc318c5acdc9ce377424` | `references/observed/171/feature-play-9.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `e1b49e5217749aa19f8a` | `references/observed/171/feature-play-10.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `9f4ea53eb81211d7a7b3` | `references/observed/171/feature-play-11.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `cb1083162c3deb4dac7a` | `references/observed/171/feature-play-12.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `8e36c930508e95309260` | `references/observed/171/feature-play-13.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `4d8f1243b6d91b64e90c` | `references/observed/171/feature-play-14.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `4090bde7445f00a81e08` | `references/observed/171/spin.opus` | [4090bde7445f00a81e08.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/4090bde7445f00a81e08.opus) |
| `f4439ec0f93292c3c0ab` | `references/observed/171/audio-levels.png` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `c1301faa35a433a25c2f` | `references/replay-scenes/171/Кадры.html` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `c37a0da3d4ad89fe104d` | `references/replay-scenes/171/open-0.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `5cef2eaa9afcd66ff3a6` | `references/replay-scenes/171/play-5.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `ad614d1c7ea5e95b1c6f` | `references/replay-scenes/171/play-21.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `236c59d0d88dd9c88c5a` | `references/replay-scenes/171/play-43.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `96438961f3dc414e027a` | `references/replay-scenes/171/replay.webm` | [96438961f3dc414e027a.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/96438961f3dc414e027a.webm) |
| `cec4f2cf68b55c4f5b74` | `references/replay-scenes/171/play-1.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `f6cf7d82f3d84a88444a` | `references/replay-scenes/171/play-2.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `e3f55b06de27546f66c1` | `references/replay-scenes/171/play-3.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `45e829948b530b8a0177` | `references/replay-scenes/171/play-4.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `10ca600c00f7df3af2ae` | `references/replay-scenes/171/play-8.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `c86c8cb21c49057f205b` | `references/replay-scenes/171/play-12.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `4606c6161b7d876bf401` | `references/replay-scenes/171/play-13.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `8f78e6cd825683cd26b1` | `references/replay-scenes/171/play-16.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `020be188b1b9487f3168` | `references/replay-scenes/171/play-26.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `5c888cd16637066cd660` | `references/replay-scenes/171/play-44.jpg` | [atlas-files-045.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-045.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `e79298047ac3597e5d60` | `references/published-scenes/titan--dojo-duel-2-1.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `72a943301d04517c261a` | `references/published-scenes/titan--dojo-duel-2-2.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `631c7ce03fa6c9649ef7` | `references/published-scenes/titan--dojo-duel-2-3.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `0a67f6b9ff4fb2f937dd` | `references/production/164-dojo-duel-2.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
