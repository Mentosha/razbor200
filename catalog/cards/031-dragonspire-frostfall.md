# Dragonspire Frostfall · Paperclip Gaming

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№31 среди слотов, №32 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/paperclip/dragonspire-frostfall?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/paperclip/dragonspire-frostfall)

## Рисовка и читаемость · Контурная иллюстрация, Геометрическая графика

*Опубликованный кадр*

Горы составлены из крупных угловатых синих плоскостей. Лёд наверху и когти по углам превращают раму в силуэт дракона, а в поле более мелкие кристаллы отделены цветом и тёмной кромкой. Золотой контур у 100× сохраняет читаемость поверх голубой фигуры.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `dc34a2864831d9b1b873`

[Источник](https://bonustiime.com/slots/all-slots/dragonspire-frostfall/)

## Три источника силы дракона

*Справка*

На каскадной сетке 5×5 Dragon Wild получает ×2–×10, Frozen Wild остаётся на месте, а Dragon’s Call ставит увеличенного дракона с ×25–×100. Пороги шкалы 35, 40 и 45 дают соответственно 4, 5 и 6 FS. На бонусном спине возможны Wild, Clear и Freeze.

[Источник](https://studio.engine.io/insights/games/paperclip/dragonspire-frostfall?range=30d)

## Режимы и условия

*Справка*

Ante 3×, Dragon Bonus 100×, Dragon’s Call через Special 250× или Specialx 1 000×, Super 500× объединяет бонус и гарантированный Call.

[Источник](https://studio.engine.io/insights/games/paperclip/dragonspire-frostfall?range=30d)

## Как запустить Dragon’s Call и что собирает дракон

*Справка*

Две позиции подсвечиваются как усилители. Если в них оказался выигравший кластер, эффект применяется после завершения падений. В начале бонуса выделяются 13 позиций. Выигрыши на всех 13 вызывают дракона размером 2 × 2. Он спускается по полю и прибавляет множители замороженных wild на своём пути. Версия Dragon Super гарантирует этот вызов.

[Источник](https://paperclipgaming.com/games/dragonspire-frostfall)

## Проверка для своего прототипа

*Гипотеза*

До нового падения покажите контур замороженного wild и отличающийся размер вызванного дракона. Проверяйте эти два признака в одном кадре со шкалой фриспинов.

## Публичный повтор максимального выигрыша · BASE

*Источник повтора*

На карточке Dragonspire Frostfall кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 381346 в режиме BASE, клиент v10, версия математики 4. Кнопка вернула для этого исхода максимум 20 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://paperclip.live.stake-engine.com/dragonspire-frostfall/v10/?replay=true&game=019e38e6-e3b8-72ba-be6b-a55842abf14f&version=4&mode=BASE&event=381346&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/dragonspire-frostfall/)

## Замороженные wild сохраняют позиции до перехода в Super

*Данные повтора*

Вход происходит при значении бонусного счётчика 45 и даёт шесть вращений. До и во время этого перехода отдельно записаны появление wild и их заморозка. В первом таком действии закреплён один wild ×7. Позднее включается Super с множителем 100. Следующее раскрытие хранит три замороженных wild, показывает isSuper=true и ноль оставшихся вращений. Бонус заканчивается с totalSpins=6, а итог фиксируется на 20 000×.

Итог раунда 381346 — 20 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019e38e6-e3b8-72ba-be6b-a55842abf14f/4/BASE/381346)

[Источник](https://paperclip.live.stake-engine.com/dragonspire-frostfall/v10/?replay=true&game=019e38e6-e3b8-72ba-be6b-a55842abf14f&version=4&mode=BASE&event=381346&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/dragonspire-frostfall/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `BASE`, версия математики 4, ID исхода 381346. В ответе Engine указан множитель выплаты 20000×. Множитель стоимости режима 1×. В списке состояния 129 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 3 | Поле и особые события | `tumbleWin` | — |
| 19 | Завершение расчёта | `totalWin` | — |
| 20 | Запуск или шаг бонуса | `bonusEnter` | тип бонуса = bonus |
| 126 | Поле и особые события | `cumulativeTumbleWin` | — |
| 129 | Завершение расчёта | `finalWin` | — |

По порядку первого появления типы событий шли так: `s` → `reveal` → `tumbleWin` (44×) → `tumbleBoard` (48×) → `spawnWilds` (4×) → `freezeWilds` (4×) → `cumulativeTumbleWin` (8×) → `totalWin` (8×) → `bonusEnter` → `bonusReveal` (7×) → `superActivate` → `bonusExit` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=031`

[Читать последовательность · 129 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `ba91edd3d5718ae3a75c`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `41f058c8a2815bcd26b8`

[Открыть этот повтор в официальном клиенте](https://paperclip.live.stake-engine.com/dragonspire-frostfall/v10/?replay=true&game=019e38e6-e3b8-72ba-be6b-a55842abf14f&version=4&mode=BASE&event=381346&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019e38e6-e3b8-72ba-be6b-a55842abf14f/4/BASE/381346)

## Меню Dragon’s Call и покупки серии используют разные кнопки

*Серия кадров*

На опубликованном игровом экране все пять карт расположены в один ряд поверх тёмной горной сцены. Первая показывает кольцо 35/35, на Dragon’s Call X за $1 000 голубая полоска MINIMUM 25X. У первых трёх действий розовые кнопки Activate, у Dragon Bonus $100 и Dragon Super $500 жёлтые Buy. Отдельная нижняя панель показывает ставку $1. Текущий запуск дошёл до логотипа Paperclip.

[Источник](https://bonustiime.com/slots/all-slots/dragonspire-frostfall/)

## Маленькая доска сохраняет координаты особых клеток

*Серия кадров*

При включённом Extra Chance за $3 левая верхняя шкала показывает 0/35. Пока барабаны пусты, в четвёртой колонке светится W, в пятой X. После заполнения на этих местах появились лиловый камень и золотой клинок, но голубой контур остался. На маленькой сетке слева отдельно видны отметки W и X в соответствующих позициях. Касание режима подтверждается одновременно жёлтой DISABLE и подписью EXTRA CHANCE $3 внизу.

[Иллюстрация к наблюдению · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `b0ac42bdda4cdd769137`

[Иллюстрация к наблюдению · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `9b6bb0bef6723dd505a3`

[Иллюстрация к наблюдению · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `a69d8e386cb1f53f6e51`

[Источник](https://paperclip.live.engine.io/dragonspire-frostfall/v10/)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 18. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения.

[Кадр сеанса · 20.47–20.52 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `631b6e47dd53289d2c21`

[Кадр сеанса · 22.06–22.09 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `154c320734939ea1bbfa`

[Кадр сеанса · 23.62–23.66 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `2f20f7e049927971c6f0`

[Кадр сеанса · 25.19–25.20 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `f9bd90d194cad959a71e`

[Кадр сеанса · 26.75–26.78 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `88fa2ecc4e20f22ff904`

[Кадр сеанса · 28.31–28.34 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `85011bf3d22dc5761649`

[Кадр сеанса · 28.36–28.39 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `fc80000f7252543ee4d7`

[Кадр сеанса · 29.08–29.11 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `fd4a2f0d6a18bd4be7f8`

[После ввода спина · 0.28–0.33 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `bb7552d5b78ac1f741fd`

[После ввода спина · 1.06–1.09 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `9a429f80114607ee7327`

[После ввода спина · 2.34–2.38 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `4d05bce9e8ef3c99ee5c`

[После ввода спина · 3.95–3.98 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `11bc75e2e96f409a4367`

[Кадр сеанса · 33.66–33.69 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `17ca2e8f96dd404f9f53`

[Кадр сеанса · 36.09–36.12 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `1bba3320639c35f7be7c`

[Кадр сеанса · 36.69–36.73 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `53f543b279c0f2043454`

[Кадр сеанса · 37.38–37.39 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `faaf4192cde3d5192b98`

[Кадр сеанса · 38.05–38.08 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `36deb455631984db646e`

[Кадр сеанса · 38.72–38.77 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) · `fce450116c02de38804b`

[Источник](https://paperclip.live.engine.io/dragonspire-frostfall/v10/)

## Повторный сеанс · меню и сцены режима

*Запись демо*

Повторный запуск официального демо с отдельным демонстрационным балансом. Материалы относятся к этому сеансу. Большая часть захвата посвящена выбору режима и последующим состояниям.

[Видео повторного сеанса без звуковой дорожки](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/fcdc038bf1695335a6b3.webm)

[Звук спина из этой же версии](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/588f6b299cafbd9c884c.opus)

[Кадр повторного сеанса · 2.77–2.81 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `1e599dd549e56ed6aa73`

[Кадр повторного сеанса · 7.50–8.11 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `8b34ab391a7b4b9584fa`

[Кадр повторного сеанса · 11.00–11.69 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `b4a744e0e7cfc0e9b89a`

[Кадр повторного сеанса · 13.97–14.19 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `f64e851022a2bc84833f`

[Кадр повторного сеанса · 14.72–15.31 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `d2caf998d79cd0c89fb4`

[Кадр повторного сеанса · 16.98–17.19 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `b9d035403d96c839acaf`

[Кадр повторного сеанса · 20.50–20.77 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `340df6e1b20a56a4448d`

[Кадр повторного сеанса · 21.69–21.92 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `6e68e8b9e3661cd8c14e`

[Кадр повторного сеанса · 23.47–23.70 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `e78d9e094f1b507df820`

[Кадр повторного сеанса · 26.50–27.17 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `6a362c3070ba81c29b63`

[Кадр повторного сеанса · 28.81–28.97 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `40cb9e8f667a4a749f97`

[Кадр повторного сеанса · 33.70–34.22 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `e4740345f68b706a1f4b`

[Кадр повторного сеанса · 35.45–36.06 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `b0ac42bdda4cdd769137`

[Кадр повторного сеанса · 38.44–39.00 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `c832169582d84d5e1324`

[Кадр повторного сеанса · 41.31–41.44 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `463466887f2e2522ee78`

[Кадр повторного сеанса · 44.36–44.50 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `9b6bb0bef6723dd505a3`

[Кадр повторного сеанса · 47.22–47.39 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `04958ab9b07b101a47c2`

[Кадр повторного сеанса · 50.45–50.95 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `cd18a092d168f9fd79b4`

[Кадр повторного сеанса · 54.44–55.02 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) · `a69d8e386cb1f53f6e51`

[Источник](https://paperclip.live.engine.io/dragonspire-frostfall/v10/)

## Рисовка обложки

*Обложка*

Синий кристаллический дракон внутри золотой рамки

[Источник](https://studio.engine.io/api/asset/image/019e38e7-3556-7f0a-af48-d37c635d9d3d)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v10. Адрес ведёт к фиксированному исходу 381346 в режиме BASE. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 42 · `references/replay-scenes/032/Кадры.html`

[Окно повтора · 3,92 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `0984ea36ddfc29b64625`

[Окно повтора · 84,53 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `8b848896607ee1a7239a`

[Окно повтора · 173,00 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `47975dc38433238df581`

[Окно повтора · 262,09 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `e56c1c46675cb14ff95e`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/8e9df01244414c4e4e2d.webm)

[Источник](https://paperclip.live.stake-engine.com/dragonspire-frostfall/v10/?replay=true&game=019e38e6-e3b8-72ba-be6b-a55842abf14f&version=4&mode=BASE&event=381346&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Шкала льда и миниатюра повторяют положение событий

*Кадры публичного повтора*

Справа на поле светятся ледяные клетки, слева под круглым индикатором отдельная уменьшенная сетка. В её крайнем правом столбце отмечены снежинка и W. На исходном поле одновременно показаны две суммы — 0.20 за вертикаль красных камней и 0.70 над нижним рядом свитков. Затем круг меняется с 28/35 на 37/35, а WIN снизу — с $2.30 на $3.20.

[Кадр повтора · 64,94 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `54fa688f5d38b3baec10`

[Кадр повтора · 71,47 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `445937fa9f8dced36aeb`

[Кадр повтора · 90,48 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `c6d8744b15f84ab35f3c`

[Источник](https://paperclip.live.stake-engine.com/dragonspire-frostfall/v10/?replay=true&game=019e38e6-e3b8-72ba-be6b-a55842abf14f&version=4&mode=BASE&event=381346&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Дракон остаётся связан со своей ячейкой

*Кадры публичного повтора*

Два синих дракона выпирают за золотые рамки клеток. На них подписаны 5× и 6×, рядом розовым вынесено 48.00 поверх корон. Та же сумма ещё висит над освобождающимися столбцами, когда снизу уже обновился WIN. Разницу между значением множителя и суммой здесь передают и форма, и размещение.

[Кадр повтора · 90,48 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `c6d8744b15f84ab35f3c`

[Кадр повтора · 98,19 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `ab16e25f2aa863048413`

[Источник](https://paperclip.live.stake-engine.com/dragonspire-frostfall/v10/?replay=true&game=019e38e6-e3b8-72ba-be6b-a55842abf14f&version=4&mode=BASE&event=381346&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Шесть вращений зажигают метки в пещере

*Кадры публичного повтора*

Заставка Dragon Bonus показывает узор из драконьих голов и обещает дракона размером 2 × 2 за активацию всех позиций. В пещере этот же узор нанесён на тёмное поле и на мини-карту. Отдельные головы загораются белым, когда остальные остаются силуэтами. На этих кадрах видно пять, затем четыре оставшихся спина. Крупный дракон обозначен здесь как цель.

[Кадр повтора · 168,25 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `f9046a96e7e458a5cb57`

[Кадр повтора · 191,41 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `bd46f4adddc8f91efc10`

[Кадр повтора · 211,64 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `7b18fd80393bd4f5e4fa`

[Источник](https://paperclip.live.stake-engine.com/dragonspire-frostfall/v10/?replay=true&game=019e38e6-e3b8-72ba-be6b-a55842abf14f&version=4&mode=BASE&event=381346&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `7b18fd80393bd4f5e4fa`

[Источник](https://paperclip.live.stake-engine.com/dragonspire-frostfall/v10/?replay=true&game=019e38e6-e3b8-72ba-be6b-a55842abf14f&version=4&mode=BASE&event=381346&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 4, именованных клипов — 98. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| dsff_screens.skel · epicwin · `Анимации.html#game=031&q=dsff_screens.skel+epicwin` | Длительность 7,53333 с | Метки 0,13333 с — `big` / 1,63333 с — `super` / 3,23333 с — `mega` / 5,23333 с — `epic`. Кости `big_win_b_coin`, `big_win_coin_holder`, `big_win_f_coin`, `big_win_horn`. |
| dsff_reelhouse.skel · 27_super_multiplier · `Анимации.html#game=031&q=dsff_reelhouse.skel+27_super_multiplier` | Длительность 11,5 с | Метки 0,96667 с — `update_multiplier` / 1,43333 с — `update_multiplier` / 2,26667 с — `update_multiplier` / … / 9,66667 с — `shake`. Кости `circle_bar`, `circle_bar_dragon_glow`, `dragon's_call_text2`, `slot_meter_text`. |
| dsff_backgounds.skel · 0_base_enter · `Анимации.html#game=031&q=dsff_backgounds.skel+0_base_enter` | Длительность 0,33333 с | Кости `background_bonus_sun_light`, `background_normal_bird`, `background_normal_bird2`, `background_normal_bird4`. |
| dsff_symbols.skel · h1_land · `Анимации.html#game=031&q=dsff_symbols.skel+h1_land` | Длительность 0,5 с | Кости `high_symbol_crown`, `high_symbol_crown_1`, `high_symbol_crown_3d_cst`, `p3`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=031`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Голубой дракон и 100× перекрывают область размером в несколько клеток. Слева отдельно закреплён круг 0/35, на фигурной раме видны головы драконов.

Три карточки разделяют заполнение счётчика для Dragon Bonus, расширение дракона в Dragon’s Call и предел выигрыша.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/dragonspire-frostfall/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/06/paperclip-dragonspire-frostfall-slot-game-preview.webp)

[Dragonspire Frostfall · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `dc34a2864831d9b1b873`

[Источник](https://bonustiime.com/slots/all-slots/dragonspire-frostfall/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/06/paperclip-dragonspire-frostfall-bonus-buy.webp)

[Dragonspire Frostfall · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `d7d87a08228b6b0f48f2`

[Источник](https://bonustiime.com/slots/all-slots/dragonspire-frostfall/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/06/paperclip-dragonspire-frostfall-intro-screen.webp)

[Dragonspire Frostfall · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `96ed9af22f2080ed995b`

[Источник](https://bonustiime.com/slots/all-slots/dragonspire-frostfall/)

## Задний план и оформление поля · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `dsff_reelhouse.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/dragonspire-frostfall/v10/assets/index-DC4s7onY.js)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `dsff_symbols.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/dragonspire-frostfall/v10/assets/index-DC4s7onY.js)

## Звуки и музыка · карта клиента

*Настройки клиента*

Имена взяты из звуковой карты этой версии. Они позволяют найти дорожки остановки, расчёта или перехода. Синхронность с жестом и слышимая громкость требуют записи.

| Группа | Идентификаторы |
|---|---|
| Посадка и остановки | `p_reel_stop_0`, `p_reel_stop_1`, `p_reel_stop_2`, `p_reel_stop_3`, `p_reel_stop_4`, `p_reel_stop_5` |
| Выигрыш и счёт | `drfr_cluster_win_big`, `drfr_cluster_win_small`, `drfr_special_win`, `drfr_win_mult_0`, `drfr_win_mult_1`, `drfr_win_mult_2`, `drfr_win_mult_3`, `drfr_win_mult_4` |
| Бонус | `drfr_amb_bonus`, `drfr_bgm_bonus_l0`, `drfr_bgm_bonus_l1`, `drfr_bgm_bonus_l2`, `drfr_fs_intro_end`, `drfr_fs_intro_start` |
| scene | `drfr_bgm_base_l0`, `drfr_bgm_base_l1`, `drfr_bgm_base_l2`, `drfr_bgm_bonus_l0`, `drfr_bgm_bonus_l1`, `drfr_bgm_bonus_l2`, `drfr_bgm_fanfare` |
| mechanic | `drfr_dragon_transform_0`, `drfr_dragon_transform_1`, `drfr_dragon_transform_2`, `drfr_dragon_transform_3`, `drfr_dragon_transform_fixed` |

[Источник](https://paperclip.live.engine.io/dragonspire-frostfall/v10/assets/dsff_sounds.json)

## Скелетная анимация · длительности клипов

*Настройки клиента*

Риг `dsff_screens.skel`, версия формата Spine 4.3.01, костей: 215. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| 5fs | 0.000 с |
| 6fs | 0.000 с |
| bigwin | 1.500 с |
| bonus_intro | 58.933 с |
| bonus_outro | 0.600 с |
| epicwin | 7.533 с |
| maxwin | 10.300 с |
| megawin | 5.200 с |
| smallwin | 1.500 с |
| superwin | 3.233 с |
| total_win_end | 1.033 с |
| total_win_idle | 2.000 с |
| total_win_start | 1.400 с |

[Источник](https://paperclip.live.engine.io/dragonspire-frostfall/v10/assets/dsff_screens.skel)

## Символы, эффекты и движение · длительности клипов

*Настройки клиента*

Риг `dsff_symbols.skel`, версия формата Spine 4.3.01, костей: 240. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| dissolve | 0.833 с |
| h1_land | 0.500 с |
| h1_static | 1.333 с |
| h1_win | 0.667 с |
| h2_land | 0.400 с |
| h2_static | 0.000 с |
| h2_win | 0.667 с |
| h3_land | 0.400 с |
| h3_static | 0.000 с |
| h3_win | 0.667 с |
| h4_land | 0.400 с |
| h4_static | 0.000 с |
| h4_win | 0.667 с |
| l1_static | 0.000 с |
| l1_win | 0.800 с |
| l2_static | 0.000 с |
| l2_win | 0.800 с |
| l3_static | 0.000 с |
| l3_win | 0.800 с |
| l4_static | 0.000 с |
| l4_win | 0.800 с |
| wild_expanded | 0.000 с |
| wild_frozen_land | 0.533 с |
| wild_frozen_spawn | 1.300 с |
| wild_frozen_static | 2.000 с |
| wild_frozen_win | 1.600 с |
| wild_land | 0.533 с |
| wild_spawn | 1.233 с |
| wild_static | 2.000 с |
| wild_win | 1.467 с |

[Источник](https://paperclip.live.engine.io/dragonspire-frostfall/v10/assets/dsff_symbols.skel)

## Показатели Engine Insights

*Справка*

Оборот 15 274 178 USD · игроков 28 601 · ставок 13 209 486 · RTP 96.00% · дата релиза по данным Engine 2026-06-01.

[Источник](https://studio.engine.io/insights/games/paperclip/dragonspire-frostfall?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Опубликованный кадр · Настройки клиента |
| Символы и их движение | Данные повтора · Кадры публичного повтора · Настройки клиента |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка · Серия кадров · Запись демо · Опубликованный кадр |
| Вход в бонус | Отдельного разбора пока нет |
| Бонусная игра | Данные публичного повтора · Серия кадров |
| Выход и зачисление | Отдельного разбора пока нет |
| Маскот и взаимодействия | Отдельного разбора пока нет |
| Задний план и эффекты | Запись демо · Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `a8115c264654c291356b`

[Engine Insights](https://studio.engine.io/insights/games/paperclip/dragonspire-frostfall)

[Обложка издателя](https://studio.engine.io/api/asset/image/019e38e7-3556-7f0a-af48-d37c635d9d3d)

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `dc34a2864831d9b1b873` | `references/published-scenes/paperclip--dragonspire-frostfall-1.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `ba91edd3d5718ae3a75c` | `references/replays/031.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `41f058c8a2815bcd26b8` | `references/replays/031.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `b0ac42bdda4cdd769137` | `references/observed/032/repeat/buy-choice.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `9b6bb0bef6723dd505a3` | `references/observed/032/repeat/feature-3.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `a69d8e386cb1f53f6e51` | `references/observed/032/repeat/feature-6.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `631b6e47dd53289d2c21` | `references/observed/032/opening.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `154c320734939ea1bbfa` | `references/observed/032/entry-1.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `2f20f7e049927971c6f0` | `references/observed/032/entry-2.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `f9bd90d194cad959a71e` | `references/observed/032/entry-3.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `88fa2ecc4e20f22ff904` | `references/observed/032/entry-4.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `85011bf3d22dc5761649` | `references/observed/032/entry-5.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `fc80000f7252543ee4d7` | `references/observed/032/field.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `fd4a2f0d6a18bd4be7f8` | `references/observed/032/idle-b.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `bb7552d5b78ac1f741fd` | `references/observed/032/spin-a.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `9a429f80114607ee7327` | `references/observed/032/spin-b.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `4d05bce9e8ef3c99ee5c` | `references/observed/032/spin-c.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `11bc75e2e96f409a4367` | `references/observed/032/spin-d.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `17ca2e8f96dd404f9f53` | `references/observed/032/action-a.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `1bba3320639c35f7be7c` | `references/observed/032/action-b.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `53f543b279c0f2043454` | `references/observed/032/panel-1.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `faaf4192cde3d5192b98` | `references/observed/032/panel-2.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `36deb455631984db646e` | `references/observed/032/panel-3.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `fce450116c02de38804b` | `references/observed/032/panel-4.jpg` | [atlas-files-009.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-009.zip) |
| `fcdc038bf1695335a6b3` | `references/observed/032/repeat/demo.webm` | [fcdc038bf1695335a6b3.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/fcdc038bf1695335a6b3.webm) |
| `588f6b299cafbd9c884c` | `references/observed/032/repeat/spin.opus` | [588f6b299cafbd9c884c.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/588f6b299cafbd9c884c.opus) |
| `1e599dd549e56ed6aa73` | `references/observed/032/repeat/launch-initial.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `8b34ab391a7b4b9584fa` | `references/observed/032/repeat/opening.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `b4a744e0e7cfc0e9b89a` | `references/observed/032/repeat/entry-1.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `f64e851022a2bc84833f` | `references/observed/032/repeat/entry-2.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `d2caf998d79cd0c89fb4` | `references/observed/032/repeat/field.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `b9d035403d96c839acaf` | `references/observed/032/repeat/idle-b.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `340df6e1b20a56a4448d` | `references/observed/032/repeat/spin-a.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `6e68e8b9e3661cd8c14e` | `references/observed/032/repeat/spin-b.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `e78d9e094f1b507df820` | `references/observed/032/repeat/spin-c.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `6a362c3070ba81c29b63` | `references/observed/032/repeat/spin-d.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `40cb9e8f667a4a749f97` | `references/observed/032/repeat/controls-attempt.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `e4740345f68b706a1f4b` | `references/observed/032/repeat/panel-1.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `c832169582d84d5e1324` | `references/observed/032/repeat/feature-1.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `463466887f2e2522ee78` | `references/observed/032/repeat/feature-2.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `04958ab9b07b101a47c2` | `references/observed/032/repeat/feature-4.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `cd18a092d168f9fd79b4` | `references/observed/032/repeat/feature-5.jpg` | [atlas-files-010.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-010.zip) |
| `dc8290ffcc675f2c4bed` | `references/replay-scenes/032/Кадры.html` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `0984ea36ddfc29b64625` | `references/replay-scenes/032/open-0.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `8b848896607ee1a7239a` | `references/replay-scenes/032/play-7.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `47975dc38433238df581` | `references/replay-scenes/032/play-21.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `e56c1c46675cb14ff95e` | `references/replay-scenes/032/play-35.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `8e9df01244414c4e4e2d` | `references/replay-scenes/032/replay.webm` | [8e9df01244414c4e4e2d.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/8e9df01244414c4e4e2d.webm) |
| `54fa688f5d38b3baec10` | `references/replay-scenes/032/play-4.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `445937fa9f8dced36aeb` | `references/replay-scenes/032/play-5.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `c6d8744b15f84ab35f3c` | `references/replay-scenes/032/play-8.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `ab16e25f2aa863048413` | `references/replay-scenes/032/play-9.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `f9046a96e7e458a5cb57` | `references/replay-scenes/032/play-20.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `bd46f4adddc8f91efc10` | `references/replay-scenes/032/play-24.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `7b18fd80393bd4f5e4fa` | `references/replay-scenes/032/play-27.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `d7d87a08228b6b0f48f2` | `references/published-scenes/paperclip--dragonspire-frostfall-2.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `96ed9af22f2080ed995b` | `references/published-scenes/paperclip--dragonspire-frostfall-3.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `a8115c264654c291356b` | `references/production/031-dragonspire-frostfall.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
