# Conductor of Death · Paperclip Gaming

[Все 200 карточек](../games.md) · [Как открыть кадр или запись](../media.md)

№169 среди слотов, №176 в общей таблице Engine. 5 ноября — 4 декабря 2026 года, 30 полных дней · место по обороту.

[Engine Insights](https://studio.engine.io/insights/games/paperclip/conductor-of-death?range=30d) · [Демо](https://affiliate.engine.io/v1/game/url/studio/paperclip/conductor-of-death)

## Рисовка и читаемость · Контурная иллюстрация, Плоская заливка

*Серия кадров*

Тонкие чёрные штрихи на костях и складках мантии контрастируют с почти плоской силуэтной архитектурой дальнего плана. Черепа повторяются и в клетках, и в куче у основания рамы. Зелёная, жёлтая, фиолетовая или красная деталь на маленькой иконке помогает различить похожие светлые формы.

[Смычок продолжает двигаться, пока кладбищенская сетка пуста · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `b23831977c242e458a23`

[Источник](https://paperclip.live.engine.io/conductor-of-death/v4/)

## Нота принадлежит границе кластеров

*Справка*

Поле 6×5 платит за пять и более одинаковых соседей по горизонтали или вертикали. У кластера срабатывает Note Wild с множителем. Персонаж — скелет-скрипач, а символ ноты связывает расчёт с музыкальной темой.

[Источник](https://studio.engine.io/insights/games/paperclip/conductor-of-death?range=30d)

## Проверка для своего прототипа

*Гипотеза*

Проверь кадр, где нота находится между группами. При подаче двух групп подсвечивай вклад ноты для каждой оплаты, иначе одна из сумм кажется взятой с потолка.

[Источник](https://studio.engine.io/insights/games/paperclip/conductor-of-death?range=30d)

## Смычок продолжает двигаться, пока кладбищенская сетка пуста

*Серия кадров*

На первом кадре шесть дорожек совершенно пусты. На рамке остаются скелеты и черепа, а справа музыкант держит смычок почти горизонтально. На следующем сетка уже заполнена черепами с разноцветными инструментами. Предплечье скрипача поднято и угол смычка изменился. Черепа у ног и костяные колонны рамки занимают прежнее место, поэтому жест читается независимо от замены символов.

[пустые дорожки и положение смычка · окно съёмки 35,8–36,5 с от начала этого сеанса · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `0d02366af03c35c64a9a`

[заполненная сетка и поднятый смычок · окно съёмки 41,2–41,8 с от начала этого сеанса · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `b23831977c242e458a23`

[Источник](https://paperclip.live.engine.io/conductor-of-death/v4/)

## Музыкальные слои базы и бонусов вызываются в одном пакете

*Журнал демо*

После p_cndct_game_enter на 2,335 с клиент за 2 мс вызвал музыкальные слои базы l0, l1 и l2, фоновую петлю и слои бонусных тем overture и epic_requiem. Такие имена позволяют выделить момент общей подготовки музыкальных дорожек. В этом сеансе была техническая пауза. Сам пакет запусков не доказывает, что в эту секунду игрок слышал все перечисленные темы. Отдельные вызовы p_cndct_symbols_land_1 и p_cndct_symbols_land_0 отмечены позже, на 3,511 и 3,982 с.

Отметки одного демосеанса отсчитаны от команды спина. Это время вызовов Web Audio в браузере. Для измерения слышимого начала, громкости и наложения дорожек нужен звукозаписанный сигнал.

[Источник](https://paperclip.live.engine.io/conductor-of-death/v4/assets/cod_sounds.json)

[Источник](https://paperclip.live.engine.io/conductor-of-death/v4/)

## У скрипача меняется направление смычка · рендер рига

*Рендер рига*

Сидящий среди надгробий скелет в капюшоне держит скрипку у подбородка. На 0,651 с светлый смычок вынесен вправо положе, на 1,383 и 2,155 с его конец заметно ниже. Драпировка и ряд черепов у земли помогают видеть это движение по отношению к неподвижным деталям. Если поставить музыканта у поля, сверь размах смычка с границей ближайшей клетки.

Публичная сборка v4, экспорт Spine 4.3.23, клип win. Шесть поз рассчитаны официальным spine-pixi-v8 4.3.13 при постоянном масштабе. Метки относятся к локальному времени клипа. Фактический запуск в игре проверяется по записи. [Атлас рига](https://paperclip.live.engine.io/conductor-of-death/v4/assets/sd/cod_master.atlas)

[Шесть поз · win · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `dcca2d193059375ca8ee`

[Источник](https://paperclip.live.engine.io/conductor-of-death/v4/assets/cod_character.skel)

## Музыканты окружают игровое поле · иллюстрация издателя

*Обложка*

Официальный панорамный арт помещает маленький участок сетки между фигурами скелетов. Бирюзовый свет проходит сквозь кости и дымку, коричнево-золотые детали отмечают инструменты. Это видимая связь темы музыки с окружением поля.

[Опубликованная иллюстрация · Engine Insights · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) · `a3dabaab313f9be1046c`

[Источник](https://studio.engine.io/api/asset/image/01a17bbd-89ab-761d-b2f4-b96b6532754a)

## Выигравшие черепа оказываются на переднем плане

*Серия кадров*

После остановки Conductor of Death фон и обычные символы потемнели. В левой части поля стоят яркие черепа с жёлтыми деталями и зелёным числом, внизу отдельно указан WIN $0.60. Скрипач за правой стойкой остался читаем. При подобном выигрыше проследи, куда попадает взгляд первым, если периферийный маскот движется в тот же момент.

[25.12–25.89 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `81008e03f5da17de3129`

[59.77–60.91 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `2f591b528c593b3e4f5c`

[Источник](https://paperclip.live.engine.io/conductor-of-death/v4/)

## Гарантия на карточке и на поле показана разными средствами

*Серия кадров*

Подтверждение SUPER BONUS за $300 показывает три плашки 10× над словом GUARANTEED. Текст уточняет, что десять FS начинаются с Note Wild и его множитель не опустится ниже 5×. В следующей последовательности слева стоят два красных символа, справа ещё один проявляется среди синих лучей и нот. В своём входе проверь согласованность крупной иллюстрации и текстового минимума.

[71.62–73.27 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `b05b60cb4470d8057951`

[7.09–7.77 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `66d73679c186327061be`

[17.98–18.86 с после действия на подтверждении · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `31bfc58f5ae755de88ba`

[Источник](https://paperclip.live.engine.io/conductor-of-death/v4/)

## В телефоне скрипач оказывается над выигрышной группой

*Серия кадров*

В портрете верхнюю половину занимает небо с замком. Маскот за верхней рамой держит скрипку правее логотипа, под ними на затемнённом поле выделены фиолетовые черепа и зелёное 0.30. Даже при открытых слева аудиоползунках виден центр доски. Для мобильного макета проверь, не перекрывает ли меню ту часть комбинации, к которой герой привлекает внимание.

[59.77–60.91 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `2f591b528c593b3e4f5c`

[106.62–107.73 с от открытия демо · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `ea727f7c13577e564fe5`

[Источник](https://paperclip.live.engine.io/conductor-of-death/v4/)

## Между вспышкой удаляемых символов и суммой следующего каскада проходит 2,52 секунды

*Замер по записи*

В обычном спине со ставкой $1 две группы выигравших черепов исчезают. На 56,56 с в ячейках ещё видны тёмные промежутки, а на 56,60 с места удалённых символов окрашивает яркая красная вспышка. На 59,08 с уже видны новые символы, все ещё одинаково освещённые. На 59,12 с фон вокруг новой группы темнеет и в поле появляется сумма 0.15. От первого красного кадра до первого кадра со следующей суммой прошло 2,52 с по непрерывной записи, шаг 0,04 с, неопределённость интервала до 0,04 с. В этот отрезок входят рассеивание вспышки, падение и заполнение поля. В своём каскаде сравни эти три части отдельно, прежде чем менять скорость вращения.

[Две границы между соседними каскадами. Время дано по записи · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) · `c19f35493d6cb51b716b`

[Источник](https://paperclip.live.engine.io/conductor-of-death/v4/)

## Кадры контрольного сеанса

*Серия кадров*

Окно демо 880×550. Сохранено кадров: 26. Интервал под снимком отсчитывается на компьютере наблюдателя и включает получение изображения. Клиент получил ответы для 3 демораунда(ов). В этом сеансе браузер приостанавливался по загрузке компьютера. Интервалы подходят только для навигации по снимкам.

[Кадр сеанса · 2.77–2.80 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `5de5f537b1268d2e7432`

[Кадр сеанса · 7.05–7.09 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `3ef5f26b3578e134ab0f`

[Кадр сеанса · 8.67–9.75 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `f7e482666733abcfd9ac`

[Кадр сеанса · 12.69–13.84 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `25c226dc59efb82ef988`

[Кадр сеанса · 18.00–19.28 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `5b549c4ed2c36de2a36e`

[Кадр сеанса · 22.83–24.05 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `517856a6d58ce3a9aa2b`

[Кадр сеанса · 25.12–25.89 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `81008e03f5da17de3129`

[Кадр сеанса · 27.50–28.28 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `15815f848505892c6f2e`

[После ввода спина · 1.56–1.73 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `4d716afa56569a781e7e`

[После ввода спина · 2.72–3.45 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `0d02366af03c35c64a9a`

[После ввода спина · 4.73–5.27 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `9686365e5d8adceea5d5`

[После ввода спина · 8.08–8.73 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `b23831977c242e458a23`

[Кадр сеанса · 44.19–44.95 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `7762f02ed6cc5b52b1ca`

[Кадр сеанса · 46.59–47.30 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `feae3438f3009305fdf8`

[Кадр сеанса · 48.98–49.62 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `a988e722927417403d7d`

[Кадр сеанса · 51.91–52.67 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `b1970c51741d81ca910c`

[Кадр сеанса · 53.72–54.45 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `6355891b204f2dcfe2b0`

[Кадр сеанса · 59.77–60.91 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `2f591b528c593b3e4f5c`

[Кадр сеанса · 68.08–69.84 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `a8ac362bb162debdcc7e`

[Кадр сеанса · 71.62–73.27 с от открытия · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `b05b60cb4470d8057951`

[После подтверждения в демо · 0.55–1.30 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `370bd0751bcb6f2a1657`

[После подтверждения в демо · 3.58–4.20 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `66c614d10f69c6d573fa`

[После подтверждения в демо · 7.09–7.77 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `66d73679c186327061be`

[После подтверждения в демо · 10.55–11.34 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `0575ec08f078c9b4a45d`

[После подтверждения в демо · 14.70–15.41 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `112db1ede5efba867caf`

[После подтверждения в демо · 17.98–18.86 с · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `31bfc58f5ae755de88ba`

[Источник](https://paperclip.live.engine.io/conductor-of-death/v4/)

## Компоновка интерфейса при смене ориентации

*Серия кадров*

В завершение того же демосеанса окно браузера последовательно изменено до 390×844 и 844×390. Кадры позволяют сравнить область поля, размер кнопок и положение панели в состоянии, в котором находилась игра. Ввод с сенсорного экрана в этом сеансе не проверялся.

[Портретное окно · 390×844 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `ea727f7c13577e564fe5`

[Альбомное окно · 844×390 · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `dae6fe2ec6ae1d920e77`

[Источник](https://paperclip.live.engine.io/conductor-of-death/v4/)

## Расчёт спина · события демораунда

*Журнал демо*

Типы событий в порядке первого появления. Число в скобках — сколько раз тип встретился. Серверный ответ подтверждает состав результата. Кадры и звук служат отдельным свидетельством его показа.

- Ответ 1, нулевая выплата. `s` → `reveal` → `cumulativeTumbleWin` → `finalWin`.
- Ответ 2, есть выплата. `s` → `reveal` → `tumbleWin` (2×) → `tumbleBoard` (2×) → `cumulativeTumbleWin` → `finalWin`.
- Ответ 3, есть выплата. `s` → `reveal` → `tumbleWin` (15×) → `tumbleBoard` (15×) → `cumulativeTumbleWin` (12×) → `bonusEnter` → `bonusReveal` (11×) → `crescendo` (5×) → `totalWin` (11×) → `bonusRetrigger` → `bonusExit` → `finalWin`.

[Источник](https://paperclip.live.engine.io/conductor-of-death/v4/)

## Видео демосеанса

*Запись демо*

Непрерывная запись окна браузера на демонстрационном балансе. У этого WebM только видеодорожка. Ориентир для перемотки к команде спина — около 33 с от открытия. Действие на окне подтверждения отмечено около 78 с. Во время записи была техническая пауза по нагрузке компьютера.

[Воспроизвести демосеанс](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/7f3b5864564978a9c74d.webm)

[Источник](https://paperclip.live.engine.io/conductor-of-death/v4/)

## Звук контрольного спина

*Запись демо*

Отдельная запись выхода Web Audio в момент подачи команды спина. Начало дорожки привязано к работе браузера. Длина фрагмента 6,2 с. Самый громкий по средней энергии участок длиной 0,1 с начинается на 5,7 с от начала аудиозаписи (-18,1 dBFS RMS). Среди измеренных полос наибольшая доля энергии пришлась на 250–1200 Гц (73% энергии в диапазоне 60–5800 Гц). График показывает сумму музыки, эффектов и остальных звуков на выходе игры. Участок можно прослушать и сопоставить с порядком событий в демо.

[Прослушать фрагмент](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/d5e32f5bd0cae41179a1.opus)

[Громкость по времени · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) · `493a917e9f9e77618b17`

[Источник](https://paperclip.live.engine.io/conductor-of-death/v4/)

## Звук спина · журнал запуска

*Журнал демо*

Отсчёт от команды спина. Web Audio сообщает о запуске буфера клиентом. У аудиоспрайта указано имя фрагмента, если имя файла и смещение однозначно совпали с таблицей той же версии. В этом окне могут запускаться фоновые дорожки.

| После ввода | Звуковой ресурс | Имя фрагмента по смещению |
|---:|---|---|
| 2.335 с | `cod_sounds.ogg` | p_cndct_game_enter |
| 2.336 с | `cod_sounds.ogg` | p_cndct_bgm_base_l0 |
| 2.337 с | `cod_sounds.ogg` | p_cndct_bgm_base_l0 |
| 2.337 с | `cod_sounds.ogg` | p_cndct_bgm_base_l1 |
| 2.337 с | `cod_sounds.ogg` | p_cndct_bgm_base_l1 |
| 2.337 с | `cod_sounds.ogg` | p_cndct_bgm_base_l2 |
| 2.337 с | `cod_sounds.ogg` | p_cndct_bgm_base_l2 |
| 2.337 с | `cod_sounds.ogg` | p_cndct_amb_base_loop |
| 2.337 с | `cod_sounds.ogg` | p_cndct_amb_base_loop |
| 2.337 с | `cod_sounds.ogg` | p_cndct_bgm_overture_bonus_l0 |
| 2.337 с | `cod_sounds.ogg` | p_cndct_bgm_overture_bonus_l0 |
| 2.337 с | `cod_sounds.ogg` | p_cndct_bgm_overture_bonus_l1 |
| 2.337 с | `cod_sounds.ogg` | p_cndct_bgm_overture_bonus_l1 |
| 2.337 с | `cod_sounds.ogg` | p_cndct_bgm_overture_bonus_l2 |
| 2.337 с | `cod_sounds.ogg` | p_cndct_bgm_overture_bonus_l2 |
| 2.337 с | `cod_sounds.ogg` | p_cndct_amb_overture_bonus_loop |
| 2.337 с | `cod_sounds.ogg` | p_cndct_amb_overture_bonus_loop |
| 2.337 с | `cod_sounds.ogg` | p_cndct_bgm_epic_requiem_bonus_l0 |
| 2.337 с | `cod_sounds.ogg` | p_cndct_bgm_epic_requiem_bonus_l0 |
| 2.337 с | `cod_sounds.ogg` | p_cndct_bgm_epic_requiem_bonus_l1 |
| 2.337 с | `cod_sounds.ogg` | p_cndct_bgm_epic_requiem_bonus_l1 |
| 2.337 с | `cod_sounds.ogg` | p_cndct_bgm_epic_requiem_bonus_l2 |
| 2.338 с | `cod_sounds.ogg` | p_cndct_bgm_epic_requiem_bonus_l2 |
| 2.338 с | `cod_sounds.ogg` | p_cndct_amb_epic_requiem_bonus_loop |
| 2.338 с | `cod_sounds.ogg` | p_cndct_amb_epic_requiem_bonus_loop |
| 2.338 с | `cod_sounds.ogg` | p_cndct_amb_creature_1 |
| 3.511 с | `cod_sounds.ogg` | p_cndct_symbols_land_1 |
| 3.982 с | `cod_sounds.ogg` | p_cndct_symbols_land_0 |

[Источник](https://paperclip.live.engine.io/conductor-of-death/v4/assets/cod_sounds.json)

## Рисовка обложки

*Обложка*

Скелет-дирижёр в синем капюшоне

[Источник](https://studio.engine.io/api/asset/image/01a056b5-370b-73d0-8fa2-8dcfc62acaaf)

## Анимации ригов · кости, слоты скелета и события

*Настройки клиента*

Файлов ригов в этой версии — 7, именованных клипов — 76. В справочнике доступны анимируемые кости, слоты скелета, каналы и метки событий.

Выборка из дорожек этой версии. Время события отсчитано от начала клипа. Скорость показа и момент вызова в игре проверяются по записи.

| Файл и клип | Время в сборке | Что можно проверить на дорожке |
|---|---|---|
| cod_screens.skel · epicwin · `Анимации.html#game=169&q=cod_screens.skel+epicwin` | Длительность 7,9 с | Метки 0,1 с — `big` / 1,9 с — `super` / 3,6 с — `mega` / 5,73333 с — `epic`. Кости `bat_00`, `bat_01`, `bat_02`, `bat_03`. |
| cod_transition.skel · transition · `Анимации.html#game=169&q=cod_transition.skel+transition` | Длительность 2,93333 с | Метки 1,83333 с — `transition`. Кости `all8`, `bat_00`, `bat_01`, `bat_02`. |
| cod_symbols.skel · multiplier_level_up · `Анимации.html#game=169&q=cod_symbols.skel+multiplier_level_up` | Длительность 0,7 с | Метки 0,1 с — `mult_update`. Кости `bat_00`, `bat_01`, `bat_02`, `bat_03`. |
| cod_character.skel · win · `Анимации.html#game=169&q=cod_character.skel+win` | Длительность 4,06667 с | Кости `ALL3`, `ALL4`, `bat_05`, `bat_06`. |
| cod_backgrounds.skel · 0_base_idle · `Анимации.html#game=169&q=cod_backgrounds.skel+0_base_idle` | Длительность 20 с | Кости `bat_00`, `bat_01`, `bat_03`, `bone5`. |

Открыть справочник анимаций этой игры · `Анимации.html#game=169`

## Записи игровых трансляций

*Ссылка на запись*

Отдельные ролики в подборке Paperclip Gaming. У каждого есть собственная страница просмотра. Время в подписи относится ко всему фрагменту трансляции.

[Эпизод 1 · tokyogambling · 58 с](https://cliprally.com/clips/ec23e00d-4b9e-42b5-b049-57cad5f30e4e)

[Эпизод 2 · tokyogambling · 58 с](https://cliprally.com/clips/a3f56b1c-ccae-4e88-a10f-2c70de05db7b)

[Источник](https://cliprally.com/games/conductor-of-death)

## Опубликованные экраны поля, интерфейса и режимов

*Опубликованный кадр*

Фиолетовый ×64 виден на центральной клетке между черепами. Скелеты формируют раму, скрипач находится справа вне поля.

На средней карте Multiplier Wilds показаны три ярких номинала. Слева Requiem Bonus иллюстрирован тремя отдельными эмблемами.

Скриншоты самой игры, размещённые в сторонней галерее BonusTiime. Дата съёмки, версия, движение между кадрами и звук неизвестны.

[Источник](https://bonustiime.com/slots/all-slots/conductor-of-death/)

## Игровое поле · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/10/paperclip-conductor-of-death-slot-game-preview.webp)

[Conductor of Death · игровое поле · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `f06331b21072322ee4c3`

[Источник](https://bonustiime.com/slots/all-slots/conductor-of-death/)

## Меню покупки · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/10/paperclip-conductor-of-death-bonus-buy.webp)

[Conductor of Death · меню покупки · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `c340873228b5dc0961fa`

[Источник](https://bonustiime.com/slots/all-slots/conductor-of-death/)

## Заставка · опубликованный экран

*Опубликованный кадр*

Опубликованный снимок, независимая галерея. [Оригинал 1](https://bonustiime.com/wp-content/uploads/2026/10/paperclip-conductor-of-death-intro-screen.webp)

[Conductor of Death · заставка · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) · `e7a214597e03485c3a85`

[Источник](https://bonustiime.com/slots/all-slots/conductor-of-death/)

## Вход, выход и бонусная сцена · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `cod_transition.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/conductor-of-death/v4/assets/index-B24yCNzR.js)

## Маскот и его реакции · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `cod_character.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/conductor-of-death/v4/assets/index-B24yCNzR.js)

## Задний план и оформление поля · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `cod_reelhouse.skel`, `cod_backgrounds.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/conductor-of-death/v4/assets/index-B24yCNzR.js)

## Символы, эффекты и движение · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `cod_symbols.skel`, `cod_reel_antic.skel`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/conductor-of-death/v4/assets/index-B24yCNzR.js)

## Звуковые сигналы · ресурсы сборки

*Настройки клиента*

В перечне ресурсов сборки указаны `cod_sounds.json`. Это подтверждает состав клиента. Привязка ресурса к показу или вводу проверяется по эпизоду демо.

[Источник](https://paperclip.live.engine.io/conductor-of-death/v4/assets/index-B24yCNzR.js)

## Звуки и музыка · карта клиента

*Настройки клиента*

Имена взяты из звуковой карты этой версии. Они позволяют найти дорожки остановки, расчёта или перехода. Синхронность с жестом и слышимая громкость требуют записи.

| Группа | Идентификаторы |
|---|---|
| Посадка и остановки | `p_cndct_reel_stop_0`, `p_cndct_reel_stop_1`, `p_cndct_reel_stop_2`, `p_cndct_reel_stop_3`, `p_cndct_reel_stop_4`, `p_cndct_reel_stop_5`, `p_cndct_symbols_land_0`, `p_cndct_symbols_land_1` |
| Выигрыш и счёт | `p_cndct_fs_win`, `p_shared_totalwin_big`, `p_shared_totalwin_coins`, `p_shared_totalwin_intro`, `p_shared_totalwin_outro`, `p_shared_totalwin_small`, `p_shared_win_count`, `p_shared_win_crystals_0` |
| Ожидание | `p_cndct_anticipation` |
| Бонус | `p_cndct_amb_epic_requiem_bonus_loop`, `p_cndct_amb_overture_bonus_loop`, `p_cndct_bgm_epic_requiem_bonus_fanfare`, `p_cndct_bgm_epic_requiem_bonus_l0`, `p_cndct_bgm_epic_requiem_bonus_l1`, `p_cndct_bgm_epic_requiem_bonus_l2`, `p_cndct_bgm_overture_bonus_fanfare`, `p_cndct_bgm_overture_bonus_l0` |
| scene | `p_cndct_bgm_base_l0`, `p_cndct_bgm_base_l1`, `p_cndct_bgm_base_l2`, `p_cndct_bgm_epic_requiem_bonus_fanfare`, `p_cndct_bgm_epic_requiem_bonus_l0`, `p_cndct_bgm_epic_requiem_bonus_l1`, `p_cndct_bgm_epic_requiem_bonus_l2`, `p_cndct_bgm_overture_bonus_fanfare` |

[Источник](https://paperclip.live.engine.io/conductor-of-death/v4/assets/cod_sounds.json)

## Маскот и его реакции · длительности клипов

*Настройки клиента*

Риг `cod_character.skel`, версия формата Spine 4.3.23, костей: 109. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| idle | 6.000 с |
| win | 4.067 с |

[Источник](https://paperclip.live.engine.io/conductor-of-death/v4/assets/cod_character.skel)

## Задний план и оформление поля · длительности клипов

*Настройки клиента*

Риг `cod_backgrounds.skel`, версия формата Spine 4.3.23, костей: 471. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| 0_base_idle | 20.000 с |
| 0_bonus_idle | 20.000 с |
| 0_epic_idle | 20.000 с |
| 1_zoom_in | 1.667 с |
| 1_zoom_out | 1.667 с |
| 2_from_base_bonus_enter | 0.667 с |
| 2_from_base_epic_enter | 0.667 с |
| 2_from_bonus_base_enter | 0.667 с |
| 2_from_bonus_epic_enter | 0.667 с |
| 2_from_epic_base_enter | 0.667 с |
| 2_from_epic_bonus_enter | 0.667 с |
| 3_shake | 0.333 с |

[Источник](https://paperclip.live.engine.io/conductor-of-death/v4/assets/cod_backgrounds.skel)

## Символы, эффекты и движение · длительности клипов

*Настройки клиента*

Риг `cod_symbols.skel`, версия формата Spine 4.3.23, костей: 312. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| dissolve | 0.833 с |
| fs_land | 0.667 с |
| fs_static | 2.000 с |
| fs_win | 1.333 с |
| fs_win_bonus | 1.333 с |
| fs_win_static | 2.000 с |
| h1_land | 0.567 с |
| h1_static | 2.000 с |
| h1_win | 0.833 с |
| h2_land | 0.567 с |
| h2_static | 0.000 с |
| h2_win | 0.833 с |
| h3_land | 0.567 с |
| h3_static | 0.000 с |
| h3_win | 0.833 с |
| h4_land | 0.667 с |
| h4_static | 0.000 с |
| h4_win | 0.833 с |
| l1_static | 0.000 с |
| l1_win | 0.833 с |
| l2_static | 0.000 с |
| l2_win | 0.833 с |
| l3_static | 0.000 с |
| l3_win | 0.833 с |
| l4_static | 0.000 с |
| l4_win | 0.833 с |
| l5_static | 0.000 с |
| l5_win | 0.833 с |
| multiplier_land | 0.667 с |
| multiplier_level_up | 0.700 с |
| multiplier_static | 2.000 с |
| multiplier_win | 1.333 с |

[Источник](https://paperclip.live.engine.io/conductor-of-death/v4/assets/cod_symbols.skel)

## Символы, эффекты и движение · длительности клипов

*Настройки клиента*

Риг `cod_reel_antic.skel`, версия формата Spine 4.3.23, костей: 181. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| end | 1.000 с |
| loop | 1.000 с |
| start | 1.000 с |

[Источник](https://paperclip.live.engine.io/conductor-of-death/v4/assets/cod_reel_antic.skel)

## Вход, выход и бонусная сцена · длительности клипов

*Настройки клиента*

Риг `cod_transition.skel`, версия формата Spine 4.3.23, костей: 280. Длины клипов считаны из файла. Скорость воспроизведения, смешивание и прерывания меняют экранное время.

| Клип | Длина |
|---|---:|
| transition | 2.933 с |

[Источник](https://paperclip.live.engine.io/conductor-of-death/v4/assets/cod_transition.skel)

## Показатели Engine Insights

*Справка*

Оборот 2 775 445 USD · игроков 7 371 · ставок 1 360 907 · RTP 96.00% · дата релиза по данным Engine 2026-10-12.

[Источник](https://studio.engine.io/insights/games/paperclip/conductor-of-death?range=30d)

## Покрытие наблюдений

*Указатель*

Таблица отсылает к подписанным разделам этой карточки. Файл рига подтверждает анимационный клип, кадр — видимое состояние. Для вывода о реакции на нажатие нужен записанный ввод и его результат.

| Тема | Основание отдельного раздела |
|---|---|
| Загрузка и интро | Опубликованный кадр |
| Поле, рисовка и нижняя панель | Серия кадров · Опубликованный кадр · Настройки клиента |
| Символы и их движение | Рендер рига · Серия кадров · Замер по записи · Настройки клиента |
| Выигрыш и крупные суммы | Рендер рига · Серия кадров · Замер по записи · Журнал демо |
| Ожидание перед бонусом | Отдельного разбора пока нет |
| Меню, цены и правила | Серия кадров · Опубликованный кадр |
| Вход в бонус | Серия кадров · Настройки клиента |
| Бонусная игра | Журнал демо · Серия кадров · Настройки клиента |
| Выход и зачисление | Настройки клиента |
| Маскот и взаимодействия | Серия кадров · Рендер рига · Настройки клиента |
| Задний план и эффекты | Серия кадров · Настройки клиента |
| Интерактивная пасхалка | Отдельного разбора пока нет |
| Звук и музыка | Журнал демо · Запись демо · Настройки клиента |

[Полный перечень обнаруженных ригов, клипов и звуковых имён · JSON · ZIP](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) · `9d30083f8a6e6faede2d`

[Engine Insights](https://studio.engine.io/insights/games/paperclip/conductor-of-death)

[Обложка издателя](https://studio.engine.io/api/asset/image/01a056b5-370b-73d0-8fa2-8dcfc62acaaf)

## Файлы этой карточки

У изображения в ZIP указан путь внутри архива. ID подходит для точного поиска медиа в навыке Claude. HTML-страницы используют соседние данные полной копии атласа.

| ID | Путь в атласе | Файл приватного релиза |
|---|---|---|
| `b23831977c242e458a23` | `references/observed/176/spin-d.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `0d02366af03c35c64a9a` | `references/observed/176/spin-b.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `dcca2d193059375ca8ee` | `references/rig-previews/paperclip--conductor-of-death.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `a3dabaab313f9be1046c` | `references/studio-media/176-0.jpg` | [atlas-files-050.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-050.zip) |
| `81008e03f5da17de3129` | `references/observed/176/field.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `2f591b528c593b3e4f5c` | `references/observed/176/panel-1.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `b05b60cb4470d8057951` | `references/observed/176/buy-choice.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `66d73679c186327061be` | `references/observed/176/feature-3.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `31bfc58f5ae755de88ba` | `references/observed/176/feature-6.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `ea727f7c13577e564fe5` | `references/observed/176/layout-portrait.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `c19f35493d6cb51b716b` | `references/studio-media/conductor-cascade.jpg` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `5de5f537b1268d2e7432` | `references/observed/176/launch-initial.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `3ef5f26b3578e134ab0f` | `references/observed/176/opening.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `f7e482666733abcfd9ac` | `references/observed/176/entry-1.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `25c226dc59efb82ef988` | `references/observed/176/entry-2.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `5b549c4ed2c36de2a36e` | `references/observed/176/entry-3.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `517856a6d58ce3a9aa2b` | `references/observed/176/entry-4.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `15815f848505892c6f2e` | `references/observed/176/idle-b.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `4d716afa56569a781e7e` | `references/observed/176/spin-a.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `9686365e5d8adceea5d5` | `references/observed/176/spin-c.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `7762f02ed6cc5b52b1ca` | `references/observed/176/base-repeat-2-1.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `feae3438f3009305fdf8` | `references/observed/176/base-repeat-2-2.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `a988e722927417403d7d` | `references/observed/176/base-repeat-2-3.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `b1970c51741d81ca910c` | `references/observed/176/base-repeat-2-4.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `6355891b204f2dcfe2b0` | `references/observed/176/controls-attempt.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `a8ac362bb162debdcc7e` | `references/observed/176/panel-2.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `370bd0751bcb6f2a1657` | `references/observed/176/feature-1.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `66c614d10f69c6d573fa` | `references/observed/176/feature-2.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `0575ec08f078c9b4a45d` | `references/observed/176/feature-4.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `112db1ede5efba867caf` | `references/observed/176/feature-5.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `dae6fe2ec6ae1d920e77` | `references/observed/176/layout-landscape.jpg` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `7f3b5864564978a9c74d` | `references/observed/176/demo.webm` | [7f3b5864564978a9c74d.webm](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/7f3b5864564978a9c74d.webm) |
| `d5e32f5bd0cae41179a1` | `references/observed/176/spin.opus` | [d5e32f5bd0cae41179a1.opus](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/d5e32f5bd0cae41179a1.opus) |
| `493a917e9f9e77618b17` | `references/observed/176/audio-levels.png` | [atlas-files-027.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-027.zip) |
| `45d8f3f4383b096ab51c` | `Анимации.html` | [atlas-files-051.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-051.zip) |
| `f06331b21072322ee4c3` | `references/published-scenes/paperclip--conductor-of-death-1.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `c340873228b5dc0961fa` | `references/published-scenes/paperclip--conductor-of-death-2.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `e7a214597e03485c3a85` | `references/published-scenes/paperclip--conductor-of-death-3.jpg` | [atlas-files-032.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-032.zip) |
| `9d30083f8a6e6faede2d` | `references/production/169-conductor-of-death.json` | [atlas-files-031.zip](https://github.com/Mentosha/razbor200/releases/download/atlas-2026-12-v1/atlas-files-031.zip) |
