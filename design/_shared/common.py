# -*- coding: utf-8 -*-
import blocks as B
from blocks import (L, M, ph, head, sec, btn, check_list, hero, subnav, services_grid, img_text,
                    includes, compare_table, details_list, situations, steps, advantages,
                    stats, cases, geography, gallery, video, reviews, faq, documents,
                    lead_form, cta, cert_block, partner_block, about_company, partners_slider, rich_media, intro_cards, steps_image, file_list, promo, rich_text, note_block, ann, modal_html,
                    PHONE, PHONE_TEL)

# =================================================================== Глобальные элементы
# Навигация по аудиториям: один источник для шапки и футера.
# «Акции» и «О нас» — самостоятельные пункты меню, поэтому в списках ниже их нет.
# Партнёрские пункты — только в «Партнёрам» и названы так, как их назвал клиент на встрече
# (две разные группы: продающие продукты и исполнители).
NAV_CLIENTS = ['Как получить сервис', 'Отказ от договора и возврат', 'Вопросы и ответы']
NAV_PARTNERS = ['Стать партнёром по продажам', 'Стать исполнителем услуг']
NAV_INFO = ['Контакты', 'Правовая информация и документы', 'О компании', 'Новости']


def header(active='services'):
    def cls(k):
        return 'nav-link is-active' if k == active else 'nav-link'
    realty = [('Домовой сервис', L('home-service')), ('Чекап недвижимости', L('checkup')),
              ('Приёмка от застройщика', L('acceptance')), ('Оценка недвижимости', L('appraisal'))]
    col = lambda title, href, links: (
        '<div class="mega-col"><h4><a href="%s">%s</a></h4><ul class="plain">%s</ul></div>'
        % (href, title, ''.join('<li><a href="%s">%s</a></li>' % (l[1], l[0]) for l in links)))
    mega = ('<div class="mega"><div class="mega-grid">%s%s%s</div></div>'
            % (col('Сервисы для недвижимости', L('realty'), realty),
               col('Сервисы для авто', L('stub'), [('Техпомощь на дороге', L('stub'))]),
               col('Сервисы для жизни', L('stub'), [('Финансовый защитник', L('stub'))])))
    droplist = lambda items: '<div class="drop">%s</div>' % ''.join('<a href="%s">%s</a>' % (L('stub'), x) for x in items)
    drop = ('<div class="drop"><a href="%s">Все акции</a><a href="%s">Для клиентов</a><a href="%s">Для партнёров</a></div>'
            % (L('stub'), L('stub'), L('stub')))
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
              % (L('home-service'), L('home-service'), L('acceptance'), L('appraisal'), L('stub'),
                 L('home-service'), L('checkup'), L('stub'), L('services')))

    # меню бургера (экраны до 1024px): поиск, разделы аккордеоном, телефон
    def m_links(items):
        return '<ul class="plain">%s</ul>' % ''.join('<li><a href="%s">%s</a></li>' % (h, t) for t, h in items)

    def m_stub(items):
        return m_links([(x, L('stub')) for x in items])

    def m_group(title, href, items):
        return '<div class="mnav-group"><a class="mnav-group-title" href="%s">%s</a>%s</div>' % (href, title, m_links(items))

    def m_sec(title, key, body, opened=False):
        return ('<details%s><summary%s>%s</summary><div class="acc-body">%s</div></details>'
                % (' open' if opened else '', ' class="is-active"' if key == active else '', title, body))
    m_services = (m_links([('Все сервисы', L('services'))])
                  + m_group('Сервисы для недвижимости', L('realty'), realty)
                  + m_group('Сервисы для авто', L('stub'), [('Техпомощь на дороге', L('stub'))])
                  + m_group('Сервисы для жизни', L('stub'), [('Финансовый защитник', L('stub'))]))
    mnav = ('<div class="mnav" hidden>%s<div class="acc" data-single>%s%s%s%s%s<a class="mnav-link" href="%s">О нас</a></div>'
            '<div class="mnav-phone"><a class="phone-big" href="tel:%s">%s</a><span class="caption">Круглосуточно, бесплатно по России</span></div></div>'
            % (search, m_sec('Наши сервисы', 'services', m_services, True),
               m_sec('Акции', 'promo', m_stub(['Все акции', 'Для клиентов', 'Для партнёров'])),
               m_sec('Партнёрам', 'partners', m_stub(NAV_PARTNERS)),
               m_sec('Клиентам', 'clients', m_stub(NAV_CLIENTS)),
               m_sec('Информация', 'info', m_stub([x for x in NAV_INFO if x != 'О компании'])),
               L('stub'), PHONE_TEL, PHONE))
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
            % (L('services'), search, PHONE_TEL, PHONE, btn('Оставить заявку', '#', 'primary', M('buy')), mobile_btns, mnav,
               cls('services'), L('services'), mega, cls('promo'), L('stub'), drop,
               cls('partners'), L('stub'), droplist(NAV_PARTNERS), cls('clients'), L('stub'), droplist(NAV_CLIENTS),
               cls('info'), L('stub'), droplist([x for x in NAV_INFO if x != 'О компании']), cls('about'), L('stub')))


def crumbs(items):
    # текущую страницу не показываем; на мобильных CSS оставляет только предыдущий раздел
    out = ['<a href="%s">%s</a>' % (href, t) for t, href in items[:-1]]
    return '<nav class="wrap crumbs" aria-label="Хлебные крошки">%s</nav>' % '<span>/</span>'.join(out)


def footer():
    def col(title, links):
        return '<div><h4>%s</h4><ul class="plain">%s</ul></div>' % (title, ''.join('<li><a href="%s">%s</a></li>' % (l[1], l[0]) for l in links))
    s = L('stub')
    return ('<footer class="ftr"><div class="wrap"><div class="ftr-grid"><div class="ftr-brand">'
            '<a class="logo" href="%s"><span class="logo-mark">МСГ</span><span class="logo-name">МультиСервисГарант<small>Сервисы для авто, дома и жизни</small></span></a>'
            '<p>Сервисы для авто, дома и жизни по всей России. Входим в экосистему САО «ВСК».</p>'
            '<div><a class="tel" href="tel:%s">%s</a><br><a href="mailto:info@msgrf.ru">info@msgrf.ru</a></div>%s</div>%s%s%s%s</div>'
            '<div class="ftr-bottom"><span>© 2026 ООО «МультиСервисГарант»</span>'
            '<a href="%s">Политика обработки персональных данных</a>'
            '<a href="%s">Согласие на обработку персональных данных</a>'
            '<a href="%s">Библиотека секций (для команды)</a></div></div></footer>'
            % (L('services'), PHONE_TEL, PHONE, btn('Оставить заявку', '#', 'secondary', M('buy')),
               col('Наши сервисы', [('Все сервисы', L('services')), ('Сервисы для недвижимости', L('realty')),
                                    ('Сервисы для авто', s), ('Сервисы для жизни', s)]),
               col('Клиентам', [(x, s) for x in NAV_CLIENTS]),
               col('Партнёрам', [(x, s) for x in NAV_PARTNERS]),
               col('Информация', [(x, s) for x in NAV_INFO]),
               L('privacy'), L('consent'), L('blocks')))


HOME = ('Главная', None)
def C(*items):
    base = [('Главная', L('services'))]
    return crumbs(base + list(items))


# =================================================================== Общие данные
def get_cards():
  return {
    'home-service': dict(title='Домовой сервис', cat='Сервисы для недвижимости', catkey='realty',
                         desc='Решение любых бытовых проблем владельцев недвижимости.',
                         price='от 5 000 ₽ <small>/ год</small>',
                         img='мастер-сантехник в квартире клиента, 3:2', href=L('home-service')),
    'checkup': dict(title='Чекап недвижимости', cat='Сервисы для недвижимости', catkey='realty',
                    desc='Техническая проверка жилья при покупке или аренде.',
                    price='15 000 ₽',
                    img='эксперт осматривает электрощиток, 3:2', href=L('checkup')),
    'acceptance': dict(title='Приёмка от застройщика', cat='Сервисы для недвижимости', catkey='realty',
                       desc='Осмотр объекта перед подписанием акта приёма-передачи.',
                       price='12 900 ₽',
                       img='специалист с лазерным нивелиром в новостройке, 3:2', href=L('acceptance')),
    'appraisal': dict(title='Оценка недвижимости', cat='Сервисы для недвижимости', catkey='realty',
                      desc='Определение рыночной стоимости объекта в соответствии с ФЗ-135.',
                      price='5 000 ₽',
                      img='оценщик фотографирует квартиру, 3:2', href=L('appraisal')),
    'tech': dict(title='Техпомощь', cat='Сервисы для авто', catkey='auto',
                 desc='Комплексные услуги для помощи в экстренных ситуациях на дороге.',
                 price='5 000 ₽ <small>/ год</small>',
                 img='эвакуатор на трассе, 3:2', href=L('stub')),
    'fin': dict(title='Финансовый защитник', cat='Сервисы для жизни', catkey='life',
                desc='Комплексные услуги для защиты данных и финансов от мошенников.',
                price='от 5 000 ₽ <small>/ год</small>',
                img='человек проверяет уведомление в смартфоне, 3:2', href=L('stub')),
  }


class _Cards(object):
    def __getitem__(self, k):
        return get_cards()[k]


CARDS = _Cards()


def realty_cards():
    return [CARDS[k] for k in ('home-service', 'checkup', 'acceptance', 'appraisal')]


def related(keys, alt=False):
    return services_grid([CARDS[k] for k in keys], variant='slider', id='related', alt=alt,
                         h=head('Связанные сервисы', right='<a class="link-more" href="%s">Все сервисы для недвижимости →</a>' % L('realty')))


def stats_std(alt=False):
    """Общие цифры компании — одинаковые на всех страницах, размещаются внизу после формы заявки."""
    return stats([('500 000+', 'клиентов с 2023 года'), ('1 500+', 'проверенных исполнителей'),
                  ('24/7', 'работает колл-центр'), ('9,5+', 'индекс удовлетворённости клиентов (CSI)')], alt=alt)



def about_std(alt=False):
    return about_company('О компании',
                         ['МультиСервисГарант входит в экосистему САО «ВСК». Мы дорожим своей репутацией и делаем сервисы для людей: '
                          'с 2023 года более 500 000 клиентов приобрели сервисы и обслуживаются компанией.',
                          'Колл-центр работает круглосуточно и каждый день — готов помочь в любой ситуации.'],
                         'сотрудники МСГ в офисе или колл-центр, 3:2', id='about', alt=alt)



def partners_std(alt=False):
    return partners_slider('Наши партнёры', 'Банки, застройщики, риелторы и автодилеры добавляют сервисы МСГ к своим продуктам',
                           ['партнёр %d' % i for i in range(1, 9)], id='partners', alt=alt)


def docs_std(name):
    return documents([('Правила оказания услуг «%s»' % name, 'PDF, 320 КБ · редакция от 01.09.2026'),
                      ('Публичная оферта', 'PDF, 210 КБ · редакция от 01.09.2026'),
                      ('Политика обработки персональных данных', 'PDF, 180 КБ · редакция от 15.06.2026')],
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
