# -*- coding: utf-8 -*-
"""Библиотека секций — страница для команды."""
import blocks as B
from blocks import (I, L, btn, data_table, head, hero, hero_banner, hero_banner_price, img_text, lead_form, note_block, partner_block, rich_text, sec,
                    steps, tariff_table, vs_table)
from lib_settings import (F, FL, FT, opt, N, cfg_block, accordion_demo, img_cards_demo, documents_demo, why_demo, stats_demo,
                          icon_cards_demo, reviews_demo, partners_demo, geography_demo, gallery_demo, cta_demo)


# Секции библиотеки: название → якорь (имя функции в _shared/blocks.py; якорь не меняется при переименовании).
# Номеров нет: на секции ссылаемся по названию. В оглавлении и на странице секции идут по алфавиту —
# чтобы добавить секцию, допишите её сюда и добавьте демо A('<название>', ...) в p_blocks.
SECTIONS = {
    'Hero с фото/видео под текстом': 'hero-a', 'Hero компактный': 'hero-c', 'Hero Banner': 'hero-banner', 'Hero Banner с ценой': 'hero-banner-price',
    'Медиа и текст': 'img-text', 'Текстовая секция': 'rich-text',
    'Карточки с фото': 'img-cards', 'Карточки с иконкой': 'icon-cards',
    'Аккордеон': 'accordion', 'Таблица тарифов': 'tariff-table', 'Таблица': 'data-table', 'Две карточки': 'two-cards',
    'Шаги': 'steps', 'Почему МСГ': 'why-block', 'Цифры': 'stats', 'Сравнение': 'vs-table', 'Отзывы': 'reviews', 'Логотипы': 'partners-slider',
    'Список городов': 'geography', 'Документы': 'documents', 'Галерея': 'gallery',
    'Форма заявки': 'lead-form', 'Призыв к действию': 'cta', 'Блок с выгодами': 'partner-block',
}
ORDER = sorted(SECTIONS, key=lambda n: n.lower())
OUT = {}  # демо секций, собирает A(); на страницу выводятся в порядке ORDER


def A(key, settings=(), render=None, bg=True):
    """Секция библиотеки: пометка (название из SECTIONS) и демо. settings — список opt(...),
    render(**значения настроек) — HTML секции; bg=False — у секции нет фона на выбор (hero, вкладки).
    Демо складывается в OUT, на страницу секции выводятся по алфавиту. Окно «Настройки» — в _shared/lib_settings.py."""
    OUT[key] = cfg_block(SECTIONS[key], key, settings, render, bg)
    return ''


def p_blocks():
    toc = '<ul class="plain toc-list">%s</ul>' % ''.join('<li><a href="#%s">%s</a></li>' % (SECTIONS[n], n) for n in ORDER)
    intro = hero('C', 'Библиотека секций', lead='Кнопки, поля, иконки и другие мелкие элементы — в <a href="%s">Библиотеке компонентов</a>' % L('components'))
    intro += sec('<div class="toc">%s</div>' % toc)
    o = intro
    fish3 = [('Пункт списка с галочкой'), ('Второй пункт списка'), ('Третий пункт')]
    two = [btn('Главное действие'), btn('Второе действие', '#', 'secondary')]
    media = opt('Медиа', 'media', [('photo', 'фото'), ('video', 'видео')])
    TEL = '+7 000 000-00-00'  # демо обезличено: свои телефон, подписи и сноски вместо данных МСГ
    PN = '* Сноска к цене.'

    # === Первый экран
    o += A('Hero с фото/видео под текстом', [media],
           lambda media: hero('A', 'Заголовок страницы в одну-две строки', lead=FL, bullets=fish3, buttons=two,
                              img='главная иллюстрация услуги', video='click' if media == 'video' else None), bg=False)
    o += A('Hero компактный', render=lambda: hero('C', 'Заголовок каталога', lead=FL), bg=False)
    o += A('Hero Banner', [media],
           lambda media: hero_banner('Заголовок страницы в две-три строки', lead=FL, bullets=fish3, buttons=two, img='главная иллюстрация',
                                     video='click' if media == 'video' else None), bg=False)
    o += A('Hero Banner с ценой', [media],
           lambda media: hero_banner_price('Заголовок страницы в две-три строки', lead=FL, bullets=fish3, img='главная иллюстрация',
                                           video='click' if media == 'video' else None,
                                           price=('Стоимость услуги', '0 000 ₽'),
                                           desc='Описание стоимости: срок, условие, проверка или акция', buttons=two, price_note=PN), bg=False)


    # === Текст и описание
    o += A('Медиа и текст', [opt('Медиа', 'media', [('img', 'картинка'), ('video', 'видео')]), opt('Сторона медиа', 'side', [('left', 'слева'), ('right', 'справа')])],
           lambda media, side: img_text(F, [FL, 'Второй абзац текста. ' + FT], 'ролик об услуге, 4:3' if media == 'video' else 'иллюстрация к тексту, 4:3',
                                        kicker='Надзаголовок', sub='Подзаголовок третьего уровня', bullets=fish3, button=btn('Действие', '#', 'secondary'),
                                        side=side, video=media == 'video'))
    o += A('Текстовая секция',
           render=lambda: rich_text('<h2>%s</h2><p>%s <a href="#">Ссылка в тексте</a>. %s</p><h3>Подзаголовок третьего уровня</h3><ul><li>Пункт списка</li><li>Пункт списка</li></ul>'
                                    '<blockquote>Цитата или важная мысль, выделенная в тексте.</blockquote><ol><li>Нумерованный пункт</li><li>Нумерованный пункт</li></ol>%s'
                                    % (F, FL, FL, note_block('Примечание внутри текста.'))))

    # === Сервисы и состав

    o += A('Карточки с фото', *img_cards_demo())

    o += A('Карточки с иконкой', *icon_cards_demo())

    o += A('Аккордеон', *accordion_demo())

    tfs = [dict(name='Тариф %d' % i, for_='Кому подходит, одна-две строки', price='0 000 ₽', per='за период', extra=['Вторая строка цены'],
                button=btn('Действие')) for i in (1, 2, 3)]
    tfr = [('Группа строк', [('Позиция', [True, True, True]), ('Позиция', [False, True, True]), ('Позиция', ['1', '2', '3'])]),
           ('Группа строк', [('Позиция', ['Короткий текст', True, True]), ('Позиция', [False, False, True])])]
    o += A('Таблица тарифов', render=lambda: tariff_table(F, tfs, tfr, lead=FL, note='Сноска к таблице. ' + PN))

    row = ['Позиция', 'Значение', 'Условие', 'Срок']
    o += A('Таблица', render=lambda: data_table(['Столбец 1', 'Столбец 2', 'Столбец 3'], ['Группа строк'] + [row] * 3 + ['Группа строк'] + [row] * 2,
                                                first='Позиция', h=head(F, FL), note='Сноска к таблице.', copy='Скопировать'))

    # поля карточки: заголовок, подзаголовок, текст (абзацы, h4, кнопки), список с галочками или прочерками, шаги, низ (телефон, кнопки)
    o += A('Две карточки',
           render=lambda: B.two_cards([dict(title='Заголовок карточки', sub='Подзаголовок карточки', body='<p>%s</p>' % FL, list=['Пункт списка', 'Пункт списка', 'Пункт списка'],
                                            foot=btn('Главное действие')),
                                       dict(title='Заголовок карточки', sub='Подзаголовок карточки', steps=[('Шаг процесса', FT)] * 3,
                                            foot=B.phone_box(TEL, 'Подпись к телефону') + btn('Второе действие', '#', 'secondary'))],
                                      h=head(F, FL), note='Сноска к карточкам.', id='s-two'))


    # === Процесс
    o += A('Шаги', [], lambda: steps([('Шаг процесса', FT)] * 7, h=head(F, FL)))  # 7 шагов: видно, как шестой и седьмой переходят во второй ряд

    # === Доверие
    o += A('Почему МСГ', *why_demo())
    o += A('Цифры', *stats_demo())
    o += A('Сравнение', render=lambda: vs_table(['Вариант 1', 'Вариант 2'], [['Параметр сравнения', 'Значение варианта 1', 'Значение варианта 2']] * 4, h=head(F, FL)))
    o += A('Отзывы', *reviews_demo())
    o += A('Логотипы', *partners_demo())

    # === Справка
    o += A('Список городов', *geography_demo())
    o += A('Документы', *documents_demo())

    # === Медиа
    o += A('Галерея', *gallery_demo())

    # === Конверсия

    def r_form(kind):
        if kind == 'lead':
            return lead_form(F, FL, fish3, id='s-form', contact=(TEL, 'Подпись к телефону'))
        mail = ('name@site.ru', 'Подпись к почте') if kind in ('sales', 'contractor') else None
        return lead_form(F, FL, fish3, id='form-' + kind, kind=kind, email=mail, contact=None if mail else (TEL, 'Подпись к телефону'))

    o += A('Форма заявки', [opt('Форма', 'kind', [('lead', 'заявка'), ('sales', 'партнёр по продажам'), ('contractor', 'исполнитель услуг'), ('refund', 'заявление на возврат'), ('ask', 'вопрос')])],
           r_form)
    o += A('Призыв к действию', *cta_demo(), bg=False)
    o += A('Блок с выгодами', [opt('Вид', 'card', [('no', 'без карточки'), ('yes', 'в карточке')])],
           lambda card: partner_block(F, FL, [(I('star'), 'Выгода', FT)] * 3, card=card == 'yes', kicker='Надзаголовок', button=btn('Действие')))
    return o + ''.join(OUT[n] for n in ORDER)
