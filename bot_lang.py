# bot_lang.py - Система локализации

TEXTS = {
    'ru': {
        'welcome': """<tg-emoji emoji-id=5893255507380014983>💼</tg-emoji> <b>Добро пожаловать в Playerok Bot</b> <tg-emoji emoji-id=5253826926744708585>🫂</tg-emoji>

<blockquote><tg-emoji emoji-id=5902016123972358349>🛡</tg-emoji> <b>Ваш надёжный P2P-гарант:</b>
<tg-emoji emoji-id=5794182096603847292>1⃣</tg-emoji> Автоматические сделки — NFT, подарки, Stars
<tg-emoji emoji-id=5794303034292968945>2⃣</tg-emoji> <tg-emoji emoji-id=5902016123972358349>🛡</tg-emoji> Полная защита покупателя и продавца
<tg-emoji emoji-id=5794031944547178894>3⃣</tg-emoji> <tg-emoji emoji-id=6039802097916974085>🪙</tg-emoji> Быстрые выплаты · Комиссия всего 1%
<tg-emoji emoji-id=5793901252987330401>4⃣</tg-emoji> <tg-emoji emoji-id=5778672437122045013>📦</tg-emoji> Товары через менеджера: @Manager_Giftov</blockquote>

<tg-emoji emoji-id=5406745015365943482>⬇️</tg-emoji> <b>Выберите действие ниже</b> <tg-emoji emoji-id=5406745015365943482>⬇️</tg-emoji>""",

        'verified_status': '\n<tg-emoji emoji-id=5774022692642492953>✅</tg-emoji> <b>Статус:</b> Верифицированный пользователь',

        # Кнопки главного меню
        'btn_create_deal': '<tg-emoji emoji-id=5219943216781995020>⚡</tg-emoji> Создать сделку',
        'btn_my_profile': '<tg-emoji emoji-id=5920344347152224466>👤</tg-emoji> Мой профиль',
        'btn_balance_req': '<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji> Баланс и реквизиты',
        'btn_verification': '<tg-emoji emoji-id=5879585266426973039>🌐</tg-emoji> Верификация',
        'btn_verification_done': '<tg-emoji emoji-id=5879585266426973039>🌐</tg-emoji> Верификация <tg-emoji emoji-id=5985596818912712352>✅</tg-emoji>',
        'btn_referrals': '<tg-emoji emoji-id=5222148368955877900>🔥</tg-emoji> Рефералы',
        'btn_my_tag': '<tg-emoji emoji-id=5987718983728503684>🏷</tg-emoji>️ Мой тег',
        'btn_worker_panel': '<tg-emoji emoji-id=5819078828017849357>🤖</tg-emoji> Воркер панель',
        'btn_admin_panel': '<tg-emoji emoji-id=5253952855185829086>⚙️</tg-emoji> Админ панель',
        'btn_support': '<tg-emoji emoji-id=5897602448075263134>📞</tg-emoji> Поддержка',
        'btn_my_mammoths': '<tg-emoji emoji-id=5931347928810526429>👥</tg-emoji> Мои мамонты',
        'btn_back_menu': '<tg-emoji emoji-id=5253622963042788670>⬅️</tg-emoji> В меню',
        'btn_back': '<tg-emoji emoji-id=5253622963042788670>⬅️</tg-emoji> Назад',
        'btn_refresh': '<tg-emoji emoji-id=6005682147573109056>🔄</tg-emoji> Обновить',
        'btn_my_deals': '<tg-emoji emoji-id=5924720918826848520>📦</tg-emoji> Мои сделки',
        'btn_cancel': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Отмена',
        'btn_send_receipt': '<tg-emoji emoji-id=5877540355187937244>📤</tg-emoji> Отправить чек',
        'btn_confirm_withdraw': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Подтвердить вывод',
        'btn_withdraw_item': '<tg-emoji emoji-id=5877540355187937244>📤</tg-emoji> Вывести товар',
        'btn_all_deals': '<tg-emoji emoji-id=5253622963042788670>⬅️</tg-emoji> Все сделки',
        'btn_to_admin': '<tg-emoji emoji-id=5253952855185829086>⚙️</tg-emoji> В админку',
        'btn_new_deal': '<tg-emoji emoji-id=5219943216781995020>⚡</tg-emoji> Новая сделка',

        # Реквизиты
        'bind_requisites': """<tg-emoji emoji-id=5332455502917949981>🏦</tg-emoji> <b>Привязка реквизитов:</b>
<tg-emoji emoji-id=5881702736843511327>⚠️</tg-emoji> <b>Для создания сделки необходимо привязать хотя бы одни реквизиты!
Укажите реквизиты для получения платежей:</b>
<tg-emoji emoji-id=5219943216781995020>⚡</tg-emoji> Ton — для получения ton
<tg-emoji emoji-id=5927169041595634481>💳</tg-emoji> Карта — для получения рублей и других валют
<tg-emoji emoji-id=5769403330761593044>👛</tg-emoji> Usdt — для получения стейблкоинов
<tg-emoji emoji-id=5985833664884250583>📱</tg-emoji> Телефон — для Qiwi/юmoney
<tg-emoji emoji-id=5888645706096319818>⬇️</tg-emoji> <b>Выберите тип реквизитов</b> <tg-emoji emoji-id=5888645706096319818>⬇️</tg-emoji>""",

        'no_requisites_alert': 'Добавь реквизиты!',
        'blocked_alert': '<tg-emoji emoji-id=5922712343011135025>🚫</tg-emoji> Вы заблокированы и не можете создавать сделки',

        # Создание сделки
        'create_deal_title': '<tg-emoji emoji-id=5773677501825945508>⚡</tg-emoji> <b>СОЗДАНИЕ НОВОЙ СДЕЛКИ</b>',
        'create_deal_text': """<tg-emoji emoji-id=5219943216781995020>⚡</tg-emoji> <b>СОЗДАНИЕ НОВОЙ СДЕЛКИ</b>
<b>Выберите способ получения оплаты:</b>
• <tg-emoji emoji-id=5219943216781995020>⚡</tg-emoji> Ton — мгновенные платежи в сети TON
• <tg-emoji emoji-id=5778139491810155937>💎</tg-emoji> Usdt — популярные стейблкоины (TRC20)
• <tg-emoji emoji-id=5467784510756104319>🇷🇺</tg-emoji> Rub — российские рубли
• <tg-emoji emoji-id=5465318847340882369>🇺🇸</tg-emoji> Usd — доллары США
• <tg-emoji emoji-id=5233527863331800065>🇰🇿</tg-emoji> Kzt — казахстанские тенге
• <tg-emoji emoji-id=5465590473957582883>🇺🇦</tg-emoji> Uah — украинские гривны
• <tg-emoji emoji-id=5465607134135723504>🇧🇾</tg-emoji> Byn — белорусские рубли
• <tg-emoji emoji-id=5453969572354878595>⭐</tg-emoji> Stars — Telegram Stars
<b>Ваши реквизиты будут показаны покупателям автоматически.</b>""",

        # Профиты
        'profit_new': '<tg-emoji emoji-id=6039802097916974085>🪙</tg-emoji> <b>НОВЫЙ ПРОФИТ!</b>',
        'profit_type': '<tg-emoji emoji-id=5197371802136892976>⛏</tg-emoji> <b>Тип:</b>',
        'profit_amount': '<tg-emoji emoji-id=5445353829304387411>💳</tg-emoji> <b>Сумма:</b>',
        'profit_desc': '<tg-emoji emoji-id=5197269100878907942>✍️</tg-emoji> <b>Описание:</b>',
        'profit_deal': '<tg-emoji emoji-id=5195033767969839232>🚀</tg-emoji> <b>Сделка:</b>',
        'profit_success': '<tg-emoji emoji-id=5774022692642492953>✅</tg-emoji> <b>Успешная мамонтизация!</b>',
        'profit_direct_transfer': 'Прямой перевод',

        # Язык
        'lang_select': '<tg-emoji emoji-id=5776233299424843260>🌐</tg-emoji> <b>Выберите язык / Select language:</b>',
        'lang_ru': '<tg-emoji emoji-id=5467784510756104319>🇷🇺</tg-emoji> Русский',
        'lang_en': '<tg-emoji emoji-id=5465424954507930083>🇬🇧</tg-emoji> English',

        # Алерты
        'already_verified': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Вы уже верифицированы!',
        'access_denied': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Доступ запрещён',
        'deal_not_found': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Сделка не найдена',
        'deal_already_paid': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Сделка уже оплачена или завершена',
        'deal_not_paid': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Сделка еще не оплачена',
        'deal_no_buyer': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> В сделке нет покупателя',
        'not_buyer': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Вы не являетесь покупателем в этой сделке',
        'not_seller': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Вы не являетесь продавцом в этой сделке',
        'insufficient_funds': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Недостаточно средств на балансе',
        'tag_workers_only': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Установка тега доступна только воркерам и администраторам',
        'no_tag_set': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> У вас не установлен тег',
        'workers_admins_only': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Доступно только воркерам и администраторам',
        'choose_payment_first': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Сначала выберите способ оплаты верификации',
        'payment_confirmed': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Оплата подтверждена, профит отправлен',
        'user_not_found': 'Пользователь не найден',

        # Верификация
        'verification_receipt_title': '<tg-emoji emoji-id=5877540355187937244>📤</tg-emoji> <b>ОТПРАВКА ЧЕКА НА ВЕРИФИКАЦИЮ</b>',
        'verification_receipt_text': """<tg-emoji emoji-id=5877540355187937244>📤</tg-emoji> <b>ОТПРАВКА ЧЕКА НА ВЕРИФИКАЦИЮ</b>

<b>Отправьте фото или документ с подтверждением перевода.</b>

<b>Требования к чеку:</b>
• Четкое изображение
• Видна сумма перевода
• Видна дата перевода
• Видны реквизиты получателя

<b>После отправки чека администратор проверит его и подтвердит верификацию.</b>
<i>Обычно проверка занимает до 15 минут.</i>""",

        # Теги
        'tag_manage_title': '<tg-emoji emoji-id=5987718983728503684>🏷</tg-emoji>️ <b>УПРАВЛЕНИЕ ТЕГОМ</b>',
        'tag_current': '<b>Текущий тег:</b>',
        'tag_not_set': 'Не установлен',
        'tag_used_in_profits': '<b>Тег используется в профитах вместо вашего имени.</b>',
        'tag_example': '<i>Пример: В профитах будет отображаться "{tag}" вместо сгенерированного имени</i>',
        'tag_auto_hint': '<i>Если тег не установлен, будет сгенерировано автоматическое имя (воркер2035, воркер2914 и т.д.)</i>',
        'tag_choose_action': '<b>Выберите действие:</b>',
        'tag_setup_title': '<tg-emoji emoji-id=5987718983728503684>🏷</tg-emoji>️ <b>УСТАНОВКА ТЕГА</b>',
        'tag_setup_text': """<tg-emoji emoji-id=5987718983728503684>🏷</tg-emoji>️ <b>УСТАНОВКА ТЕГА</b>

<b>Введите ваш тег:</b>
• Тег должен начинаться с символа #
• Можно использовать буквы, цифры и подчеркивание
• Длина тега: от 2 до 20 символов
• Пример: #best_worker, #top_admin, #playerok_pro

<b>Тег будет отображаться в профитах.</b>
<b>Если тег не установлен, будет сгенерировано автоматическое имя.</b>

<b>Введите тег:</b>""",
        'tag_removed': '<tg-emoji emoji-id=5985493993100679671>🗑</tg-emoji>️ <b>ТЕГ УДАЛЕН</b>',
        'tag_removed_text': """<tg-emoji emoji-id=5985493993100679671>🗑</tg-emoji>️ <b>ТЕГ УДАЛЕН</b>

<b>Удаленный тег:</b> {tag}
<b>Теперь в профитах будет использоваться сгенерированное имя.</b>
<i>Вы можете установить новый тег в любое время.</i>""",
        'btn_set_tag': '<tg-emoji emoji-id=5987718983728503684>🏷</tg-emoji>️ Установить тег',
        'btn_remove_tag': '<tg-emoji emoji-id=5985493993100679671>🗑</tg-emoji>️ Удалить тег',
        'btn_set_new_tag': '<tg-emoji emoji-id=5987718983728503684>🏷</tg-emoji>️ Установить новый',

        # Товары
        'items_title': '<tg-emoji emoji-id=5778672437122045013>📦</tg-emoji> <b>МОИ ТОВАРЫ</b>',
        'items_empty': '<b>У вас пока нет товаров.</b>',
        'items_hint': '<i>Товары появляются здесь после успешного завершения сделок, где вы выступали в роли покупателя.</i>',
        'items_how_to': '<b>Как получить товар:</b>',
        'no_items_withdraw': '<tg-emoji emoji-id=5877307202888273539>📥</tg-emoji> <b>Нет товаров для вывода</b>\n\nУ вас пока нет невыведенных товаров.',

        # Вывод товара
        'withdraw_title': '<tg-emoji emoji-id=5877540355187937244>📤</tg-emoji> <b>ПОДТВЕРЖДЕНИЕ ВЫВОДА ТОВАРА</b>',
        'withdraw_text': """<tg-emoji emoji-id=5877540355187937244>📤</tg-emoji> <b>ПОДТВЕРЖДЕНИЕ ВЫВОДА ТОВАРА</b>

<b>Товар ID:</b> <code>{item_id}</code>
<b>Для вывода товара, пожалуйста, обратитесь в техподдержку:</b>
<tg-emoji emoji-id=5253617001628181935>👌</tg-emoji> @Manager_Giftov

<b>После обращения укажите номер товара и следуйте инструкциям поддержки.</b>
<i>Верифицированные пользователи получают приоритетное обслуживание и 0% комиссии.</i>

<b>Подтвердите вывод товара:</b>""",

        # Категория товара
        'category_title': """<tg-emoji emoji-id=5877332341331857066>📁</tg-emoji> <b>ВЫБЕРИТЕ КАТЕГОРИЮ ТОВАРА</b>

<b>Доступные категории:</b>
• <tg-emoji emoji-id=6030822047150512346>🎁</tg-emoji> Подарок — цифровые подарки, стикеры
• <tg-emoji emoji-id=5987718983728503684>🏷</tg-emoji>️ NFT тег — NFT метки, коллекции
• <tg-emoji emoji-id=5771511103141975115>📢</tg-emoji> Канал/чат — Telegram каналы, чаты
• <tg-emoji emoji-id=5453969572354878595>⭐</tg-emoji> Stars — Telegram Stars
• <tg-emoji emoji-id=5924720918826848520>📦</tg-emoji> Другое — любой другой товар

<b>Выберите категорию:</b>""",

        # Оплата
        'payment_confirmed_buyer': """<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> <b>ОПЛАТА ПОДТВЕРЖДЕНА</b>

<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> <b>Сделка:</b> #{deal_id}
<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji> <b>Списано с баланса:</b> {amount} {currency}
<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> <b>Остаток на балансе:</b> {balance} {currency}

<b>Ожидайте отправки товара от продавца.</b>
<i>Обычно это занимает до 15 минут.</i>

<b>Важно:</b> Товар будет передан только через поддержку!
Продавец отправит товар @Manager_Giftov, после проверки вы получите уведомление.""",

        'payment_received_seller': """<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji> <b>ОПЛАТА ПОЛУЧЕНА!</b>

<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> <b>Сделка:</b> #{deal_id}
<tg-emoji emoji-id=5920344347152224466>👤</tg-emoji> <b>Покупатель:</b> @{buyer}
<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> <b>Верификация покупателя:</b> {verified}
<tg-emoji emoji-id=5454409660473827001>💱</tg-emoji> <b>Сумма:</b> {amount} {currency}

<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji> <b>Средства зачислены на ваш баланс.</b>
Покупатель оплатил сделку с баланса. Отправьте товар поддержке!

<tg-emoji emoji-id=5931409969613116639>🛡</tg-emoji>️ <b>Критически важное правило:</b>
Товар должен быть передан исключительно поддержке - @Manager_Giftov!

<b>После того как вы отправили товар поддержке, нажмите кнопку снизу:</b>""",

        'btn_sent_item': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Я отправил товар',

        # Сделка создана
        'deal_created': """<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> <b>СДЕЛКА СОЗДАНА!</b>

<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> <b>ID сделки:</b> #{deal_id}
<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji> <b>Сумма:</b> {amount} {currency}
<tg-emoji emoji-id=5877332341331857066>📁</tg-emoji> <b>Категория:</b> {category}
<b>Ссылка/Описание:</b> {description}
<tg-emoji emoji-id=5920344347152224466>👤</tg-emoji> <b>Продавец:</b> @{seller}
<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> <b>Верификация продавца:</b> {verified}

<b>Ссылка для покупателя:</b>
{link}

<b>Отправьте эту ссылку покупателю:</b>
{link}

<i>Как только покупатель перейдёт по ссылке, сделка начнётся.</i>""",

        # warning_title / btn_support_manager / btn_to_buyer удалены вместе с warning-викториной (ТЗ 2026-05-10)

        # Ошибки вывода
        'withdrawal_error': """<tg-emoji emoji-id=5881702736843511327>⚠️</tg-emoji> <b>Ошибка вывода товара</b>

Произошла ошибка при обработке вашего запроса на вывод. Пожалуйста, свяжитесь с техподдержкой: @Manager_Giftov""",
        'balance_withdrawal_error': """<tg-emoji emoji-id=5881702736843511327>⚠️</tg-emoji> <b>Ошибка вывода средств</b>

Произошла ошибка при обработке вашего запроса на вывод. Пожалуйста, свяжитесь с техподдержкой: @Manager_Giftov""",

        # Сделка завершена
        'deal_completed_buyer': """<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> <b>СДЕЛКА УСПЕШНО ЗАВЕРШЕНА!</b>

<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> <b>ID сделки:</b> #{deal_id}
<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji> <b>Сумма:</b> {amount} {currency}
<tg-emoji emoji-id=5920344347152224466>👤</tg-emoji> <b>Продавец:</b> @{seller}
<tg-emoji emoji-id=5924720918826848520>📦</tg-emoji> <b>Товар:</b> {description}

<b>Информация:</b>
• Товар добавлен в раздел "Мои товары"
• Вы можете вывести его в любое время
• Для вывода перейдите в профиль и нажмите "Мои товары"

<tg-emoji emoji-id=5294096239464295059>🔵</tg-emoji> Спасибо за использование Playerok OTC!""",

        'deal_completed_seller': """<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> <b>СДЕЛКА УСПЕШНО ЗАВЕРШЕНА!</b>

<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> <b>ID сделки:</b> #{deal_id}
<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji> <b>Сумма:</b> {amount} {currency}
<tg-emoji emoji-id=5920344347152224466>👤</tg-emoji> <b>Покупатель:</b> @{buyer}
<tg-emoji emoji-id=5924720918826848520>📦</tg-emoji> <b>Товар:</b> {description}

<b>Информация:</b>
• Товар передан покупателю
• Сделка успешно завершена

<tg-emoji emoji-id=5294096239464295059>🔵</tg-emoji> Спасибо за использование Playerok OTC!""",

        # Профиль
        'profile_title': '<b><tg-emoji emoji-id=5807461353799030682>👑</tg-emoji> ПРОФИЛЬ Playerok Bot</b>',
        'deals_empty': '<tg-emoji emoji-id=5877307202888273539>📥</tg-emoji> <b>У ВАС ПОКА НЕТ АКТИВНЫХ СДЕЛОК</b>\n\nСоздайте свою первую сделку с помощью кнопки ниже!',
        'deals_title': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> <b>ВАШИ АКТИВНЫЕ СДЕЛКИ</b>',
        'deals_select': 'Выберите сделку для управления:',

        # Роли
        'role_user': '<tg-emoji emoji-id=5920344347152224466>👤</tg-emoji> Пользователь',
        'role_owner': '<tg-emoji emoji-id=5807461353799030682>👑</tg-emoji> Владелец системы',
        'role_admin': '<tg-emoji emoji-id=5253952855185829086>⚙️</tg-emoji> Администратор',
        'role_worker': '<tg-emoji emoji-id=5807461353799030682>👑</tg-emoji> Воркер',
        'role_blocked': '<tg-emoji emoji-id=5922712343011135025>🚫</tg-emoji> (Заблокирован)',
        'verified_yes': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Верифицирован',
        'verified_no': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Не верифицирован',

        # Суммы вводов
        'enter_amount': '<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji> <b>Введите сумму сделки:</b>',
        'invalid_amount': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>НЕВЕРНЫЙ ФОРМАТ СУММЫ</b>\n\nВведите число, например: 1500 или 5.75',
        'amount_zero': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>СУММА ДОЛЖНА БЫТЬ БОЛЬШЕ НУЛЯ</b>',
        'description_short': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>ССЫЛКА/ОПИСАНИЕ СЛИШКОМ КОРОТКОЕ</b>\n\nМинимум 5 символов',

        # Направления профита
        'direction_sell': 'Продажа товара мамонту',
        'direction_buy': 'Покупка товара у мамонта',
        'direction_ad': 'Реклама бота',
        'direction_deposit': 'Пополнение баланса мамонтом',

        # Баланс
        'balance_deposit': '<tg-emoji emoji-id=5778421276024509124>💰</tg-emoji> <b>БАЛАНС УСПЕШНО ПОПОЛНЕН!</b>',
        'deposit_confirmed': """<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> <b>БАЛАНС УСПЕШНО ПОПОЛНЕН!</b>

<tg-emoji emoji-id=5778139491810155937>💎</tg-emoji> <b>Сумма:</b> {amount} {currency}
<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> <b>Текущий баланс:</b> {balance} {currency}

<b>Информация:</b>
• Средства зачислены на ваш баланс
• Вы можете использовать их для покупки товаров
• Для вывода средств обратитесь в техподдержку

<tg-emoji emoji-id=5294096239464295059>🔵</tg-emoji> Спасибо за использование Playerok OTC!""",

        # Верификация инфо
        'verification_info': """<tg-emoji emoji-id=5255999175174137421>🛡</tg-emoji> <b>ПРОГРАММА ВЕРИФИКАЦИИ PLAYEROK OTC</b>

<b>ПРЕИМУЩЕСТВА ВЕРИФИКАЦИИ:</b>

<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> <b>0% комиссии на вывод</b>
   — Выводите товары без дополнительных затрат

<tg-emoji emoji-id=5935795874251674052>⚡️</tg-emoji> <b>Вывод в течение часа</b>
   — Приоритетная обработка заявок

<tg-emoji emoji-id=6019523512908124649>🔒</tg-emoji> <b>Без дополнительных проверок</b>
   — Не требуются повторные подтверждения

<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji> <b>ОСОБОЕ УСЛОВИЕ:</b>
При покупке верификации, полная стоимость вернется на ваш баланс!

<b>СТОИМОСТЬ ВЕРИФИКАЦИИ:</b>
• <tg-emoji emoji-id=5927169041595634481>💳</tg-emoji> Карта РФ: 1000 RUB
• <tg-emoji emoji-id=5778139491810155937>💎</tg-emoji> USDT: 13 USDT
• <tg-emoji emoji-id=5233527863331800065>🇰🇿</tg-emoji> KZT: 5600 KZT
• <tg-emoji emoji-id=5465607134135723504>🇧🇾</tg-emoji> BYN: 40 BYN
• <tg-emoji emoji-id=5994352358853709217>⭐️</tg-emoji> Stars: 900 Stars

После оплаты отправьте чек для подтверждения

Для приобретения верификации нажмите кнопку ниже или уточните реквизиты у поддержки:""",

        # Статистика
        'stats_title': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> <b>СТАТИСТИКА PLAYEROK OTC</b>',
        'stats_advantages': """<tg-emoji emoji-id=5453969572354878595>⭐</tg-emoji> <b>Наша платформа активно развивается!</b>
<i>Присоединяйтесь к растущему сообществу</i>

<tg-emoji emoji-id=5294096239464295059>🔵</tg-emoji> <b>Преимущества Playerok OTC:</b>
• <tg-emoji emoji-id=6019523512908124649>🔒</tg-emoji> Гарант сделок
• <tg-emoji emoji-id=5219943216781995020>⚡</tg-emoji> Быстрые выплаты
• <tg-emoji emoji-id=5778139491810155937>💎</tg-emoji> Выгодные курсы
• <tg-emoji emoji-id=5897602448075263134>📞</tg-emoji> Поддержка 24/7
• <tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Система верификации

<tg-emoji emoji-id=5899833370052923106>❤</tg-emoji> <b>Мы растем вместе с вами!</b>""",

        # Реквизиты пользователя
        'requisites_card': '<tg-emoji emoji-id=5927169041595634481>💳</tg-emoji> Карта',
        'requisites_ton': '<tg-emoji emoji-id=5219943216781995020>⚡</tg-emoji> Ton',
        'requisites_phone': '<tg-emoji emoji-id=5985833664884250583>📱</tg-emoji> Телефон',
        'requisites_usdt': '<tg-emoji emoji-id=5778139491810155937>💎</tg-emoji> Usdt',
        'not_specified': 'Не указан',
        'not_specified_f': 'Не указана',

        # Кнопки воркер панели
        'btn_my_stats': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Моя статистика',
        'btn_my_deals_worker': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Мои сделки',
        'btn_fake_deals': '<tg-emoji emoji-id=5967389567781703494>💼</tg-emoji> Накрутка сделок',
        'btn_fake_balance': '<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji> Накрутка баланса',
        'btn_remove_deals': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Открутка сделок',
        'btn_trim_profile': '<tg-emoji emoji-id=6007895992760799065>✂️</tg-emoji> Урезать профиль',

        # Items menu
        'items_total': 'Всего товаров:',
        'items_pending': 'Ожидают вывода:',
        'items_withdrawn': 'Выведено:',
        'items_pending_title': 'ОЖИДАЮТ ВЫВОДА:',
        'items_withdrawn_title': 'ВЫВЕДЕННЫЕ ТОВАРЫ:',
        'items_item': 'Товар',
        'items_desc': 'Описание',
        'items_received': 'Получен',
        'items_withdrawn_at': 'Выведен',
        'items_unknown': 'Неизвестно',
        'items_how_to_steps': """1. Найдите продавца и создайте сделку
2. Оплатите сделку с баланса
3. После подтверждения продавцом, товар появится здесь
4. Вы сможете вывести товар в любое время""",

        # Withdraw menu
        'withdraw_menu_title': 'ВЫВОД ТОВАРА',
        'withdraw_items_waiting': 'товаров, ожидающих вывода',
        'withdraw_select': 'Выберите товар для вывода или введите его ID:',

        # Balance withdraw
        'balance_withdraw_title': 'ВЫВОД СРЕДСТВ',
        'balance_your': 'Ваш баланс:',
        'balance_enter_amount': 'Введите сумму и валюту для вывода:',
        'balance_min': 'Минимальная сумма вывода:',
        'balance_contact_support': 'После запроса свяжитесь с поддержкой',
        'btn_to_profile': '<tg-emoji emoji-id=5253622963042788670>⬅️</tg-emoji> В профиль',

        # Verification menu buttons
        'btn_pay_card': '<tg-emoji emoji-id=5927169041595634481>💳</tg-emoji> Оплатить картой РФ',
        'btn_pay_usdt': '<tg-emoji emoji-id=5778139491810155937>💎</tg-emoji> Оплатить USDT',
        'btn_pay_kzt': '<tg-emoji emoji-id=5233527863331800065>🇰🇿</tg-emoji> Оплатить KZT',
        'btn_pay_byn': '<tg-emoji emoji-id=5465607134135723504>🇧🇾</tg-emoji> Оплатить BYN',
        'btn_pay_stars': '<tg-emoji emoji-id=5453969572354878595>⭐</tg-emoji> Оплатить Stars',

        # Product categories
        'cat_gift': '<tg-emoji emoji-id=6030822047150512346>🎁</tg-emoji> Подарок',
        'cat_nft': '<tg-emoji emoji-id=5987718983728503684>🏷</tg-emoji>️ Nft тег',
        'cat_channel': '<tg-emoji emoji-id=5771511103141975115>📢</tg-emoji> Канал/чат',
        'cat_stars': '<tg-emoji emoji-id=5453969572354878595>⭐</tg-emoji> Stars',
        'cat_other': '<tg-emoji emoji-id=5924720918826848520>📦</tg-emoji> Другое',

        # Profile labels
        'profile_name': 'Имя:',
        'profile_rating': 'Рейтинг:',
        'profile_success_deals': 'Успешных сделок:',
        'profile_disputes_won': 'Споров выиграно:',
        'profile_active_deals': 'Активных сделок:',
        'profile_balance': 'Баланс:',

        # Deals list
        'deals_role_seller': '<tg-emoji emoji-id=5258024802010026053>🛒</tg-emoji> Продавец',
        'deals_role_buyer': '<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji> Покупатель',
        'deals_buyer_label': 'Покупатель:',
        'deals_seller_label': 'Продавец:',
        'deals_awaiting': 'Ожидается',
        'deals_more': 'И еще {count} сделок...',
        'deals_deal': 'Сделка',

        # Deal view
        'deal_view_seller_title': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> <b>ВАША СДЕЛКА</b>',
        'deal_view_buyer_title': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> <b>ВАША СДЕЛКА</b>',
        'deal_view_id': '<b>ID:</b>',
        'deal_view_status': '<b>Статус:</b>',
        'deal_view_category': '<b>Категория:</b>',
        'deal_view_desc': '<b>Товар/Ссылка:</b>',
        'deal_view_amount': '<b>Сумма:</b>',
        'deal_view_payment_method': '<b>Метод оплаты:</b>',
        'deal_view_your_verification': '<b>Ваша верификация:</b>',
        'deal_view_buyer_link': '<b>Ссылка для покупателя:</b>',
        'deal_view_buyer': '<b>Покупатель:</b>',
        'deal_view_send_link': '<b>Отправьте эту ссылку покупателю:</b>',
        'deal_view_seller': '<b>Продавец:</b>',
        'deal_view_seller_rating': '<b>Рейтинг продавца:</b>',
        'deal_view_seller_verification': '<b>Верификация продавца:</b>',
        'deal_view_pay_from_balance': '<b>Оплата будет произведена с вашего баланса.</b>',
        'deal_status_awaiting_buyer': 'Ожидание покупателя',
        'deal_status_awaiting_payment': 'Ожидание оплаты',
        'deal_status_paid': 'Оплачено',
        'deal_buyer_awaiting': 'Ожидается',
        'deal_category_default': 'Товар',
        'deal_verified_yes': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Да',
        'deal_verified_no': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Нет',

        # Buyer joined
        'buyer_joined_seller': """<b><tg-emoji emoji-id=5219943216781995020>⚡</tg-emoji> К сделке #{deal_id} присоединился покупатель @{buyer}!</b>

<blockquote><tg-emoji emoji-id=5927169041595634481>💳</tg-emoji> После получения средств, вы получите уведомление для передачи товара менеджеру</blockquote>

<blockquote><tg-emoji emoji-id=5994378914636500516>📈</tg-emoji> Завершённых сделок у продавца: {success_deals}</blockquote>

<tg-emoji emoji-id=5931409969613116639>🛡</tg-emoji> Передача товара проходит ТОЛЬКО через менеджера {manager}. Не переводите товары напрямую продавцу!

<tg-emoji emoji-id=5775887550262546277>❗️</tg-emoji> Проверьте уведомление в боте о получение средств!""",

        'buyer_joined_buyer': """<b><tg-emoji emoji-id=5219943216781995020>⚡</tg-emoji> К сделке #{deal_id} присоединился продавец @{seller}!</b>

<blockquote><tg-emoji emoji-id=5927169041595634481>💳</tg-emoji> Реквизиты менеджера для оплаты: {manager}</blockquote>

<blockquote><tg-emoji emoji-id=5994378914636500516>📈</tg-emoji> Завершённых сделок у продавца: {success_deals}</blockquote>

<tg-emoji emoji-id=5931409969613116639>🛡</tg-emoji> Вся оплата проходит ТОЛЬКО через менеджера {manager}. Не переводите средства напрямую продавцу!

<tg-emoji emoji-id=5775887550262546277>❗️</tg-emoji> Проверьте реквизиты перед оплатой!

<b>Товар/Ссылка:</b> {description}

<tg-emoji emoji-id=5454409660473827001>💱</tg-emoji> <b>Сумма:</b> {amount} {currency}""",

        # Balance & requisites
        'balance_req_title': '<b><tg-emoji emoji-id=5778421276024509124>💰</tg-emoji> БАЛАНС И РЕКВИЗИТЫ</b>',
        'balance_your_title': '<b>Ваш баланс:</b>',
        'requisites_your_title': '<b>Ваши реквизиты:</b>',
        'requisites_card_label': 'Карта',
        'requisites_phone_label': 'Телефон',
        'balance_choose_action': '<b>Выберите действие:</b>',
        'not_specified_req': 'Не указан',
        'btn_deposit_balance': '<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji> Пополнить баланс',
        'btn_withdraw_balance': '<tg-emoji emoji-id=5454409660473827001>💱</tg-emoji> Вывести',
        'btn_ton_wallet': '<tg-emoji emoji-id=5219943216781995020>⚡</tg-emoji> Ton кошелёк',
        'btn_card_req': '<tg-emoji emoji-id=5927169041595634481>💳</tg-emoji> Карта',
        'btn_phone_req': '<tg-emoji emoji-id=5985833664884250583>📱</tg-emoji> Телефон',
        'btn_usdt_wallet': '<tg-emoji emoji-id=5778139491810155937>💎</tg-emoji> Usdt кошелёк',

        # Referral
        'referral_title': '<b><tg-emoji emoji-id=6032693626394382504>👤</tg-emoji> Реф. система</b>',
        'referral_percent': 'Ваш реферальный процент',
        'referral_invited': 'Приглашено пользователей',
        'referral_balance_ton': 'Реф. баланс TON',
        'referral_balance_usdt': 'Реф. баланс USDT TON',
        'referral_link_label': '<b>Ваша ссылка для приглашения:\n\n{ref_link}</b>',
        'btn_copy_link': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Копировать',

        # Buttons for deals
        'btn_pay_balance': '<tg-emoji emoji-id=5454409660473827001>💱</tg-emoji> Оплатить с баланса',
        'btn_open_dispute': '<tg-emoji emoji-id=5881702736843511327>⚠️</tg-emoji> Открыть спор',
        'btn_my_deals_nav': '<tg-emoji emoji-id=5253622963042788670>⬅️</tg-emoji> Мои сделки',
        'btn_deal_link': '<tg-emoji emoji-id=5956561916573782596>📄</tg-emoji> Сделка',

        # Deposit
        'deposit_title': '<tg-emoji emoji-id=5778421276024509124>💰</tg-emoji> <b>ПОПОЛНЕНИЕ БАЛАНСА</b>',
        'deposit_choose': '<b>Выберите способ пополнения:</b>',
        'deposit_card_ru': '<tg-emoji emoji-id=5445353829304387411>💳</tg-emoji> Карта РФ — пополнение рублями',
        'deposit_card_ua': '<tg-emoji emoji-id=5445353829304387411>💳</tg-emoji> Карта UA — пополнение гривнами',
        'deposit_crypto': '₿ Криптовалюта — BTC, ETH, USDT, TON, BNB, SOL',
        'deposit_stars': '<tg-emoji emoji-id=5453969572354878595>⭐</tg-emoji> Telegram Stars — пополнение звездами',
        'deposit_after': '<b>После выбора способа вам будут показаны реквизиты для перевода.</b>',
        'deposit_important': '<b>Важно:</b> После перевода обязательно отправьте чек кнопкой "<tg-emoji emoji-id=5877540355187937244>📤</tg-emoji> Отправить чек"!',
        'deposit_verified_hint': '<i>Верифицированные пользователи получают приоритетную обработку заявок</i>',

        # Deal view
        'deal_info_title': '<b><tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> ИНФОРМАЦИЯ О СДЕЛКЕ</b>',
        'deal_status_label': '<b>Статус:</b>',
        'deal_status_created': '<tg-emoji emoji-id=5967333011652350314>🔴</tg-emoji> Ожидает оплаты',
        'deal_status_paid': '<tg-emoji emoji-id=5339135753316222622>🟢</tg-emoji> Оплачена',
        'deal_status_completed': '<tg-emoji emoji-id=5294096239464295059>🔵</tg-emoji> Завершена',
        'deal_status_disputed': '<tg-emoji emoji-id=5967333011652350314>🔴</tg-emoji> Спор',
        'deal_buyer_awaiting': 'Ожидается',
        'deal_send_link': '<b>Отправьте эту ссылку покупателю:</b>',
        'deal_buyer_prompt': '<b>Для оплаты нажмите кнопку ниже</b>',

        # Seller sent item
        'seller_sent_item': '<tg-emoji emoji-id=5774022692642492953>✅</tg-emoji> <b>ТОВАР ОТПРАВЛЕН!</b>',
        'seller_sent_wait': '<b>Ожидайте подтверждения от поддержки.</b>',

        # Verification payment
        'verification_pay_title': '<tg-emoji emoji-id=5255999175174137421>🛡</tg-emoji> <b>ОПЛАТА ВЕРИФИКАЦИИ ({method})</b>',
        'verification_pay_cost': '<b>Стоимость верификации:</b> {price} {currency}',
        'verification_pay_after': '<b>После перевода нажмите кнопку "<tg-emoji emoji-id=5877540355187937244>📤</tg-emoji> Отправить чек" и прикрепите подтверждение оплаты.</b>',
        'verif_pay_card_msg': '<tg-emoji emoji-id=5255999175174137421>🛡</tg-emoji> <b>ОПЛАТА ВЕРИФИКАЦИИ (КАРТА РФ)</b>\n\n<b>Стоимость верификации:</b> {price} RUB\n{details}\n\n<b>После перевода нажмите кнопку "<tg-emoji emoji-id=5877540355187937244>📤</tg-emoji> Отправить чек" и прикрепите подтверждение оплаты.</b>',
        'verif_pay_usdt_msg': '<tg-emoji emoji-id=5255999175174137421>🛡</tg-emoji> <b>ОПЛАТА ВЕРИФИКАЦИИ (USDT TRC20)</b>\n\n<b>Стоимость верификации:</b> {price} USDT\n{details}\n\n<b>После перевода нажмите кнопку "<tg-emoji emoji-id=5877540355187937244>📤</tg-emoji> Отправить чек" и прикрепите подтверждение оплаты.</b>',
        'verif_pay_simple_msg': '<tg-emoji emoji-id=5255999175174137421>🛡</tg-emoji> <b>ОПЛАТА ВЕРИФИКАЦИИ ({method})</b>\n\n<b>Стоимость верификации:</b> {price} {currency}\nСвяжитесь с поддержкой для уточнения реквизитов.\n\n<b>Инструкция:</b>\n1. Свяжитесь с @Manager_Giftov для оплаты.\n2. После проверки администратором средства поступят на баланс.',
        'verif_pay_stars_msg': '<tg-emoji emoji-id=5255999175174137421>🛡</tg-emoji> <b>ОПЛАТА ВЕРИФИКАЦИИ (Stars)</b>\n\n<b>Стоимость верификации:</b> {price} Stars\nПереведите оплату звёздами на аккаунт поддержки\nСеть: Stars\n\n<b>Инструкция:</b>\n1. Переведите Stars на аккаунт поддержки (@Manager_Giftov)\n2. После проверки администратором средства поступят на баланс',

        # Error messages
        'error_own_deal': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Вы не можете присоединиться к своей собственной сделке как покупатель.',
        'error_deal_taken': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Эта сделка уже занята другим покупателем.',

        # Wallet updates
        'wallet_ton_title': '<tg-emoji emoji-id=5773677501825945508>⚡</tg-emoji> <b>TON КОШЕЛЁК</b>',
        'wallet_card_title': '<tg-emoji emoji-id=5445353829304387411>💳</tg-emoji> <b>БАНКОВСКАЯ КАРТА</b>',
        'wallet_phone_title': '<tg-emoji emoji-id=5330319637156479518>📱</tg-emoji> <b>НОМЕР ТЕЛЕФОНА</b>',
        'wallet_usdt_title': '<tg-emoji emoji-id=5836907383292436018>💎</tg-emoji> <b>USDT КОШЕЛЁК</b>',
        'wallet_current': '<b>Текущий адрес:</b>',
        'wallet_current_card': '<b>Текущие реквизиты:</b>',
        'wallet_current_phone': '<b>Текущий номер:</b>',
        'wallet_send_new': '<b>Отправьте новый адрес кошелька:</b>',
        'wallet_send_card': '<b>Отправьте новые реквизиты:</b>',
        'wallet_send_phone': '<b>Отправьте номер телефона:</b>',
        'wallet_send_usdt': '<b>Отправьте адрес Usdt (TRC20):</b>',
        'wallet_ton_updated': '<tg-emoji emoji-id=5774022692642492953>✅</tg-emoji> <b>TON КОШЕЛЁК ОБНОВЛЁН</b>',
        'wallet_card_updated': '<tg-emoji emoji-id=5774022692642492953>✅</tg-emoji> <b>БАНКОВСКАЯ КАРТА ОБНОВЛЕНА</b>',
        'wallet_phone_updated': '<tg-emoji emoji-id=5774022692642492953>✅</tg-emoji> <b>НОМЕР ТЕЛЕФОНА ОБНОВЛЁН</b>',
        'wallet_usdt_updated': '<tg-emoji emoji-id=5774022692642492953>✅</tg-emoji> <b>USDT КОШЕЛЁК ОБНОВЛЁН</b>',
        'wallet_new_address': '<b>Новый адрес:</b>',
        'wallet_new_card': '<b>Новые реквизиты:</b>',
        'wallet_new_phone': '<b>Новый номер:</b>',
        'wallet_card_note': '<b>Теперь вы можете получать рублёвые платежи на эту карту.</b>\n<i>Реквизиты будут автоматически показаны покупателям.</i>',
        'wallet_phone_note': '<b>Теперь вы можете получать платежи Qiwi/юmoney на этот номер.</b>\n<i>Убедитесь, что номер активен и привязан к кошельку.</i>',
        'wallet_usdt_note': '<b>Теперь вы можете получать Usdt платежи на этот кошелёк.</b>\n<i>Проверьте, что адрес принадлежит сети TRC20.</i>',
        'btn_all_requisites': '<tg-emoji emoji-id=5246942081284320100>💼</tg-emoji> Все реквизиты',

        # Admin panel buttons & messages
        'btn_add_worker': '<tg-emoji emoji-id=5807461353799030682>👑</tg-emoji> Добавить воркера',
        'btn_remove_worker': '<tg-emoji emoji-id=5985493993100679671>🗑</tg-emoji>️ Удалить воркера',
        'btn_check_deals': '<tg-emoji emoji-id=5258274739041883702>🔍</tg-emoji> Проверить сделки',
        'btn_demote_worker': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Понизить воркера',
        'btn_export_csv': '<tg-emoji emoji-id=5877307202888273539>📥</tg-emoji> Экспорт в CSV',
        'btn_worker_panel_nav': '<tg-emoji emoji-id=5807461353799030682>👑</tg-emoji> Воркер панель',
        'btn_admin_panel_nav': '<tg-emoji emoji-id=5253952855185829086>⚙️</tg-emoji> Админ панель',
        'btn_all_deals': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Все сделки',
        'btn_stats': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Статистика',
        'btn_my_profile_nav': '<tg-emoji emoji-id=5920344347152224466>👤</tg-emoji> Мой профиль',
        'btn_my_items': '<tg-emoji emoji-id=5924720918826848520>📦</tg-emoji> Мои товары',
        'btn_my_deals_nav2': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Мои сделки',
        'btn_manage_tag': '<tg-emoji emoji-id=5987718983728503684>🏷</tg-emoji>️ Управление тегом',
        'btn_to_profile': '<tg-emoji emoji-id=5253622963042788670>⬅️</tg-emoji> В профиль',
        'btn_to_worker_panel': '<tg-emoji emoji-id=5253622963042788670>⬅️</tg-emoji> В воркер панель',
        'btn_confirm_withdraw': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Подтвердить вывод',
        'btn_confirm_deposit': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Подтвердить пополнение',
        'btn_decline': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Отклонить',
        'btn_verify_user': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Верифицировать',
        'btn_unverify_user': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Снять верификацию',
        'btn_add_balance': '<tg-emoji emoji-id=5920090136627908485>➕</tg-emoji> Добавить',
        'btn_set_balance': '<tg-emoji emoji-id=5839380464116175529>✏️</tg-emoji> Установить',
        'btn_deduct_balance': '<tg-emoji emoji-id=5875008416132370818>🔽</tg-emoji> Списать',
        'btn_trim_deals': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Урезать сделки',
        'btn_trim_balance': '<tg-emoji emoji-id=5454409660473827001>💱</tg-emoji> Урезать баланс',
        'btn_remove_admin': '<tg-emoji emoji-id=5985493993100679671>🗑</tg-emoji>️ Удалить админа',
        'btn_profile_view': '<tg-emoji emoji-id=5920344347152224466>👤</tg-emoji> Профиль',
        'btn_demote': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Понизить',
        'btn_select_other': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Выбрать другого',
        'btn_to_list': '<tg-emoji emoji-id=5253622963042788670>⬅️</tg-emoji> К списку',
        'btn_new_broadcast': '<tg-emoji emoji-id=5771511103141975115>📢</tg-emoji> Новая рассылка',
        'btn_new_message': '<tg-emoji emoji-id=5951665980273858529>✉️</tg-emoji> Новое сообщение',
        'btn_try_again': '<tg-emoji emoji-id=6005682147573109056>🔄</tg-emoji> Попробовать снова',
        'btn_recipient_list': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Список получателей',
        'btn_not_paid': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Не оплатил',
        'btn_not_sent': '<tg-emoji emoji-id=5924720918826848520>📦</tg-emoji> Не отправил',
        'btn_wrong_item': '<tg-emoji emoji-id=6005682147573109056>🔄</tg-emoji> Не тот товар',
        'btn_other_reason': '<tg-emoji emoji-id=5922712343011135025>🚫</tg-emoji> Другое',
        'btn_contact_manager': '<tg-emoji emoji-id=5897602448075263134>📞</tg-emoji> Связаться с менеджером',
        'btn_to_deal': '<tg-emoji emoji-id=5253622963042788670>⬅️</tg-emoji> К сделке',
        'btn_deal_complete_profit': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Завершить с профитом',
        'btn_update': '<tg-emoji emoji-id=6005682147573109056>🔄</tg-emoji> Обновить',
        'btn_contact_support': '<tg-emoji emoji-id=5897602448075263134>📞</tg-emoji> Поддержка',
        'btn_balance_manage': '<tg-emoji emoji-id=5253622963042788670>⬅️</tg-emoji> Управление балансом',

        # Admin alerts
        'admin_only': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Доступ запрещён. Только администраторы могут выполнять это действие',
        'admin_complete_only': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Доступ запрещён. Только администраторы могут завершать сделки',
        'admin_confirm_only': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Доступ запрещён. Только администраторы могут подтверждать получение товара',
        'owner_only_admins': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Доступ запрещён. Только владелец системы может просматривать список всех админов',
        'owner_only_add_admin': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Доступ запрещён. Только владелец системы может добавлять администраторов',
        'owner_only_remove_admin': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Доступ запрещён. Только владелец системы может удалять администраторов',
        'admin_block_only': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Доступ запрещён. Только администраторы могут управлять блокировками',
        'cannot_block_owner': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Нельзя заблокировать владельца системы',
        'already_blocked': '<tg-emoji emoji-id=5881702736843511327>⚠️</tg-emoji> Пользователь уже заблокирован',
        'owner_unblock_only': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Только владелец системы может разблокировать владельца',
        'not_blocked': '<tg-emoji emoji-id=5881702736843511327>⚠️</tg-emoji> Пользователь не заблокирован',
        'user_not_worker': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Пользователь не является воркером',
        'method_not_found': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Метод не найден',
        'error_generic': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Ошибка',
        'deposit_approved': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Пополнение подтверждено!',
        'deposit_error': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Ошибка подтверждения',
        'deposit_declined': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Пополнение отклонено',
        'deposit_declined_user': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Ваш запрос на пополнение баланса был отклонен администратором. Свяжитесь с поддержкой для уточнения причин.',
        'user_verified_alert': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Пользователь верифицирован',
        'user_unverified_alert': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Верификация снята',
        'data_saved': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Данные сохранены успешно!',
        'you_are_blocked': '<tg-emoji emoji-id=5922712343011135025>🚫</tg-emoji> Вы заблокированы',
        'export_in_dev': '<tg-emoji emoji-id=5877307202888273539>📥</tg-emoji> Функция экспорта в разработке',
        'lang_changed': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Язык изменён!',
        'payment_not_supported': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Оплата через подтверждение больше не поддерживается. Используйте оплату с баланса.',

        # Admin error messages
        'invalid_id_format': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>НЕВЕРНЫЙ ФОРМАТ ID</b>\n\nВведите целое число',
        'invalid_format': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>НЕВЕРНЫЙ ФОРМАТ</b>',
        'invalid_amount_format': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>НЕВЕРНЫЙ ФОРМАТ СУММЫ</b>\n\nВведите число, например: 1000 или 0.01',
        'invalid_currency': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>НЕВЕРНАЯ ВАЛЮТА</b>',
        'user_not_found_id': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>ПОЛЬЗОВАТЕЛЬ НЕ НАЙДЕН</b>',
        'cannot_block_owner_full': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>НЕЛЬЗЯ ЗАБЛОКИРОВАТЬ ВЛАДЕЛЬЦА СИСТЕМЫ</b>',
        'cannot_remove_owner': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>НЕЛЬЗЯ УДАЛИТЬ ВЛАДЕЛЬЦА СИСТЕМЫ</b>',
        'cannot_add_owner_admin': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>НЕЛЬЗЯ ДОБАВИТЬ ВЛАДЕЛЬЦА СИСТЕМЫ КАК АДМИНА</b>',
        'edit_cancelled': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>Редактирование отменено.</b>',
        'method_not_found_full': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>Ошибка: метод не найден.</b>',
        'send_receipt_first': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Сначала выберите способ пополнения и введите сумму.',
        'send_photo_doc': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Пожалуйста, отправьте фото или документ с чеком.',
        'deal_deleted': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>СДЕЛКА НЕ НАЙДЕНА</b>\n\nСделка была удалена или не существует.',
        'scam_desc_short': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>СЛИШКОМ КОРОТКОЕ ОПИСАНИЕ</b>\n\nОпишите подробнее на что заскамили (минимум 3 символа).',
        'deal_complete_error': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>ОШИБКА ЗАВЕРШЕНИЯ СДЕЛКИ</b>\n\nНе удалось завершить сделку.',
        'amount_negative': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>НЕВЕРНАЯ СУММА</b>\n\nСумма должна быть больше 0',
        'amount_too_small': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>СЛИШКОМ МАЛЕНЬКАЯ СУММА</b>',
        'insufficient_funds_full': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>НЕДОСТАТОЧНО СРЕДСТВ</b>',
        'tag_must_start_hash': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>ТЕГ ДОЛЖЕН НАЧИНАТЬСЯ С СИМВОЛА #</b>\n\nПример: #best_worker',
        'tag_too_short': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>ТЕГ СЛИШКОМ КОРОТКИЙ</b>\n\nМинимум 2 символа (включая #)',
        'tag_too_long': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>ТЕГ СЛИШКОМ ДЛИННЫЙ</b>\n\nМаксимум 20 символов',
        'tag_already_used': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>ТЕГ УЖЕ ИСПОЛЬЗУЕТСЯ</b>',
        'no_recipients': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>НЕТ ПОЛУЧАТЕЛЕЙ</b>\n\nДля выбранного типа рассылки не найдено получателей.',
        'verified_not_found': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>Верифицированные пользователи не найдены</b>',
        'deals_not_found_search': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>СДЕЛКИ НЕ НАЙДЕНЫ</b>',
        'users_not_found_search': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>ПОЛЬЗОВАТЕЛИ НЕ НАЙДЕНЫ</b>',
        'bot_error': 'Ошибка использования бота.',
        'access_denied_block': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>ДОСТУП ЗАПРЕЩЁН</b>\n\nТолько администраторы могут блокировать пользователей.',
        'access_denied_unblock': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>ДОСТУП ЗАПРЕЩЁН</b>\n\nТолько администраторы могут разблокировать пользователей.',
        'access_denied_full': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>ДОСТУП ЗАПРЕЩЁН</b>\nУ вас нет прав администратора',
        'deals_negative': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Количество сделок не может быть отрицательным',
        'enter_integer': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Введите целое число',
        'amount_negative_balance': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Сумма не может быть отрицательной',

        # UI keyboard buttons (admin/worker/user-facing)
        'btn_deposit_card_ru': '<tg-emoji emoji-id=5927169041595634481>💳</tg-emoji> Карта РФ',
        'btn_deposit_card_ua': '<tg-emoji emoji-id=5927169041595634481>💳</tg-emoji> Карта UA',
        'btn_deposit_crypto': '₿ Криптовалюта',
        'btn_deposit_stars': '<tg-emoji emoji-id=5453969572354878595>⭐</tg-emoji> Telegram Stars',
        'btn_admin_stats': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Статистика',
        'btn_admin_users': '<tg-emoji emoji-id=5931347928810526429>👥</tg-emoji> Пользователи',
        'btn_admin_all_deals': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Все сделки',
        'btn_admin_deal_activities': '<tg-emoji emoji-id=5258274739041883702>🔍</tg-emoji> Действия в сделке',
        'btn_admin_user_activities': '<tg-emoji emoji-id=5920344347152224466>👤</tg-emoji> Действия пользователя',
        'btn_admin_broadcast': '<tg-emoji emoji-id=5771511103141975115>📢</tg-emoji> Рассылка',
        'btn_admin_workers_list': '<tg-emoji emoji-id=5807461353799030682>👑</tg-emoji> Список воркеров',
        'btn_admin_private_msg': '<tg-emoji emoji-id=5951665980273858529>✉️</tg-emoji> Личное сообщение',
        'btn_admin_add_worker': '<tg-emoji emoji-id=5807461353799030682>👑</tg-emoji> Выдать воркера',
        'btn_admin_remove_worker': '<tg-emoji emoji-id=5985493993100679671>🗑</tg-emoji>️ Удалить воркера',
        'btn_admin_check_deals': '<tg-emoji emoji-id=5258274739041883702>🔍</tg-emoji> Проверить сделки',
        'btn_admin_demote_worker': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Понизить воркера',
        'btn_admin_fake_deals': '<tg-emoji emoji-id=5967389567781703494>💼</tg-emoji> Накрутка сделок',
        'btn_admin_fake_balance': '<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji> Накрутка баланса',
        'btn_admin_balance_mgmt': '<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji> Управление балансом',
        'btn_admin_block_mgmt': '<tg-emoji emoji-id=5922712343011135025>🚫</tg-emoji> Управление блокировками',
        'btn_admin_verif_requests': '<tg-emoji emoji-id=5255999175174137421>🛡</tg-emoji> Заявки на верификацию',
        'btn_admin_verif_mgmt': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Управление верификацией',
        'btn_admin_deposit_req': '<tg-emoji emoji-id=5927169041595634481>💳</tg-emoji> Реквизиты для пополнения',
        'btn_admin_admins_list': '<tg-emoji emoji-id=5807461353799030682>👑</tg-emoji> Список админов',
        'btn_admin_add_admin': '<tg-emoji emoji-id=5807461353799030682>👑</tg-emoji> Выдать админку',
        'btn_admin_remove_admin': '<tg-emoji emoji-id=5985493993100679671>🗑</tg-emoji>️ Удалить админа',
        'btn_admin_system_info': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Информация',
        'btn_verify_user_action': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Верифицировать пользователя',
        'btn_unverify_user_action': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Снять верификацию',
        'btn_verified_list': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Список верифицированных',
        'btn_search_by_id': '<tg-emoji emoji-id=5258274739041883702>🔍</tg-emoji> Поиск по ID',
        'btn_add_balance_action': '<tg-emoji emoji-id=5920090136627908485>➕</tg-emoji> Добавить баланс',
        'btn_set_balance_action': '<tg-emoji emoji-id=5839380464116175529>✏️</tg-emoji> Установить баланс',
        'btn_deduct_balance_action': '<tg-emoji emoji-id=5875008416132370818>🔽</tg-emoji> Списать баланс',
        'btn_check_balance': '<tg-emoji emoji-id=5258274739041883702>🔍</tg-emoji> Проверить баланс',
        'btn_block_user': '<tg-emoji emoji-id=5922712343011135025>🚫</tg-emoji> Заблокировать',
        'btn_unblock_user': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Разблокировать',
        'btn_blocked_list': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Список заблокированных',
        'btn_no_blocked': '<tg-emoji emoji-id=5877307202888273539>📥</tg-emoji> Нет заблокированных',
        'btn_no_admins': '<tg-emoji emoji-id=5877307202888273539>📥</tg-emoji> Нет администраторов',
        'btn_no_deals': '<tg-emoji emoji-id=5877307202888273539>📥</tg-emoji> Нет сделок',
        'btn_no_deal_activities': '<tg-emoji emoji-id=5877307202888273539>📥</tg-emoji> Нет сделок с активностью',
        'btn_search_deal': '<tg-emoji emoji-id=5258274739041883702>🔍</tg-emoji> Поиск сделки',
        'btn_broadcast_all': '<tg-emoji emoji-id=5771511103141975115>📢</tg-emoji> Всем пользователям',
        'btn_broadcast_workers': '<tg-emoji emoji-id=5807461353799030682>👑</tg-emoji> Всем воркерам',
        'btn_broadcast_admins': '<tg-emoji emoji-id=5807461353799030682>👑</tg-emoji> Всем админам',
        'btn_broadcast_user': '<tg-emoji emoji-id=5920344347152224466>👤</tg-emoji> Конкретному пользователю',
        'btn_write_user': '<tg-emoji emoji-id=5951665980273858529>✉️</tg-emoji> Написать пользователю',
        'btn_recipient_list_admin': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Список получателей',
        'btn_prev': '<tg-emoji emoji-id=5877536313623711363>⬅️</tg-emoji> Назад',
        'btn_next': 'Вперед <tg-emoji emoji-id=5931778537936657593>➡️</tg-emoji>',
        'btn_owner_label': '<tg-emoji emoji-id=5807461353799030682>👑</tg-emoji> Владелец',
        'btn_admin_label': '<tg-emoji emoji-id=5253952855185829086>⚙️</tg-emoji> Админ',
        'btn_remove_worker_confirm': '<tg-emoji emoji-id=5985493993100679671>🗑</tg-emoji>️ Удалить воркера',
        'btn_demote_confirm': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Понизить',
        'btn_check_deals_worker': '<tg-emoji emoji-id=5258274739041883702>🔍</tg-emoji> Проверить сделки',
        'btn_worker_stats': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Статистика',
        'btn_card_short': '<tg-emoji emoji-id=5927169041595634481>💳</tg-emoji> Карта',
        'btn_phone_short': '<tg-emoji emoji-id=5985833664884250583>📱</tg-emoji> Телефон',
    },

    'en': {
        'welcome': """<tg-emoji emoji-id=5893255507380014983>💼</tg-emoji> <b>Welcome to Playerok Bot</b> <tg-emoji emoji-id=5253826926744708585>🫂</tg-emoji>

<blockquote><tg-emoji emoji-id=5902016123972358349>🛡</tg-emoji> <b>Your trusted P2P escrow:</b>
<tg-emoji emoji-id=5794182096603847292>1⃣</tg-emoji> Automated deals — NFTs, gifts, Stars
<tg-emoji emoji-id=5794303034292968945>2⃣</tg-emoji> <tg-emoji emoji-id=5902016123972358349>🛡</tg-emoji> Full protection for buyer & seller
<tg-emoji emoji-id=5794031944547178894>3⃣</tg-emoji> <tg-emoji emoji-id=6039802097916974085>🪙</tg-emoji> Instant payouts · Only 1% fee
<tg-emoji emoji-id=5793901252987330401>4⃣</tg-emoji> <tg-emoji emoji-id=5778672437122045013>📦</tg-emoji> Items via manager: @Manager_Giftov</blockquote>
<tg-emoji emoji-id=5406745015365943482>⬇️</tg-emoji> Pick an option below <tg-emoji emoji-id=5406745015365943482>⬇️</tg-emoji>""",

        'verified_status': '\n<tg-emoji emoji-id=5774022692642492953>✅</tg-emoji> <b>Status:</b> Verified',

        # Main menu buttons
        'btn_create_deal': '<tg-emoji emoji-id=5219943216781995020>⚡</tg-emoji> New deal',
        'btn_my_profile': '<tg-emoji emoji-id=5920344347152224466>👤</tg-emoji> Profile',
        'btn_balance_req': '<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji> Balance & payouts',
        'btn_verification': '<tg-emoji emoji-id=5879585266426973039>🌐</tg-emoji> Get verified',
        'btn_verification_done': '<tg-emoji emoji-id=5879585266426973039>🌐</tg-emoji> Verified <tg-emoji emoji-id=5985596818912712352>✅</tg-emoji>',
        'btn_referrals': '<tg-emoji emoji-id=5222148368955877900>🔥</tg-emoji> Referrals',
        'btn_my_tag': '<tg-emoji emoji-id=5987718983728503684>🏷</tg-emoji>️ My tag',
        'btn_worker_panel': '<tg-emoji emoji-id=5819078828017849357>🤖</tg-emoji> Worker panel',
        'btn_admin_panel': '<tg-emoji emoji-id=5253952855185829086>⚙️</tg-emoji> Admin panel',
        'btn_support': '<tg-emoji emoji-id=5897602448075263134>📞</tg-emoji> Support',
        'btn_my_mammoths': '<tg-emoji emoji-id=5931347928810526429>👥</tg-emoji> My customers',
        'btn_back_menu': '<tg-emoji emoji-id=5253622963042788670>⬅️</tg-emoji> Menu',
        'btn_back': '<tg-emoji emoji-id=5253622963042788670>⬅️</tg-emoji> Back',
        'btn_refresh': '<tg-emoji emoji-id=6005682147573109056>🔄</tg-emoji> Refresh',
        'btn_my_deals': '<tg-emoji emoji-id=5924720918826848520>📦</tg-emoji> My deals',
        'btn_cancel': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Cancel',
        'btn_send_receipt': '<tg-emoji emoji-id=5877540355187937244>📤</tg-emoji> Send receipt',
        'btn_confirm_withdraw': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Confirm withdrawal',
        'btn_withdraw_item': '<tg-emoji emoji-id=5877540355187937244>📤</tg-emoji> Claim item',
        'btn_all_deals': '<tg-emoji emoji-id=5253622963042788670>⬅️</tg-emoji> All deals',
        'btn_to_admin': '<tg-emoji emoji-id=5253952855185829086>⚙️</tg-emoji> Admin panel',
        'btn_new_deal': '<tg-emoji emoji-id=5219943216781995020>⚡</tg-emoji> New deal',

        # Payout setup
        'bind_requisites': """<tg-emoji emoji-id=5332455502917949981>🏦</tg-emoji> <b>Set up payout details</b>
<tg-emoji emoji-id=5881702736843511327>⚠️</tg-emoji> <b>You need at least one payout method to create a deal.</b>
Choose how you'd like to be paid:
<tg-emoji emoji-id=5219943216781995020>⚡</tg-emoji> TON — TON wallet
<tg-emoji emoji-id=5927169041595634481>💳</tg-emoji> Bank card — for fiat payouts
<tg-emoji emoji-id=5769403330761593044>👛</tg-emoji> USDT — TRC-20 stablecoin
<tg-emoji emoji-id=5985833664884250583>📱</tg-emoji> Phone — for YooMoney / SBP
<tg-emoji emoji-id=5888645706096319818>⬇️</tg-emoji> <b>Pick a method</b> <tg-emoji emoji-id=5888645706096319818>⬇️</tg-emoji>""",

        'no_requisites_alert': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Add at least one payout method before creating a deal.',
        'blocked_alert': '<tg-emoji emoji-id=5922712343011135025>🚫</tg-emoji> You are blocked and can\'t create deals.',

        # Deal creation
        'create_deal_title': '<tg-emoji emoji-id=5773677501825945508>⚡</tg-emoji> <b>NEW DEAL</b>',
        'create_deal_text': """<tg-emoji emoji-id=5219943216781995020>⚡</tg-emoji> <b>NEW DEAL</b>
<b>How will you accept payment?</b>
• <tg-emoji emoji-id=5219943216781995020>⚡</tg-emoji> TON — instant on-chain payments
• <tg-emoji emoji-id=5778139491810155937>💎</tg-emoji> USDT — TRC-20 stablecoin
• <tg-emoji emoji-id=5467784510756104319>🇷🇺</tg-emoji> RUB — Russian ruble
• <tg-emoji emoji-id=5465318847340882369>🇺🇸</tg-emoji> USD — US dollar
• <tg-emoji emoji-id=5233527863331800065>🇰🇿</tg-emoji> KZT — Kazakh tenge
• <tg-emoji emoji-id=5465590473957582883>🇺🇦</tg-emoji> UAH — Ukrainian hryvnia
• <tg-emoji emoji-id=5465607134135723504>🇧🇾</tg-emoji> BYN — Belarusian ruble
• <tg-emoji emoji-id=5453969572354878595>⭐</tg-emoji> Stars — Telegram Stars
<b>Your payout details will be shown to the buyer automatically.</b>""",

        # Profits
        'profit_new': '<tg-emoji emoji-id=6039802097916974085>🪙</tg-emoji> <b>NEW PROFIT</b>',
        'profit_type': '<tg-emoji emoji-id=5197371802136892976>⛏</tg-emoji> <b>Type:</b>',
        'profit_amount': '<tg-emoji emoji-id=5445353829304387411>💳</tg-emoji> <b>Amount:</b>',
        'profit_desc': '<tg-emoji emoji-id=5197269100878907942>✍️</tg-emoji> <b>Note:</b>',
        'profit_deal': '<tg-emoji emoji-id=5195033767969839232>🚀</tg-emoji> <b>Deal:</b>',
        'profit_success': '<tg-emoji emoji-id=5774022692642492953>✅</tg-emoji> <b>Deal closed successfully!</b>',
        'profit_direct_transfer': 'Direct transfer',

        # Language
        'lang_select': '<tg-emoji emoji-id=5776233299424843260>🌐</tg-emoji> <b>Select language:</b>',
        'lang_ru': '<tg-emoji emoji-id=5467784510756104319>🇷🇺</tg-emoji> Русский',
        'lang_en': '<tg-emoji emoji-id=5465424954507930083>🇬🇧</tg-emoji> English',

        # Alerts
        'already_verified': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> You\'re already verified!',
        'access_denied': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Access denied',
        'deal_not_found': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Deal not found',
        'deal_already_paid': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> This deal has already been paid or closed',
        'deal_not_paid': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> This deal hasn\'t been paid yet',
        'deal_no_buyer': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> This deal has no buyer yet',
        'not_buyer': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> You\'re not the buyer of this deal',
        'not_seller': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> You\'re not the seller of this deal',
        'insufficient_funds': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Insufficient balance',
        'tag_workers_only': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Tags are available to workers and admins only',
        'no_tag_set': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> You haven\'t set a tag yet',
        'workers_admins_only': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Workers and admins only',
        'choose_payment_first': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Choose a payment method first',
        'payment_confirmed': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Payment confirmed — profit recorded',
        'user_not_found': 'User not found',

        # Verification
        'verification_receipt_title': '<tg-emoji emoji-id=5877540355187937244>📤</tg-emoji> <b>SUBMIT VERIFICATION RECEIPT</b>',
        'verification_receipt_text': """<tg-emoji emoji-id=5877540355187937244>📤</tg-emoji> <b>SUBMIT VERIFICATION RECEIPT</b>

<b>Send a photo or document showing the payment.</b>

<b>The receipt must show:</b>
• A clear, readable image
• The amount paid
• The payment date
• Recipient details

<b>An admin will review it once you submit.</b>
<i>Review usually takes up to 15 minutes.</i>""",

        # Tags
        'tag_manage_title': '<tg-emoji emoji-id=5987718983728503684>🏷</tg-emoji>️ <b>TAG SETTINGS</b>',
        'tag_current': '<b>Current tag:</b>',
        'tag_not_set': 'Not set',
        'tag_used_in_profits': '<b>Your tag will appear in profit reports instead of your username.</b>',
        'tag_example': '<i>Example: profit reports will show "{tag}" instead of an auto-generated name.</i>',
        'tag_auto_hint': '<i>Without a tag, the bot generates names like worker2035, worker2914, etc.</i>',
        'tag_choose_action': '<b>Choose an action:</b>',
        'tag_setup_title': '<tg-emoji emoji-id=5987718983728503684>🏷</tg-emoji>️ <b>SET A TAG</b>',
        'tag_setup_text': """<tg-emoji emoji-id=5987718983728503684>🏷</tg-emoji>️ <b>SET A TAG</b>

<b>Tag rules:</b>
• Must start with #
• Letters, digits and underscores only
• 2 to 20 characters
• Examples: #best_worker, #top_admin, #playerok_pro

<b>This tag appears in profit reports.</b>
<b>Without one, an auto-generated name is used.</b>

<b>Type your tag:</b>""",
        'tag_removed': '<tg-emoji emoji-id=5985493993100679671>🗑</tg-emoji>️ <b>TAG REMOVED</b>',
        'tag_removed_text': """<tg-emoji emoji-id=5985493993100679671>🗑</tg-emoji>️ <b>TAG REMOVED</b>

<b>Removed:</b> {tag}
<b>Profit reports will now use an auto-generated name.</b>
<i>You can set a new tag any time.</i>""",
        'btn_set_tag': '<tg-emoji emoji-id=5987718983728503684>🏷</tg-emoji>️ Set tag',
        'btn_remove_tag': '<tg-emoji emoji-id=5985493993100679671>🗑</tg-emoji>️ Remove tag',
        'btn_set_new_tag': '<tg-emoji emoji-id=5987718983728503684>🏷</tg-emoji>️ Set new tag',

        # Items
        'items_title': '<tg-emoji emoji-id=5778672437122045013>📦</tg-emoji> <b>MY ITEMS</b>',
        'items_empty': '<b>No items yet.</b>',
        'items_hint': '<i>Items show up here after a deal closes where you were the buyer.</i>',
        'items_how_to': '<b>How to get items:</b>',
        'no_items_withdraw': '<tg-emoji emoji-id=5877307202888273539>📥</tg-emoji> <b>Nothing to claim</b>\n\nYou don\'t have any unclaimed items.',

        # Claim item
        'withdraw_title': '<tg-emoji emoji-id=5877540355187937244>📤</tg-emoji> <b>CLAIM ITEM</b>',
        'withdraw_text': """<tg-emoji emoji-id=5877540355187937244>📤</tg-emoji> <b>CLAIM ITEM</b>

<b>Item ID:</b> <code>{item_id}</code>
<b>To claim this item, contact our manager:</b>
<tg-emoji emoji-id=5253617001628181935>👌</tg-emoji> @Manager_Giftov

<b>Send them the item ID and follow their instructions.</b>
<i>Verified users get priority service and 0% fee.</i>

<b>Confirm claim:</b>""",

        # Product category
        'category_title': """<tg-emoji emoji-id=5877332341331857066>📁</tg-emoji> <b>PICK A CATEGORY</b>

<b>Available types:</b>
• <tg-emoji emoji-id=6030822047150512346>🎁</tg-emoji> Gift — Telegram gifts, stickers
• <tg-emoji emoji-id=5987718983728503684>🏷</tg-emoji>️ NFT username — usernames and collections
• <tg-emoji emoji-id=5771511103141975115>📢</tg-emoji> Channel / chat — Telegram channels & groups
• <tg-emoji emoji-id=5453969572354878595>⭐</tg-emoji> Stars — Telegram Stars
• <tg-emoji emoji-id=5924720918826848520>📦</tg-emoji> Other — anything else

<b>Pick one:</b>""",

        # Payment
        'payment_confirmed_buyer': """<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> <b>PAYMENT CONFIRMED</b>

<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> <b>Deal:</b> #{deal_id}
<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji> <b>Charged from balance:</b> {amount} {currency}
<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> <b>Balance left:</b> {balance} {currency}

<b>Waiting for the seller to hand off the item.</b>
<i>This usually takes up to 15 minutes.</i>

<b>Reminder:</b> all items are escrowed through our manager.
The seller transfers the item to @Manager_Giftov and you'll be notified once we verify it.""",

        'payment_received_seller': """<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji> <b>PAYMENT RECEIVED</b>

<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> <b>Deal:</b> #{deal_id}
<tg-emoji emoji-id=5920344347152224466>👤</tg-emoji> <b>Buyer:</b> @{buyer}
<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> <b>Buyer verified:</b> {verified}
<tg-emoji emoji-id=5454409660473827001>💱</tg-emoji> <b>Amount:</b> {amount} {currency}

<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji> <b>Funds added to your balance.</b>
The buyer paid from their wallet — now hand off the item to our manager.

<tg-emoji emoji-id=5931409969613116639>🛡</tg-emoji>️ <b>Critical rule:</b>
Transfer the item ONLY to @Manager_Giftov. Never directly to the buyer.

<b>Once you've sent it, tap the button below:</b>""",

        'btn_sent_item': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Item sent',

        # Deal created
        'deal_created': """<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> <b>DEAL CREATED</b>

<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> <b>Deal ID:</b> #{deal_id}
<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji> <b>Amount:</b> {amount} {currency}
<tg-emoji emoji-id=5877332341331857066>📁</tg-emoji> <b>Category:</b> {category}
<b>Link / description:</b> {description}
<tg-emoji emoji-id=5920344347152224466>👤</tg-emoji> <b>Seller:</b> @{seller}
<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> <b>Seller verified:</b> {verified}

<b>Buyer link:</b>
{link}

<b>Share this link with the buyer:</b>
{link}

<i>The deal starts as soon as the buyer opens it.</i>""",

        # warning_title / btn_support_manager / btn_to_buyer удалены вместе с warning-викториной (ТЗ 2026-05-10)

        # Withdrawal errors
        'withdrawal_error': """<tg-emoji emoji-id=5881702736843511327>⚠️</tg-emoji> <b>Couldn't process the claim</b>

Something went wrong while processing your item claim. Please reach out to support: @Manager_Giftov""",
        'balance_withdrawal_error': """<tg-emoji emoji-id=5881702736843511327>⚠️</tg-emoji> <b>Couldn't process the withdrawal</b>

Something went wrong while processing your withdrawal. Please reach out to support: @Manager_Giftov""",

        # Deal completed
        'deal_completed_buyer': """<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> <b>DEAL CLOSED</b>

<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> <b>Deal ID:</b> #{deal_id}
<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji> <b>Amount:</b> {amount} {currency}
<tg-emoji emoji-id=5920344347152224466>👤</tg-emoji> <b>Seller:</b> @{seller}
<tg-emoji emoji-id=5924720918826848520>📦</tg-emoji> <b>Item:</b> {description}

<b>What's next:</b>
• Item is now in "My Items"
• Claim it whenever you're ready
• Profile → My Items → pick it → claim

<tg-emoji emoji-id=5294096239464295059>🔵</tg-emoji> Thanks for using Playerok OTC!""",

        'deal_completed_seller': """<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> <b>DEAL CLOSED</b>

<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> <b>Deal ID:</b> #{deal_id}
<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji> <b>Amount:</b> {amount} {currency}
<tg-emoji emoji-id=5920344347152224466>👤</tg-emoji> <b>Buyer:</b> @{buyer}
<tg-emoji emoji-id=5924720918826848520>📦</tg-emoji> <b>Item:</b> {description}

<b>What's next:</b>
• Item delivered to the buyer
• Funds are settled

<tg-emoji emoji-id=5294096239464295059>🔵</tg-emoji> Thanks for using Playerok OTC!""",

        # Profile
        'profile_title': '<b><tg-emoji emoji-id=5807461353799030682>👑</tg-emoji> PLAYEROK BOT — PROFILE</b>',
        'deals_empty': '<tg-emoji emoji-id=5877307202888273539>📥</tg-emoji> <b>NO ACTIVE DEALS</b>\n\nTap the button below to create your first one.',
        'deals_title': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> <b>YOUR ACTIVE DEALS</b>',
        'deals_select': 'Pick a deal to manage:',

        # Roles
        'role_user': '<tg-emoji emoji-id=5920344347152224466>👤</tg-emoji> User',
        'role_owner': '<tg-emoji emoji-id=5807461353799030682>👑</tg-emoji> System owner',
        'role_admin': '<tg-emoji emoji-id=5253952855185829086>⚙️</tg-emoji> Administrator',
        'role_worker': '<tg-emoji emoji-id=5807461353799030682>👑</tg-emoji> Worker',
        'role_blocked': '<tg-emoji emoji-id=5922712343011135025>🚫</tg-emoji> (Blocked)',
        'verified_yes': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Verified',
        'verified_no': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Not verified',

        # Amount entry
        'enter_amount': '<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji> <b>Enter the deal amount:</b>',
        'invalid_amount': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>INVALID AMOUNT</b>\n\nEnter a number, e.g. 1500 or 5.75',
        'amount_zero': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>AMOUNT MUST BE GREATER THAN ZERO</b>',
        'description_short': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>LINK / DESCRIPTION IS TOO SHORT</b>\n\nAt least 5 characters.',

        # Profit directions
        'direction_sell': 'Sold item to customer',
        'direction_buy': 'Bought item from customer',
        'direction_ad': 'Bot referral profit',
        'direction_deposit': 'Customer balance top-up',

        # Balance
        'balance_deposit': '<tg-emoji emoji-id=5778421276024509124>💰</tg-emoji> <b>BALANCE TOPPED UP</b>',
        'deposit_confirmed': """<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> <b>BALANCE TOPPED UP</b>

<tg-emoji emoji-id=5778139491810155937>💎</tg-emoji> <b>Amount:</b> {amount} {currency}
<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> <b>Current balance:</b> {balance} {currency}

<b>What's next:</b>
• Funds are now on your balance
• Use them to pay for any deal
• For withdrawals, message support

<tg-emoji emoji-id=5294096239464295059>🔵</tg-emoji> Thanks for using Playerok OTC!""",

        # Verification info
        'verification_info': """<tg-emoji emoji-id=5255999175174137421>🛡</tg-emoji> <b>PLAYEROK OTC VERIFICATION</b>

<b>WHAT YOU GET:</b>

<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> <b>0% claim fee</b>
   — Pull out your items at no extra cost

<tg-emoji emoji-id=5935795874251674052>⚡️</tg-emoji> <b>Same-hour processing</b>
   — Your requests jump the queue

<tg-emoji emoji-id=6019523512908124649>🔒</tg-emoji> <b>No extra checks</b>
   — No repeated re-verifications

<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji> <b>BONUS:</b>
The full fee is credited back to your balance once you're verified.

<b>PRICES:</b>
• <tg-emoji emoji-id=5927169041595634481>💳</tg-emoji> RU bank card: 1,000 RUB
• <tg-emoji emoji-id=5778139491810155937>💎</tg-emoji> USDT: 13 USDT
• <tg-emoji emoji-id=5233527863331800065>🇰🇿</tg-emoji> KZT: 5,600 KZT
• <tg-emoji emoji-id=5465607134135723504>🇧🇾</tg-emoji> BYN: 40 BYN
• <tg-emoji emoji-id=5994352358853709217>⭐️</tg-emoji> Stars: 900 Stars

After paying, send the receipt for review.

Tap a button below to pay, or message support if you need details:""",

        # Stats
        'stats_title': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> <b>PLAYEROK OTC — STATS</b>',
        'stats_advantages': """<tg-emoji emoji-id=5453969572354878595>⭐</tg-emoji> <b>The platform keeps growing.</b>
<i>Join the community.</i>

<tg-emoji emoji-id=5294096239464295059>🔵</tg-emoji> <b>Why Playerok OTC:</b>
• <tg-emoji emoji-id=6019523512908124649>🔒</tg-emoji> Real escrow on every deal
• <tg-emoji emoji-id=5219943216781995020>⚡</tg-emoji> Fast payouts
• <tg-emoji emoji-id=5778139491810155937>💎</tg-emoji> Best rates around
• <tg-emoji emoji-id=5897602448075263134>📞</tg-emoji> 24/7 support
• <tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Built-in verification

<tg-emoji emoji-id=5899833370052923106>❤</tg-emoji> <b>Built with our users.</b>""",

        # Payout method labels
        'requisites_card': '<tg-emoji emoji-id=5927169041595634481>💳</tg-emoji> Card',
        'requisites_ton': '<tg-emoji emoji-id=5219943216781995020>⚡</tg-emoji> TON',
        'requisites_phone': '<tg-emoji emoji-id=5985833664884250583>📱</tg-emoji> Phone',
        'requisites_usdt': '<tg-emoji emoji-id=5778139491810155937>💎</tg-emoji> USDT',
        'not_specified': 'Not set',
        'not_specified_f': 'Not set',

        # Worker panel buttons
        'btn_my_stats': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> My stats',
        'btn_my_deals_worker': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> My deals',
        'btn_fake_deals': '<tg-emoji emoji-id=5967389567781703494>💼</tg-emoji> Fake deals',
        'btn_fake_balance': '<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji> Fake balance',
        'btn_remove_deals': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Remove deals',
        'btn_trim_profile': '<tg-emoji emoji-id=6007895992760799065>✂️</tg-emoji> Reset profile',

        # Items menu
        'items_total': 'Total items:',
        'items_pending': 'Unclaimed:',
        'items_withdrawn': 'Claimed:',
        'items_pending_title': 'UNCLAIMED:',
        'items_withdrawn_title': 'CLAIMED:',
        'items_item': 'Item',
        'items_desc': 'Description',
        'items_received': 'Received',
        'items_withdrawn_at': 'Claimed',
        'items_unknown': 'Unknown',
        'items_how_to_steps': """1. Find a seller and open a deal
2. Pay it from your balance
3. Once the seller delivers — the item shows up here
4. Claim it whenever you want""",

        # Claim menu
        'withdraw_menu_title': 'CLAIM AN ITEM',
        'withdraw_items_waiting': 'items waiting to be claimed',
        'withdraw_select': 'Pick an item or paste its ID:',

        # Balance withdraw
        'balance_withdraw_title': 'WITHDRAW FUNDS',
        'balance_your': 'Your balance:',
        'balance_enter_amount': 'How much do you want to withdraw, and in which currency?',
        'balance_min': 'Minimum amount:',
        'balance_contact_support': 'Once you submit the request, message support to finish.',
        'btn_to_profile': '<tg-emoji emoji-id=5253622963042788670>⬅️</tg-emoji> Profile',

        # Verification menu buttons
        'btn_pay_card': '<tg-emoji emoji-id=5927169041595634481>💳</tg-emoji> RU card',
        'btn_pay_usdt': '<tg-emoji emoji-id=5778139491810155937>💎</tg-emoji> USDT',
        'btn_pay_kzt': '<tg-emoji emoji-id=5233527863331800065>🇰🇿</tg-emoji> KZT',
        'btn_pay_byn': '<tg-emoji emoji-id=5465607134135723504>🇧🇾</tg-emoji> BYN',
        'btn_pay_stars': '<tg-emoji emoji-id=5453969572354878595>⭐</tg-emoji> Stars',

        # Product categories
        'cat_gift': '<tg-emoji emoji-id=6030822047150512346>🎁</tg-emoji> Gift',
        'cat_nft': '<tg-emoji emoji-id=5987718983728503684>🏷</tg-emoji>️ NFT username',
        'cat_channel': '<tg-emoji emoji-id=5771511103141975115>📢</tg-emoji> Channel / chat',
        'cat_stars': '<tg-emoji emoji-id=5453969572354878595>⭐</tg-emoji> Stars',
        'cat_other': '<tg-emoji emoji-id=5924720918826848520>📦</tg-emoji> Other',

        # Profile labels
        'profile_name': 'Name:',
        'profile_rating': 'Rating:',
        'profile_success_deals': 'Closed deals:',
        'profile_disputes_won': 'Disputes won:',
        'profile_active_deals': 'Active deals:',
        'profile_balance': 'Balance:',

        # Deals list
        'deals_role_seller': '<tg-emoji emoji-id=5258024802010026053>🛒</tg-emoji> Seller',
        'deals_role_buyer': '<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji> Buyer',
        'deals_buyer_label': 'Buyer:',
        'deals_seller_label': 'Seller:',
        'deals_awaiting': 'Pending',
        'deals_more': '+{count} more deals…',
        'deals_deal': 'Deal',

        # Deal view
        'deal_view_seller_title': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> <b>YOUR DEAL</b>',
        'deal_view_buyer_title': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> <b>YOUR DEAL</b>',
        'deal_view_id': '<b>ID:</b>',
        'deal_view_status': '<b>Status:</b>',
        'deal_view_category': '<b>Category:</b>',
        'deal_view_desc': '<b>Item / link:</b>',
        'deal_view_amount': '<b>Amount:</b>',
        'deal_view_payment_method': '<b>Payment method:</b>',
        'deal_view_your_verification': '<b>You verified:</b>',
        'deal_view_buyer_link': '<b>Buyer link:</b>',
        'deal_view_buyer': '<b>Buyer:</b>',
        'deal_view_send_link': '<b>Share this link with the buyer:</b>',
        'deal_view_seller': '<b>Seller:</b>',
        'deal_view_seller_rating': '<b>Seller rating:</b>',
        'deal_view_seller_verification': '<b>Seller verified:</b>',
        'deal_view_pay_from_balance': '<b>Payment will be charged from your balance.</b>',
        'deal_status_awaiting_buyer': 'Waiting for buyer',
        'deal_status_awaiting_payment': 'Waiting for payment',
        'deal_status_paid': 'Paid',
        'deal_buyer_awaiting': 'Pending',
        'deal_category_default': 'Item',
        'deal_verified_yes': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Yes',
        'deal_verified_no': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> No',

        # Buyer joined
        'buyer_joined_seller': """<b><tg-emoji emoji-id=5219943216781995020>⚡</tg-emoji> @{buyer} joined deal #{deal_id}</b>

<blockquote><tg-emoji emoji-id=5927169041595634481>💳</tg-emoji> Once the payment lands you'll get a ping — then hand the item off to our manager.</blockquote>

<blockquote><tg-emoji emoji-id=5994378914636500516>📈</tg-emoji> Seller's closed deals: {success_deals}</blockquote>

<tg-emoji emoji-id=5931409969613116639>🛡</tg-emoji> Items go ONLY through {manager}. Never hand them directly to the buyer.

<tg-emoji emoji-id=5775887550262546277>❗️</tg-emoji> Watch for the payment notification in the bot.""",

        'buyer_joined_buyer': """<b><tg-emoji emoji-id=5219943216781995020>⚡</tg-emoji> Seller @{seller} joined deal #{deal_id}</b>

<blockquote><tg-emoji emoji-id=5927169041595634481>💳</tg-emoji> Pay through our manager: {manager}</blockquote>

<blockquote><tg-emoji emoji-id=5994378914636500516>📈</tg-emoji> Seller's closed deals: {success_deals}</blockquote>

<tg-emoji emoji-id=5931409969613116639>🛡</tg-emoji> Payments go ONLY through {manager}. Never pay the seller directly.

<tg-emoji emoji-id=5775887550262546277>❗️</tg-emoji> Double-check the payout details before sending money.

<b>Item / link:</b> {description}

<tg-emoji emoji-id=5454409660473827001>💱</tg-emoji> <b>Amount:</b> {amount} {currency}""",

        # Balance & payout details
        'balance_req_title': '<b><tg-emoji emoji-id=5778421276024509124>💰</tg-emoji> BALANCE & PAYOUTS</b>',
        'balance_your_title': '<b>Your balance:</b>',
        'requisites_your_title': '<b>Your payout details:</b>',
        'requisites_card_label': 'Card',
        'requisites_phone_label': 'Phone',
        'balance_choose_action': '<b>What do you want to do?</b>',
        'not_specified_req': 'Not set',
        'btn_deposit_balance': '<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji> Deposit',
        'btn_withdraw_balance': '<tg-emoji emoji-id=5454409660473827001>💱</tg-emoji> Withdraw',
        'btn_ton_wallet': '<tg-emoji emoji-id=5219943216781995020>⚡</tg-emoji> TON wallet',
        'btn_card_req': '<tg-emoji emoji-id=5927169041595634481>💳</tg-emoji> Card',
        'btn_phone_req': '<tg-emoji emoji-id=5985833664884250583>📱</tg-emoji> Phone',
        'btn_usdt_wallet': '<tg-emoji emoji-id=5778139491810155937>💎</tg-emoji> USDT wallet',

        # Referral
        'referral_title': '<b><tg-emoji emoji-id=6032693626394382504>👤</tg-emoji> Referral program</b>',
        'referral_percent': 'Your share',
        'referral_invited': 'Invited users',
        'referral_balance_ton': 'TON earned',
        'referral_balance_usdt': 'USDT earned',
        'referral_link_label': '<b>Your referral link:\n\n{ref_link}</b>',
        'btn_copy_link': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Copy',

        # Buttons for deals
        'btn_pay_balance': '<tg-emoji emoji-id=5454409660473827001>💱</tg-emoji> Pay from balance',
        'btn_open_dispute': '<tg-emoji emoji-id=5881702736843511327>⚠️</tg-emoji> Open dispute',
        'btn_my_deals_nav': '<tg-emoji emoji-id=5253622963042788670>⬅️</tg-emoji> My deals',
        'btn_deal_link': '<tg-emoji emoji-id=5956561916573782596>📄</tg-emoji> Deal',

        # Deposit
        'deposit_title': '<tg-emoji emoji-id=5778421276024509124>💰</tg-emoji> <b>DEPOSIT</b>',
        'deposit_choose': '<b>Pick a deposit method:</b>',
        'deposit_card_ru': '<tg-emoji emoji-id=5445353829304387411>💳</tg-emoji> RU card — deposit in RUB',
        'deposit_card_ua': '<tg-emoji emoji-id=5445353829304387411>💳</tg-emoji> UA card — deposit in UAH',
        'deposit_crypto': '₿ Crypto — BTC, ETH, USDT, TON, BNB, SOL',
        'deposit_stars': '<tg-emoji emoji-id=5453969572354878595>⭐</tg-emoji> Telegram Stars — deposit in Stars',
        'deposit_after': '<b>Once you pick a method, the payment details will appear.</b>',
        'deposit_important': '<b>Important:</b> after sending the payment, hit "<tg-emoji emoji-id=5877540355187937244>📤</tg-emoji> Send receipt" so we can credit your balance.',
        'deposit_verified_hint': '<i>Verified users get priority processing.</i>',

        # Deal view
        'deal_info_title': '<b><tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> DEAL DETAILS</b>',
        'deal_status_label': '<b>Status:</b>',
        'deal_status_created': '<tg-emoji emoji-id=5967333011652350314>🔴</tg-emoji> Awaiting payment',
        'deal_status_paid': '<tg-emoji emoji-id=5339135753316222622>🟢</tg-emoji> Paid',
        'deal_status_completed': '<tg-emoji emoji-id=5294096239464295059>🔵</tg-emoji> Closed',
        'deal_status_disputed': '<tg-emoji emoji-id=5967333011652350314>🔴</tg-emoji> Disputed',
        'deal_buyer_awaiting': 'Pending',
        'deal_send_link': '<b>Share this link with the buyer:</b>',
        'deal_buyer_prompt': '<b>Tap the button below to pay.</b>',

        # Seller sent item
        'seller_sent_item': '<tg-emoji emoji-id=5774022692642492953>✅</tg-emoji> <b>ITEM SENT</b>',
        'seller_sent_wait': '<b>Sit tight — we\'re verifying it on our side.</b>',

        # Verification payment
        'verification_pay_title': '<tg-emoji emoji-id=5255999175174137421>🛡</tg-emoji> <b>VERIFICATION ({method})</b>',
        'verification_pay_cost': '<b>Fee:</b> {price} {currency}',
        'verification_pay_after': '<b>After paying, hit "<tg-emoji emoji-id=5877540355187937244>📤</tg-emoji> Send receipt" and attach proof.</b>',
        'verif_pay_card_msg': '<tg-emoji emoji-id=5255999175174137421>🛡</tg-emoji> <b>VERIFICATION PAYMENT (RU CARD)</b>\n\n<b>Fee:</b> {price} RUB\n{details}\n\n<b>Once you\'ve paid, tap "<tg-emoji emoji-id=5877540355187937244>📤</tg-emoji> Send receipt" and attach the proof.</b>',
        'verif_pay_usdt_msg': '<tg-emoji emoji-id=5255999175174137421>🛡</tg-emoji> <b>VERIFICATION PAYMENT (USDT TRC-20)</b>\n\n<b>Fee:</b> {price} USDT\n{details}\n\n<b>Once you\'ve paid, tap "<tg-emoji emoji-id=5877540355187937244>📤</tg-emoji> Send receipt" and attach the proof.</b>',
        'verif_pay_simple_msg': '<tg-emoji emoji-id=5255999175174137421>🛡</tg-emoji> <b>VERIFICATION PAYMENT ({method})</b>\n\n<b>Fee:</b> {price} {currency}\nReach out to support to confirm the payment details.\n\n<b>How it works:</b>\n1. Message @Manager_Giftov to pay.\n2. Once the admin reviews it, the amount lands on your balance.',
        'verif_pay_stars_msg': '<tg-emoji emoji-id=5255999175174137421>🛡</tg-emoji> <b>VERIFICATION PAYMENT (Stars)</b>\n\n<b>Fee:</b> {price} Stars\nSend the Stars to the support account.\nNetwork: Stars\n\n<b>How it works:</b>\n1. Send the Stars to the support account (@Manager_Giftov).\n2. Once the admin reviews it, the amount lands on your balance.',

        # Error messages
        'error_own_deal': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> You can\'t join your own deal as a buyer.',
        'error_deal_taken': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Another buyer has already taken this deal.',

        # Wallet updates
        'wallet_ton_title': '<tg-emoji emoji-id=5773677501825945508>⚡</tg-emoji> <b>TON WALLET</b>',
        'wallet_card_title': '<tg-emoji emoji-id=5445353829304387411>💳</tg-emoji> <b>BANK CARD</b>',
        'wallet_phone_title': '<tg-emoji emoji-id=5330319637156479518>📱</tg-emoji> <b>PHONE NUMBER</b>',
        'wallet_usdt_title': '<tg-emoji emoji-id=5836907383292436018>💎</tg-emoji> <b>USDT WALLET</b>',
        'wallet_current': '<b>Current address:</b>',
        'wallet_current_card': '<b>Current details:</b>',
        'wallet_current_phone': '<b>Current number:</b>',
        'wallet_send_new': '<b>Send the new wallet address:</b>',
        'wallet_send_card': '<b>Send new card details:</b>',
        'wallet_send_phone': '<b>Send the phone number:</b>',
        'wallet_send_usdt': '<b>Send a TRC-20 USDT address:</b>',
        'wallet_ton_updated': '<tg-emoji emoji-id=5774022692642492953>✅</tg-emoji> <b>TON WALLET UPDATED</b>',
        'wallet_card_updated': '<tg-emoji emoji-id=5774022692642492953>✅</tg-emoji> <b>BANK CARD UPDATED</b>',
        'wallet_phone_updated': '<tg-emoji emoji-id=5774022692642492953>✅</tg-emoji> <b>PHONE NUMBER UPDATED</b>',
        'wallet_usdt_updated': '<tg-emoji emoji-id=5774022692642492953>✅</tg-emoji> <b>USDT WALLET UPDATED</b>',
        'wallet_new_address': '<b>New address:</b>',
        'wallet_new_card': '<b>New details:</b>',
        'wallet_new_phone': '<b>New number:</b>',
        'wallet_card_note': '<b>You can now accept ruble payments to this card.</b>\n<i>Buyers will see these details automatically.</i>',
        'wallet_phone_note': '<b>You can now accept SBP / YooMoney payments to this number.</b>\n<i>Make sure the number is active and linked to a wallet.</i>',
        'wallet_usdt_note': '<b>You can now accept USDT (TRC-20) payments here.</b>\n<i>Double-check the address is on the TRC-20 network.</i>',
        'btn_all_requisites': '<tg-emoji emoji-id=5246942081284320100>💼</tg-emoji> All payout details',

        # Admin panel buttons & messages
        'btn_add_worker': '<tg-emoji emoji-id=5807461353799030682>👑</tg-emoji> Add worker',
        'btn_remove_worker': '<tg-emoji emoji-id=5985493993100679671>🗑</tg-emoji>️ Remove worker',
        'btn_check_deals': '<tg-emoji emoji-id=5258274739041883702>🔍</tg-emoji> Check deals',
        'btn_demote_worker': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Demote worker',
        'btn_export_csv': '<tg-emoji emoji-id=5877307202888273539>📥</tg-emoji> Export to CSV',
        'btn_worker_panel_nav': '<tg-emoji emoji-id=5807461353799030682>👑</tg-emoji> Worker panel',
        'btn_admin_panel_nav': '<tg-emoji emoji-id=5253952855185829086>⚙️</tg-emoji> Admin panel',
        'btn_all_deals': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> All deals',
        'btn_stats': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Statistics',
        'btn_my_profile_nav': '<tg-emoji emoji-id=5920344347152224466>👤</tg-emoji> My profile',
        'btn_my_items': '<tg-emoji emoji-id=5924720918826848520>📦</tg-emoji> My items',
        'btn_my_deals_nav2': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> My deals',
        'btn_manage_tag': '<tg-emoji emoji-id=5987718983728503684>🏷</tg-emoji>️ Tag management',
        'btn_to_profile': '<tg-emoji emoji-id=5253622963042788670>⬅️</tg-emoji> To profile',
        'btn_to_worker_panel': '<tg-emoji emoji-id=5253622963042788670>⬅️</tg-emoji> Worker panel',
        'btn_confirm_withdraw': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Confirm withdrawal',
        'btn_confirm_deposit': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Confirm deposit',
        'btn_decline': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Decline',
        'btn_verify_user': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Verify',
        'btn_unverify_user': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Remove verification',
        'btn_add_balance': '<tg-emoji emoji-id=5920090136627908485>➕</tg-emoji> Add',
        'btn_set_balance': '<tg-emoji emoji-id=5839380464116175529>✏️</tg-emoji> Set',
        'btn_deduct_balance': '<tg-emoji emoji-id=5875008416132370818>🔽</tg-emoji> Deduct',
        'btn_trim_deals': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Trim deals',
        'btn_trim_balance': '<tg-emoji emoji-id=5454409660473827001>💱</tg-emoji> Trim balance',
        'btn_remove_admin': '<tg-emoji emoji-id=5985493993100679671>🗑</tg-emoji>️ Remove admin',
        'btn_profile_view': '<tg-emoji emoji-id=5920344347152224466>👤</tg-emoji> Profile',
        'btn_demote': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Demote',
        'btn_select_other': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Select another',
        'btn_to_list': '<tg-emoji emoji-id=5253622963042788670>⬅️</tg-emoji> To list',
        'btn_new_broadcast': '<tg-emoji emoji-id=5771511103141975115>📢</tg-emoji> New broadcast',
        'btn_new_message': '<tg-emoji emoji-id=5951665980273858529>✉️</tg-emoji> New message',
        'btn_try_again': '<tg-emoji emoji-id=6005682147573109056>🔄</tg-emoji> Try again',
        'btn_recipient_list': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Recipient list',
        'btn_not_paid': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Not paid',
        'btn_not_sent': '<tg-emoji emoji-id=5924720918826848520>📦</tg-emoji> Not sent',
        'btn_wrong_item': '<tg-emoji emoji-id=6005682147573109056>🔄</tg-emoji> Wrong item',
        'btn_other_reason': '<tg-emoji emoji-id=5922712343011135025>🚫</tg-emoji> Other',
        'btn_contact_manager': '<tg-emoji emoji-id=5897602448075263134>📞</tg-emoji> Contact manager',
        'btn_to_deal': '<tg-emoji emoji-id=5253622963042788670>⬅️</tg-emoji> To deal',
        'btn_deal_complete_profit': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Complete with profit',
        'btn_update': '<tg-emoji emoji-id=6005682147573109056>🔄</tg-emoji> Update',
        'btn_contact_support': '<tg-emoji emoji-id=5897602448075263134>📞</tg-emoji> Support',
        'btn_balance_manage': '<tg-emoji emoji-id=5253622963042788670>⬅️</tg-emoji> Balance management',

        # Admin alerts
        'admin_only': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Admins only.',
        'admin_complete_only': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Only admins can close deals.',
        'admin_confirm_only': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Only admins can confirm item receipt.',
        'owner_only_admins': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Only the system owner can view the admin list.',
        'owner_only_add_admin': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Only the system owner can add admins.',
        'owner_only_remove_admin': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Only the system owner can remove admins.',
        'admin_block_only': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Only admins can manage blocks.',
        'cannot_block_owner': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> You can\'t block the system owner.',
        'already_blocked': '<tg-emoji emoji-id=5881702736843511327>⚠️</tg-emoji> User is already blocked.',
        'owner_unblock_only': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Only the system owner can unblock the owner.',
        'not_blocked': '<tg-emoji emoji-id=5881702736843511327>⚠️</tg-emoji> User isn\'t blocked.',
        'user_not_worker': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> User isn\'t a worker.',
        'method_not_found': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Method not found.',
        'error_generic': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Error',
        'deposit_approved': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Deposit approved.',
        'deposit_error': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Couldn\'t approve the deposit.',
        'deposit_declined': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Deposit declined.',
        'deposit_declined_user': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Your deposit was declined by an admin. Reach out to support for details.',
        'user_verified_alert': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> User verified.',
        'user_unverified_alert': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Verification removed.',
        'data_saved': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Saved.',
        'you_are_blocked': '<tg-emoji emoji-id=5922712343011135025>🚫</tg-emoji> You\'re blocked.',
        'export_in_dev': '<tg-emoji emoji-id=5877307202888273539>📥</tg-emoji> Export is still in development.',
        'lang_changed': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Language updated.',
        'payment_not_supported': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> This payment flow is retired — pay from your balance instead.',

        # Admin error messages
        'invalid_id_format': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>INVALID ID</b>\n\nEnter a whole number.',
        'invalid_format': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>INVALID FORMAT</b>',
        'invalid_amount_format': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>INVALID AMOUNT</b>\n\nEnter a number, e.g. 1000 or 0.01.',
        'invalid_currency': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>INVALID CURRENCY</b>',
        'user_not_found_id': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>USER NOT FOUND</b>',
        'cannot_block_owner_full': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>CAN\'T BLOCK THE SYSTEM OWNER</b>',
        'cannot_remove_owner': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>CAN\'T REMOVE THE SYSTEM OWNER</b>',
        'cannot_add_owner_admin': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>CAN\'T ADD THE SYSTEM OWNER AS AN ADMIN</b>',
        'edit_cancelled': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>Edit cancelled.</b>',
        'method_not_found_full': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>Method not found.</b>',
        'send_receipt_first': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Pick a deposit method and enter the amount first.',
        'send_photo_doc': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Send a photo or document with the receipt.',
        'deal_deleted': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>DEAL NOT FOUND</b>\n\nIt was deleted or never existed.',
        'scam_desc_short': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>DESCRIPTION TOO SHORT</b>\n\nGive at least 3 characters.',
        'deal_complete_error': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>FAILED TO CLOSE DEAL</b>',
        'amount_negative': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>INVALID AMOUNT</b>\n\nMust be greater than 0.',
        'amount_too_small': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>AMOUNT TOO SMALL</b>',
        'insufficient_funds_full': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>INSUFFICIENT FUNDS</b>',
        'tag_must_start_hash': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>TAGS MUST START WITH #</b>\n\nExample: #best_worker',
        'tag_too_short': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>TAG TOO SHORT</b>\n\nAt least 2 characters (including #).',
        'tag_too_long': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>TAG TOO LONG</b>\n\nMax 20 characters.',
        'tag_already_used': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>TAG ALREADY TAKEN</b>',
        'no_recipients': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>NO RECIPIENTS</b>\n\nNo one matches the chosen broadcast type.',
        'verified_not_found': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>No verified users yet.</b>',
        'deals_not_found_search': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>NO DEALS FOUND</b>',
        'users_not_found_search': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>NO USERS FOUND</b>',
        'bot_error': 'Bot error.',
        'access_denied_block': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>ACCESS DENIED</b>\n\nAdmins only.',
        'access_denied_unblock': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>ACCESS DENIED</b>\n\nAdmins only.',
        'access_denied_full': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> <b>ACCESS DENIED</b>\nYou don\'t have admin rights.',
        'deals_negative': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Deal count can\'t be negative.',
        'enter_integer': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Enter a whole number.',
        'amount_negative_balance': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Amount can\'t be negative.',

        # UI keyboard buttons (admin/worker/user-facing)
        'btn_deposit_card_ru': '<tg-emoji emoji-id=5927169041595634481>💳</tg-emoji> RU card',
        'btn_deposit_card_ua': '<tg-emoji emoji-id=5927169041595634481>💳</tg-emoji> UA card',
        'btn_deposit_crypto': '₿ Crypto',
        'btn_deposit_stars': '<tg-emoji emoji-id=5453969572354878595>⭐</tg-emoji> Telegram Stars',
        'btn_admin_stats': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Stats',
        'btn_admin_users': '<tg-emoji emoji-id=5931347928810526429>👥</tg-emoji> Users',
        'btn_admin_all_deals': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> All deals',
        'btn_admin_deal_activities': '<tg-emoji emoji-id=5258274739041883702>🔍</tg-emoji> Deal activity',
        'btn_admin_user_activities': '<tg-emoji emoji-id=5920344347152224466>👤</tg-emoji> User activity',
        'btn_admin_broadcast': '<tg-emoji emoji-id=5771511103141975115>📢</tg-emoji> Broadcast',
        'btn_admin_workers_list': '<tg-emoji emoji-id=5807461353799030682>👑</tg-emoji> Workers',
        'btn_admin_private_msg': '<tg-emoji emoji-id=5951665980273858529>✉️</tg-emoji> DM a user',
        'btn_admin_add_worker': '<tg-emoji emoji-id=5807461353799030682>👑</tg-emoji> Add worker',
        'btn_admin_remove_worker': '<tg-emoji emoji-id=5985493993100679671>🗑</tg-emoji>️ Remove worker',
        'btn_admin_check_deals': '<tg-emoji emoji-id=5258274739041883702>🔍</tg-emoji> Audit deals',
        'btn_admin_demote_worker': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Demote',
        'btn_admin_fake_deals': '<tg-emoji emoji-id=5967389567781703494>💼</tg-emoji> Fake deals',
        'btn_admin_fake_balance': '<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji> Fake balance',
        'btn_admin_balance_mgmt': '<tg-emoji emoji-id=5987583383021034169>💰</tg-emoji> Balance ops',
        'btn_admin_block_mgmt': '<tg-emoji emoji-id=5922712343011135025>🚫</tg-emoji> Blocks',
        'btn_admin_verif_requests': '<tg-emoji emoji-id=5255999175174137421>🛡</tg-emoji> Verification queue',
        'btn_admin_verif_mgmt': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Verification ops',
        'btn_admin_deposit_req': '<tg-emoji emoji-id=5927169041595634481>💳</tg-emoji> Deposit details',
        'btn_admin_admins_list': '<tg-emoji emoji-id=5807461353799030682>👑</tg-emoji> Admins',
        'btn_admin_add_admin': '<tg-emoji emoji-id=5807461353799030682>👑</tg-emoji> Add admin',
        'btn_admin_remove_admin': '<tg-emoji emoji-id=5985493993100679671>🗑</tg-emoji>️ Remove admin',
        'btn_admin_system_info': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Info',
        'btn_admin_commands': '<tg-emoji emoji-id=5253775593295588000>📝</tg-emoji> Command list',
        'btn_verify_user_action': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Verify user',
        'btn_unverify_user_action': '<tg-emoji emoji-id=5985346521103604145>❌</tg-emoji> Unverify',
        'btn_verified_list': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Verified users',
        'btn_search_by_id': '<tg-emoji emoji-id=5258274739041883702>🔍</tg-emoji> Search by ID',
        'btn_add_balance_action': '<tg-emoji emoji-id=5920090136627908485>➕</tg-emoji> Add balance',
        'btn_set_balance_action': '<tg-emoji emoji-id=5839380464116175529>✏️</tg-emoji> Set balance',
        'btn_deduct_balance_action': '<tg-emoji emoji-id=5875008416132370818>🔽</tg-emoji> Deduct',
        'btn_check_balance': '<tg-emoji emoji-id=5258274739041883702>🔍</tg-emoji> Check balance',
        'btn_block_user': '<tg-emoji emoji-id=5922712343011135025>🚫</tg-emoji> Block',
        'btn_unblock_user': '<tg-emoji emoji-id=5985596818912712352>✅</tg-emoji> Unblock',
        'btn_blocked_list': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Blocked',
        'btn_no_blocked': '<tg-emoji emoji-id=5877307202888273539>📥</tg-emoji> Nobody blocked',
        'btn_no_admins': '<tg-emoji emoji-id=5877307202888273539>📥</tg-emoji> No admins',
        'btn_no_deals': '<tg-emoji emoji-id=5877307202888273539>📥</tg-emoji> No deals',
        'btn_no_deal_activities': '<tg-emoji emoji-id=5877307202888273539>📥</tg-emoji> No active deals',
        'btn_search_deal': '<tg-emoji emoji-id=5258274739041883702>🔍</tg-emoji> Search deal',
        'btn_broadcast_all': '<tg-emoji emoji-id=5771511103141975115>📢</tg-emoji> Everyone',
        'btn_broadcast_workers': '<tg-emoji emoji-id=5807461353799030682>👑</tg-emoji> All workers',
        'btn_broadcast_admins': '<tg-emoji emoji-id=5807461353799030682>👑</tg-emoji> All admins',
        'btn_broadcast_user': '<tg-emoji emoji-id=5920344347152224466>👤</tg-emoji> One user',
        'btn_write_user': '<tg-emoji emoji-id=5951665980273858529>✉️</tg-emoji> Message user',
        'btn_recipient_list_admin': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Recipients',
        'btn_prev': '<tg-emoji emoji-id=5877536313623711363>⬅️</tg-emoji> Back',
        'btn_next': 'Next <tg-emoji emoji-id=5931778537936657593>➡️</tg-emoji>',
        'btn_owner_label': '<tg-emoji emoji-id=5807461353799030682>👑</tg-emoji> Owner',
        'btn_admin_label': '<tg-emoji emoji-id=5253952855185829086>⚙️</tg-emoji> Admin',
        'btn_remove_worker_confirm': '<tg-emoji emoji-id=5985493993100679671>🗑</tg-emoji>️ Remove worker',
        'btn_demote_confirm': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Demote',
        'btn_check_deals_worker': '<tg-emoji emoji-id=5258274739041883702>🔍</tg-emoji> Audit deals',
        'btn_worker_stats': '<tg-emoji emoji-id=5933629020301169337>📊</tg-emoji> Stats',
        'btn_card_short': '<tg-emoji emoji-id=5927169041595634481>💳</tg-emoji> Card',
        'btn_phone_short': '<tg-emoji emoji-id=5985833664884250583>📱</tg-emoji> Phone',
    }
}


def get_text(user_id, key, users_dict=None):
    """Получает локализованный текст для пользователя"""
    lang = 'ru'
    if users_dict and user_id in users_dict:
        lang = users_dict[user_id].get('lang', 'ru')
    texts = TEXTS.get(lang, TEXTS['ru'])
    return texts.get(key, TEXTS['ru'].get(key, key))


def get_lang(user_id, users_dict=None):
    """Получает язык пользователя"""
    if users_dict and user_id in users_dict:
        return users_dict[user_id].get('lang', 'ru')
    return 'ru'

import re as _re_lang

def strip_tg_emoji(text: str) -> str:
    """Strip <tg-emoji ...>CHAR</tg-emoji> tags, keep fallback unicode char.
    Use this when you need plain text for InlineKeyboardButton labels."""
    if text and '<tg-emoji' in text:
        text = _re_lang.sub(r'<tg-emoji[^>]*>([^<]*)</tg-emoji>', r'\1', text)
    return text

def get_btn_text(user_id, key, users_dict=None) -> str:
    """get_text() but with tg-emoji HTML stripped — safe for button labels."""
    return strip_tg_emoji(get_text(user_id, key, users_dict))

