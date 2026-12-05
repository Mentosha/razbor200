# Chocolate 98 · Creative City

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№32 среди слотов, №33 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/creative-city/chocolate-98?range=30d)

## Рисовка и читаемость · Объём и блики

*Кадры публичного повтора*

Доска 5×3 собрана как плитка шоколада. У каждой дольки свой скошенный край. Слева из трубы льётся золото, справа за полем виден освещённый резервуар. WILD читается тёмной надписью на белом прямоугольнике. У двух клеток с потёками глазури ×2 и ×8 почти сливаются с белой заливкой. Для сравнения контраста на том же кадре видны золотой контур букв A и Q и крупный оранжевый счётчик 12 бесплатных вращений под правым краем доски.

[Постоянные значения выдавлены прямо в белой глазури · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `f984b6b7f795d9c56ed1`

[Источник](https://creative-city.live.stake-engine.com/chocolate-98/v11/?replay=true&game=019d4932-b7c7-76aa-8130-17cc74b05c67&version=8&mode=mega&event=1698&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Jawbreaker начинает следующий ход

*Справка*

Леденец Jawbreaker запускает респин, занимая позицию как липкий wild с множителем. Новая такая посадка поддерживает серию, множители достигают ×256. В обычных и золотых фриспинах доступны дополнительные входы в серию.

[Источник](https://studio.engine.io/insights/games/creative-city/chocolate-98?range=30d)

## Режимы и условия

*Справка*

Extra Chance 2×, Feature Spins 10×, Mega 25×, Bonus 100×, Super Bonus 300×. У Mega потолок 40 000×, в остальных указанных режимах 20 000×.

[Источник](https://studio.engine.io/insights/games/creative-city/chocolate-98?range=30d)

## Проверка для своего прототипа

*Гипотеза*

Сначала обозначьте новое место фиксации, затем запускайте респин. Два подряд леденца должны оставлять видимую историю своих колонок.

## Публичный повтор максимального выигрыша · mega

*Источник повтора*

На карточке Chocolate 98 кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 1698 в режиме mega, клиент v11, версия математики 8. Кнопка вернула для этого исхода максимум 40 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://creative-city.live.stake-engine.com/chocolate-98/v11/?replay=true&game=019d4932-b7c7-76aa-8130-17cc74b05c67&version=8&mode=mega&event=1698&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/chocolate-98/)

## Девять закреплённых wild на пяти барабанах и три дополнительных вращения

*Данные повтора*

Режим Mega в этом исходе открыл Super-бонус. В стартовом поле четыре обычных scatter и один superscatter, запись назначает 16 вращений. Первый sticky wild имеет ×8 на четвёртом барабане. Когда добавляются сразу три wild на первом, втором и пятом барабанах, superRetrigger выдаёт ещё три вращения. Мини-барабаны отдельно записывают пустые результаты и кувшины, изменяющие множители уже закреплённых позиций. К 19-му вращению закреплено девять wild на пяти барабанах. Первый wild ×8 дошёл до ×64. Бонусный расчёт сохранил 43 069,8, тогда как wincap и фактический итог ограничены 40 000×. Для подачи показателен путь именно этого ×8 до ×64 — его можно проследить без сложения всех чисел на поле.

Итог раунда 1698 — 40 000× базовой ставки. Стоимость режима mega в записи — 25× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019d4932-b7c7-76aa-8130-17cc74b05c67/8/mega/1698)

[Источник](https://creative-city.live.stake-engine.com/chocolate-98/v11/?replay=true&game=019d4932-b7c7-76aa-8130-17cc74b05c67&version=8&mode=mega&event=1698&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/chocolate-98/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `mega`, версия математики 8, ID исхода 1698. В ответе Engine указан множитель выплаты 40000×. Множитель стоимости режима 25×. В списке состояния 172 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 2 | Завершение расчёта | `setTotalWin` | amount = 0 |
| 3 | Запуск или шаг бонуса | `freeSpinTrigger` | назначено FS = 16, позиций в списке 5 |
| 13 | Поле и особые события | `stickyWildAdd` | тип бонуса = super |
| 72 | Продление | `superRetrigger` | тип бонуса = super |
| 138 | Поле и особые события | `stickyWildAdd` | тип бонуса = super |
| 161 | Запуск или шаг бонуса | `bonusSpinStart` | осталось вращений = 1, индекс вращения = 18, тип бонуса = super |
| 172 | Завершение расчёта | `finalWin` | amount = 4000000 |

По порядку первого появления типы событий шли так: `reveal` (20×) → `setTotalWin` (20×) → `freeSpinTrigger` → `bonusStart` → `bonusSpinStart` (19×) → `updateFreeSpin` (19×) → `bonusSpinEnd` (19×) → `stickyWildAdd` (7×) → `winInfo` (14×) → `setWin` (13×) → `miniStart` (17×) → `miniBatch` (17×) → `superRetrigger` → `wincap` → `bonusEnd` → `freeSpinEnd` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=032`

[Читать последовательность · 172 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `37fa7d75bb148057986f`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `92fa95762fff64e2cfcb`

[Открыть этот повтор в официальном клиенте](https://creative-city.live.stake-engine.com/chocolate-98/v11/?replay=true&game=019d4932-b7c7-76aa-8130-17cc74b05c67&version=8&mode=mega&event=1698&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019d4932-b7c7-76aa-8130-17cc74b05c67/8/mega/1698)

## Три иллюстрации для трёх обещаний на заставке Chocolate 98

*Кадры публичного повтора*

Над логотипом Chocolate 98 написано 98% RTP. На светлом фоне труб и шоколада стоят три бордовые таблички, увенчанные одинаковыми золотыми билетами. Внутри самих табличек картинки различаются: стрелки вверх у Extra Chance, пачка сияющих билетов у Super и перевязанная плитка у Max Win. Общая подпись CLICK TO CONTINUE расположена ниже и не заслоняет описания.

[Иллюстрация к наблюдению · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `423bdff92f9c0426622f`

[Источник](https://creative-city.live.stake-engine.com/chocolate-98/v11/?replay=true&game=019d4932-b7c7-76aa-8130-17cc74b05c67&version=8&mode=mega&event=1698&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Доска собрана из одной шоколадной плитки

*Кадры публичного повтора*

На кадре с фирменным знаком Chocolate 98 обычные буквы выглядят продавленными в шоколаде, а стаканчики и светлые билеты лежат на его коричневых дольках сверху. Пятый столбец всё ещё гладкий, без отдельных квадратных рамок. Здесь золотой билет выделяется вращающейся световой дугой, тогда как четыре уже остановившихся билета BONUS остались белыми. Край плиты, поток из трубы слева и сосуд справа продолжают оформление фабрики.

[Иллюстрация к наблюдению · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `6fdaee0bd0029440b664`

[Источник](https://creative-city.live.stake-engine.com/chocolate-98/v11/?replay=true&game=019d4932-b7c7-76aa-8130-17cc74b05c67&version=8&mode=mega&event=1698&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Рисовка обложки

*Обложка*

Один золотой подарочный бант

[Источник](https://studio.engine.io/api/asset/image/019e8555-1222-739c-958f-08dcb8a317dd)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v11. Адрес ведёт к фиксированному исходу 1698 в режиме mega. Клиент показал ошибку загрузки повтора. Сохранены предшествующие видимые экраны. Пошаговый расчёт этого исхода подтверждён отдельно ответом Engine. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 6 · `references/replay-scenes/033/Кадры.html`

[Окно повтора · 3,77 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `1e02fbc050026f7cca59`

[Окно повтора · 26,52 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `423bdff92f9c0426622f`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/b5976fffe619c622c353.webm)

[Источник](https://creative-city.live.stake-engine.com/chocolate-98/v11/?replay=true&game=019d4932-b7c7-76aa-8130-17cc74b05c67&version=8&mode=mega&event=1698&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Официальное вступление и граница воспроизведения

*Кадры публичного повтора*

На экране Chocolate 98 три плаката крепятся к трубам шоколадной фабрики. Слева Extra Chance объясняет Bonus Hunt. В центре Super показывает золотой билет и условие трёх scatter, среди которых хотя бы один золотой. Справа на коробке шоколада стоят пределы 20 000× и 40 000× в Degen Spins. После продолжения официальный плеер вывел Replay unavailable / Failed to fetch. В этом захвате можно проверить оформление и текст вступления; показ расчётной выплаты в игровом поле отсутствует.

[Кадр повтора · 26,52 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `423bdff92f9c0426622f`

[Сообщение клиента об ошибке воспроизведения · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `86f3d045d9ba9e727ded`

[Источник](https://creative-city.live.stake-engine.com/chocolate-98/v11/?replay=true&game=019d4932-b7c7-76aa-8130-17cc74b05c67&version=8&mode=mega&event=1698&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Второй просмотр опубликованного исхода

*Кадры публичного повтора*

Запись окна официального клиента v11. Адрес ведёт к фиксированному исходу 1698 в режиме mega. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. В этом сеансе были технические паузы из-за нагрузки компьютера. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 48 · `references/replay-scenes/033-b/Кадры.html`

[Окно повтора · 3,48 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `a9131eac87dee29c8fdb`

[Окно повтора · 73,84 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `80dc1dd016f98e5f3787`

[Окно повтора · 180,72 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `d0bb250b4dbb4cde7373`

[Окно повтора · 261,47 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `b0832b8ecc9193ba686d`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/86dba777ab87cfbbd14e.webm)

[Источник](https://creative-city.live.stake-engine.com/chocolate-98/v11/?replay=true&game=019d4932-b7c7-76aa-8130-17cc74b05c67&version=8&mode=mega&event=1698&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Пять билетов открывают золотую версию фабрики

*Кадры публичного повтора*

У диалога ROUND REPLAY MEGA заранее показаны цена $25 и ожидаемый итог $40 000. После старта на коричневом поле видны четыре светлых билета BONUS и яркий SUPER в верхнем правом углу. Приглашение GOLDEN BONUS на 16 вращений само выглядит как огромный билет. Оно поясняет удвоение липких множителей в колонке нового Jawbreaker и одноразовые +3 вращения за Jawbreaker в каждой колонке. Когда открывается бонусная доска, из трубы слева уже течёт жидкое золото, под ней лежат золотые плитки.

[Кадр повтора · 42,97 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `d7cb33d140a81aa4ab03`

[Кадр повтора · 53,06 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `6fdaee0bd0029440b664`

[Кадр повтора · 57,81 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `9c5370d58f64a738c066`

[Кадр повтора · 73,84 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `80dc1dd016f98e5f3787`

[Источник](https://creative-city.live.stake-engine.com/chocolate-98/v11/?replay=true&game=019d4932-b7c7-76aa-8130-17cc74b05c67&version=8&mode=mega&event=1698&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Постоянные значения выдавлены прямо в белой глазури

*Кадры публичного повтора*

При 12 оставшихся спинах в верхней клетке третьей колонки белая плитка 2×, в нижней четвёртой — 8×. За одно деление счётчика первая остаётся 2×, вторая становится 16×, а вверху пятой появляется ещё одна залитая клетка. Слово WILD на соседних леденцах шоколадно-коричневое и заметно сразу. Светло-кремовое число на глазури читается значительно слабее, особенно при уменьшении кадра.

[Кадр повтора · 99,98 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `f984b6b7f795d9c56ed1`

[Кадр повтора · 111,84 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `932a906ed64f4b2a0850`

[Кадр повтора · 117,78 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `f2e97ccbc0a8f264bca5`

[Источник](https://creative-city.live.stake-engine.com/chocolate-98/v11/?replay=true&game=019d4932-b7c7-76aa-8130-17cc74b05c67&version=8&mode=mega&event=1698&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Три дополнительных спина видны одновременно с оплатой линии

*Кадры публичного повтора*

На том же заполненном поле светящаяся линия проходит через WILD и тёмные клетки. Возле неё стоит 0.15, справа отдельно написано +3 SPINS, а нижний счётчик меняется с 7 на 10. Экран EPIC WIN показывает 240.22 и затем 567.80. Нижний TOTAL WIN в это время уже достиг $589.20, включая прежние $21.40. У линии, отдельного празднования и накопленного бонуса разные суммы.

[Кадр повтора · 190,81 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `60ac2d077128a76ecfd3`

[Кадр повтора · 195,58 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `d8eadedf1bf226c47456`

[Кадр повтора · 201,53 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `4722c04703e4b044489b`

[Кадр повтора · 206,84 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `ba1269959b5b5b3d20bb`

[Источник](https://creative-city.live.stake-engine.com/chocolate-98/v11/?replay=true&game=019d4932-b7c7-76aa-8130-17cc74b05c67&version=8&mode=mega&event=1698&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) · `d8eadedf1bf226c47456`

[Источник](https://creative-city.live.stake-engine.com/chocolate-98/v11/?replay=true&game=019d4932-b7c7-76aa-8130-17cc74b05c67&version=8&mode=mega&event=1698&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Доступность демо

*Проверка ссылки*

При проверке официальный адрес запуска вернул HTTP 404. Источники кадров и сведений о механике указаны рядом с соответствующими сценами.

[Источник](https://studio.engine.io/insights/games/creative-city/chocolate-98?range=30d)

## Показатели Engine Insights

*Справка*

Оборот 14 918 175 USD · игроков 471 · ставок 4 209 987 · RTP 98.00% · дата релиза по данным Engine 2026-04-09.

[Источник](https://studio.engine.io/insights/games/creative-city/chocolate-98?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Кадры публичного повтора |
| Поле, рисовка и нижняя панель | Кадры публичного повтора · Данные повтора |
| Символы и их движение | Данные повтора |
| Выигрыш и крупные суммы | Источник повтора · Данные повтора · Данные публичного повтора |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Справка |
| Вход в бонус | Отдельного разбора пока нет |
| Бонусная игра | Данные публичного повтора |
| Выход и зачисление | Отдельного разбора пока нет |
| Маскот и взаимодействия | Отдельного разбора пока нет |
| Задний план и эффекты | Отдельного разбора пока нет |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Отдельного разбора пока нет |

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `f984b6b7f795d9c56ed1` | `references/replay-scenes/033-b/play-12.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `37fa7d75bb148057986f` | `references/replays/032.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `92fa95762fff64e2cfcb` | `references/replays/032.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `423bdff92f9c0426622f` | `references/replay-scenes/033/open-5.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `6fdaee0bd0029440b664` | `references/replay-scenes/033-b/play-3.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `0c67b481ee1235160db3` | `references/replay-scenes/033/Кадры.html` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `1e02fbc050026f7cca59` | `references/replay-scenes/033/open-0.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `b5976fffe619c622c353` | `references/replay-scenes/033/replay.webm` | [b5976fffe619c622c353.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/b5976fffe619c622c353.webm) |
| `86f3d045d9ba9e727ded` | `references/replay-scenes/033/play-0.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `4c4d67905f3e9cfd856c` | `references/replay-scenes/033-b/Кадры.html` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `a9131eac87dee29c8fdb` | `references/replay-scenes/033-b/open-0.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `80dc1dd016f98e5f3787` | `references/replay-scenes/033-b/play-7.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `d0bb250b4dbb4cde7373` | `references/replay-scenes/033-b/play-27.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `b0832b8ecc9193ba686d` | `references/replay-scenes/033-b/play-41.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `86dba777ab87cfbbd14e` | `references/replay-scenes/033-b/replay.webm` | [86dba777ab87cfbbd14e.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/86dba777ab87cfbbd14e.webm) |
| `d7cb33d140a81aa4ab03` | `references/replay-scenes/033-b/play-1.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `9c5370d58f64a738c066` | `references/replay-scenes/033-b/play-4.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `932a906ed64f4b2a0850` | `references/replay-scenes/033-b/play-14.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `f2e97ccbc0a8f264bca5` | `references/replay-scenes/033-b/play-15.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `60ac2d077128a76ecfd3` | `references/replay-scenes/033-b/play-29.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `d8eadedf1bf226c47456` | `references/replay-scenes/033-b/play-30.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `4722c04703e4b044489b` | `references/replay-scenes/033-b/play-31.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
| `ba1269959b5b5b3d20bb` | `references/replay-scenes/033-b/play-32.jpg` | [atlas-files-037.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-037.zip) |
