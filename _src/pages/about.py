"""About — section 5.5 of the copy document (new page)."""


def render(c):
    t, n = c.t, c.n

    roles = [
        (t('Physicians', 'Medici'), t('carry out the medical assessment.', 'svolgono la valutazione clinica.')),
        (t('Drug safety officers', 'Drug safety officer'), t('manage cases and reports.', 'gestiscono casi e report.')),
        (t('Quality assurance', 'Quality assurance'), t('audits the system.', 'sottopone il sistema ad audit.')),
        (t('IT', 'IT'), t('keeps the databases validated and the data safe.', 'mantiene i database validati e i dati al sicuro.')),
    ]
    roles_html = c.rows([(a, b[0].upper() + b[1:]) for a, b in roles])

    figures = [
        (n.years_active, t('years in pharmacovigilance', 'anni di farmacovigilanza')),
        (f'{n.retention}%', t('with us for more than a year', 'con noi da oltre un anno')),
        (f'+{n.growth}%', t('team growth between 2024 and 2026', 'crescita del team tra 2024 e 2026')),
        (f'{n.client_years}+', t('years with our key clients', 'anni con i clienti principali')),
    ]
    fig_html = "".join(f"<li><strong{chr(32)}class=\"hm-accent\">{a}</strong><span>{b}</span></li>" if i % 2 else f"<li><strong>{a}</strong><span>{b}</span></li>" for i, (a, b) in enumerate(figures))

    body = c.page_header(
        t('About', 'Chi siamo'),
        t('A medical and scientific team, in pharmacovigilance since 2001', 'Un team medico-scientifico, nella farmacovigilanza dal 2001'),
        t('Physicians, pharmacists, biologists, quality and IT specialists in Saronno, near Milan, working for marketing authorisation holders and clinical trial sponsors.',
          'Medici, farmacisti, biologi, specialisti della qualità e dell\'IT a Saronno, vicino a Milano, al lavoro per titolari AIC e sponsor di sperimentazioni cliniche.'),
        toc=[('history', t('Where we come from', 'Da dove veniamo')), ('team', t('The team', 'Il team'))],
    ) + f"""

  <!-- HISTORY: the date on the left line, the story on the split line -->
  <section class="hm-section hm-section--white hm-section--fit" id="history" aria-labelledby="history-title">
    <div class="wrap hm-wrap hm-split">
      <div>
        <p class="hm-kicker">{t('2001–2026 · 25 years in pharmacovigilance', '2001–2026 · 25 anni di farmacovigilanza')}</p>
        <h2 class="hm-h2" id="history-title" style="margin-top:var(--space-3)">{t('Where we come from', 'Da dove veniamo')}</h2>
      </div>
      <div>
        <p class="hm-lead">{t(
            'MAC was founded in 2001 by Dr Stefano Franchini, a physician specialised in sports medicine, formerly a medical executive at IRCCS Don Gnocchi and Drug Safety Unit Manager at Zambon Group.',
            'MAC è stata fondata nel 2001 dal Dr. Stefano Franchini, medico specialista in medicina dello sport, già dirigente medico all\'IRCCS Don Gnocchi e Drug Safety Unit Manager in Zambon Group.')}</p>
        <p class="hm-intro">{t(
            'The idea was simple: give pharmaceutical companies an outsourcing partner with the same scientific discipline they expect of themselves. The company has grown steadily since then, and our key clients have been with us for more than ten years.',
            'L\'idea era semplice: offrire alle aziende farmaceutiche un partner di outsourcing con lo stesso rigore scientifico che chiedono a sé stesse. Da allora l\'azienda è cresciuta con continuità, e i clienti principali sono con noi da oltre dieci anni.')}</p>
      </div>
    </div>
  </section>

  <!-- TEAM: who does what on the split line, four figures at the foot -->
  <section class="hm-section" id="team" aria-labelledby="team-title">
    <div class="wrap hm-wrap">
      <div class="hm-split">
        <div>
          <h2 class="hm-h2" id="team-title">{t('The team', 'Il team')}</h2>
          <p class="hm-lead hm-intro">{t(
              'Physicians, pharmacists, biologists, quality managers and IT specialists work on the same cases from different angles.',
              'Medici, farmacisti, biologi, quality manager e specialisti IT lavorano sugli stessi casi da prospettive diverse.')}</p>
        </div>
        {roles_html}
      </div>
      <ul class="hm-stats hm-row2">{fig_html}
      </ul>
    </div>
  </section>
{c.cta(t('Want to meet the people who would run your system?', 'Volete conoscere le persone che gestirebbero il vostro sistema?'),
       t('Arrange a call', 'Fissiamo una call'))}"""

    return {
        "title": t("A pharmacovigilance team in Italy since 2001 · MAC", "Un team di farmacovigilanza in Italia dal 2001 · MAC"),
        "desc": t("MAC is a medical and scientific team in Saronno, near Milan, working in pharmacovigilance and Medical Affairs since 2001.",
                  "MAC è un team medico-scientifico a Saronno, vicino a Milano, attivo nella farmacovigilanza e nel Medical Affairs dal 2001."),
        "body": body,
    }
