# -*- coding: utf-8 -*-
import blocks as B
from blocks import (L, M, ph, head, sec, btn, check_list, hero, subnav, services_grid, img_text,
                    includes, compare_table, details_list, situations, steps, advantages,
                    stats, cases, geography, gallery, video, reviews, faq, documents,
                    lead_form, cta, cert_block, partner_block, about_company, partners_slider, rich_media, intro_cards, steps_image, file_list, promo, rich_text, note_block, ann, modal_html,
                    geo_tabs, contact_cards, offices, requisites, offer_cards, news_cards,
                    hero_entry, hero_photo, hero_panels, hero_split, try_variants, situation_tabs, directions, partner_entries, PHONE, PHONE_TEL,
                    connect, why_block, calc, yes_no, detail_cards, work_cards, strip, flow)

# =================================================================== Глобальные элементы
# Навигация по аудиториям: один источник для шапки и футера.
# «Акции» и «О нас» — самостоятельные пункты меню, поэтому в списках ниже их нет.
# Партнёрские пункты — только в «Партнёрам» и названы так, как их назвал клиент на встрече
# (две разные группы: продающие продукты и исполнители).
# каждый пункт — (название, имя страницы)
NAV_CLIENTS = [('Как получить сервис', 'howto'), ('Отказ от договора и возврат', 'refund'), ('Вопросы и ответы', 'faq')]
NAV_PARTNERS = [('Стать партнёром по продажам', 'sales'), ('Стать исполнителем услуг', 'contractor')]
NAV_INFO = [('Контакты', 'contacts'), ('Правовая информация и документы', 'docs'), ('О компании', 'about'), ('Новости', 'news')]
NAV_PROMO = [('Все акции', 'promo'), ('Для клиентов', 'promo-clients'), ('Для партнёров', 'promo-partners')]
NAV_AUTO = [('Техпомощь на дороге', 'roadside'), ('Рули с выгодой', 'drive'), ('Гарантия на шины и диски', 'tires'),
            ('Шиномонтаж', 'auto#tirefit')]  # своей страницы нет, секция на странице «Сервисы для авто»
NAV_LIFE = [('Финансовый защитник', 'fin'), ('МультиЗащита', 'multi'), ('Личный эксперт для самозанятых', 'expert'), ('Юридическая помощь', 'legal')]


def header(active='services'):
    def cls(k):
        return 'nav-link is-active' if k == active else 'nav-link'
    realty = [('Домовой сервис', L('home-service')), ('Чекап недвижимости', L('checkup')),
              ('Приёмка от застройщика', L('acceptance')), ('Оценка недвижимости', L('appraisal'))]
    links = lambda items: [(t, L(k)) for t, k in items]
    col = lambda title, href, sub, links: (
        '<div class="mega-col"><h4><a href="%s">%s</a></h4><p class="caption">%s</p><ul class="plain">%s</ul></div>'
        % (href, title, sub, ''.join('<li><a href="%s">%s</a></li>' % (l[1], l[0]) for l in links)))
    mega = ('<div class="mega"><div class="mega-grid">%s%s%s</div></div>'
            % (col('Сервисы для недвижимости', L('realty'), 'Ремонт, проверка и оценка жилья', realty),
               col('Сервисы для авто', L('auto'), 'Помощь на дороге, скидки, шины', links(NAV_AUTO)),
               col('Сервисы для жизни', L('life'), 'Юрист, налоги, защита от мошенников', links(NAV_LIFE))))
    droplist = lambda items: '<div class="drop">%s</div>' % ''.join('<a href="%s">%s</a>' % (L(k), t) for t, k in items)
    drop = droplist(NAV_PROMO)
    search = ('<div class="search"><span class="search-ico">🔍</span>'
              '<input type="search" placeholder="Поиск по сервисам" aria-label="Поиск по сервисам">'
              '<div class="search-drop"><p class="caption">Популярные запросы</p><div class="search-chips">'
              '<a class="chip" href="%s">Сантехник</a><a class="chip" href="%s">Электрик</a><a class="chip" href="%s">Приёмка квартиры</a>'
              '<a class="chip" href="%s">Оценка для ипотеки</a><a class="chip" href="%s">Эвакуатор</a></div>'
              '<p class="caption">Сервисы</p><div class="search-res">'
              '<a href="%s"><span>Домовой сервис</span><span class="caption">Недвижимость</span></a>'
              '<a href="%s"><span>Чекап недвижимости</span><span class="caption">Недвижимость</span></a>'
              '<a href="%s"><span>Техпомощь на дороге</span><span class="caption">Авто</span></a></div>'
              '<a class="search-all" href="%s">Все сервисы →</a></div></div>'
              % (L('home-service'), L('home-service'), L('acceptance'), L('appraisal'), L('roadside'),
                 L('home-service'), L('checkup'), L('roadside'), L('services')))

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
    mnav = ('<div class="mnav" hidden>%s<div class="acc" data-single>%s%s%s%s%s<a class="mnav-link" href="%s">О нас</a></div>'
            '<div class="mnav-phone"><a class="phone-big" href="tel:%s">%s</a><span class="caption">Круглосуточно, бесплатно по России</span></div></div>'
            % (search, m_sec('Наши сервисы', 'services', m_services, True),
               m_sec('Акции', 'promo', m_stub(NAV_PROMO)),
               m_sec('Партнёрам', 'partners', m_stub(NAV_PARTNERS)),
               m_sec('Клиентам', 'clients', m_stub(NAV_CLIENTS)),
               m_sec('Информация', 'info', m_stub([x for x in NAV_INFO if x[1] != 'about'])),
               L('about'), PHONE_TEL, PHONE))
    mobile_btns = ('<a class="hdr-call" href="tel:%s" aria-label="Позвонить: %s">📞</a>'
                   '<button class="burger" type="button" aria-label="Открыть меню" aria-expanded="false">☰</button>' % (PHONE_TEL, PHONE))
    return ('<header class="hdr"><div class="wrap hdr-top">'
            '<a class="logo" href="%s"><span class="logo-mark">МСГ</span><span class="logo-name">МультиСервисГарант<small>Сервисы для авто, дома и жизни</small></span></a>'
            '%s<div class="hdr-phone"><a href="tel:%s">%s</a><span class="caption">Круглосуточно, бесплатно по России</span></div>%s%s</div>%s'
            '<nav class="hdr-nav" aria-label="Основное меню"><div class="wrap" style="position:static"><ul>'
            '<li class="has-mega"><a class="%s" href="%s">Наши сервисы <span class="caret">▼</span></a>%s</li>'
            '<li class="has-drop" style="position:relative"><a class="%s" href="%s">Акции <span class="caret">▼</span></a>%s</li>'
            '<li class="has-drop" style="position:relative"><a class="%s" href="%s">Партнёрам <span class="caret">▼</span></a>%s</li>'
            '<li class="has-drop" style="position:relative"><a class="%s" href="%s">Клиентам <span class="caret">▼</span></a>%s</li>'
            '<li class="has-drop" style="position:relative"><a class="%s" href="%s">Информация <span class="caret">▼</span></a>%s</li>'
            '<li><a class="%s" href="%s">О нас</a></li>'
            '</ul></div></nav></header>'
            % (L('home'), search, PHONE_TEL, PHONE, btn('Оставить заявку', '#', 'primary', M('buy')), mobile_btns, mnav,
               cls('services'), L('services'), mega, cls('promo'), L('promo'), drop,
               cls('partners'), L('sales'), droplist(NAV_PARTNERS), cls('clients'), L('howto'), droplist(NAV_CLIENTS),
               cls('info'), L('contacts'), droplist([x for x in NAV_INFO if x[1] != 'about']), cls('about'), L('about')))


def crumbs(items):
    # текущую страницу не показываем; на мобильных CSS оставляет только предыдущий раздел
    out = ['<a href="%s">%s</a>' % (href, t) for t, href in items[:-1]]
    return '<nav class="wrap crumbs" aria-label="Хлебные крошки">%s</nav>' % '<span>/</span>'.join(out)


def footer():
    def col(title, links):
        return '<div><h4>%s</h4><ul class="plain">%s</ul></div>' % (title, ''.join('<li><a href="%s">%s</a></li>' % (l[1], l[0]) for l in links))
    links = lambda items: [(t, L(k)) for t, k in items]
    return ('<footer class="ftr"><div class="wrap"><div class="ftr-grid"><div class="ftr-brand">'
            '<a class="logo" href="%s"><span class="logo-mark">МСГ</span><span class="logo-name">МультиСервисГарант<small>Сервисы для авто, дома и жизни</small></span></a>'
            '<p>Сервисы для авто, дома и жизни по всей России. Входим в экосистему САО «ВСК».</p>'
            '<div><a class="tel" href="tel:%s">%s</a><br><a href="mailto:info@msgrf.ru">info@msgrf.ru</a></div>%s</div>%s%s%s%s</div>'
            '<div class="ftr-bottom"><span>© 2026 ООО «МультиСервисГарант»</span>'
            '<a href="%s">Политика обработки персональных данных</a>'
            '<a href="%s">Согласие на обработку персональных данных</a>'
            '<a href="%s">Библиотека секций (для команды)</a></div></div></footer>'
            % (L('home'), PHONE_TEL, PHONE, btn('Оставить заявку', '#', 'secondary', M('buy')),
               col('Наши сервисы', [('Все сервисы', L('services')), ('Сервисы для недвижимости', L('realty')),
                                    ('Сервисы для авто', L('auto')), ('Сервисы для жизни', L('life')), ('Акции', L('promo'))]),
               col('Клиентам', links(NAV_CLIENTS)),
               col('Партнёрам', links(NAV_PARTNERS)),
               col('Информация', links(NAV_INFO)),
               L('privacy'), L('consent'), L('blocks')))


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
                         price='от 5 000 ₽ <small>/ год</small>', term='От 1 года',
                         img='мастер-сантехник в квартире клиента, 3:2', href=L('home-service')),
    'checkup': dict(title='Чекап недвижимости', cat='Сервисы для недвижимости', catkey='realty',
                    desc='Эксперт проверит жильё перед покупкой или арендой.',
                    price='15 000 ₽', term='Разовая услуга',
                    img='эксперт осматривает электрощиток, 3:2', href=L('checkup')),
    'acceptance': dict(title='Приёмка от застройщика', cat='Сервисы для недвижимости', catkey='realty',
                       desc='Специалист проверит квартиру до подписания акта приёма-передачи.',
                       price='12 900 ₽', term='Разовая услуга',
                       img='специалист с лазерным нивелиром в новостройке, 3:2', href=L('acceptance')),
    'appraisal': dict(title='Оценка недвижимости', cat='Сервисы для недвижимости', catkey='realty',
                      desc='Отчёт о рыночной стоимости для банка по ФЗ-135.',
                      price='5 000 ₽', term='Разовая услуга',
                      img='оценщик фотографирует квартиру, 3:2', href=L('appraisal')),
    'tech': dict(title='Техпомощь на дороге', cat='Сервисы для авто', catkey='auto',
                 desc='Эвакуатор, запуск двигателя, замена колеса и юрист.',
                 price='5 000 ₽ <small>/ год</small>', term='На 1 год',
                 img='эвакуатор на трассе, 3:2', href=L('roadside')),
    'drive': dict(title='Рули с выгодой', cat='Сервисы для авто', catkey='auto',
                  desc='Скидки в автосервисах, помощь на дороге и страхование.',
                  price='9 900 ₽ <small>/ год</small>', term='На 1 год',
                  img='автомобиль на подъёмнике в автосервисе, 3:2', href=L('drive')),
    'tires': dict(title='Гарантия на шины и диски', cat='Сервисы для авто', catkey='auto',
                  desc='Отремонтируем или заменим повреждённые шины и диски.',
                  price='4 900 ₽ <small>/ год</small>', term='На 1 год',
                  img='мастер меняет колесо, 3:2', href=L('tires')),
    'tirefit': dict(title='Шиномонтаж', cat='Сервисы для авто', catkey='auto',
                    desc='Снимем, установим и отбалансируем колёса.',
                    price='2 900 ₽ <small>/ год</small>', term='На 1 год, для клиентов с КАСКО',
                    img='балансировка колеса, 3:2', href=L('auto', 'tirefit')),
    'fin': dict(title='Финансовый защитник', cat='Сервисы для жизни', catkey='life',
                desc='Юридическая защита от мошенников и консультации по финансам.',
                price='от 5 000 ₽ <small>/ год</small>', term='На 1 год',
                img='человек проверяет уведомление в смартфоне, 3:2', href=L('fin')),
    'multi': dict(title='МультиЗащита', cat='Сервисы для жизни', catkey='life',
                  desc='Юрист, налоговый эксперт, помощь с работой и техникой.',
                  price='6 900 ₽ <small>/ год</small>', term='На 1 год',
                  img='пара обсуждает документы с консультантом по видеосвязи, 3:2', href=L('multi')),
    'expert': dict(title='Личный эксперт для самозанятых', cat='Сервисы для жизни', catkey='life',
                   desc='Консультации по налогам, праву, учёту и развитию своего дела.',
                   price='7 900 ₽ <small>/ год</small>', term='На 1 год',
                   img='самозанятый мастер за ноутбуком, 3:2', href=L('expert')),
    'legal': dict(title='Юридическая помощь', cat='Сервисы для жизни', catkey='life',
                  desc='Консультации и документы по личным правовым вопросам.',
                  price='4 900 ₽ <small>/ год</small>', term='На 1 год',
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
    return [CARDS[k] for k in ('tech', 'drive', 'tires', 'tirefit')]


def life_cards():
    return [CARDS[k] for k in ('fin', 'multi', 'expert', 'legal')]


def related(keys, alt=False, group='realty'):
    page, text = RELATED_ALL[group]
    return services_grid([CARDS[k] for k in keys], variant='slider', id='related', alt=alt,
                         h=head('Связанные сервисы', right='<a class="link-more" href="%s">%s →</a>' % (L(page), text)))


# Общие цифры компании, одинаковые на всех страницах
FIGURES = [('500 000+', 'клиентов с 2023 года'), ('1 500+', 'исполнителей работают по договору с МСГ'),
           ('24/7', 'работает колл-центр'), ('9,5+', 'индекс удовлетворённости клиентов (CSI)')]


def stats_std(alt=False):
    return stats(FIGURES, alt=alt)


def why(items, alt=False, **kw):
    """«Почему МСГ» на страницах сервисов: преимущества, цифры и ссылка «О компании»."""
    return why_block(items, FIGURES, alt=alt, **kw)


def partner_card():
    """Вход для партнёров на каталогах физлиц: партнёрский блок в серой карточке, на белой секции."""
    return partner_block('Продаёте недвижимость, автомобили или финансовые продукты?',
                         'Предлагайте клиентам сервисы МСГ вместе со своим продуктом и получайте комиссию.',
                         [('💰', 'Комиссия за проданные сервисы', 'Условия обсуждаем индивидуально.'),
                          ('📦', 'Пакет под ваш продукт', 'Подберём сервисы и схему продаж для вашей аудитории.'),
                          ('🤝', 'Клиентам помогает МСГ', 'Заявки, качество и претензии на нашей стороне.')],
                         kicker='Партнёрам', button=btn('Условия для партнёров', L('sales')), card=True)


# Чекап, приёмка и оценка работают в одних и тех же городах (решение пользователя 2026-12-03)
REALTY_CITIES = ['Воронеж', 'Екатеринбург', 'Ижевск', 'Казань', 'Краснодар', 'Москва и область', 'Нижний Новгород', 'Новосибирск',
                 'Омск', 'Пенза', 'Ростов-на-Дону', 'Рязань', 'Санкт-Петербург', 'Саратов', 'Тверь', 'Тула', 'Тюмень', 'Ульяновск',
                 'Челябинск', 'Ярославль']


def about_std(alt=False):
    return about_company('О компании',
                         ['МультиСервисГарант входит в экосистему САО «ВСК». С 2023 года сервисы приобрели более 500 000 клиентов.',
                          'Колл-центр принимает обращения круглосуточно, без выходных.'],
                         'сотрудники МСГ в офисе или колл-центр, 3:2', id='about', alt=alt)



def partners_std(alt=False):
    return partners_slider('Наши партнёры', 'Банки, застройщики, риелторы и автодилеры добавляют сервисы МСГ к своим продуктам',
                           ['партнёр %d' % i for i in range(1, 9)], id='partners', alt=alt)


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
