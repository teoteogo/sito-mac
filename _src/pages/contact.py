"""Contact — section 5.6 of the copy document."""
from urllib.parse import quote

import build


def render(c):
    t, I = c.t, c.icon

    items = [
        t('Products and countries', 'Prodotti e paesi'),
        t('Case volumes per year', 'Volumi annui di casi'),
        t('Services you are considering', 'Servizi che state valutando'),
        t('Upcoming deadlines, such as an inspection, a PSUR or a change of QPPV',
          'Scadenze in arrivo, per esempio un\'ispezione, uno PSUR o un cambio di QPPV'),
    ]
    subject = t('Pharmacovigilance enquiry', 'Richiesta farmacovigilanza')
    mail_body = "\n".join(f"{x}:\n" for x in [
        t('Products and countries', 'Prodotti e paesi'),
        t('Case volumes per year', 'Volumi annui di casi'),
        t('Services we are considering', 'Servizi che stiamo valutando'),
        t('Upcoming deadlines', 'Scadenze in arrivo'),
    ])
    mailto = f"mailto:{build.EMAIL}?subject={quote(subject)}&amp;body={quote(mail_body)}"

    body = c.page_header(
        t('Contact', 'Contatti'),
        t('Tell us what you need to cover', 'Diteci cosa dovete coprire'),
        t('Write to us. We reply within one working day, and your message goes straight to the pharmacovigilance team.',
          'Scriveteci. Rispondiamo entro un giorno lavorativo, e il vostro messaggio arriva direttamente al team di farmacovigilanza.'),
    ) + f"""

  <!-- ONE SCREEN: what to write on the left line, the details on the split line -->
  <section class="hm-section hm-section--white" id="write" aria-labelledby="include-title">
    <div class="wrap hm-wrap hm-split">
      <div>
        <h2 class="hm-h2" id="include-title">{t('What to include', 'Cosa indicarci')}</h2>
        {c.rows([(x, '') for x in items], 'hm-rows--plain hm-rows--num')}
        <div class="hm-actions">
          <a href="{mailto}" class="btn btn--primary btn--lg">{t('Write to us', 'Scriveteci')} {I['arrow']}</a>
        </div>
        <p class="hm-note">{t('or write to', 'oppure scrivete a')} <a href="mailto:{build.EMAIL}">{build.EMAIL}</a>.
          {t('Before writing, please read how we handle your data:', 'Prima di scriverci, leggete come trattiamo i vostri dati:')}
          <a href="{c.url('privacy-clients')}">{t('privacy notice', 'informativa privacy')}</a>.</p>
        <p class="hm-warning" role="note">{t(
            'Please do not send patient data or adverse reaction reports to this address.',
            'Non inviate a questo indirizzo dati di pazienti o segnalazioni di reazioni avverse.')}</p>
      </div>
      <div>
        <h2 class="hm-h3" id="details-title">{t('Contact details', 'Recapiti')}</h2>
        <dl class="hm-dl" aria-labelledby="details-title">
          <div><dt>Email</dt><dd><a href="mailto:{build.EMAIL}">{build.EMAIL}</a></dd></div>
          <div><dt>{t('Address', 'Indirizzo')}</dt><dd><address>Medical Affairs Consulting S.r.l.<br>Corso Italia 39<br>21047 Saronno (VA){t(', Italy', '')}</address></dd></div>
          <div><dt>LinkedIn</dt><dd><a href="{build.LINKEDIN}" target="_blank" rel="noopener">Medical Affairs Consulting</a></dd></div>
          <div><dt>{t('Careers', 'Lavora con noi')}</dt><dd><a href="{c.url('careers')}">{t('Roles and spontaneous applications', 'Ruoli e candidature spontanee')}</a></dd></div>
        </dl>
      </div>
    </div>
  </section>"""

    return {
        "title": t("Contact the pharmacovigilance team · MAC", "Contattate il team di farmacovigilanza · MAC"),
        "desc": t("Tell us which products, countries and case volumes you need to cover. We reply within one working day.",
                  "Diteci quali prodotti, paesi e volumi di casi dovete coprire. Rispondiamo entro un giorno lavorativo."),
        "body": body,
    }
