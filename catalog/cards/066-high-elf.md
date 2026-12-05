# High Elf · Valkyrie

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№66 среди слотов, №71 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/valkyrie/high-elf?range=30d) · [Демо](https://valkyriestudio.gg/game/high-elf)

## Рисовка и читаемость · Живописный фон, Портретная иллюстрация

*Опубликованный кадр*

В High Elf рыжее небо переходит в жёлто-зелёные холмы, в траве видны отдельные ромашки и грибы. На этом светлом фоне тёмная фигура героини легко читается слева. Её портрет повторён внутри доски, где яркие листья и белёсая чаша WILD заметнее тёмно-красного дерева.

[Игровое поле · опубликованный экран · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `ebbd4d522352b440f5a8`

[Источник](https://bonustiime.com/slots/all-slots/high-elf/)

## Два scatter уже меняют всё поле

*Справка*

На 5×3 и 13 линиях платят три одинаковых слева. Два scatter ставят по wild на каждый барабан. Три дают 10 FS с липкими wild. Wild на всех барабанах добавляют пять спинов. Один Super Scatter запускает Super с двумя случайными wild, два дают Legendary.

[Источник](https://studio.engine.io/insights/games/valkyrie/high-elf?range=30d)

## Режимы и условия

*Справка*

Ante 3×, Super Ante 10×, Bonus 100×, Mystery Spins и Super Bonus по 500×.

[Источник](https://studio.engine.io/insights/games/valkyrie/high-elf?range=30d)

## Проверка для своего прототипа

*Гипотеза*

Для двух scatter покажите появление пяти wild как завершённое самостоятельное событие. В случае бонуса дополните это подтверждением числа FS, чтобы похожие посадки имели разные окончания.

## Публичный повтор максимального выигрыша · base

*Источник повтора*

На карточке High Elf кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 1630 в режиме base, клиент v7, версия математики 11. Кнопка вернула для этого исхода максимум 42 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://valkyrie.live.stake-engine.com/high-elf/v7/?replay=true&game=019fdd61-c528-79ee-afe0-edcbdb964239&version=11&mode=base&event=1630&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/high-elf/)

## Обычный скаттер улучшается, а Wild сохраняются и усиливаются

*Данные повтора*

Перед входом добавляются скаттеры и один из них превращается в SS. Три позиции открывают десять вращений freegame4. Бонус сначала фиксирует пять Wild, затем отдельно закрепляет новые и меняет множители уже помеченных позиций. Например, после первого такого закрепления сразу два Wild получают новое значение. Одно продление поднимает число назначенных вращений до 15. При проверке интерфейса стоит различать появление Wild и изменение значения на уже занятой клетке.

Итог раунда 1630 — 42 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019fdd61-c528-79ee-afe0-edcbdb964239/11/base/1630)

[Источник](https://valkyrie.live.stake-engine.com/high-elf/v7/?replay=true&game=019fdd61-c528-79ee-afe0-edcbdb964239&version=11&mode=base&event=1630&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/high-elf/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `base`, версия математики 11, ID исхода 1630. В ответе Engine указан множитель выплаты 42000×. Множитель стоимости режима 1×. В списке состояния 79 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 3 | Завершение расчёта | `setTotalWin` | amount = 0 |
| 4 | Поле и особые события | `upgradeScatter` | — |
| 5 | Запуск или шаг бонуса | `freeSpinTrigger` | назначено FS = 10, позиций в списке 3 |
| 14 | Продление | `retrigger` | назначено FS = 15 |
| 79 | Завершение расчёта | `finalWin` | amount = 4200000 |

По порядку первого появления типы событий шли так: `reveal` (13×) → `spawnScatter` → `setTotalWin` (13×) → `upgradeScatter` → `freeSpinTrigger` → `bonusLockWilds` → `updateFreeSpin` (12×) → `lockWilds` (5×) → `setWildMulti` (5×) → `winInfo` (12×) → `setWin` (11×) → `retrigger` → `wincap` → `freeSpinEnd` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=066`

[Читать последовательность · 79 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `58e8cd7cba2cc9f8dfcf`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `9b58fff39108b09737be`

[Открыть этот повтор в официальном клиенте](https://valkyrie.live.stake-engine.com/high-elf/v7/?replay=true&game=019fdd61-c528-79ee-afe0-edcbdb964239&version=11&mode=base&event=1630&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019fdd61-c528-79ee-afe0-edcbdb964239/11/base/1630)

## На одной ставке зелёный и красный лист раскрываются в двух ценовых рядах

*Серия кадров*

В опубликованном меню при ставке $1 отдельный зелёный лист с плюсом обозначает Bonus Enhancer за $3, красный с плюсом — Super Bonus Enhancer за $10. На нижнем ряду группа из трёх зелёных листьев означает Bonus Buy за $100, группа с красным в центре — Super Bonus Buy за $500. На всех четырёх кнопках одно слово ACTIVATE, верхний ряд фиолетовый, нижний золотой. Пятый вариант Mystery Spin показывает проценты прямо на четырёх миниатюрах.

[Источник](https://bonustiime.com/slots/all-slots/high-elf/)

## При покупке десятки вращений поляна переходит из дня в ночь

*Серия кадров*

После покупки Bonus за $100 три зелёных листа на дневном поле сменяются аркой с котлом и надписью YOU WON 10 FREE SPINS. После продолжения эльфийка и дом остаются на тех же сторонах, но теперь лес синий, окна горят жёлтым, а в HUD появился счётчик FREE SPINS. На позднем кадре 9/10 одновременно видны один котёл WILD слева вверху и ещё два внизу; в строке выигрыша $3.70. Отдельная сцена объявления награды заканчивается прежде, чем начинается ночная игра.

[76.22–76.75 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `c769bac90420be9edfac`

[6.42–6.55 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `8b169a987a8d7274935d`

[15.89–16.50 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `4d39ba2ff4acaa8d8d66`

[21.20–21.30 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `a4ef73e35340492c83c9`

[51.50–51.66 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `8bea90871654d22828ed`

[74.64–74.80 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `6076fb849173bfb601e4`

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 50. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 5 демораунда(ов).

[Кадр сеанса · 7.66–7.67 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `5d8c05d748d26ca77b35`

[Кадр сеанса · 14.36–14.45 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `386d5b32c3fd788603da`

[Кадр сеанса · 16.73–16.91 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `8944da89cb82be9e0913`

[Кадр сеанса · 19.70–19.86 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `1a76107e1c1122ec1b98`

[Кадр сеанса · 22.69–22.78 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `cfdebe1a5d7193377ec3`

[Кадр сеанса · 25.64–25.78 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `1b72132c2a123963f171`

[Кадр сеанса · 28.62–28.77 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `faad389961ac19d87eed`

[Кадр сеанса · 30.98–31.12 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `1b4bd6998478c1e1e8ab`

[Кадр сеанса · 32.28–32.38 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `8fe56761728812bd14dd`

[Кадр сеанса · 34.55–34.69 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `35045d21bbf78a0bddae`

[После ввода спина · 1.05–1.20 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `e5d0ffe7cbb1e526807a`

[После ввода спина · 2.27–2.44 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `0eb3e0623363d99e11fe`

[После ввода спина · 4.02–4.16 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `a2eb8caccc65f2d29096`

[После ввода спина · 6.39–6.52 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `9f819f8023f024d5274b`

[Кадр сеанса · 44.64–44.77 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `877dd91d6d8f0310f2dc`

[Кадр сеанса · 45.84–45.98 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `7971c2f2aa0c25c79a26`

[Кадр сеанса · 47.66–47.77 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `d1846c27e3b56c889b69`

[Кадр сеанса · 49.98–50.11 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `a940bf230b93b3a1d904`

[Кадр сеанса · 51.77–51.92 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `1abeb90213e91cd58d62`

[Кадр сеанса · 52.97–53.08 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `3c79705c7840fe7815e2`

[Кадр сеанса · 54.73–54.86 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `765c604d67fbf76d8618`

[Кадр сеанса · 57.11–57.27 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `edad951e6dd84db5af2b`

[Кадр сеанса · 58.38–58.47 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `adffe24fcd77accaa750`

[Кадр сеанса · 59.48–59.64 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `ba1cd0bfe5f2a3c23da5`

[Кадр сеанса · 61.30–61.42 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `3f61eceb4a14dc4051f3`

[Кадр сеанса · 63.64–63.80 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `490352cc4a5d75b93ee5`

[Кадр сеанса · 64.83–64.92 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `c9c888681d5b85ea8fed`

[Кадр сеанса · 72.03–72.16 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `4c03aa3c34906ad773b7`

[Кадр сеанса · 76.22–76.75 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `c769bac90420be9edfac`

[После подтверждения в демо · 0.52–1.11 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `d3587fb710a2915ae34e`

[После подтверждения в демо · 2.98–3.55 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `f7cd91ef22a28519e227`

[После подтверждения в демо · 6.42–6.55 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `8b169a987a8d7274935d`

[После подтверждения в демо · 9.33–9.48 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `bc7325015375cbda4942`

[После подтверждения в демо · 12.36–12.45 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `39e8790de4a8d907cca1`

[После подтверждения в демо · 15.89–16.50 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `4d39ba2ff4acaa8d8d66`

[После подтверждения в демо · 21.20–21.30 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `a4ef73e35340492c83c9`

[После подтверждения в демо · 24.83–25.38 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `84bb2bed341f036f5be1`

[После подтверждения в демо · 28.95–29.09 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `3844aaca0c5983830f48`

[После подтверждения в демо · 32.56–33.08 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `87b9abb0f01133d6ffb7`

[После подтверждения в демо · 36.66–36.77 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `6be7222edbd179e86f64`

[После подтверждения в демо · 40.30–40.84 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `a5c6135fcf8792845ff6`

[После подтверждения в демо · 43.84–44.38 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `12d0e1f0f9e65915a1db`

[После подтверждения в демо · 47.92–48.06 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `72f6bac596e0c8cf2e9e`

[После подтверждения в демо · 51.50–51.66 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `8bea90871654d22828ed`

[После подтверждения в демо · 55.12–55.64 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `cd712e5fcc6c6b76673f`

[После подтверждения в демо · 59.23–59.81 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `f3dab464b057e778f8d8`

[После подтверждения в демо · 63.36–63.50 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `1e6ff34e37c8a9ea6df6`

[После подтверждения в демо · 67.00–67.09 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `9866ad6514db58dd61d5`

[После подтверждения в демо · 70.58–71.08 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `f5599398b4d527f5e644`

[После подтверждения в демо · 74.64–74.80 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `6076fb849173bfb601e4`

[Источник](https://valkyrie.live.engine.io/high-elf/v7/)

## Компоновка интерфейса при смене ориентации

*Серия кадров*

В завершение того же демосеанса окно браузера последовательно изменено до 390×844 и 844×390. Кадры позволяют сравнить область поля, размер кнопок и положение панели в состоянии, в котором находилась игра. Ввод с сенсорного экрана в этом сеансе не проверялся.

[Портретное окно · 390×844 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `5631696a935040612773`

[Альбомное окно · 844×390 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `a97f75b8ff05607f67ac`

[Источник](https://valkyrie.live.engine.io/high-elf/v7/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `reveal` → `setTotalWin` → `finalWin`.
- Ответ 2, нулевая выплата. `reveal` → `setTotalWin` → `finalWin`.
- Ответ 3, нулевая выплата. `reveal` → `setTotalWin` → `finalWin`.
- Ответ 4, нулевая выплата. `reveal` → `setTotalWin` → `finalWin`.
- Ответ 5, есть выплата. `reveal` (11×) → `setTotalWin` (11×) → `freeSpinTrigger` → `updateFreeSpin` (10×) → `lockWilds` (3×) → `setWildMulti` (3×) → `winInfo` (6×) → `setWin` (6×) → `freeSpinEnd` → `finalWin`.

[Источник](https://valkyrie.live.engine.io/high-elf/v7/)

## Движение до ввода · сравнение кадров

*Серия кадров*

От окончания первого захвата до начала второго прошло 2,17 с. При делении экрана на девять зон больше всего изменившихся пикселей оказалось слева посередине. Изменения выше порога затронули около 2,3% уменьшенного кадра. Слева и посередине показаны исходные состояния, справа изменения выделены тёплым цветом. Между захватами не подавалась команда спина, наведения или нажатия. Причину движения можно уточнить по видео.

[Два состояния до спина и карта различий · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `2705bd905dffecac0f6b`

[Источник](https://valkyrie.live.engine.io/high-elf/v7/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `76fef0d68ba01acc512c`

[Источник](https://valkyrie.live.engine.io/high-elf/v7/)

## Базовый спин 2 без выплаты · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Базовый спин 2 без выплаты · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `3f8723371b1b1a2c5115`

[Источник](https://valkyrie.live.engine.io/high-elf/v7/)

## Базовый спин 3 без выплаты · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Базовый спин 3 без выплаты · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `1528814a64a5872a0994`

[Источник](https://valkyrie.live.engine.io/high-elf/v7/)

## Базовый спин 4 без выплаты · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Базовый спин 4 без выплаты · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `19e49437912a7957f198`

[Источник](https://valkyrie.live.engine.io/high-elf/v7/)

## После подтверждения режима · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После подтверждения режима · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) · `646b9eb6659acf0b71f6`

[Источник](https://valkyrie.live.engine.io/high-elf/v7/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 37 с от открытия. Действие на окне подтверждения отмечено около 79 с.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/e435a08c8fb6a969224b.webm)

[Источник](https://valkyrie.live.engine.io/high-elf/v7/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 6,3 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 2,4 с от начала аудиозаписи (-22,3 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 60–250 Гц (66% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/0296acc458bfdf525207.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) · `275b2eceeb3c64320c00`

[Источник](https://valkyrie.live.engine.io/high-elf/v7/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.049 с | `sounds.ogg` | — |
| 1.851 с | `sounds.ogg` | — |
| 2.340 с | `sounds.ogg` | — |
| 2.931 с | `sounds.ogg` | — |
| 2.932 с | `sounds.ogg` | — |
| 3.523 с | `sounds.ogg` | — |

[Источник](https://valkyrie.live.engine.io/high-elf/v7/)

## Рисовка обложки

*Обложка*

Остроухая героиня с рогами и тёмно-красными волосами

[Источник](https://studio.engine.io/api/asset/image/01a03edc-8297-7da9-a650-ecf706b3f236)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v7. Адрес ведёт к фиксированному исходу 1630 в режиме base. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 56 · `references/replay-scenes/071/Кадры.html`

[Окно повтора · 3,53 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) · `8e807eb2a92de339de6f`

[Окно повтора · 127,33 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) · `734d71553103638dbed8`

[Окно повтора · 252,56 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) · `8bbf97e4dd5e0e4f1fcf`

[Окно повтора · 390,92 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) · `c28b223e703acf632d45`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/e4999ad96c1dfb87e9fb.webm)

[Источник](https://valkyrie.live.stake-engine.com/high-elf/v7/?replay=true&game=019fdd61-c528-79ee-afe0-edcbdb964239&version=11&mode=base&event=1630&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## От трёх огненных листьев к шести котелкам

*Кадры публичного повтора*

Три листа SUPER загораются в нижней строке через одну клетку. Фиолетовая дверь объявляет 10 SUPER FREE SPINS и показывает котёл Mythic посреди монет. Первый спин проходит уже в ночном лесу. В шести клетках стоят котелки WILD с маленькими радугами, а затем отдельная надпись поверх них объявляет ещё пять вращений.

[Кадр повтора · 39,48 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) · `a404de512853657cc7c3`

[Кадр повтора · 45,95 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) · `306b0254bbd81842fde3`

[Кадр повтора · 60,83 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) · `83783cad544b7409295e`

[Кадр повтора · 94,62 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) · `80581ebba0ff69f890a3`

[Источник](https://valkyrie.live.stake-engine.com/high-elf/v7/?replay=true&game=019fdd61-c528-79ee-afe0-edcbdb964239&version=11&mode=base&event=1630&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Как различить уже усиленные WILD

*Кадры публичного повтора*

Когда счётчик показывает 3/15, на двух котелках справа синий ×2, тогда как на других по-прежнему только слово WILD. К 7/15 на правой стороне видны уже оранжевые ×3. Во время выплаты радуги и края конкретных котелков вспыхивают, поверх выигравших значков появляется локальная сумма. Изменение цвета цифр помогает замечать накопленные усиления даже на почти заполненном поле.

[Кадр повтора · 113,62 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) · `62f550633b783731e9f3`

[Кадр повтора · 168,33 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) · `68c10253620b902eb87c`

[Кадр повтора · 203,41 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) · `ff9b3d5cd7a66b8685a2`

[Кадр повтора · 211,00 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) · `e6461d5b5726ef9afdd3`

[Источник](https://valkyrie.live.stake-engine.com/high-elf/v7/?replay=true&game=019fdd61-c528-79ee-afe0-edcbdb964239&version=11&mode=base&event=1630&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) · `ec4486040eaa37f3565c`

[Источник](https://valkyrie.live.stake-engine.com/high-elf/v7/?replay=true&game=019fdd61-c528-79ee-afe0-edcbdb964239&version=11&mode=base&event=1630&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 23, именованных клипов — 76. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| scatter.json · hit · `Анимации.html#game=066&q=scatter.json+hit` | Последний ключ 1 с | Кости `main2`, `main3`, `text2`, `text3`. |
| agaric.json · landing · `Анимации.html#game=066&q=agaric.json+landing` | Последний ключ 1 с | Кости `drop9`, `drop8`, `drop7`, `drop6`. |
| character.json · idle · `Анимации.html#game=066&q=character.json+idle` | Последний ключ 1,6667 с | Кости `high_elf_full_body`, `high_elf_full_right_leg`, `high_elf_full_left_leg_2`, `high_elf_full_body2`. |
| intro.json · legendary/idle · `Анимации.html#game=066&q=intro.json+legendary%2Fidle` | Последний ключ 1,3333 с | Кости `counter`, `bg2`, `main2`, `bg`. |
| big_win.json · idle · `Анимации.html#game=066&q=big_win.json+idle` | Последний ключ 1,3333 с | Кости `text`, `bg`, `particles`, `particles2`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=066`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Персонаж вынесен влево, деревянная сетка занимает центр. Котёл WILD и SUPER-лист занимают ячейки наряду с обычными символами.

Перед игрой 42 000× и текст о волатильности находятся на отдельном экране. В меню листы разного цвета отличают обычный и усиленный бонус.

Опубликованные изображения самой игры из галереи BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны. Текущий ранг сверяется отдельно в Engine Insights.

[Источник](https://bonustiime.com/slots/all-slots/high-elf/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/08/valkyrie-high-elf-slot-game-preview.webp)

[High Elf · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `ebbd4d522352b440f5a8`

[Источник](https://bonustiime.com/slots/all-slots/high-elf/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/08/valkyrie-high-elf-bonus-buy.webp)

[High Elf · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `2a2a5952f694c7a8ac64`

[Источник](https://bonustiime.com/slots/all-slots/high-elf/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/08/valkyrie-high-elf-intro-screen.webp)

[High Elf · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) · `425861a1d668e216e08f`

[Источник](https://bonustiime.com/slots/all-slots/high-elf/)

## Показатели Engine Insights

*Справка*

Оборот 7 831 687 USD · игроков 9 582 · ставок 5 049 934 · RTP 96.70% · дата релиза по данным Engine 2026-08-26.

[Источник](https://studio.engine.io/insights/games/valkyrie/high-elf?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Опубликованный кадр · Справка · Серия кадров |
| Символы и их движение | Данные повтора · Серия кадров · Кадры публичного повтора |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора · Журнал демо · Кадры демо |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка · Серия кадров · Кадры демо · Опубликованный кадр |
| Вход в бонус | Кадры демо |
| Бонусная игра | Данные публичного повтора |
| Выход и зачисление | Отдельного разбора пока нет |
| Маскот и взаимодействия | Отдельного разбора пока нет |
| Задний план и эффекты | Опубликованный кадр |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Запись демо · Журнал демо |

[Engine Insights](https://studio.engine.io/insights/games/valkyrie/high-elf)

[Обложка издателя](https://studio.engine.io/api/asset/image/01a03edc-8297-7da9-a650-ecf706b3f236)

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `ebbd4d522352b440f5a8` | `references/published-scenes/valkyrie--high-elf-1.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `58e8cd7cba2cc9f8dfcf` | `references/replays/066.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `9b58fff39108b09737be` | `references/replays/066.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `c769bac90420be9edfac` | `references/observed/071/buy-choice.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `8b169a987a8d7274935d` | `references/observed/071/feature-3.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `4d39ba2ff4acaa8d8d66` | `references/observed/071/feature-6.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `a4ef73e35340492c83c9` | `references/observed/071/feature-first.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `8bea90871654d22828ed` | `references/observed/071/feature-play-8.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `6076fb849173bfb601e4` | `references/observed/071/feature-play-14.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `5d8c05d748d26ca77b35` | `references/observed/071/launch-initial.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `386d5b32c3fd788603da` | `references/observed/071/opening.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `8944da89cb82be9e0913` | `references/observed/071/entry-1.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `1a76107e1c1122ec1b98` | `references/observed/071/entry-2.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `cfdebe1a5d7193377ec3` | `references/observed/071/entry-3.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `1b72132c2a123963f171` | `references/observed/071/entry-4.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `faad389961ac19d87eed` | `references/observed/071/entry-5.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `1b4bd6998478c1e1e8ab` | `references/observed/071/entry-6.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `8fe56761728812bd14dd` | `references/observed/071/field.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `35045d21bbf78a0bddae` | `references/observed/071/idle-b.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `e5d0ffe7cbb1e526807a` | `references/observed/071/spin-a.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `0eb3e0623363d99e11fe` | `references/observed/071/spin-b.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `a2eb8caccc65f2d29096` | `references/observed/071/spin-c.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `9f819f8023f024d5274b` | `references/observed/071/spin-d.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `877dd91d6d8f0310f2dc` | `references/observed/071/base-repeat-2-1.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `7971c2f2aa0c25c79a26` | `references/observed/071/base-repeat-2-2.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `d1846c27e3b56c889b69` | `references/observed/071/base-repeat-2-3.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `a940bf230b93b3a1d904` | `references/observed/071/base-repeat-2-4.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `1abeb90213e91cd58d62` | `references/observed/071/base-repeat-3-1.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `3c79705c7840fe7815e2` | `references/observed/071/base-repeat-3-2.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `765c604d67fbf76d8618` | `references/observed/071/base-repeat-3-3.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `edad951e6dd84db5af2b` | `references/observed/071/base-repeat-3-4.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `adffe24fcd77accaa750` | `references/observed/071/base-repeat-4-1.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `ba1cd0bfe5f2a3c23da5` | `references/observed/071/base-repeat-4-2.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `3f61eceb4a14dc4051f3` | `references/observed/071/base-repeat-4-3.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `490352cc4a5d75b93ee5` | `references/observed/071/base-repeat-4-4.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `c9c888681d5b85ea8fed` | `references/observed/071/controls-attempt.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `4c03aa3c34906ad773b7` | `references/observed/071/panel-1.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `d3587fb710a2915ae34e` | `references/observed/071/feature-1.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `f7cd91ef22a28519e227` | `references/observed/071/feature-2.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `bc7325015375cbda4942` | `references/observed/071/feature-4.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `39e8790de4a8d907cca1` | `references/observed/071/feature-5.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `84bb2bed341f036f5be1` | `references/observed/071/feature-play-1.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `3844aaca0c5983830f48` | `references/observed/071/feature-play-2.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `87b9abb0f01133d6ffb7` | `references/observed/071/feature-play-3.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `6be7222edbd179e86f64` | `references/observed/071/feature-play-4.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `a5c6135fcf8792845ff6` | `references/observed/071/feature-play-5.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `12d0e1f0f9e65915a1db` | `references/observed/071/feature-play-6.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `72f6bac596e0c8cf2e9e` | `references/observed/071/feature-play-7.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `cd712e5fcc6c6b76673f` | `references/observed/071/feature-play-9.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `f3dab464b057e778f8d8` | `references/observed/071/feature-play-10.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `1e6ff34e37c8a9ea6df6` | `references/observed/071/feature-play-11.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `9866ad6514db58dd61d5` | `references/observed/071/feature-play-12.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `f5599398b4d527f5e644` | `references/observed/071/feature-play-13.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `5631696a935040612773` | `references/observed/071/layout-portrait.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `a97f75b8ff05607f67ac` | `references/observed/071/layout-landscape.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `2705bd905dffecac0f6b` | `references/observed/071/idle-motion.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `76fef0d68ba01acc512c` | `references/observed/071/spin-sequence.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `3f8723371b1b1a2c5115` | `references/observed/071/base-repeat-2.jpg` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `1528814a64a5872a0994` | `references/observed/071/base-repeat-3.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `19e49437912a7957f198` | `references/observed/071/base-repeat-4.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `646b9eb6659acf0b71f6` | `references/observed/071/feature-sequence.jpg` | [atlas-files-014.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-014.zip) |
| `e435a08c8fb6a969224b` | `references/observed/071/demo.webm` | [e435a08c8fb6a969224b.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/e435a08c8fb6a969224b.webm) |
| `0296acc458bfdf525207` | `references/observed/071/spin.opus` | [0296acc458bfdf525207.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/0296acc458bfdf525207.opus) |
| `275b2eceeb3c64320c00` | `references/observed/071/audio-levels.png` | [atlas-files-013.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-013.zip) |
| `0c30e30181a8ebf18c4f` | `references/replay-scenes/071/Кадры.html` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `8e807eb2a92de339de6f` | `references/replay-scenes/071/open-0.jpg` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `734d71553103638dbed8` | `references/replay-scenes/071/play-13.jpg` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `8bbf97e4dd5e0e4f1fcf` | `references/replay-scenes/071/play-30.jpg` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `c28b223e703acf632d45` | `references/replay-scenes/071/play-49.jpg` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `e4999ad96c1dfb87e9fb` | `references/replay-scenes/071/replay.webm` | [e4999ad96c1dfb87e9fb.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/e4999ad96c1dfb87e9fb.webm) |
| `a404de512853657cc7c3` | `references/replay-scenes/071/play-1.jpg` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `306b0254bbd81842fde3` | `references/replay-scenes/071/play-2.jpg` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `83783cad544b7409295e` | `references/replay-scenes/071/play-4.jpg` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `80581ebba0ff69f890a3` | `references/replay-scenes/071/play-9.jpg` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `62f550633b783731e9f3` | `references/replay-scenes/071/play-11.jpg` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `68c10253620b902eb87c` | `references/replay-scenes/071/play-18.jpg` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `ff9b3d5cd7a66b8685a2` | `references/replay-scenes/071/play-23.jpg` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `e6461d5b5726ef9afdd3` | `references/replay-scenes/071/play-24.jpg` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `ec4486040eaa37f3565c` | `references/replay-scenes/071/play-48.jpg` | [atlas-files-039.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-039.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `2a2a5952f694c7a8ac64` | `references/published-scenes/valkyrie--high-elf-2.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
| `425861a1d668e216e08f` | `references/published-scenes/valkyrie--high-elf-3.jpg` | [atlas-files-033.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-033.zip) |
