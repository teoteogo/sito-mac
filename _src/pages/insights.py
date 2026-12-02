"""Insights — the three real columns: PV Glossary, Regulatory Update, Quality."""
import build


def render(c):
    t, I = c.t, c.icon

    columns = [
        ('PV Glossary', t('One pharmacovigilance term at a time, explained in plain words.',
                          'Un termine di farmacovigilanza alla volta, spiegato in parole semplici.')),
        ('Regulatory Update', t('What changes in EU and Italian pharmacovigilance rules, and what it means in practice.',
                                'Cosa cambia nelle regole di farmacovigilanza europee e italiane, e cosa significa in pratica.')),
        ('Quality', t('Controls, method and quality in day-to-day pharmacovigilance work.',
                      'Controlli, metodo e qualità nel lavoro quotidiano di farmacovigilanza.')),
    ]
    cols = "".join(f"""
        <li>
          <span class="hm-steps__n" aria-hidden="true">{i:02d}</span>
          <h3>{a}</h3>
          <p>{b}</p>
        </li>""" for i, (a, b) in enumerate(columns, 1))

    body = c.page_header(
        t('Insights', 'Approfondimenti'),
        t('Pharmacovigilance, explained and kept up to date', 'La farmacovigilanza, spiegata e aggiornata'),
        t('Three columns written by our team: PV Glossary, Regulatory Update and Quality.',
          'Tre rubriche scritte dal nostro team: PV Glossary, Regulatory Update e Quality.'),
        toc=[('columns', t('Columns', 'Rubriche')), ('posts', t('Articles', 'Articoli'))],
    ) + f"""

  <!-- COLUMNS: three numbered columns -->
  <section class="hm-section hm-section--white hm-section--fit" id="columns" aria-labelledby="columns-title">
    <div class="wrap hm-wrap">
      <h2 class="hm-h2" id="columns-title">{t('Columns', 'Rubriche')}</h2>
      <ol class="hm-cols">{cols}
      </ol>
    </div>
  </section>

  <!-- ARTICLES: filters as tabs, loaded by js/blog.js -->
  <section class="hm-section" id="posts" aria-labelledby="posts-title">
    <div class="wrap hm-wrap">
      <h2 class="hm-h2" id="posts-title">{t('Articles', 'Articoli')}</h2>
      <div class="filters" role="group" aria-label="{t('Filter by column', 'Filtra per rubrica')}"></div>
      <div id="blog-container" class="grid-3"></div>
      <noscript><p>{t('Our articles are published on', 'I nostri articoli sono pubblicati su')} <a href="{build.LINKEDIN}">LinkedIn</a>.</p></noscript>
    </div>
  </section>
{c.cta(t('New articles appear first on LinkedIn.', 'I nuovi articoli escono prima su LinkedIn.'),
       t('Follow MAC on LinkedIn', 'Seguite MAC su LinkedIn'), href=build.LINKEDIN)}"""

    return {
        "title": t("Insights: PV Glossary, Regulatory Update, Quality · MAC",
                   "Approfondimenti: PV Glossary, Regulatory Update, Quality · MAC"),
        "desc": t("Articles by the MAC team on pharmacovigilance terms, regulatory changes and quality in drug safety.",
                  "Articoli del team MAC su termini di farmacovigilanza, novità normative e qualità nella drug safety."),
        "scripts": ["js/blog.js"],
        "body": body,
    }
