"""The PV System — section 5.2 of the copy document (2026 redesign, see RESTYLE.md)."""


def render(c):
    t, n, I = c.t, c.n, c.icon

    rows = [
        (t('A qualified person, resident and operating in the EU/EEA.', 'Una persona qualificata che risiede e opera in UE/SEE.'),
         t(f'We provide the EU-QPPV and a deputy, for marketing authorisation holders in Italy, Germany and Switzerland, and the local pharmacovigilance contact for Italy.',
           f'Mettiamo a disposizione EU-QPPV e deputy, per titolari AIC in Italia, Germania e Svizzera, e il referente locale di farmacovigilanza per l\'Italia.')),
        (t('A PSMF that describes the system as it is.', 'Un PSMF che descrive il sistema com\'è.'),
         t('We write it, keep it current and record deviations in it.',
           'Lo redigiamo, lo teniamo aggiornato e vi registriamo le deviazioni.')),
        (t('Serious cases submitted within 15 days, non-serious within 90.', 'Casi gravi trasmessi entro 15 giorni, non gravi entro 90.'),
         t('Intake, validity check, duplicate search, MedDRA coding, medical assessment, follow-up and E2B(R3) submission to EudraVigilance.',
           'Ricezione, verifica di validità, ricerca dei duplicati, codifica MedDRA, valutazione medica, follow-up e trasmissione E2B(R3) a EudraVigilance.')),
        (t('Medical literature monitored every week.', 'Letteratura medica monitorata ogni settimana.'),
         t('Weekly searches in PubMed and Embase, and screening of the EMA medical literature monitoring (MLM) output.',
           'Ricerche settimanali su PubMed ed Embase e screening dei risultati del servizio MLM di EMA.')),
        (t('Periodic safety update reports and risk management plans.', 'PSUR e piani di gestione del rischio.'),
         t(f'More than {n.reports} aggregate reports a year for EU and non-EU authorities; PSURs in PBRER format.',
           f'Oltre {n.reports} report aggregati l\'anno per autorità UE ed extra-UE; PSUR in formato PBRER.')),
        (t('Signals detected, validated and documented.', 'Segnali rilevati, validati e documentati.'),
         t(f'More than {n.signal_sessions} signal detection sessions a year, EVDAS analysis and medical review.',
           f'Oltre {n.signal_sessions} sessioni di signal detection l\'anno, analisi EVDAS e revisione medica.')),
        (t('Product data kept up to date.', 'Dati di prodotto aggiornati.'),
         t('Article 57 data in XEVMPD, and the transition to the EMA Product Management Service (PMS).',
           'Dati art. 57 in XEVMPD e transizione al Product Management Service (PMS) di EMA.')),
        (t('Safety variations and authority requests.', 'Variazioni di sicurezza e richieste delle autorità.'),
         t('Updates to the summary of product characteristics (SmPC) and package leaflet, and replies to EMA and AIFA requests.',
           'Aggiornamenti di RCP e foglio illustrativo, risposte alle richieste di EMA e AIFA.')),
        (t('A quality system that is audited.', 'Un sistema qualità sottoposto ad audit.'),
         t('Documented procedures, compliance indicators and risk-based audits that include our own subcontractors.',
           'Procedure documentate, indicatori di compliance e audit basati sul rischio, estesi ai nostri fornitori.')),
    ]
    table = "".join(f"""
          <tr role="row">
            <td role="cell" class="pv-oblig__n">{i:02d}</td>
            <th role="rowheader" scope="row">{a}</th>
            <td role="cell">{b}</td>
          </tr>""" for i, (a, b) in enumerate(rows, 1))

    steps = [
        (t('Gap assessment and plan', 'Gap assessment e piano'),
         t('We review your current system and agree a documented transition plan with dates.',
           'Esaminiamo il sistema attuale e concordiamo un piano di transizione documentato, con le date.')),
        (t('Agreements, QPPV and PSMF', 'Accordi, QPPV e PSMF'),
         t('Contract and SDEA signed, QPPV change notified, PSMF written or transferred.',
           'Firma di contratto e SDEA, notifica del cambio di QPPV, redazione o trasferimento del PSMF.')),
        (t('Data migration', 'Migrazione dei dati'),
         t('Cases and product data move into the validated database, and the migration is verified.',
           'Casi e dati di prodotto passano nel database validato, e la migrazione viene verificata.')),
        (t('Go-live and close follow-up', 'Avvio e affiancamento'),
         t('We take over operations and review the first weeks with you.',
           'Prendiamo in carico le attività e rivediamo con voi le prime settimane.')),
    ]
    step_items = "".join(f"""
        <li>
          <span class="hm-steps__n" aria-hidden="true">{i:02d}</span>
          <h3>{a}</h3>
          <p>{b}</p>
        </li>""" for i, (a, b) in enumerate(steps, 1))

    project = [
        (t('Progress meetings', 'Riunioni di avanzamento'),
         t('We meet you throughout the project, daily, weekly or monthly as the project requires, and review the status of every open activity.',
           'Ci incontriamo con voi per tutta la durata del progetto, ogni giorno, ogni settimana o ogni mese a seconda delle esigenze, e rivediamo lo stato di ogni attività aperta.')),
        (t('Activities tracked', 'Attività tracciate'),
         t('Every activity is tracked with its status, from the moment it opens until it is closed.',
           'Ogni attività è tracciata con il suo stato, da quando si apre a quando si chiude.')),
        (t('Deadlines on record', 'Scadenze documentate'),
         t('Regulatory and contractual deadlines, such as submission dates and the data lock point of each periodic report, are written into the project plan.',
           'Le scadenze normative e contrattuali, come le date di trasmissione e la data lock point di ogni report periodico, sono scritte nel piano di progetto.')),
        (t('A shared mailbox for each project', 'Una casella condivisa per ogni progetto'),
         t('Messages reach the whole project team, nothing depends on one person\'s inbox, and every exchange stays on record.',
           'I messaggi arrivano a tutto il gruppo di progetto, nulla dipende dalla casella di una sola persona e ogni scambio resta agli atti.')),
    ]
    project_html = '<ul class="hm-cols" style="--cols:2">' + "".join(f"""
        <li>
          <h3>{a}</h3>
          <p>{b}</p>
        </li>""" for a, b in project) + "\n      </ul>"

    reg = [
        t('Subcontracts must define roles, data exchange and audit rights.', 'I contratti di subappalto devono definire ruoli, scambio dei dati e diritti di audit.'),
        t('A subcontractor cannot pass work on without written consent.', 'Il fornitore non può affidare attività a terzi senza consenso scritto.'),
        t('Major and critical deviations go into the PSMF.', 'Le deviazioni maggiori e critiche vanno nel PSMF.'),
        t('Risk-based audits cover every pharmacovigilance activity, vendors included.', 'Gli audit basati sul rischio coprono ogni attività di farmacovigilanza, fornitori inclusi.'),
    ]
    reg_items = "".join(f"\n            <li>{x}</li>" for x in reg)

    body = f"""
  <!-- HERO: the promise, who carries what, one action -->
  <section class="hm-hero sub-hero" aria-labelledby="hero-title" data-enter>
    <div class="wrap hm-wrap sub-hero__inner">
      <div class="hero-text">
      <p class="hm-kicker">{t('The PV System', 'Il sistema PV')}</p>
      <h1 class="hm-h1" id="hero-title">{t('A complete pharmacovigilance system, <span class="text-primary">run for you</span>',
                                           'Un sistema di farmacovigilanza completo, <span class="text-primary">gestito per voi</span>')}</h1>
      <div class="hm-hero__row">
        <p class="hm-lead">{t(
            f'For {n.word("full_systems")} marketing authorisation holders we are the entire pharmacovigilance system.',
            f'Per {n.word("full_systems")} titolari AIC siamo l\'intero sistema di farmacovigilanza.')}</p>
        <p class="hm-proof">{t(
            'Legal responsibility stays with the marketing authorisation holder (MAH), as the law requires. Who does what is written into the contract and the pharmacovigilance system master file (PSMF).',
            'La responsabilità legale resta del titolare AIC, come prevede la normativa. Chi fa cosa è scritto nel contratto e nel PSMF.')}</p>
      </div>
      <div class="hm-actions">
        <a href="{c.url('contact')}" class="btn btn--primary btn--lg">{t('Plan a transition', 'Pianifichiamo la transizione')} {I['arrow']}</a>
        <a href="#oblig" class="btn btn--outline btn--lg">{t('See what we cover', 'Cosa copriamo')}</a>
      </div>
      </div>
      <nav class="sub-hero__toc" style="--toc-n:5" aria-label="{t('On this page', 'In questa pagina')}">
        <a href="#oblig"><span>01</span>{t('Your obligations', 'I vostri obblighi')}</a>
        <a href="#governance"><span>02</span>{t('Who does what', 'Chi fa cosa')}</a>
        <a href="#project-management"><span>03</span>{t('How projects run', 'Gestione dei progetti')}</a>
        <a href="#transition"><span>04</span>{t('Moving to MAC', 'Il trasferimento')}</a>
        <a href="#regulation-2025-1466"><span>05</span>{t('Regulation (EU) 2025/1466', 'Reg. (UE) 2025/1466')}</a>
      </nav>
    </div>
  </section>

  <!-- COVERAGE: nine obligations, each on the split line -->
  <section class="hm-section hm-section--white" id="oblig" aria-labelledby="oblig-title">
    <div class="wrap hm-wrap">
      <h2 class="hm-h2" id="oblig-title">{t('Your obligations, and how we cover them', 'I vostri obblighi, e come li copriamo')}</h2>
      <table class="pv-oblig" role="table">
        <thead>
          <tr role="row">
            <th role="columnheader" scope="col"><span class="sr-only">#</span></th>
            <th role="columnheader" scope="col">{t('What the MAH must have', 'Cosa deve avere il titolare AIC')}</th>
            <th role="columnheader" scope="col">{t('How we cover it', 'Come lo copriamo')}</th>
          </tr>
        </thead>
        <tbody>{table}
        </tbody>
      </table>
    </div>
  </section>

  <!-- GOVERNANCE, with inspections as the second row: the one brand band -->
  <section class="hm-section hm-section--band" id="governance" aria-labelledby="who-title">
    <div class="wrap hm-wrap">
      <div class="hm-split">
        <h2 class="hm-h2" id="who-title">{t('Who does what', 'Chi fa cosa')}</h2>
        <div>
          <p class="hm-lead">{t('You keep the decisions that belong to the MAH. We run the operations and report on them.',
                                'A voi restano le decisioni che spettano al titolare AIC. Noi gestiamo le attività operative e ne rendiamo conto.')}</p>
          <p class="pv-follow">{t('The contract and the safety data exchange agreement (SDEA) set out roles, data flows, timelines and your right to audit us. You receive compliance indicators at the frequency we agree, and you always know who your contacts are.',
                'Il contratto e l\'accordo di scambio dei dati di sicurezza (SDEA) definiscono ruoli, flussi di dati, tempi e il vostro diritto di sottoporci ad audit. Ricevete gli indicatori di compliance con la frequenza concordata e sapete sempre chi sono i vostri referenti.')}</p>
        </div>
      </div>
      <div class="hm-split pv-insp" id="inspection">
        <h3 class="hm-h3" id="insp-title">{t('When the inspector arrives', 'Quando arriva l\'ispettore')}</h3>
        <p class="hm-lead">{t('We prepare the PSMF and the supporting evidence, take part in the inspection with you and manage the corrective actions that follow',
                              'Prepariamo il PSMF e le evidenze a supporto, partecipiamo all\'ispezione al vostro fianco e gestiamo le azioni correttive successive')}.</p>
      </div>
    </div>
  </section>

  <!-- PROJECT MANAGEMENT: the evidence of oversight, four guarantees -->
  <section class="hm-section hm-section--white" id="project-management" aria-labelledby="pm-title">
    <div class="wrap hm-wrap">
      <div class="hm-split">
        <h2 class="hm-h2" id="pm-title">{t('How every project is run', 'Come gestiamo ogni progetto')}</h2>
        <div>
          <p class="hm-lead">{t('You always know where each activity stands, and you can show it.',
                                'Sapete sempre a che punto è ogni attività, e potete dimostrarlo.')}</p>
          <p class="pv-follow">{t('The law leaves the MAH responsible for what it outsources, so it needs evidence that it oversees the work. Progress meetings, tracked activities, documented deadlines and a dedicated mailbox give you that evidence for audits and inspections.',
                'La normativa lascia al titolare AIC la responsabilità di ciò che esternalizza: serve quindi l\'evidenza che ne supervisiona il lavoro. Riunioni di avanzamento, attività tracciate, scadenze documentate e una casella dedicata ve la danno, per gli audit e per le ispezioni.')}</p>
        </div>
      </div>
      {project_html}
    </div>
  </section>

  <!-- TRANSITION: four numbered steps -->
  <section class="hm-section" id="transition" aria-labelledby="transition-title">
    <div class="wrap hm-wrap">
      <h2 class="hm-h2" id="transition-title">{t('Moving your system to MAC', 'Trasferire il vostro sistema a MAC')}</h2>
      <ol class="hm-steps pv-steps">{step_items}
      </ol>
    </div>
  </section>

  <!-- REGULATION (EU) 2025/1466 -->
  <section class="hm-section hm-section--white" id="regulation-2025-1466" aria-labelledby="reg-title">
    <div class="wrap hm-wrap hm-split">
      <h2 class="hm-h2" id="reg-title">{t('What Regulation (EU) 2025/1466 asks of outsourced pharmacovigilance', 'Cosa chiede il Reg. (UE) 2025/1466 a chi esternalizza la farmacovigilanza')}</h2>
      <div>
        <p class="hm-label">{t('Since 12 February 2026:', 'Dal 12 febbraio 2026:')}</p>
        <ul class="hm-rows pv-reg">{reg_items}
        </ul>
        <p class="pv-follow">{t('Our contracts and procedures are built on these requirements', 'I nostri contratti e le nostre procedure sono costruiti su questi requisiti')}.</p>
      </div>
    </div>
  </section>"""

    close = f"""
    <div class="footer__close">
      <h2 class="hm-h2" id="cta-title">{t('Planning to outsource, or to change provider?', 'State valutando di esternalizzare, o di cambiare fornitore?')}</h2>
      <p>{t('We reply within one working day.', 'Rispondiamo entro un giorno lavorativo.')}</p>
      <a href="{c.url('contact')}" class="btn btn--primary btn--lg">{t('Plan a transition', 'Pianifichiamo la transizione')} {I['arrow']}</a>
    </div>"""

    return {
        "title": t("Full pharmacovigilance outsourcing: EU-QPPV, PSMF, transition · MAC",
                   "Outsourcing completo della farmacovigilanza: EU-QPPV, PSMF, transizione · MAC"),
        "desc": t("What full pharmacovigilance outsourcing covers: EU-QPPV and PSMF, cases, literature, aggregate reports, signals, product data, governance and a documented transition plan.",
                  "Cosa copre l'outsourcing completo della farmacovigilanza: EU-QPPV e PSMF, casi, letteratura, report aggregati, segnali, dati di prodotto, governance e un piano di transizione documentato."),
        "body": body,
        "close": close,
        # The hero enters once on load; without script it simply stands.
        "head": "\n  <script>document.documentElement.classList.add('m-enter');setTimeout(()=>document.documentElement.classList.add('m-enter-done'),900)</script>",
    }
