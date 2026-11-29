"""Careers — footer page. Italian uses the informal "tu" here (and only here)."""


def render(c):
    t, I = c.t, c.icon

    values = [
        (t('Structured GVP training', 'Formazione GVP strutturata'),
         t('Each role has a training plan, with documented steps from first case to independent work.',
           'Ogni ruolo ha un piano di formazione, con tappe documentate dal primo caso al lavoro in autonomia.')),
        (t('A defined competency path', 'Un percorso di competenze definito'),
         t('You know what is expected at each level, from data entry officer to senior drug safety officer.',
           'Sai cosa è richiesto a ogni livello, dal data entry al drug safety officer senior.')),
        (t('Work that matters', 'Un lavoro che conta'),
         t('Every case you handle contributes to the safe use of medicines.',
           'Ogni caso che gestisci contribuisce all\'uso sicuro dei medicinali.')),
    ]
    vals = "".join(f"""
        <li>
          <span class="hm-steps__n" aria-hidden="true">{i:02d}</span>
          <h3>{a}</h3>
          <p>{b}</p>
        </li>""" for i, (a, b) in enumerate(values, 1))

    profiles = [
        (t('Quality Assurance, pharmacovigilance (senior)', 'Quality Assurance di farmacovigilanza (senior)'),
         t('5+ years in pharmacovigilance QA. Excellent knowledge of EU/EEA pharmacovigilance legislation.',
           'Almeno 5 anni in QA di farmacovigilanza. Ottima conoscenza della normativa UE/SEE di farmacovigilanza.')),
        (t('Medical Expert (senior)', 'Medical Expert (senior)'),
         t('Degree in medicine. 2+ years of medical activities in pharmacovigilance.',
           'Laurea in medicina. Almeno 2 anni di attività mediche in farmacovigilanza.')),
        (t('Drug Safety Officer (senior)', 'Drug Safety Officer (senior)'),
         t('Pharmacist or biologist. 2+ years in pharmacovigilance.',
           'Farmacista o biologo. Almeno 2 anni in farmacovigilanza.')),
        (t('Drug Safety Officer (junior)', 'Drug Safety Officer (junior)'),
         t('Pharmacist or biologist. 6 months to 2 years in pharmacovigilance.',
           'Farmacista o biologo. Da 6 mesi a 2 anni in farmacovigilanza.')),
        (t('Data Entry Officer', 'Data Entry Officer'),
         t('Pharmacist or biologist. Up to 6 months in pharmacovigilance or in processing individual case safety reports (ICSRs).',
           'Farmacista o biologo. Fino a 6 mesi in farmacovigilanza o nella gestione degli ICSR.')),
    ]
    prof = c.rows(profiles)

    body = c.page_header(
        t('Careers', 'Lavora con noi'),
        t('Work in pharmacovigilance, with a team that trains you', 'Lavora nella farmacovigilanza, con un team che ti forma'),
        t('We look for physicians, pharmacists, biologists and quality professionals who want to grow in drug safety.',
          'Cerchiamo medici, farmacisti, biologi e professionisti della qualità che vogliono crescere nella drug safety.'),
        toc=[('growth', t('How you grow here', 'Come cresci qui')),
             ('profiles', t('The roles on our team', 'I ruoli del nostro team')),
             ('apply', t('Send us your CV', 'Inviaci il tuo CV'))],
    ) + f"""

  <!-- GROWTH: three numbered columns -->
  <section class="hm-section hm-section--white hm-section--fit" id="growth" aria-labelledby="why-mac">
    <div class="wrap hm-wrap">
      <h2 class="hm-h2" id="why-mac">{t('How you grow here', 'Come cresci qui')}</h2>
      <ol class="hm-cols">{vals}
      </ol>
    </div>
  </section>

  <!-- PROFILES: the requirements on the left line, five roles on the split line -->
  <section class="hm-section" id="profiles" aria-labelledby="profiles-title">
    <div class="wrap hm-wrap hm-split">
      <div>
        <h2 class="hm-h2" id="profiles-title">{t('The roles on our team', 'I ruoli del nostro team')}</h2>
        <p class="hm-intro">{t('For every role: a scientific or clinical degree, knowledge of EU/EEA pharmacovigilance legislation, MS Office and, for senior roles, good English.',
                               'Per ogni ruolo: laurea scientifica o clinica, conoscenza della normativa UE/SEE di farmacovigilanza, MS Office e, per i ruoli senior, un buon inglese.')}</p>
      </div>
      {prof}
    </div>
  </section>

  <!-- APPLY: the page's one dark band -->
  <section class="hm-section hm-section--band hm-section--fit" id="apply" aria-labelledby="apply-title">
    <div class="wrap hm-wrap hm-split">
      <h2 class="hm-h2" id="apply-title">{t('Send us your CV', 'Inviaci il tuo CV')}</h2>
      <div>
        <p class="hm-lead">{t(
            'There are no open positions at the moment. We read every application and get in touch when a suitable role opens.',
            'Al momento non ci sono posizioni aperte. Leggiamo tutte le candidature e ti contattiamo quando si apre un ruolo adatto.')}</p>
        <div class="hm-actions"><a href="mailto:recruiting@med-af-consulting.it" class="btn btn--primary btn--lg">recruiting@med-af-consulting.it {I['arrow']}</a></div>
        <p class="hm-note">{t('Attach your CV as a PDF. We handle your data as described in the',
                              'Allega il CV in PDF. Trattiamo i tuoi dati come descritto nell\'')}
          <a href="{c.url('privacy-candidates')}">{t('privacy notice for candidates', 'informativa privacy per i candidati')}</a>.</p>
      </div>
    </div>
  </section>
{c.cta(t('Curious about who you would work with?', 'Vuoi sapere con chi lavoreresti?'),
       t('Meet the team', 'Conosci il team'), href=c.url('about'))}"""

    return {
        "title": t("Careers in pharmacovigilance · MAC", "Lavorare nella farmacovigilanza · MAC"),
        "desc": t("Roles, training and how to apply to Medical Affairs Consulting, a pharmacovigilance team in Saronno, near Milan.",
                  "Ruoli, formazione e come candidarsi a Medical Affairs Consulting, un team di farmacovigilanza a Saronno, vicino a Milano."),
        "body": body,
    }
