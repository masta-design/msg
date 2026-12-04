# -*- coding: utf-8 -*-
import blocks as B
from blocks import (I, L, M, ph, head, sec, btn, check_list, hero, subnav, img_cards, img_text, tariff_table, data_table, vs_table, accordion, steps,
                    geography, gallery, reviews, documents, lead_form, cta, partner_block, partners_slider,
                    promo, rich_text, note_block, ann, modal_html,
                    PHONE, PHONE_TEL, connect, why_block, stats, savings, payout,
                    yes_no, icon_cards, page_tabs)

# =================================================================== Глобальные элементы
# Навигация по аудиториям: один источник для шапки и футера.
# «Акции» и «О компании» — самостоятельные пункты меню без подменю.
# Партнёрские пункты — только в «Партнёрам» и названы так, как их назвал клиент на встрече
# (две разные группы: продающие продукты и исполнители).
# каждый пункт — (название, имя страницы)
NAV_CLIENTS = [('Как получить сервис', 'howto'), ('Отказ от договора и возврат', 'refund'), ('Вопросы и ответы', 'faq')]
NAV_PARTNERS = [('Стать партнёром по продажам', 'sales'), ('Стать исполнителем услуг', 'contractor')]
NAV_INFO = [('Контакты', 'contacts'), ('Правовая информация и документы', 'docs'), ('О компании', 'about'), ('Новости', 'news')]
NAV_AUTO = [('Техпомощь на дороге', 'roadside'), ('Рули с выгодой', 'drive'), ('Гарантия на шины и диски', 'tires')]  # «Шиномонтаж» — секция на странице «Гарантия на шины и диски», в меню и карточках его нет
NAV_LIFE = [('Финансовый защитник', 'fin'), ('МультиЗащита', 'multi'), ('Личный эксперт для самозанятых', 'expert'), ('Юридическая помощь', 'legal')]


def lead_btn(active, page, kind):
    """«Оставить заявку» в шапке и футере. На партнёрских страницах сразу открывает «Партнёрство» с подходящей заявкой."""
    m = M('partner', who='contractor' if page == 'contractor' else 'sales') if active == 'partners' else M('buy')
    return btn('Оставить заявку', '#', kind, m)


def search_box():
    return ('<div class="search"><span class="search-ico"><i class="ms" data-i="search" aria-hidden="true"></i></span>'
           '<input type="search" placeholder="Поиск по сервисам" aria-label="Поиск по сервисам">'
           '<div class="search-drop"><p class="caption">Популярные запросы</p><div class="search-chips">'
           '<a class="chip" href="%s">Сантехник</a><a class="chip" href="%s">Электрик</a><a class="chip" href="%s">Приёмка квартиры</a>'
           '<a class="chip" href="%s">Оценка для ипотеки</a><a class="chip" href="%s">Эвакуатор</a></div>'
           '<p class="caption">Сервисы</p><div class="search-res">'
           '<a href="%s"><span>Домовой сервис</span><span class="caption">Недвижимость</span></a>'
           '<a href="%s"><span>Чекап недвижимости</span><span class="caption">Недвижимость</span></a>'
           '<a href="%s"><span>Техпомощь на дороге</span><span class="caption">Авто</span></a></div>'
           '<a class="search-all" href="%s">Все сервисы <i class="ms" data-i="chevron_right" aria-hidden="true"></i></a></div></div>'
           % (L('home-service'), L('home-service'), L('acceptance'), L('appraisal'), L('roadside'),
              L('home-service'), L('checkup'), L('roadside'), L('services')))


def header(active='services', page=''):
    def cls(k):
        return 'nav-link is-active' if k == active else 'nav-link'
    realty = [('Домовой сервис', L('home-service')), ('Чекап недвижимости', L('checkup')),
              ('Приёмка от застройщика', L('acceptance')), ('Оценка недвижимости', L('appraisal'))]
    links = lambda items: [(t, L(k)) for t, k in items]
    col = lambda title, href, links: (
        '<div class="mega-col"><h4><a href="%s">%s</a></h4><ul class="plain">%s</ul></div>'
        % (href, title, ''.join('<li><a href="%s">%s</a></li>' % (l[1], l[0]) for l in links)))
    mega = ('<div class="mega"><div class="mega-grid">%s%s%s</div></div>'
            % (col('Сервисы для недвижимости', L('realty'), realty),
               col('Сервисы для авто', L('auto'), links(NAV_AUTO)),
               col('Сервисы для жизни', L('life'), links(NAV_LIFE))))
    droplist = lambda items: '<div class="drop">%s</div>' % ''.join('<a href="%s">%s</a>' % (L(k), t) for t, k in items)
    search = search_box()

    # меню бургера (экраны до 1024px): поиск, разделы аккордеоном, телефон
    def m_links(items):
        return '<ul class="plain">%s</ul>' % ''.join('<li><a href="%s">%s</a></li>' % (h, t) for t, h in items)

    def m_stub(items):
        return m_links(links(items))

    def m_group(title, href, items):
        return '<div class="mnav-group"><a class="mnav-group-title" href="%s">%s</a>%s</div>' % (href, title, m_links(items))

    def m_sec(title, key, body, opened=False):
        return ('<details%s><summary%s>%s</summary><div class="acc-body">%s</div></details>'
                % (' open' if opened else '', ' class="is-active"' if key == active else '', title, body))
    m_services = (m_links([('Все сервисы', L('services'))])
                  + m_group('Сервисы для недвижимости', L('realty'), realty)
                  + m_group('Сервисы для авто', L('auto'), links(NAV_AUTO))
                  + m_group('Сервисы для жизни', L('life'), links(NAV_LIFE)))
    mnav = ('<div class="mnav" hidden>%s<div class="acc" data-single>%s<a class="mnav-link" href="%s">Акции</a>%s%s%s<a class="mnav-link" href="%s">О компании</a></div>'
            '<div class="mnav-phone"><a class="phone-big" href="tel:%s">%s</a><span class="caption">Круглосуточно, бесплатно по России</span></div></div>'
            % (search, m_sec('Наши сервисы', 'services', m_services, True),
               L('promo'),
               m_sec('Партнёрам', 'partners', m_stub(NAV_PARTNERS)),
               m_sec('Клиентам', 'clients', m_stub(NAV_CLIENTS)),
               m_sec('Информация', 'info', m_stub([x for x in NAV_INFO if x[1] != 'about'])),
               L('about'), PHONE_TEL, PHONE))
    mobile_btns = ('<a class="hdr-call" href="tel:%s" aria-label="Позвонить: %s"><i class="ms" data-i="call" aria-hidden="true"></i></a>'
                   '<button class="burger" type="button" aria-label="Открыть меню" aria-expanded="false"><i class="ms" data-i="menu" aria-hidden="true"></i></button>' % (PHONE_TEL, PHONE))
    return ('<header class="hdr"><div class="wrap hdr-top">'
            '<a class="logo" href="%s"><span class="logo-mark">МСГ</span><span class="logo-name">МультиСервисГарант<small>Сервисы для авто, дома и жизни</small></span></a>'
            '%s<div class="hdr-phone"><a href="tel:%s">%s</a><span class="caption">Круглосуточно, бесплатно по России</span></div>%s%s</div>%s'
            '<nav class="hdr-nav" aria-label="Основное меню"><div class="wrap" style="position:static"><ul>'
            '<li class="has-mega"><a class="%s" href="%s">Наши сервисы <span class="caret"><i class="ms" data-i="expand_more" aria-hidden="true"></i></span></a>%s</li>'
            '<li><a class="%s" href="%s">Акции</a></li>'
            '<li class="has-drop" style="position:relative"><a class="%s" href="%s">Партнёрам <span class="caret"><i class="ms" data-i="expand_more" aria-hidden="true"></i></span></a>%s</li>'
            '<li class="has-drop" style="position:relative"><a class="%s" href="%s">Клиентам <span class="caret"><i class="ms" data-i="expand_more" aria-hidden="true"></i></span></a>%s</li>'
            '<li class="has-drop" style="position:relative"><a class="%s" href="%s">Информация <span class="caret"><i class="ms" data-i="expand_more" aria-hidden="true"></i></span></a>%s</li>'
            '<li><a class="%s" href="%s">О компании</a></li>'
            '</ul></div></nav></header>'
            % (L('home'), search, PHONE_TEL, PHONE, lead_btn(active, page, 'primary'), mobile_btns, mnav,
               cls('services'), L('services'), mega, cls('promo'), L('promo'),
               cls('partners'), L('sales'), droplist(NAV_PARTNERS), cls('clients'), L('howto'), droplist(NAV_CLIENTS),
               cls('info'), L('contacts'), droplist([x for x in NAV_INFO if x[1] != 'about']), cls('about'), L('about')))


def crumbs(items):
    # текущую страницу не показываем; на мобильных CSS оставляет только предыдущий раздел
    out = ['<a href="%s">%s</a>' % (href, t) for t, href in items[:-1]]
    return '<nav class="wrap crumbs" aria-label="Хлебные крошки">%s</nav>' % '<span>/</span>'.join(out)


def footer(active='', page=''):
    """Футер — тёмная полоса на всю ширину экрана, содержимое в ширину контента: колонки разделов сайта, после промежутка «Контакты»;
    внизу слева крупный логотип и под ним строка о компании, справа столбиком служебные ссылки и под ними копирайт."""
    def col(title, items, cls=''):
        return '<div%s><h4>%s</h4><ul class="plain">%s</ul>' % (cls, title, ''.join('<li><a href="%s">%s</a></li>' % (u, t) for t, u in items))
    links = lambda items: [(t, L(k)) for t, k in items]
    cols = ''.join(c + '</div>' for c in [
        col('Наши сервисы', [('Все сервисы', L('services')), ('Сервисы для недвижимости', L('realty')), ('Сервисы для авто', L('auto')),
                             ('Сервисы для жизни', L('life')), ('Акции', L('promo'))]),
        col('Клиентам', links(NAV_CLIENTS)), col('Партнёрам', links(NAV_PARTNERS)), col('Информация', links(NAV_INFO))])
    contacts = ('<div class="ftr-contacts"><h4>Контакты</h4><ul class="plain"><li><a class="ftr-tel" href="tel:%s">%s</a></li>'
                '<li><a href="mailto:info@msgrf.ru">info@msgrf.ru</a></li></ul>%s</div>' % (PHONE_TEL, PHONE, lead_btn(active, page, 'secondary')))
    legal = ''.join('<li><a href="%s">%s</a></li>' % x for x in [(L('privacy'), 'Политика обработки персональных данных'),
                                                                 (L('consent'), 'Согласие на обработку персональных данных'),
                                                                 (L('blocks'), 'Библиотека секций (для команды)'), (L('lab'), 'Демо-страница вариантов (временно)')])
    return ('<footer class="ftr"><div class="ftr-card"><div class="ftr-cols">%s%s</div><div class="ftr-bottom">'
            '<div class="ftr-brand"><a class="ftr-logo" href="%s" aria-label="МультиСервисГарант, на главную">МСГ</a>'
            '<p>Сервисы для авто, дома и жизни по всей России. Входим в экосистему САО «ВСК».</p></div>'
            '<div class="ftr-legal"><ul class="plain">%s</ul><span>© 2026 ООО «МультиСервисГарант»</span></div></div></div></footer>'
            % (cols, contacts, L('home'), legal))


HOME = ('Главная', None)
def C(*items):
    base = [('Главная', L('home'))]
    return crumbs(base + list(items))


# =================================================================== Общие данные
# Цены «Рули с выгодой», «Гарантии на шины», «Шиномонтажа», «МультиЗащиты», «Личного эксперта» и «Юридической помощи» — демо.
def get_cards():
  return {
    'home-service': dict(title='Домовой сервис', cat='Сервисы для недвижимости', catkey='realty',
                         desc='Сантехник, электрик, слесарь, уборка и юрист по одному сертификату.',
                         price='от 5 000 ₽ <small>/ год</small>',
                         img='мастер-сантехник в квартире клиента, 3:2', href=L('home-service')),
    'checkup': dict(title='Чекап недвижимости', cat='Сервисы для недвижимости', catkey='realty',
                    desc='Эксперт проверит жильё перед покупкой или арендой.',
                    price='15 000 ₽ <small>/ единоразово</small>',
                    img='эксперт осматривает электрощиток, 3:2', href=L('checkup')),
    'acceptance': dict(title='Приёмка от застройщика', cat='Сервисы для недвижимости', catkey='realty',
                       desc='Специалист проверит квартиру до подписания акта приёма-передачи.',
                       price='12 900 ₽ <small>/ единоразово</small>',
                       img='специалист с лазерным нивелиром в новостройке, 3:2', href=L('acceptance')),
    'appraisal': dict(title='Оценка недвижимости', cat='Сервисы для недвижимости', catkey='realty',
                      desc='Отчёт о рыночной стоимости для банка по ФЗ-135.',
                      price='5 000 ₽ <small>/ единоразово</small>',
                      img='оценщик фотографирует квартиру, 3:2', href=L('appraisal')),
    'tech': dict(title='Техпомощь на дороге', cat='Сервисы для авто', catkey='auto',
                 desc='Эвакуатор, запуск двигателя, замена колеса и юрист.',
                 price='5 000 ₽ <small>/ на 1 год</small>',
                 img='эвакуатор на трассе, 3:2', href=L('roadside')),
    'drive': dict(title='Рули с выгодой', cat='Сервисы для авто', catkey='auto',
                  desc='Скидки в автосервисах, помощь на дороге и страхование.',
                  price='9 900 ₽ <small>/ на 1 год</small>',
                  img='автомобиль на подъёмнике в автосервисе, 3:2', href=L('drive')),
    'tires': dict(title='Гарантия на шины и диски', cat='Сервисы для авто', catkey='auto',
                  desc='Отремонтируем или заменим повреждённые шины и диски.',
                  price='4 900 ₽ <small>/ на 1 год</small>',
                  img='мастер меняет колесо, 3:2', href=L('tires')),
    'fin': dict(title='Финансовый защитник', cat='Сервисы для жизни', catkey='life',
                desc='Юридическая защита от мошенников и консультации по финансам.',
                price='от 5 000 ₽ <small>/ на 1 год</small>',
                img='человек проверяет уведомление в смартфоне, 3:2', href=L('fin')),
    'multi': dict(title='МультиЗащита', cat='Сервисы для жизни', catkey='life',
                  desc='Юрист, налоговый эксперт, помощь с работой и техникой.',
                  price='6 900 ₽ <small>/ на 1 год</small>',
                  img='пара обсуждает документы с консультантом по видеосвязи, 3:2', href=L('multi')),
    'expert': dict(title='Личный эксперт для самозанятых', cat='Сервисы для жизни', catkey='life',
                   desc='Консультации по налогам, праву, учёту и развитию своего дела.',
                   price='7 900 ₽ <small>/ на 1 год</small>',
                   img='самозанятый мастер за ноутбуком, 3:2', href=L('expert')),
    'legal': dict(title='Юридическая помощь', cat='Сервисы для жизни', catkey='life',
                  desc='Консультации и документы по личным правовым вопросам.',
                  price='4 900 ₽ <small>/ на 1 год</small>',
                  img='юрист разбирает договор с клиентом, 3:2', href=L('legal')),
  }


class _Cards(object):
    def __getitem__(self, k):
        return get_cards()[k]


CARDS = _Cards()


def realty_cards():
    return [CARDS[k] for k in ('home-service', 'checkup', 'acceptance', 'appraisal')]


RELATED_ALL = {'realty': ('realty', 'Все сервисы для недвижимости'), 'auto': ('auto', 'Все сервисы для авто'),
               'life': ('life', 'Все сервисы для жизни')}


def auto_cards():
    return [CARDS[k] for k in ('tech', 'drive', 'tires')]


def life_cards():
    return [CARDS[k] for k in ('fin', 'multi', 'expert', 'legal')]


def related(keys, alt=False, group='realty'):
    """«Связанные сервисы»: только сервисы того же направления (group), без текущего."""
    page, text = RELATED_ALL[group]
    # «Горизонтальные карточки с фото», как в каталогах; в карточках цена — сноска об ориентировочных ценах
    return img_cards([CARDS[k] for k in keys], id='related', alt=alt, note=B.PRICE_NOTE,
                         h=head('Связанные сервисы', right='<a class="link-more" href="%s">%s <i class="ms" data-i="chevron_right" aria-hidden="true"></i></a>' % (L(page), text)))


# Общие цифры компании, одинаковые на всех страницах
FIGURES = [('500 000+', 'клиентов с 2023 года'), ('1 500+', 'исполнителей работают по договору с МСГ'),
           ('24/7', 'работает колл-центр'), ('9,5+', 'индекс удовлетворённости клиентов (CSI)')]


def stats_std(alt=False):
    """«Цифры»: общие цифры компании."""
    return stats(FIGURES, alt=alt)


def faq(items, ask=True, **kw):
    """«Вопросы и ответы»: аккордеон с кнопкой «Задать свой вопрос» под заголовком (ask=False — без неё, ask='partner' — для партнёров)."""
    return accordion(items, ask=ask, **kw)


# «Почему МСГ»: вводная и факты о компании одинаковые на всех страницах (решение пользователя 2026-12-05).
# «В экосистеме САО «ВСК»» — формулировка из презентации, клиент её ещё не подтвердил.
WHY_LEAD = 'Вы заключаете договор с компанией, а не с частным мастером. Мы подбираем специалиста и отвечаем за результат.'
WHY_FACTS = [('Отвечаем по договору', 'Вы заключаете договор с МСГ. Мы подбираем специалиста и отвечаем за результат.'),
             ('Проверяем исполнителей', 'Опыт и допуски, сроки и качество работы по требованиям МСГ.'),
             ('В экосистеме САО «ВСК»', 'Крупная страховая группа за плечами сервисной компании.')]


def why(items, alt=False, **kw):
    """«Почему МСГ» на страницах сервисов: преимущества сервиса, факты о компании, место под графику и ссылка «Подробнее о МСГ»."""
    return why_block(items, WHY_FACTS, lead=WHY_LEAD, img='графика или фото: МСГ и клиент, специалист за работой',
                     link=('Подробнее о МСГ', L('about')), alt=alt, **kw)


def partner_card():
    """Вход для партнёров на каталогах физлиц: партнёрский блок в серой карточке, на белой секции."""
    return partner_block('Продаёте недвижимость, автомобили или финансовые продукты?',
                         'Предлагайте клиентам сервисы МСГ вместе со своим продуктом и получайте комиссию.',
                         [(I('payments'), 'Комиссия за проданные сервисы', 'Условия обсуждаем индивидуально.'),
                          (I('inventory_2'), 'Пакет под ваш продукт', 'Подберём сервисы и схему продаж для вашей аудитории.'),
                          (I('how_to_reg'), 'Клиентам помогает МСГ', 'Заявки, качество и претензии на нашей стороне.')],
                         kicker='Партнёрам', button=btn('Условия для партнёров', L('sales')), card=True)


# Чекап, приёмка и оценка работают в одних и тех же городах (решение пользователя 2026-12-03)
REALTY_CITIES = ['Воронеж', 'Екатеринбург', 'Ижевск', 'Казань', 'Краснодар', 'Москва и область', 'Нижний Новгород', 'Новосибирск',
                 'Омск', 'Пенза', 'Ростов-на-Дону', 'Рязань', 'Санкт-Петербург', 'Саратов', 'Тверь', 'Тула', 'Тюмень', 'Ульяновск',
                 'Челябинск', 'Ярославль']


def partners_std(alt=False, button=True):
    """«Логотипы» с кнопкой «Стать партнёром» (на самой странице «Стать партнёром по продажам» — button=False)."""
    return partners_slider('Наши партнёры', 'Банки, застройщики, риелторы и автодилеры добавляют сервисы МСГ к своим продуктам',
                           ['партнёр %d' % i for i in range(1, 9)], id='partners', alt=alt,
                           button=btn('Стать партнёром', L('sales')) if button else None)


def docs_std(name):
    return documents([('Правила оказания услуг «%s»' % name, 'PDF, 320 КБ, редакция от 01.09.2026'),
                      ('Публичная оферта', 'PDF, 210 КБ, редакция от 01.09.2026'),
                      ('Политика обработки персональных данных', 'PDF, 180 КБ, редакция от 15.06.2026')],
                     id='docs', h=head('Документы'))


REVIEWS = [
    ('Анна Петрова', 'Москва', 'Домовой сервис', 'Ночью потёк смеситель. Позвонила, утром приехал сантехник, всё заменил. '
     'Стоимость сказали заранее, ничего не доплачивала.', 'август 2026'),
    ('Игорь Смирнов', 'Казань', 'Чекап недвижимости', 'Перед покупкой квартиры эксперт нашёл старую проводку и протечку '
     'под ванной. Со сметой на руках сбили цену с продавцом.', 'июль 2026'),
    ('Мария Ким', 'Санкт-Петербург', 'Приёмка от застройщика', 'Специалист нашёл 27 замечаний, застройщик всё исправил '
     'до подписания акта. Без скандалов и судов.', 'июнь 2026'),
    ('Дмитрий Орлов', 'Екатеринбург', 'Оценка недвижимости', 'Отчёт подготовили за два дня и сами отправили в банк. '
     'Мне только документы передать.', 'май 2026'),
]
