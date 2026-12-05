# ONI WILDS · beasthand

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№163 среди слотов, №170 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/beasthand/oni-wilds?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/beasthand/oni-wilds)

## Рисовка и читаемость · Контурная иллюстрация, Плоская заливка

*Архивный разбор*

В архивном бонусном кадре от 28.11.2026 красная голова они одинаково узнаётся на середине перекладины, в символе и в маскоте справа. У персонажа большие чёрные рога, простые тёмные тени и почти белый блик на дубине. Светлая бумажная поверхность поля резко отделяет его от тёмно-красных ворот и неба.

[Бонус, сцена и ступени выигрыша · ноябрьский разбор · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `7ec520c57b978f6ff4e1`

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `5759ddee9fab2df0798c`

## Голова они задаёт границу wild

*Справка*

На каждом барабане поля 5×5 может стоять один они. Область замены тянется от головы до нижнего ряда. Значения нескольких они на одной из 19 линий складываются. В бонусе закреплённый барабан способен получать новое значение на следующем спине. Наблюдение архивной демоверсии от 28.11.2026.

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `5759ddee9fab2df0798c`

## Проверка для своего прототипа

*Гипотеза*

При смене значения сохраняй заметной старую границу покрытия. Проверяй верхний ряд над головой: без него легко ошибочно решить, что весь барабан стал wild.

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `5759ddee9fab2df0798c`

## Красный они перед воротами тории · иллюстрация издателя

*Обложка*

Герой почти сливается по цвету с небом, но чёрные рога, булава и ножки ворот задают ясный силуэт. Оранжевый горизонт опускается ниже плеча. Это оставляет свободную область за головой.

[Опубликованная иллюстрация · Engine Insights · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `939e9b94bdfc3e3b1517`

[Источник](https://studio.engine.io/api/asset/image/01a17a6c-b941-7dfb-a88a-ff7c336f6c35)

## Красная спираль на входе и деревянная итоговая плашка

*Серия кадров*

При выдаче серии центр закрывает яркая красная спираль. Голова они нависает над строкой YOU WON 10 SUPER SPINS. Позже TOTAL WIN $106.00 стоит уже на горизонтальных брёвнах поверх поля. Удвой кадр в маленьком размере: на входе сначала должен читаться тип серии, на выходе — итоговая сумма.

[Переход в серию · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `85eb4937e3f4eade50e4`

[10 Super Spins · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `c95778640360adca3342`

[Итог поверх поля · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `5e5d93a4383643bd5798`

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `527d990703bada61659b`

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 1. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Запись завершилась при техническом препятствии (TimeoutError). Последующие экраны в этой серии не проверены.

[Кадр сеанса · 2.75–2.80 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) · `de9a88da53ded81f12b7`

[Источник](https://beasthand.live.engine.io/oni-wilds/v23/)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 2, именованных клипов — 8. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| skeleton.json · mascot-bat-slam · `Анимации.html#game=163&q=skeleton.json+mascot-bat-slam` | Последний ключ 2,1 с | Метки 0,81 с — `bat-impact`. Кости `bone`, `torso`, `bone32`, `bone2`. |
| skeleton.json · symbol-collect-open · `Анимации.html#game=163&q=skeleton.json+symbol-collect-open` | Последний ключ 0,65 с | Кости `bone`, `bone2`, `bone3`, `bone4`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=163`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Головы Они начинаются в разных строках, а тела тянутся от них до нижней кромки. Внизу видны отдельные значения 500, 100, 50 и 25.

Условия представлены тремя свисающими свитками. На первом видно фигуру в барабане, второй поясняет варианты режима, последний показывает Max Win.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/oni-wilds/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/10/beasthand-oni-wilds-slot-game-preview.webp)

[ONI WILDS · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `41878592e9bbd03eea0f`

[Источник](https://bonustiime.com/slots/all-slots/oni-wilds/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/10/beasthand-oni-wilds-bonus-buy.webp)

[ONI WILDS · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `1af41118d6aa6d1670f0`

[Источник](https://bonustiime.com/slots/all-slots/oni-wilds/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/10/beasthand-oni-wilds-intro-screen.webp)

[ONI WILDS · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `b25d6a04eea552714cc4`

[Источник](https://bonustiime.com/slots/all-slots/oni-wilds/)

## Поле, источники выигрыша и время жизни · ноябрьский разбор

*Архивный разбор*

- **5×5 и 19 фиксированных линий.** Сочетания из 3–5 одинаковых стартуют с первого барабана и читаются вправо, на линии оплачивается старшее, разные линии суммируются. Десять обычных видов — пять low и пять high. Каскадов в опубликованной модели выплат нет. [Правила линий и символов](https://beasthand.live.engine.io/oni-wilds/v16/)
- На каждом барабане может появиться максимум один Они, его голова занимает одну из четырёх верхних строк. От головы вниз клетки wild для всех платящих символов, кроме FS. Поэтому один и тот же Они может помочь нижней диагонали, не дотянувшись до горизонтальной комбинации над его головой. FS не появляется под Они, максимум один FS на барабан. [Правила The Oni](https://beasthand.live.engine.io/oni-wilds/v16/)
- Пасть раскрывается **только при выигрыше через его клетки**. Ряд возможных значений — 2, 3, 5, 10, 25, 50, 100, 250 и 500×. Если выигрышная часть линии захватила ×5 и ×10, множитель линии равен 15. Стоящий дальше последнего совпавшего символа Они не считается. Особый результат **MAX** мгновенно даёт потолок всей игры при выигрыше через него. В Epic MAX сохраняет это значение. [Справка и расчёт](https://beasthand.live.engine.io/oni-wilds/v16/)
- Накопление касается бонусов Super/Epic. Закрепляется **барабан**, максимум пять, каждый новый собранный Они вернётся на свой барабан в следующих FS и заново откроет случайный множитель. В Regular Они может прийти чаще, но уйдёт после своего спина. [Официальное описание](https://studio.engine.io/insights/games/beasthand/oni-wilds?range=30d) · [Подробная справка](https://beasthand.live.engine.io/oni-wilds/v16/)

Пять high в справке — фонарь, барабан, тыква-сосуд, шлем, палица, low — 10/J/Q/K/A. Своя выплата wild за 3/4/5 клеток составляет 1/3/10× до применения множителей. Для линии из одних Они используется таблица wild, для сочетания Они с платящим символом выбирается более выгодная допустимая выплата. [Таблица выплат](https://beasthand.live.engine.io/oni-wilds/v16/)

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `5759ddee9fab2df0798c`

## Экран и иерархия · ноябрьский разбор

*Архивный разбор*

В сцене сложены фон святилища, ветер и красные облака. Основная рама отделяет клеточную зону, персонаж с палицей вынесен сбоку. У платящих и специальных символов разная функция силуэта. Обычный занимает клетку, у Они важна видимая нижняя часть колонны, у FS — отдельная маркировка. В нагруженном поле важно видеть, с какой строки начинается wild и какие его клетки подсвечивает линия. Нажатие по символу раскрывает локальную справку. В портретной раскладке клиент считает размер доступного участка для маскота отдельно от поля. [Композиция, слои сцены и управление](https://beasthand.live.engine.io/oni-wilds/v16/)

**Кадр демо 1000×650.** Красное закатное небо и силуэт тории остаются позади, поле обрамляют ещё одни красные ворота. Над полем висит крупная маска. Края крыши выступают по бокам, рога голов Они заходят за границу клеток. Логотип находится в левом верхнем углу, красный персонаж с тяжёлой палицей стоит справа у земли. Low — крупные раздельные знаки на светлом фоне, high заключены в орнаментальные квадраты. Видимая часть wild — светящийся вертикальный поток ниже пасти, число стоит у **низа колонки**, независимо от высоты головы. В стартовой демонстрационной композиции показаны ×500, ×100, ×50 и ×25 бок о бок. Это витрина до первого запроса раунда. На интро три карточки показывают два столба Они, FS и MAX. [Демо](https://affiliate.engine.io/v1/game/url/studio/beasthand/oni-wilds)

[Две раскладки демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `af37c106f9ed76c36bef`

[Горизонталь в исходном размере · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `0f8b6accbb9e301a76b7`

[Вертикаль 390×844 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `e69a8989f1da920f40d2`

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `5759ddee9fab2df0798c`

## Один спин, подача и звук · ноябрьский разбор

*Архивный разбор*

Длительности ниже заданы в клиенте либо в экспортированном риге. Это не хронометраж полного раунда. [Клиент v16](https://beasthand.live.engine.io/oni-wilds/v16/) · [Спрайт Они на барабане](https://beasthand.live.engine.io/oni-wilds/v16/assets/oni-wilds/spine/oni-collector/skeleton.json)

| Событие | Что происходит |
|---|---|
| Нажатие и остановка | Нажатие включает звуковой сигнал и меняет функцию кнопки на раннюю остановку. Для Normal задано 0,82 с первой фазы вращения, шаг между барабанами 0,34 с, торможение 0,34 с, успокоение 0,24 с. Lightning и Turbo имеют более короткие фазы. Движение заканчивается отскоком. |
| Антиципация | В Normal у ожидаемого барабана есть дополнительное окно 2,2 с. В обработчике ожидания запускается петля `cr_anticipation` и изменяется музыкальный микс. Турбо, мгновенный пропуск и купленный вход влияют на показ ожидания. |
| Выигрыш через Они | Открытие пасти показывает, какие wild-клетки оплатились. Для показа Они задана база 0,42 с и по 0,03 с на каждую дополнительную клетку вниз. В риге открытие длится до 0,65 с, удержание — до 2,4 с, закрытие — до 0,60 с. Эти отрезки могут накладываться. |
| Расчёт по линиям | Линии рисуются и включают участвующие символы по мере продвижения. В подаче есть поля базового выигрыша, множителя и итога. Группы сопровождаются последовательностью `cr_line_0…`. При пропуске Они линией его пасть остаётся закрытой. |
| Idle и быстрый просмотр | Маскот возвращается в idle, последний ключ цикла на 2,8 с. Кнопка/тап по полю сначала останавливает барабаны, следующее нажатие пропускает остаток подачи. Тап по считающейся сумме доводит её до результата. Полный пропуск бонуса подтверждается отдельно. |

**Контрольный обычный спин за $1 вернул $1.** К 0,26 с пришли в движение левые колонки, к 0,55 с виден вертикальный смаз, в 2,52 с ещё движется правая. В 3,31 и 4,31 с незадействованные знаки затемнены, А в выигрышных комбинациях яркие и выделены рамкой, сумма одной подачи — $0,50. К 5,80 с вернулся обычный вид поля и кнопки. В аудиожурнале от нажатия до клика 0,001 с, пять сигналов остановки сработали на 0,966 / 1,381 / 1,799 / 2,222 / 2,641 с. Два отдельных звука линий — на 2,881 и 3,643 с. Подача двух линий заняла часть паузы между последней остановкой и возвратом управления. [Демо](https://affiliate.engine.io/v1/game/url/studio/beasthand/oni-wilds) · [Карта звуков событий](https://beasthand.live.engine.io/oni-wilds/v16/assets/shell/audio/crimson-sfx.json)

 · [Звуковые события и результат прогона · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `c67d05524ad56511c57e`.

В ускоренном нулевом спине левый барабан уже читается к кадру около 0,70 с. При 1,60 с показан STOP, при 2,20 с снова виден значок спина. .

[Кадры обычного спина с интервалами от ввода · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `3412b317cd35d4418d66`

[Покадровая запись ускоренного спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `2542133c6b0d3eca377a`

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `5759ddee9fab2df0798c`

## Бонус, сцена и ступени выигрыша · ноябрьский разбор

*Архивный разбор*

**3 FS → Regular, 4 → Super, 5 → Epic.** Каждый начинает с десяти бесплатных спинов. Один дополнительный FS-символ даёт **+2**, итоговая длина ограничена **16**. Regular повышает частоту Они. Super начинает с двух собранных барабанов, может накопить пять, гарантирует итог не ниже **70× базовой ставки**. Epic начинает с двух или трёх, также собирает до пяти, удваивает обычные значения до **4–1 000×**, гарантирует итог не ниже **150×**. Прямой покупки Epic нет. Эти минимумы относятся к выплате всего бонуса. [Правила ретриггера и уровней](https://beasthand.live.engine.io/oni-wilds/v16/)

После празднования FS включается переход-портал, появляется карточка с ярусом и числом FS, меняется музыкальный режим. Для открытия/закрытия портала назначены разные звуки. В начале серии счётчик FS оказывается у кнопки спина, HUD отдельно ведёт общую сумму. Ретриггер даёт надпись с числом добавленных FS. TOTAL WIN ожидает продолжения и возвращает в базовую сцену. [Переходы и игровой HUD](https://beasthand.live.engine.io/oni-wilds/v16/)

**Big / Mega / Epic** в базе начинаются с **15 / 40 / 100×**, Max — **100 000×**. Для трёх ante пороги привязаны к цене активного спина. В Fury/Beast пороги равны **2 / 5 / 10 стоимостям режима**. Пример — Big в Fury начинается с 150 базовых ставок. Расчётный таймер счёта 2,2–6,0 с, можно пропустить. Так режим сохраняет осмысленный масштаб титра при изменении цены. [Настройки win-tier](https://beasthand.live.engine.io/oni-wilds/v16/)

В купленном Super за $300 при базовой ставке $1 четыре FS видны к 3,31 с после подтверждения, на 5,81 с поле закрывает красно-кремовая спираль. К 7,51 с круглая деревянная табличка с рогатой маской показывает 10 Super Spins и отдельно проговаривает старт с двух Они, предел в пять, новый бросок ×2–×500 на каждом FS. Бонус сохраняет композицию святилища, но сцена темнее, за левыми воротами яркий диск, на кнопке видны **9 SPINS LEFT**, рядом — SKIP. Это проверенная в демо подача прямой покупки Super. [Демо](https://affiliate.engine.io/v1/game/url/studio/beasthand/oni-wilds)

**До финального экрана.** В отдельном Super после скаттера поверх поля появлялось +2 FREE SPINS. В одном выигрыше деревянная табличка сменила BIG WIN на MEGA WIN и досчитала до $57,50. В конце серии на другой табличке TOTAL WIN показал $106.  ·  · .

[Вход в бонус по кадрам · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `85eb4937e3f4eade50e4`

[Кадр после входной анимации · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `c95778640360adca3342`

[Следующий этап бонуса · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `7ec520c57b978f6ff4e1`

[Ретриггер · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `581cef4fa59022e51e9a`

[MEGA WIN · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `3dfa8cde3721e0ba65a4`

[Итог Super · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `5e5d93a4383643bd5798`

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `5759ddee9fab2df0798c`

## Интро, банк режимов и покупка · ноябрьский разбор

*Архивный разбор*

Три карточки интро рассказывают о вертикальном wild с максимумом 500×, девяти режимах вместе с базой и потолке 100 000×. Быстро считывается геометрия Они. Характер сложения нескольких Oni и переопределение их чисел между FS требуют справки. На компьютере три Chance объединены в карточку с переключателем, Fury и Beast — в другую. На телефоне предусмотрена отдельная карточка каждого. При активированном режиме кнопка отмены получает цвет режима. В BEASTPLAY можно отдельно определить, на каком ярусе остановить пакет, затем подтвердить полную стоимость и посмотреть повторы. [Меню, интро и управление](https://beasthand.live.engine.io/oni-wilds/v16/)

**Для всех режимов RTP 96,70%, максимум 100 000× исходной ставки.** Уровни в последней колонке — шкала клиентских карточек. [Конфигурация режимов](https://beasthand.live.engine.io/oni-wilds/v16/)

| Режим | Цена | Обещание и ограничения | Риск / 5 |
|---|---:|---|---:|
| Base | 1× | Regular 1:250, Super 1:2 000, Epic 1:10 000 | 4 |
| Extra Chance | 3× за спин | Regular 1:95, Super 1:320, Epic 1:1 400 | 4 |
| Super Chance | 6× за спин | Только Super 1:90 и Epic 1:300 | 4 |
| Epic Chance | 20× за спин | Только Epic, 1:40 | 3 |
| Fury Spins | 75× за спин | От одного до пяти Они на разных барабанах. Скаттеров и бонуса нет | 3 |
| Beast Spins | 1 000× за спин | От трёх до пяти Они на разных барабанах. Скаттеров и бонуса нет | 3 |
| Regular | 100× один раз | Десять FS с учащённым появлением Они | 3 |
| Super | 300× один раз | Десять FS, два барабана изначально собраны, минимум результата 70× | 3 |
| Mystery | 500× за спин режима | 50% без бонуса, 40% Super, 10% Epic. На первых двух барабанах всегда FS, затем открывается остальное. В ветке «без бонуса» линии по-прежнему оплачиваются | 3 |

При базе $1 запуск Beast Spins стоит $1 000, предел выплаты — $100 000, что соответствует 100 ценам такого запуска. Порог Big в этом же режиме — $2 000. У меню и win-tier разные основания для вычисления. [Справка и пороги](https://beasthand.live.engine.io/oni-wilds/v16/)

В меню при базе $1 видно пять колонок. После переключения Extra → Epic и Fury → Beast соответствующие карточки показывают $20 и $1 000 и сохраняют кнопку ACTIVATE. Плашка Super за $300 имеет BUY. Её модальное подтверждение повторяет четыре условия, включая минимум 70×, три из пяти квадратов, цену $300, ONCE и выбор BACK / CONFIRM. В портретном виде 390×844 все 25 знаков и итог WIN $1 читаются, маскот перемещается внизу справа, а кнопки лежат перед ним. В проверенном состоянии значок молнии и панель перекрывают часть персонажа, не клетки. [Демо](https://affiliate.engine.io/v1/game/url/studio/beasthand/oni-wilds)

[Интро · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `469b5831647621757c3d`

[Открытое меню при базовой ставке $1 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `0cf81db6b53a767c332f`

[Подтверждение покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `4136e593999521165ca8`

[Дополнительные вкладки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `477f72b106aae91dc11d`

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `5759ddee9fab2df0798c`

## Маскот и производство · ноябрьский разбор

*Архивный разбор*

Из поставки непосредственно проверены **два отдельных Spine JSON и два atlas-файла**, по одной текстурной странице у каждого. Маскот Spine 4.3.26 — **64 кости**, idle и mascot-idle по 2,8 с, удар палицей 2,1 с. Риг на барабане — **20 костей**, отдельные состояния idle, symbol-idle, открыть/удерживать/закрыть пасть. Клиент синхронизирует удар с эффектом на поле и при заданном событии добавляет голос. Результат к этому моменту уже получен от сервера. У high и спецсимволов также есть многослойные спрайты и процедурная анимация. Старый список из двух имён не устанавливал устройство остальных визуальных объектов. [Маскот](https://beasthand.live.engine.io/oni-wilds/v16/assets/oni-wilds/spine/oni-mascot/skeleton.json) · [Они на поле](https://beasthand.live.engine.io/oni-wilds/v16/assets/oni-wilds/spine/oni-collector/skeleton.json) · [Клиент](https://beasthand.live.engine.io/oni-wilds/v16/)

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `5759ddee9fab2df0798c`

## Дизайнерские риски · ноябрьский разбор

*Архивный разбор*

- Закрытая пасть — намеренный исход. При пяти Они игрок может видеть пять обещаний, хотя выигрышная часть линии не проходит ни через одного. Уточнение «через голову или ниже, внутри выигравшей последовательности» точнее общего слова «Wild». [Правила открытия](https://beasthand.live.engine.io/oni-wilds/v16/)
- В Super возвращение на тот же барабан может создать ожидание прежней цифры. Для собственного прототипа полезно держать постоянную метку собранного барабана отдельно от заново раскрывающегося числа. [Правила Super](https://beasthand.live.engine.io/oni-wilds/v16/)
- Слово Mystery само по себе не описывает нулевую ветку. Здесь вероятность 50% относится к отсутствию бонуса. Две заранее показанные FS не меняют этот шанс, а линии могут заплатить. Более дорогой Mystery способен вернуть меньше гарантированного Super даже при одинаковом базовом RTP. [Справка Mystery](https://beasthand.live.engine.io/oni-wilds/v16/)

[Дополнительные кадры, реакции персонажей и выход из бонуса · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `527d990703bada61659b`

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `5759ddee9fab2df0798c`

## Поле, фон и реакции персонажей · ноябрьский разбор

*Архивный разбор*

**Красный цвет разделён светом.** У низких знаков большие светлые буквы, у ценных — бордюр с золотыми уголками. Тон головы созвучен воротам и небу, зато во время оплаты её глаза становятся жёлтыми, а поток почти белым в центре. Удобная точка сравнения — закрытая голова на 18-й секунде и те же места через три секунды.

**Мельчайшие фигуры внутри wild.** В красном столбе движутся маленькие светящиеся души. У них в клиенте есть лица, хвосты и следы, которые отделяются во время движения. Те же элементы использованы при появлении маскота из отверстия у его ног и для эффекта удара. Это деталь рисунка с общей логикой движения. Скрытое действие за нажатие на такую фигурку в проверенных материалах не установлено.

**Удар начинается со стороны героя.** В риге героя контакт палицы отмечен на 0,81 с. Сборка привязывает к удару свет на земле и короткую волну через поле. Правые колонки ближе к герою и подскакивают раньше левых. В настройках разбег волны составляет около 0,12 с, у нижнего ряда увеличение крупнее, чем у верхнего. Это визуальная реакция на уже определённое игровое событие.

**Дальняя гроза и звук.** У дальнего неба есть собственный слой разветвлённых молний и вспышки. В клиенте гром может начаться через 0,25–1,20 с после разряда, с той стороны, где он появился. Для него предусмотрены три записи и минимальный интервал 3,5 с. Этот фоновый гром можно отличить от синхронного удара рядом с барабанами.

**Символы собраны по-разному.** У Они на поле есть отдельные состояния открытия, удержания и закрытия пасти. Ценные предметы используют собственные слои. У палицы иголки искр вынесены в отдельные слои, у барабана отделены палочки, у шлема отдельно светится полумесяц. У знака FS свои световые части для пламени и букв. Это объясняет, почему каждая иконка сохраняет свой силуэт во вспышке.

**Как отличить ступень выигрыша.** Первые доски обозначают Big. На Mega за ними появляются палицы, на Epic в оформление входит Они, а для Max клиент назначает вспышку его глаз. Удар барабана подведён к появлению новой части табло. В просмотренной серии видны первые две ступени и отдельный финал TOTAL WIN; Epic и Max описаны по клиенту.

**Считать после четырёх спинов.** На кадре Mega внизу $48,50, а в центре $57,50 за отдельный спин. Их сумма — $106, к ней приходит финальный TOTAL WIN при нулевом остатке. В начале финального счёта маленький индикатор уже показывает $106, когда большая цифра ещё $87,04. Эту задержку легко принять за две разные выплаты без подписи у кадра.

**Что происходит после последнего спина.** У Super в поле BET видны $300 — уплаченная цена серии при базе $1. Слева над панелью ведётся общий выигрыш, справа восьмиугольник считает оставшиеся попытки. После завершения счёта TOTAL WIN клиент ждёт нажатия, убирает табло, включает базовую музыку, проигрывает переход обратно и освобождает место счётчика для кнопки спина.

**Они и его палица справа от поля.** Появление маскота в начале игры. В первом фрагменте виден только закат. Затем из нижнего края входят рога, следом становятся видны туловище и палица. Сетка в это время не вращается.

[Они и его палица справа от поля · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `c4bd31e5daef7a62231d`

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `527d990703bada61659b`

## Правила и нижняя панель · ноябрьский разбор

*Архивный разбор*

**Звук и правила.** Чёрное меню раскрывается над балансом. Красные ползунки музыки и эффектов раздельные. Выше расположены Game Rules и Beastplay.

**Автоматическая серия.** Кнопка повторения под молнией выделяется красным. Над ней видны ползунок со значением 100, Stop on Bonus и Start; ставка остаётся на нижней панели.

[Звук и правила · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `154aabf3f6fb287b4d6c`

[Автоматическая серия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `e9b31d0873b5218f9e1a`

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `527d990703bada61659b`

## Beast Spins · 1 000× · ноябрьский разбор

*Архивный разбор*

В этом демораунде базовая ставка составляла $1. Выплата по журналу игры — $42,60.

**Гарантия Beast.** На карточке заявлены от трёх до пяти Они в спине, более частые крупные числа и отсутствие входа в FS. Цена указана как $1 000 за каждый запуск.

**Голова устанавливает границу.** Центральный демон начинается наверху и закрывает колонну целиком. Крайние головы стоят ниже. Обычные символы над ними остаются на месте.

**Остановка на трёх значениях.** После подсчёта у оснований видны ×5, ×3 и ×3. Активный Win в панели показывает $42,60. Сумму можно сопоставить с числом только тех демонов, через которых прошла каждая линия.

[Гарантия Beast · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `6b638fc6886fe5ec9980`

[Голова устанавливает границу · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `220ac2a2c2f6d2d5896c`

[Остановка на трёх значениях · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `0ee8dbe7e476b4fddc3f`

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `527d990703bada61659b`

## Завершённая бонусная серия · ноябрьский разбор

*Архивный разбор*

Это отдельная серия при той же базовой ставке. По журналу игры её итог — $115,05.

**Итог на деревянной вывеске.** Красная маска и наконечники оружия обрамляют Total Win. Приглушённый закат и поле остаются за суммой.

**Опускается рама.** Табличка ушла, верхняя перекладина поля опустилась к низу кадра. На несколько мгновений в полный рост видны боковой демон и дальний тории с воронкой.

**Круговой переход.** Вся сцена превращается в красно-кремовую спираль. Этот переход закрывает одновременно интерфейс, маскота и фон.

**Возврат управления.** После сжатия спирали снова видны поле, Они справа и стрелка спина. Ставка возвращена к базовому значению, итог серии зачислен на баланс.

[Итог на деревянной вывеске · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `8b69e8565df569138815`

[Опускается рама · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `0791a4552087b3e73840`

[Круговой переход · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `8899222414b8bb9748b5`

[Возврат управления · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `ee3959107aa62522f626`

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `527d990703bada61659b`

## Epic и особое значение MAX · ноябрьский разбор

*Архивный разбор*

Пять знаков FS открывают Epic с двумя или тремя собранными барабанами и удвоенными обычными номиналами. MAX в пасти при подходящей выигрышной линии даёт потолок 100 000×. Маленькие лица и хвосты внутри светящегося столба принадлежат анимации душ.

[Источник · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `527d990703bada61659b`

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `beast-hand-intro.mp4`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://beasthand.live.engine.io/oni-wilds/v23/)

## Показатели Engine Insights

*Справка*

Оборот 2 887 631 USD · игроков 1 284 · ставок 139 587 · RTP 96.70% · дата релиза по данным Engine 2026-10-28.

[Источник](https://studio.engine.io/insights/games/beasthand/oni-wilds?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр · Архивный разбор |
| Поле, рисовка и нижняя панель | Архивный разбор · Опубликованный кадр |
| Символы и их движение | Справка |
| Выигрыш и крупные суммы | Архивный разбор |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Опубликованный кадр · Архивный разбор |
| Вход в бонус | Серия кадров · Настройки клиента |
| Бонусная игра | Серия кадров · Архивный разбор · Настройки клиента |
| Выход и зачисление | Серия кадров · Настройки клиента |
| Маскот и взаимодействия | Серия кадров · Архивный разбор |
| Задний план и эффекты | Архивный разбор · Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Архивный разбор |

[Развёрнутый разбор с иллюстрациями · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `5759ddee9fab2df0798c`

[Экраны, движение и возврат в игру · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) · `527d990703bada61659b`

[Запись демонстрационного сеанса](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/8aecf4e88838940050c3.mp4)

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `38280f194b055241e998`

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `7ec520c57b978f6ff4e1` | `references/atlas-media/beasthand/oni-wilds/frames/bonus-play.jpg` | [atlas-files-001.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) |
| `5759ddee9fab2df0798c` | `references/atlas-media/beasthand/oni-wilds/analysis.md` | [atlas-files-001.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) |
| `939e9b94bdfc3e3b1517` | `references/studio-media/170-0.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `85eb4937e3f4eade50e4` | `references/atlas-media/beasthand/oni-wilds/frames/bonus-entry.jpg` | [atlas-files-001.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) |
| `c95778640360adca3342` | `references/atlas-media/beasthand/oni-wilds/frames/bonus-card.jpg` | [atlas-files-001.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) |
| `5e5d93a4383643bd5798` | `references/atlas-media/beasthand/oni-wilds/frames/total.jpg` | [atlas-files-001.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) |
| `527d990703bada61659b` | `references/atlas-media/beasthand/oni-wilds/motion.md` | [atlas-files-001.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) |
| `de9a88da53ded81f12b7` | `references/observed/170/launch-initial.jpg` | [atlas-files-026.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-026.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `41878592e9bbd03eea0f` | `references/published-scenes/beasthand--oni-wilds-1.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `1af41118d6aa6d1670f0` | `references/published-scenes/beasthand--oni-wilds-2.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `b25d6a04eea552714cc4` | `references/published-scenes/beasthand--oni-wilds-3.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `af37c106f9ed76c36bef` | `references/atlas-media/beasthand/oni-wilds/frames/layouts.jpg` | [atlas-files-001.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) |
| `0f8b6accbb9e301a76b7` | `references/atlas-media/beasthand/oni-wilds/frames/base.jpg` | [atlas-files-001.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) |
| `e69a8989f1da920f40d2` | `references/atlas-media/beasthand/oni-wilds/frames/portrait.jpg` | [atlas-files-001.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) |
| `c67d05524ad56511c57e` | `references/atlas-media/beasthand/oni-wilds/timings.json` | [atlas-files-001.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) |
| `3412b317cd35d4418d66` | `references/atlas-media/beasthand/oni-wilds/frames/round-click.jpg` | [atlas-files-001.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) |
| `2542133c6b0d3eca377a` | `references/atlas-media/beasthand/oni-wilds/frames/speed.jpg` | [atlas-files-001.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) |
| `581cef4fa59022e51e9a` | `references/atlas-media/beasthand/oni-wilds/frames/retrigger.jpg` | [atlas-files-001.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) |
| `3dfa8cde3721e0ba65a4` | `references/atlas-media/beasthand/oni-wilds/frames/mega.jpg` | [atlas-files-001.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) |
| `469b5831647621757c3d` | `references/atlas-media/beasthand/oni-wilds/frames/intro.jpg` | [atlas-files-001.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) |
| `0cf81db6b53a767c332f` | `references/atlas-media/beasthand/oni-wilds/frames/menu.jpg` | [atlas-files-001.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) |
| `4136e593999521165ca8` | `references/atlas-media/beasthand/oni-wilds/frames/confirm.jpg` | [atlas-files-001.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) |
| `477f72b106aae91dc11d` | `references/atlas-media/beasthand/oni-wilds/frames/menu-variants.jpg` | [atlas-files-001.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) |
| `c4bd31e5daef7a62231d` | `references/atlas-media/beasthand/oni-wilds/frames/motion-idle.jpg` | [atlas-files-001.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) |
| `154aabf3f6fb287b4d6c` | `references/atlas-media/beasthand/oni-wilds/frames/motion-interface-controls.jpg` | [atlas-files-001.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) |
| `e9b31d0873b5218f9e1a` | `references/atlas-media/beasthand/oni-wilds/frames/motion-interface-autoplay.jpg` | [atlas-files-001.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) |
| `6b638fc6886fe5ec9980` | `references/atlas-media/beasthand/oni-wilds/frames/motion-mode-after-choice.jpg` | [atlas-files-001.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) |
| `220ac2a2c2f6d2d5896c` | `references/atlas-media/beasthand/oni-wilds/frames/motion-mode-05.5.jpg` | [atlas-files-001.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) |
| `0ee8dbe7e476b4fddc3f` | `references/atlas-media/beasthand/oni-wilds/frames/motion-mode-09.0.jpg` | [atlas-files-001.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) |
| `8b69e8565df569138815` | `references/atlas-media/beasthand/oni-wilds/frames/motion-return-final.jpg` | [atlas-files-001.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) |
| `0791a4552087b3e73840` | `references/atlas-media/beasthand/oni-wilds/frames/motion-return-01.9.jpg` | [atlas-files-001.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) |
| `8899222414b8bb9748b5` | `references/atlas-media/beasthand/oni-wilds/frames/motion-return-02.6.jpg` | [atlas-files-001.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) |
| `ee3959107aa62522f626` | `references/atlas-media/beasthand/oni-wilds/frames/motion-return-08.0.jpg` | [atlas-files-001.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-001.zip) |
| `8aecf4e88838940050c3` | `references/atlas-media/beasthand/oni-wilds/demo.mp4` | [8aecf4e88838940050c3.mp4](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/8aecf4e88838940050c3.mp4) |
| `38280f194b055241e998` | `references/production/163-oni-wilds.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
