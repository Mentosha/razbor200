# Knight Fall · Paperclip Gaming

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№197 среди слотов, №205 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/paperclip/knight-fall?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/paperclip/knight-fall)

## Рисовка и читаемость · Объём и блики, Живописный фон

*Серия кадров*

Тёмные круглые жетоны с мечами, щитами и мишенями чередуются с квадратами в цветных оправах. Блики на коронах и флаконах делают маленькие иконки заметными внутри плотной сетки 7×7. Дальняя крепость размыта, а сучки и верёвки деревянной рамы читаются чётко.

[Кадры контрольного сеанса · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `9e0e518818aa9e6fc316`

[Источник](https://paperclip.live.engine.io/knight-fall/v13/)

## Рыцари появляются из кластерных выигрышей

*Настройки клиента*

После выигрышных кластеров возникают липкие Knight Wild. Если несколько wild участвуют в одной выигрышной группе, их множители перемножаются, до ×2500. Для четырёх, пяти и шести Bonus указаны 10, 12 и 15 FS.

[Источник](https://paperclip.live.engine.io/knight-fall/v13/assets/index-BFgEKvIM.js)

## Проверка для своего прототипа

*Гипотеза*

Покажи две отметки ×n в составе одного кластера до их объединения. Проверь обратный случай с двумя wild в разных группах, чтобы одинаковая вспышка не обещала общее умножение.

[Источник](https://paperclip.live.engine.io/knight-fall/v13/assets/index-BFgEKvIM.js)

## Публичный повтор максимального выигрыша · BASE

*Источник повтора*

На карточке Knight Fall кнопка Watch the max win replay вернула прямой адрес официального игрового клиента. Сохранена ссылка на конкретный публичный исход 121581 в режиме BASE, клиент v13, версия математики 2. Кнопка вернула для этого исхода максимум 10 000×. При повторном запросе сайт может выбрать другой исход. Экранные события и их длительность по ответу кнопки не определены.

[Источник](https://paperclip.live.stake-engine.com/knight-fall/v13/?replay=true&game=019b3bb9-7f91-7e8f-ba94-60c0691eed7b&version=2&mode=BASE&event=121581&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/knight-fall/)

## Wild меняют позиции между каскадами, а последний работает уже по ×2 500

*Данные повтора*

Четыре отмеченные позиции дают десять вращений. В первом бонусном раскрытии Wild ×3 превращает базу 0,1× в 0,3×. Между каскадами журнал задаёт переходы Wild с исходными и конечными координатами, например с позиции 6/2 на 1/4, где записан ×9. В последнем вращении присутствуют три множителя, и комбинация с той же базой 0,1× теперь даёт 250× под ×2 500. Последний набор каскадов приносит 3 500,7× к общему итогу в 10 000×.

Итог раунда 121581 — 10 000× базовой ставки.

[Источник](https://rgsd.stake-engine.com/bet/replay/019b3bb9-7f91-7e8f-ba94-60c0691eed7b/2/BASE/121581)

[Источник](https://paperclip.live.stake-engine.com/knight-fall/v13/?replay=true&game=019b3bb9-7f91-7e8f-ba94-60c0691eed7b&version=2&mode=BASE&event=121581&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://bonustiime.com/slots/all-slots/knight-fall/)

## Механика опубликованного исхода · пошаговый расчёт

*Данные публичного повтора*

Раунд из официального повтора, режим `BASE`, версия математики 2, ID исхода 121581. В ответе Engine указан множитель выплаты 10000×. Множитель стоимости режима 1×. В списке состояния 87 событий. Номера ниже обозначают порядок в ответе Engine. Экранный темп исследуется отдельно по записи.

| Шаг | Фаза | Событие | Параметры ответа |
|---:|---|---|---|
| 3 | Запуск или шаг бонуса | `bonusEnter` | тип бонуса = bonus, позиций в списке 4 |
| 5 | Поле и особые события | `tumbleWin` | — |
| 8 | Завершение расчёта | `totalWin` | — |
| 84 | Поле и особые события | `cumulativeTumbleWin` | — |
| 87 | Завершение расчёта | `finalWin` | — |

По порядку первого появления типы событий шли так: `s` → `reveal` → `bonusEnter` → `bonusReveal` (10×) → `tumbleWin` (24×) → `tumbleBoard` (24×) → `cumulativeTumbleWin` (9×) → `totalWin` (9×) → `updateBoard` (6×) → `bonusExit` → `finalWin`. Полный порядок с повторами, координатами и исходными значениями сохранён в файле. Поля amount и total внутри отдельных событий приведены в единицах этой сборки.

Листать события и смотреть состав поля · `Ход повтора.html#game=197`

[Читать последовательность · 87 шагов · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `9affd429a50d82a8a6c1`

[Последовательность событий и параметры раунда · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) · `8636fdd692417b0f175d`

[Открыть этот повтор в официальном клиенте](https://paperclip.live.stake-engine.com/knight-fall/v13/?replay=true&game=019b3bb9-7f91-7e8f-ba94-60c0691eed7b&version=2&mode=BASE&event=121581&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

[Источник](https://rgsd.stake-engine.com/bet/replay/019b3bb9-7f91-7e8f-ba94-60c0691eed7b/2/BASE/121581)

## Рыцарь умещается в квадратную оправу · иллюстрация издателя

*Обложка*

В вертикальной плитке персонажа помещают внутрь отдельного зелёно-золотого квадрата. Белый заголовок расположен под ним. Такой контур помогает использовать тот же мотив в уменьшенном игровом символе.

[Опубликованная иллюстрация · Engine Insights · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) · `56a9f0183bbf5677c0c5`

[Источник](https://studio.engine.io/api/asset/image/019b3bb9-c709-7060-b361-08392ab555c0)

## В двух спинах символы занимают сперва нижний левый угол сетки

*Серия кадров*

В Knight Fall предметы падают в поле 7×7. Два разных промежуточных кадра показывают заполненный нижний левый угол и большие пустые участки справа. В одном из них у верхнего края ещё виден отдельный фиолетовый флакон, пока под ним сохраняется свободное место. Такая серия подходит для проверки порядка входа колонок: сделай снимок при заполнении первой трети сетки и посмотри, куда ведёт глаз граница уже упавших предметов.

[41.30–41.41 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `a531f7ea7d687f724db6`

[50.78–51.38 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `38c70e307c4e47a0a6c2`

[7.62–8.23 с после команды спина · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `6a921a7f00f3bc5b9ec9`

[Источник](https://paperclip.live.engine.io/knight-fall/v13/)

## Отключение усилителя меняет сторону при повороте телефона

*Серия кадров*

В подтверждении Extra Chance указана цена $3 за спин и пятикратное повышение шанса вызвать бонус. После подтверждения широкая панель показывает DISABLE слева, а вертикальная — справа от спина. На обоих кадрах режим подписан EXTRA CHANCE $3.00, сетка совпадает до отдельных корон и мешков. Сверяй такую пару по одной раскладке, чтобы отделить переразмещение управления от смены фазы спина.

[69.83–70.98 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `965f51a697fe6c628927`

[18.84–19.48 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `908fa3749cf57537ce16`

[104.95–105.47 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `fbcd70cefeb72888e27d`

[Источник](https://paperclip.live.engine.io/knight-fall/v13/)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 30. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 5 демораунда(ов).

[Кадр сеанса · 2.80–2.84 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `acf923dd80680b25ed41`

[Кадр сеанса · 6.56–6.92 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `16f82ad6a04425fcb88a`

[Кадр сеанса · 9.81–10.45 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `44d6d967b5fb67f0b489`

[Кадр сеанса · 11.11–11.75 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `9e0e518818aa9e6fc316`

[Кадр сеанса · 14.66–15.28 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `c29b3ea0c0720d0fdd49`

[После ввода спина · 1.09–1.78 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `7567687418aaca7ebf81`

[После ввода спина · 2.89–3.47 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `fb96316bb92680a01032`

[После ввода спина · 4.73–5.33 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `06937cb09a9f192ba9fa`

[После ввода спина · 7.62–8.23 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `6a921a7f00f3bc5b9ec9`

[Кадр сеанса · 29.41–29.56 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `c453e894c63bb7c010c2`

[Кадр сеанса · 30.59–31.19 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `bcf7b05ed8bcdf836736`

[Кадр сеанса · 32.97–33.06 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `6e5effa27c23fff61d05`

[Кадр сеанса · 35.34–35.44 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `27001899062297e21847`

[Кадр сеанса · 37.16–37.73 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `45447435449cf9615c54`

[Кадр сеанса · 38.91–39.50 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `7cc2f3541c46bdefad62`

[Кадр сеанса · 41.30–41.41 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `a531f7ea7d687f724db6`

[Кадр сеанса · 43.80–44.89 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `95f3e5c82bd043edc29d`

[Кадр сеанса · 46.62–47.23 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `d219cbedb033dc4bfe25`

[Кадр сеанса · 48.42–49.00 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `f02eb681ad1ac44cff55`

[Кадр сеанса · 50.78–51.38 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `38c70e307c4e47a0a6c2`

[Кадр сеанса · 53.16–53.30 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `3192ef9d1a18c026b313`

[Кадр сеанса · 55.53–56.14 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `4059550f91e2f8b31e99`

[Кадр сеанса · 65.08–65.77 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `2502798d921b965ccc91`

[Кадр сеанса · 69.83–70.98 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `965f51a697fe6c628927`

[После подтверждения в демо · 0.50–1.14 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `045b92780499706f98df`

[После подтверждения в демо · 3.42–3.56 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `0c332b6191078e582353`

[После подтверждения в демо · 7.59–8.23 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `648ad919ff5f857a5dfd`

[После подтверждения в демо · 11.12–11.72 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `76a9f9941907b834864b`

[После подтверждения в демо · 14.69–14.81 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `2bebc503992df55be05e`

[После подтверждения в демо · 18.84–19.48 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `908fa3749cf57537ce16`

[Источник](https://paperclip.live.engine.io/knight-fall/v13/)

## Компоновка интерфейса при смене ориентации

*Серия кадров*

В завершение того же демосеанса окно браузера последовательно изменено до 390×844 и 844×390. Кадры позволяют сравнить область поля, размер кнопок и положение панели в состоянии, в котором находилась игра. Ввод с сенсорного экрана в этом сеансе не проверялся.

[Портретное окно · 390×844 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `fbcd70cefeb72888e27d`

[Альбомное окно · 844×390 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `2466b71b49bbdc09c61f`

[Источник](https://paperclip.live.engine.io/knight-fall/v13/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `s` → `reveal` → `finalWin`.
- Ответ 2, нулевая выплата. `s` → `reveal` → `finalWin`.
- Ответ 3, нулевая выплата. `s` → `reveal` → `finalWin`.
- Ответ 4, нулевая выплата. `s` → `reveal` → `finalWin`.
- Ответ 5, нулевая выплата. `s` → `reveal` → `finalWin`.

[Источник](https://paperclip.live.engine.io/knight-fall/v13/)

## Движение до ввода · сравнение кадров

*Серия кадров*

От окончания первого захвата до начала второго прошло 2,91 с. При делении экрана на девять зон больше всего изменившихся пикселей оказалось вверху слева. Изменения выше порога затронули около 2,8% уменьшенного кадра. Слева и посередине показаны исходные состояния, справа изменения выделены тёплым цветом. Между захватами не подавалась команда спина, наведения или нажатия. Причину движения можно уточнить по видео.

[Два состояния до спина и карта различий · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `a31ea039c2c0feb099c2`

[Источник](https://paperclip.live.engine.io/knight-fall/v13/)

## После команды спина · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После команды спина · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `94da98edece62d3f8c5b`

[Источник](https://paperclip.live.engine.io/knight-fall/v13/)

## Базовый спин 2 без выплаты · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Базовый спин 2 без выплаты · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `87c3d297c33a5461f017`

[Источник](https://paperclip.live.engine.io/knight-fall/v13/)

## Базовый спин 3 без выплаты · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Базовый спин 3 без выплаты · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `dbe89725c87465239cd0`

[Источник](https://paperclip.live.engine.io/knight-fall/v13/)

## Базовый спин 4 без выплаты · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[Базовый спин 4 без выплаты · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `06d5652b351788b53a47`

[Источник](https://paperclip.live.engine.io/knight-fall/v13/)

## После подтверждения режима · кадры по времени

*Кадры демо*

В одной серии собраны 4 последовательных снимка из сеанса с подтверждённым демораундом. Метка под каждым снимком показывает начало и конец захвата относительно ввода. Между снимками есть пропуски. По ним можно сопоставить раскладку, акценты и положение суммы.

[После подтверждения режима · последовательность кадров · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `47f54d750527f0734463`

[Источник](https://paperclip.live.engine.io/knight-fall/v13/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 19 с от открытия. Действие на окне подтверждения отмечено около 74 с.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/9c2615e0f13f3e51642b.webm)

[Источник](https://paperclip.live.engine.io/knight-fall/v13/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 6,1 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 5,8 с от начала аудиозаписи (-27,0 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 60–250 Гц (56% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/34ca90f86e3430b8f9b8.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `98352dc506e2761c7c65`

[Источник](https://paperclip.live.engine.io/knight-fall/v13/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 0.052 с | `kf_sounds.ogg` | shared_click |

[Источник](https://paperclip.live.engine.io/knight-fall/v13/assets/kf_sounds.json)

## Запись экрана официального повтора

*Кадры публичного повтора*

Запись окна официального клиента v13. Адрес ведёт к фиксированному исходу 121581 в режиме BASE. Сохранены видимые состояния от загрузки до конца наблюдения. Ссылка ведёт к этому исходу в официальном просмотрщике. Какие фазы действительно попали на экран, отмечено в наблюдениях за этим сеансом.

Все кадры записи по времени · 47 · `references/replay-scenes/205/Кадры.html`

[Окно повтора · 3,72 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `c73bf3931de82d114411`

[Окно повтора · 71,67 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `968a9a673eb9185b050c`

[Окно повтора · 149,45 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `b970621952c443195237`

[Окно повтора · 253,95 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `527bb38235e6e3ab79e9`

[Открытие и просмотр повтора · видео без звука](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/8fb1bccd5d7e6cf4f75b.webm)

[Источник](https://paperclip.live.stake-engine.com/knight-fall/v13/?replay=true&game=019b3bb9-7f91-7e8f-ba94-60c0691eed7b&version=2&mode=BASE&event=121581&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Четыре замка сменяет витрина рыцарей

*Кадры публичного повтора*

Когда поле заполняется, голубые башни в разных частях доски остаются яркими, остальные клетки темнеют. Заставка KNIGHT BONUS обещает 10 FREE SPINS. Центральному рыцарю с мечом подписали 2500×, двум золотым фигурам по бокам — по 100×. Под рисунком прямо сказано, что совмещение полученных из кластеров рыцарей с другими рыцарями и манекенами увеличивает множитель вплоть до 2500×. Для своего вводного экрана проверь, различимы ли максимальное значение на иллюстрации и начальное состояние поля.

[Кадр повтора · 14,78 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `9d620dfc6f7bcf73f637`

[Кадр повтора · 19,44 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `7452bf7866e00af03d8a`

[Кадр повтора · 31,30 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `29c96b59878e46615073`

[Источник](https://paperclip.live.stake-engine.com/knight-fall/v13/?replay=true&game=019b3bb9-7f91-7e8f-ba94-60c0691eed7b&version=2&mode=BASE&event=121581&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Выплату можно восстановить по двум последовательным формулам

*Кадры публичного повтора*

При девяти оставшихся спинах четыре медных щита выделены на тёмном поле, поверх написано 0.10×3. Когда щиты исчезают, на их месте светится круг, в центре появляется 0.30; столько же уже стоит в WIN слева, пока отдельно справа сохраняется TOTAL WIN $0.00. На другой группе формулу 0.10×8 сменяет число 0.80. Такой повтор позволяет проверить два места своего расчёта — успевает ли зритель прочитать множители до исчезновения группы и отличает ли выплату этого шага от итога всей серии.

[Кадр повтора · 48,55 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `0c7d75196341ba43bc7d`

[Кадр повтора · 53,86 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `600efe2753fc08c66082`

[Кадр повтора · 104,94 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `b0d9f5f10eb5edc11f4b`

[Кадр повтора · 110,27 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `60c022db2a26ddce3dc8`

[Источник](https://paperclip.live.stake-engine.com/knight-fall/v13/?replay=true&game=019b3bb9-7f91-7e8f-ba94-60c0691eed7b&version=2&mode=BASE&event=121581&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Большая цифра закрывает поле, банк серии обновляется на следующем ходе

*Кадры публичного повтора*

Белое число в бирюзовой обводке растёт с 5.49 до 10.70. За ним остаются те же символы, TOTAL WIN ещё $3.20, видно семь оставшихся спинов. Когда борд вновь освещён и в нём появились пустоты, банк показывает $13.90 и осталось шесть. Сумма прошлого шага $10.70 ещё доступна в WIN слева. Последний отснятый кадр всё ещё показывает шесть спинов. Проверь в своём счётчике кадр передачи суммы в общий банк и возврат внимания с центра к следующей раскладке.

[Кадр повтора · 229,02 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `bd21afe812cf8377c8eb`

[Кадр повтора · 233,77 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `42cd5a4d236f2755fac1`

[Кадр повтора · 239,11 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `69f68fd67a44b9d9acf9`

[Кадр повтора · 253,95 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `527bb38235e6e3ab79e9`

[Источник](https://paperclip.live.stake-engine.com/knight-fall/v13/?replay=true&game=019b3bb9-7f91-7e8f-ba94-60c0691eed7b&version=2&mode=BASE&event=121581&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Граница видеозаписи повтора · Виден ход игры

*Проверка воспроизведения*

Запись охватывает игровые события этого исхода. Итоговый экран остаётся за пределами подтверждённого фрагмента.

[Виден ход игры · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) · `69f68fd67a44b9d9acf9`

[Источник](https://paperclip.live.stake-engine.com/knight-fall/v13/?replay=true&game=019b3bb9-7f91-7e8f-ba94-60c0691eed7b&version=2&mode=BASE&event=121581&currency=USD&amount=1000000&lang=en&device=desktop&social=false&demo=true&rgs_url=rgsd.stake-engine.com)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 4, именованных клипов — 66. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| kf_screens.skel · epicwin · `Анимации.html#game=197&q=kf_screens.skel+epicwin` | Длительность 7,83333 с | Метки 0,93333 с — `big` / 2,5 с — `super` / 3,9 с — `mega` / 5,63333 с — `epic`. Кости `slot_num2`, `bigwin`, `radial2`, `radial4`. |
| kf_reelhouse.skel · 1_splash_intro · `Анимации.html#game=197&q=kf_reelhouse.skel+1_splash_intro` | Длительность 1,76667 с | Кости `splash_tile_1`, `splash_tile_2`, `splash_tile_3`, `title`. |
| kf_background.skel · shake · `Анимации.html#game=197&q=kf_background.skel+shake` | Длительность 0,26667 с | Кости `bg_cont`. |
| kf_symbols.skel · bonus_land · `Анимации.html#game=197&q=kf_symbols.skel+bonus_land` | Длительность 1,33333 с | Кости `bonus`, `bonus_castle2`, `radial`, `bonusp_1`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=197`

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

На тёмном поле выделены несколько освещённых ячеек, а небольшая формула висит непосредственно над ними.

При Epic Win экран отдаёт центр красному персонажу и надписи, крупное 1107,50 находится ниже фигуры. Поле и нижняя панель остаются различимыми за оверлеем.

Опубликованные изображения самой игры из галереи BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны. Текущий ранг сверяется отдельно в Engine Insights.

[Источник](https://bonustiime.com/slots/all-slots/knight-fall/)

## Бонусный режим · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/02/Knight-Fall-slot-feature-wild-multiplier.webp)

[Knight Fall · бонусный режим · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `7b7c96c4af30def63d60`

[Источник](https://bonustiime.com/slots/all-slots/knight-fall/)

## Экран выигрыша · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/02/Knight-Fall-slot-big-win.webp)

[Knight Fall · экран выигрыша · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `1ce21981ceb674fd7b7b`

[Источник](https://bonustiime.com/slots/all-slots/knight-fall/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/02/Knight-Fall-slot-bonus-buy.webp)

[Knight Fall · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `d94e9b546820aa2511e2`

[Источник](https://bonustiime.com/slots/all-slots/knight-fall/)

## Задний план и оформление поля · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `kf_reelhouse.skel`, `kf_background.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/knight-fall/v13/assets/index-BFgEKvIM.js)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `kf_symbols.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/knight-fall/v13/assets/index-BFgEKvIM.js)

## Звуковые сигналы · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `kf_sounds.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/knight-fall/v13/assets/index-BFgEKvIM.js)

## Звуки и музыка · карта клиента

*Настройки клиента*

Имена взяты из звуковой карты этой версии. Они позволяют найти дорожки остановки, расчёта или перехода. Синхронность с жестом и слышимая громкость требуют записи.

| Группа | Идентификаторы |
|---|---|
| Посадка и остановки | `shared_reel_stop_1`, `shared_reel_stop_2`, `shared_reel_stop_3`, `shared_reel_stop_4`, `shared_reel_stop_5`, `shared_reel_stop_6`, `shared_reel_stop_7` |
| Выигрыш и счёт | `kf_bigwin`, `kf_bonus_win`, `kf_epicwin`, `kf_megawin`, `kf_superwin`, `kf_win`, `shared_totalwin`, `shared_totalwin_big` |
| Бонус | `kf_bonus_bgm`, `kf_bonus_land_0`, `kf_bonus_land_1`, `kf_bonus_land_2`, `kf_bonus_land_3`, `kf_bonus_land_4`, `kf_bonus_land_5`, `kf_bonus_win` |
| scene | `kf_base_bgm`, `kf_bonus_bgm` |

[Источник](https://paperclip.live.engine.io/knight-fall/v13/assets/kf_sounds.json)

## Скелетная анимация · длительности клипов

*Настройки клиента*

Риг `kf_screens.skel`, версия формата Spine 4.2.43, костей: 89. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| 12fs | 0.000 с |
| 15fs | 0.000 с |
| addfs | 2.067 с |
| bigwin | 2.267 с |
| bonus_intro | 1.533 с |
| bonus_outro | 0.967 с |
| epicwin | 7.833 с |
| maxwin | 10.533 с |
| megawin | 5.300 с |
| smallwin | 2.200 с |
| superwin | 3.767 с |
| totalwin_intro | 1.133 с |
| totalwin_outro | 0.833 с |

[Источник](https://paperclip.live.engine.io/knight-fall/v13/assets/kf_screens.skel)

## Задний план и оформление поля · длительности клипов

*Настройки клиента*

Риг `kf_background.skel`, версия формата Spine 4.2.43, костей: 4. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| base_enter | 0.667 с |
| bonus_enter | 0.667 с |
| idle | 6.033 с |
| shake | 0.267 с |
| zoom_in | 1.500 с |
| zoom_out | 0.967 с |

[Источник](https://paperclip.live.engine.io/knight-fall/v13/assets/kf_background.skel)

## Символы, эффекты и движение · длительности клипов

*Настройки клиента*

Риг `kf_symbols.skel`, версия формата Spine 4.2.43, костей: 93. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| bonus_land | 1.333 с |
| bonus_static | 1.233 с |
| bonus_win | 1.333 с |
| dissolve | 0.500 с |
| dummy_land | 0.767 с |
| dummy_merge | 1.333 с |
| dummy_static | 0.000 с |
| dummy_win | 0.767 с |
| h1_land | 0.500 с |
| h1_static | 0.000 с |
| h1_win | 0.567 с |
| h2_land | 0.500 с |
| h2_static | 0.000 с |
| h2_win | 0.567 с |
| h3_land | 0.500 с |
| h3_static | 0.000 с |
| h3_win | 0.567 с |
| l1_static | 0.000 с |
| l1_win | 0.567 с |
| l2_static | 0.000 с |
| l2_win | 0.567 с |
| l3_static | 0.000 с |
| l3_win | 0.567 с |
| l4_static | 0.000 с |
| l4_win | 0.567 с |
| wild_merge | 0.767 с |
| wild_move_fade | 0.667 с |
| wild_move_fade_special | 1.167 с |
| wild_spawn | 1.233 с |
| wild_static | 2.633 с |
| wild_win | 0.600 с |

[Источник](https://paperclip.live.engine.io/knight-fall/v13/assets/kf_symbols.skel)

## Показатели Engine Insights

*Справка*

Оборот 2 309 509 USD · игроков 3 623 · ставок 492 915 · RTP 96.00% · дата релиза по данным Engine 2026-02-16.

[Источник](https://studio.engine.io/insights/games/paperclip/knight-fall?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Отдельного разбора пока нет |
| Поле, рисовка и нижняя панель | Серия кадров · Кадры публичного повтора · Настройки клиента |
| Символы и их движение | Данные повтора · Серия кадров · Кадры публичного повтора · Настройки клиента |
| Выигрыш и крупные суммы | Настройки клиента · Источник повтора · Данные повтора · Данные публичного повтора · Журнал демо · Кадры демо · Кадры публичного повтора · Опубликованный кадр |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Серия кадров · Кадры демо · Кадры публичного повтора · Опубликованный кадр |
| Вход в бонус | Кадры демо · Кадры публичного повтора |
| Бонусная игра | Данные публичного повтора · Кадры публичного повтора · Опубликованный кадр |
| Выход и зачисление | Отдельного разбора пока нет |
| Маскот и взаимодействия | Отдельного разбора пока нет |
| Задний план и эффекты | Серия кадров · Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Запись демо · Журнал демо · Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `39068186e7359bba1fcd`

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `9e0e518818aa9e6fc316` | `references/observed/205/field.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `cdd2c6d7f41a07f93b76` | `Ход повтора.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `9affd429a50d82a8a6c1` | `references/replays/197.md` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `8636fdd692417b0f175d` | `references/replays/197.json` | [atlas-files-049.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-049.zip) |
| `56a9f0183bbf5677c0c5` | `references/studio-media/205-0.jpg` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `a531f7ea7d687f724db6` | `references/observed/205/base-repeat-3-3.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `38c70e307c4e47a0a6c2` | `references/observed/205/base-repeat-4-3.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `6a921a7f00f3bc5b9ec9` | `references/observed/205/spin-d.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `965f51a697fe6c628927` | `references/observed/205/buy-choice.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `908fa3749cf57537ce16` | `references/observed/205/feature-6.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `fbcd70cefeb72888e27d` | `references/observed/205/layout-portrait.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `acf923dd80680b25ed41` | `references/observed/205/launch-initial.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `16f82ad6a04425fcb88a` | `references/observed/205/opening.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `44d6d967b5fb67f0b489` | `references/observed/205/entry-1.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `c29b3ea0c0720d0fdd49` | `references/observed/205/idle-b.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `7567687418aaca7ebf81` | `references/observed/205/spin-a.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `fb96316bb92680a01032` | `references/observed/205/spin-b.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `06937cb09a9f192ba9fa` | `references/observed/205/spin-c.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `c453e894c63bb7c010c2` | `references/observed/205/base-repeat-2-1.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `bcf7b05ed8bcdf836736` | `references/observed/205/base-repeat-2-2.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `6e5effa27c23fff61d05` | `references/observed/205/base-repeat-2-3.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `27001899062297e21847` | `references/observed/205/base-repeat-2-4.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `45447435449cf9615c54` | `references/observed/205/base-repeat-3-1.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `7cc2f3541c46bdefad62` | `references/observed/205/base-repeat-3-2.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `95f3e5c82bd043edc29d` | `references/observed/205/base-repeat-3-4.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `d219cbedb033dc4bfe25` | `references/observed/205/base-repeat-4-1.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `f02eb681ad1ac44cff55` | `references/observed/205/base-repeat-4-2.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `3192ef9d1a18c026b313` | `references/observed/205/base-repeat-4-4.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `4059550f91e2f8b31e99` | `references/observed/205/controls-attempt.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `2502798d921b965ccc91` | `references/observed/205/panel-1.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `045b92780499706f98df` | `references/observed/205/feature-1.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `0c332b6191078e582353` | `references/observed/205/feature-2.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `648ad919ff5f857a5dfd` | `references/observed/205/feature-3.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `76a9f9941907b834864b` | `references/observed/205/feature-4.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `2bebc503992df55be05e` | `references/observed/205/feature-5.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `2466b71b49bbdc09c61f` | `references/observed/205/layout-landscape.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `a31ea039c2c0feb099c2` | `references/observed/205/idle-motion.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `94da98edece62d3f8c5b` | `references/observed/205/spin-sequence.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `87c3d297c33a5461f017` | `references/observed/205/base-repeat-2.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `dbe89725c87465239cd0` | `references/observed/205/base-repeat-3.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `06d5652b351788b53a47` | `references/observed/205/base-repeat-4.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `47f54d750527f0734463` | `references/observed/205/feature-sequence.jpg` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `9c2615e0f13f3e51642b` | `references/observed/205/demo.webm` | [9c2615e0f13f3e51642b.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/9c2615e0f13f3e51642b.webm) |
| `34ca90f86e3430b8f9b8` | `references/observed/205/spin.opus` | [34ca90f86e3430b8f9b8.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/34ca90f86e3430b8f9b8.opus) |
| `98352dc506e2761c7c65` | `references/observed/205/audio-levels.png` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
| `882a315e726d99b11eb8` | `references/replay-scenes/205/Кадры.html` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `c73bf3931de82d114411` | `references/replay-scenes/205/open-0.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `968a9a673eb9185b050c` | `references/replay-scenes/205/play-7.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `b970621952c443195237` | `references/replay-scenes/205/play-21.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `527bb38235e6e3ab79e9` | `references/replay-scenes/205/play-40.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `8fb1bccd5d7e6cf4f75b` | `references/replay-scenes/205/replay.webm` | [8fb1bccd5d7e6cf4f75b.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/8fb1bccd5d7e6cf4f75b.webm) |
| `9d620dfc6f7bcf73f637` | `references/replay-scenes/205/open-3.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `7452bf7866e00af03d8a` | `references/replay-scenes/205/open-4.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `29c96b59878e46615073` | `references/replay-scenes/205/play-0.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `0c7d75196341ba43bc7d` | `references/replay-scenes/205/play-3.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `600efe2753fc08c66082` | `references/replay-scenes/205/play-4.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `b0d9f5f10eb5edc11f4b` | `references/replay-scenes/205/play-13.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `60c022db2a26ddce3dc8` | `references/replay-scenes/205/play-14.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `bd21afe812cf8377c8eb` | `references/replay-scenes/205/play-35.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `42cd5a4d236f2755fac1` | `references/replay-scenes/205/play-36.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `69f68fd67a44b9d9acf9` | `references/replay-scenes/205/play-37.jpg` | [atlas-files-048.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-048.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `7b7c96c4af30def63d60` | `references/published-scenes/paperclip--knight-fall-1.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `1ce21981ceb674fd7b7b` | `references/published-scenes/paperclip--knight-fall-2.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `d94e9b546820aa2511e2` | `references/published-scenes/paperclip--knight-fall-3.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `39068186e7359bba1fcd` | `references/production/197-knight-fall.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
