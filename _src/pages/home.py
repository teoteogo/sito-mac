"""Home — section 5.1 of the copy document."""

TOOLS = ["SafetyDrugs®", "ARISg™", "EudraVigilance (EVWEB, EVDAS)", "XEVMPD", "MLM", "MedDRA", "WHODrug", "PubMed"]


def render(c):
    t, n, I = c.t, c.n, c.icon

    tools = "".join(f"<li>{x}</li>" for x in TOOLS)
    # Scrolling band: the list twice in a row, so the -50% loop joins seamlessly.
    ticker = "".join(f'<span class="tech-ticker__item">{x}</span><span class="tech-ticker__sep">·</span>'
                     for x in TOOLS * 2)

    body = f"""
  <!-- HERO: one statement, the proof, the four figures at the foot -->
  <section class="hm-hero" aria-labelledby="hero-title" data-enter>
    <div class="wrap hm-wrap">
      <div class="hero-text">
      <p class="hm-kicker">{t('Pharmacovigilance and Medical Affairs · since 2001',
                              'Farmacovigilanza e Medical Affairs · dal 2001')}</p>
      <h1 class="hm-h1" id="hero-title">{t(
          'Your pharmacovigilance system, <span class="text-primary">inspection-ready.</span>',
          'Il vostro sistema di farmacovigilanza, <span class="text-primary">pronto per l\'ispezione.</span>')}</h1>
      <div class="hm-hero__row">
        <p class="hm-lead">{t(
            'EU-QPPV, PSMF, validated safety database, case processing, aggregate reports and signal management: one GVP system, run from Italy by a medical and scientific team.',
            'EU-QPPV, PSMF, database di sicurezza validato, gestione dei casi, report aggregati e signal management: un unico sistema GVP, gestito dall\'Italia da un team medico-scientifico.')}</p>
        <p class="hm-proof">{t(
            f'Today we run pharmacovigilance for marketing authorisation holders and clinical trial sponsors: more than {n.cases} cases a year, and no PSUSA findings in the past {n.psusa_months} months.',
            f'Oggi gestiamo la farmacovigilanza di titolari AIC e sponsor di sperimentazioni: oltre {n.cases} casi l\'anno e nessun finding PSUSA negli ultimi {n.psusa_months} mesi.')}</p>
      </div>
      <div class="hm-actions">
        <a href="{c.url('contact')}" class="btn btn--primary btn--lg">{t('Discuss your PV system', 'Parliamo del vostro sistema PV')} {I['arrow']}</a>
        <a href="{c.url('pv')}" class="btn btn--outline btn--lg">{t('See how the system works', 'Come funziona il sistema')}</a>
      </div>
      </div>
      <div class="hm-facts" role="group" aria-label="{t('Key figures', 'Numeri chiave')}">
        <div class="hm-fact">
          <span class="hm-fact__n">{n.years_active}</span>
          <p>{t('years in pharmacovigilance', 'anni di farmacovigilanza')}</p>
        </div>
        <div class="hm-fact">
          <span class="hm-fact__n hm-accent">{n.client_years}+</span>
          <p>{t('years with our key clients', 'anni con i clienti principali')}</p>
        </div>
        <div class="hm-fact">
          <span class="hm-fact__n">{n.cases}+</span>
          <p>{t('cases a year', 'casi l\'anno')}</p>
        </div>
        <div class="hm-fact">
          <span class="hm-fact__n hm-accent">0</span>
          <p>{t(f'PSUSA findings in {n.psusa_months} months', f'finding PSUSA in {n.psusa_months} mesi')}</p>
        </div>
        <p class="hm-facts__note">{t(f'Figures for {n.year}.', f'Dati {n.year}.')}</p>
      </div>
    </div>
  </section>

  <!-- TWO PILLARS, with the systems and sources as the section's last row -->
  <section class="hm-section hm-section--white hm-section--fit" id="pillars" aria-labelledby="pillars-title">
    <div class="wrap hm-wrap">
      <h2 class="hm-h2" id="pillars-title">{t('The full system, or the modules you need', 'Il sistema completo, o i moduli che vi servono')}</h2>

      <div class="hm-pillars">
        <article class="hm-pillar hm-pillar--lead">
          <h3 class="hm-h3">{t('Pharmacovigilance', 'Farmacovigilanza')}</h3>
          <p>{t(
              'For some marketing authorisation holders we are the entire pharmacovigilance system. For others we run single modules: EU-QPPV and PSMF, case processing, literature monitoring, aggregate reports, signal management, QA PV supports.',
              'Per alcuni titolari AIC siamo l\'intero sistema di farmacovigilanza. Per altri gestiamo singoli moduli: EU-QPPV e PSMF, gestione dei casi, monitoraggio della letteratura, report aggregati, signal management, supporto QA PV.')}</p>
          <a href="{c.url('pv')}" class="hm-link">{t('The PV System', 'Il sistema PV')} {I['arrow']}</a>
        </article>

        <article class="hm-pillar">
          <h3 class="hm-h3">Medical Affairs</h3>
          <p>{t(
              'The scientific service required by Italian law, medical information enquiries, scientific review of promotional materials and training for medical teams.',
              'Il servizio scientifico previsto dalla normativa italiana, le richieste di informazione medica, la revisione scientifica dei materiali promozionali e la formazione dei team medici.')}</p>
          <a href="{c.url('services', 'medical-affairs')}" class="hm-link">{t('Medical Affairs services', 'Servizi di Medical Affairs')} {I['arrow']}</a>
        </article>
      </div>

    </div>
  </section>

  <!-- SYSTEMS AND SOURCES: scrolling band (the real list is for screen readers) -->
  <div class="tech-ticker">
    <p class="sr-only" id="tools-title">{t('Systems and sources we work with', 'Sistemi e fonti con cui lavoriamo')}</p>
    <ul class="sr-only" aria-labelledby="tools-title">{tools}</ul>
    <div class="tech-ticker__track" aria-hidden="true">{ticker}</div>
  </div>

  <!-- WHY MAHs STAY -->
  <section class="hm-section" id="why-us" aria-labelledby="why-title">
    <div class="wrap hm-wrap hm-split">
      <h2 class="hm-h2" id="why-title">{t('Why marketing authorisation holders stay with us', 'Perché i titolari AIC restano con noi')}</h2>

      <ul class="hm-rows">
        <li>
          <h3>{t('A direct line to the people doing the work', 'Un canale diretto con chi fa il lavoro')}</h3>
          <p>{t(
              'You speak to the specialists who process your cases and write your reports. No intermediaries.',
              'Parlate con gli specialisti che gestiscono i vostri casi e scrivono i vostri report. Nessun intermediario.')}</p>
        </li>
        <li>
          <h3>{t('Medical assessment by physicians', 'Valutazione medica fatta da medici')}</h3>
          <p>{t(
              'Cases that need medical judgement are assessed by dedicated physicians on our team.',
              'I casi che richiedono un giudizio clinico sono valutati da medici dedicati del nostro team.')}</p>
        </li>
        <li>
          <h3>{t('Your data, kept separate and protected', 'I vostri dati, separati e protetti')}</h3>
          <p>{t(
              'Access to each client project is granted by role and project training, through VPN with multi-factor authentication. Safety databases are validated.',
              'L\'accesso a ogni progetto cliente è concesso per ruolo e formazione sul progetto, tramite VPN con autenticazione a più fattori. I database di sicurezza sono validati.')}</p>
        </li>
        <li>
          <h3>{t('A record you can check', 'Risultati verificabili')}</h3>
          <p>{t(
              f'No PSUSA findings in {n.psusa_months} months. Key clients with us for more than {n.client_years} years.',
              f'Nessun finding PSUSA in {n.psusa_months} mesi. Clienti principali con noi da oltre {n.client_years} anni.')}</p>
        </li>
      </ul>
    </div>
  </section>

  <!-- THE MAC METHOD: the one brand band -->
  <section class="hm-section hm-section--band" id="method" aria-labelledby="method-title">
    <div class="wrap hm-wrap">
      <h2 class="hm-h2" id="method-title">{t('Quality is not by chance.<br>It is a method.', 'La qualità non è un caso.<br>È un metodo.')}</h2>

      <ol class="hm-steps">
        <li>
          <span class="hm-steps__n" aria-hidden="true">01</span>
          <h3>{t('People', 'Persone')}</h3>
          <p>{t(
              'Physicians, pharmacists, biologists, quality and IT professionals. Structured GVP training, a defined competency path, and low turnover ensuring consistent client support.',
              'Medici, farmacisti, biologi, professionisti della qualità e dell\'IT. Formazione GVP strutturata, un percorso di competenze definito e un basso turnover che garantisce continuità nel supporto ai clienti.')}</p>
        </li>
        <li>
          <span class="hm-steps__n" aria-hidden="true">02</span>
          <h3>{t('Processes and project management', 'Processi e project management')}</h3>
          <p>{t(
              'Every activity is governed by documented standard operating procedures (SOPs), but governance is tailored to each client. Each engagement is assigned to a dedicated team working to a shared plan of regulatory deadlines, with responsibilities and workloads monitored in real time on an operational dashboard. How often we align — within the team and with your contacts, daily or weekly — depends on the complexity of the workflows and on a risk assessment.',
              'Ogni attività è regolata da procedure operative (SOP) documentate, ma la governance è costruita su misura per ciascun cliente. Affidiamo ogni incarico a un team dedicato che opera secondo un piano condiviso delle scadenze regolatorie, monitorando in tempo reale responsabilità e carichi di lavoro attraverso un cruscotto operativo. La frequenza degli allineamenti — interni e con i vostri referenti, su base quotidiana o settimanale — viene modulata in funzione della complessità dei flussi e della valutazione del rischio.')}</p>
        </li>
        <li>
          <span class="hm-steps__n" aria-hidden="true">03</span>
          <h3>{t('Measured improvement', 'Miglioramento misurato')}</h3>
          <p>{t(
              'We review compliance indicators with you. Deviations are investigated to root cause and closed with corrective and preventive actions. New regulations enter our procedures through change control.',
              'Rivediamo con voi gli indicatori di compliance. Le deviazioni sono analizzate fino alla causa e chiuse con azioni correttive e preventive. Le nuove norme entrano nelle procedure tramite change control.')}</p>
          <a href="{c.url('quality', 'improvement')}" class="hm-link">{t('How the system improves', 'Come il sistema migliora')} {I['arrow']}</a>
        </li>
      </ol>
    </div>
  </section>

  <!-- THE YEAR IN FIGURES, with the about preview as its second row -->
  <section class="hm-section hm-section--fit" id="figures" aria-labelledby="figures-title">
    <div class="wrap hm-wrap">
      <h2 class="hm-h2" id="figures-title">{t(f'{n.year} in figures', f'Il {n.year} in numeri')}</h2>
      <ul class="hm-stats">
        <li><strong>{n.cases}+</strong><span>{t('cases managed end to end', 'casi gestiti end-to-end')}</span></li>
        <li><strong>{n.reports}+</strong><span>{t('aggregate reports', 'report aggregati')}</span></li>
        <li><strong>{n.signal_sessions}+</strong><span>{t('signal detection sessions', 'sessioni di signal detection')}</span></li>
        <li><strong>+{n.growth}%</strong><span>{t('team growth between 2024 and 2026', 'crescita del team tra 2024 e 2026')}</span></li>
      </ul>

      <div class="hm-split hm-since" id="about-preview">
        <div>
          <p class="hm-kicker">{t('2001–2026 · 25 years in pharmacovigilance', '2001–2026 · 25 anni di farmacovigilanza')}</p>
          <h3 class="hm-h3" id="about-preview-title">{t('In pharmacovigilance since 2001', 'Nella farmacovigilanza dal 2001')}</h3>
        </div>
        <div>
          <p class="hm-lead">{t(
              f'MAC was founded by a physician who had led a drug safety unit in industry. Twenty-five years later, the same scientific discipline guides the whole team.',
              f'MAC è stata fondata da un medico che aveva diretto una drug safety unit in azienda. Venticinque anni dopo, lo stesso rigore scientifico guida tutto il team.')}</p>
          <a href="{c.url('about')}" class="btn btn--outline btn--lg">{t('About us', 'Chi siamo')} {I['arrow']}</a>
        </div>
      </div>
    </div>
  </section>"""

    # The closing call is the footer's first row on the home page (one closing screen).
    close = f"""
    <div class="footer__close">
      <h2 class="hm-h2" id="cta-title">{t('Tell us which products, countries and case volumes you need to cover.', 'Diteci quali prodotti, paesi e volumi di casi dovete coprire.')}</h2>
      <p>{t('We reply within one working day.', 'Rispondiamo entro un giorno lavorativo.')}</p>
      <a href="{c.url('contact')}" class="btn btn--primary btn--lg">{t('Contact us', 'Contattateci')} {I['arrow']}</a>
    </div>"""

    return {
        "title": t("Pharmacovigilance outsourcing | Medical Affairs Consulting",
                   "Outsourcing farmacovigilanza | Medical Affairs Consulting"),
        "desc": t(f"EU-QPPV, PSMF, case processing, aggregate reports and signal management in one GVP system. {n.cases}+ cases a year. Since 2001.",
                  f"EU-QPPV, PSMF, gestione dei casi, report aggregati e signal management in un unico sistema GVP. {n.cases}+ casi l'anno. Dal 2001."),
        # Structured data: who MAC is and what it offers, so Google and AI assistants
        # describe the company from the site and not from older third-party text.
        # No client counts or team size here (owner decision, 19 Dec 2026).
        "jsonld": {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "ProfessionalService",
                    "@id": "https://www.med-af-consulting.com/#organization",
                    "name": "Medical Affairs Consulting S.r.l.",
                    "alternateName": ["MAC", "Medical Affairs Consulting"],
                    "description": t(
                        "Medical Affairs Consulting (MAC) is an Italian pharmacovigilance outsourcing provider, active since 2001. "
                        "We run the whole pharmacovigilance system for marketing authorisation holders, or single modules: "
                        "EU-QPPV and PSMF, case processing, literature monitoring, aggregate reports, signal management and audits.",
                        "Medical Affairs Consulting (MAC) è un provider italiano di farmacovigilanza in outsourcing, attivo dal 2001. "
                        "Gestiamo l'intero sistema di farmacovigilanza per i titolari AIC, oppure singoli moduli: "
                        "EU-QPPV e PSMF, gestione dei casi, monitoraggio della letteratura, report aggregati, signal management e audit."),
                    "url": c.abs(),
                    "logo": "https://www.med-af-consulting.com/img/mac-logo.png",
                    "image": "https://www.med-af-consulting.com/img/og-image.jpg",
                    "foundingDate": "2001",
                    "founder": {"@type": "Person", "name": "Stefano Franchini"},
                    "email": "contactus@med-af-consulting.it",
                    "vatID": "IT04027560129",
                    "address": {"@type": "PostalAddress", "streetAddress": "Corso Italia 39", "postalCode": "21047",
                                "addressLocality": "Saronno", "addressRegion": "VA", "addressCountry": "IT"},
                    "areaServed": [{"@type": "Country", "name": "Italy"},
                                   {"@type": "Place", "name": "European Union"}],
                    "sameAs": ["https://www.linkedin.com/company/med-af-consulting",
                               "https://www.instagram.com/medafconsulting/"],
                    "knowsAbout": ["Pharmacovigilance", "Pharmacovigilance outsourcing", "EU-QPPV",
                                   "Pharmacovigilance system master file (PSMF)",
                                   "Individual case safety reports (ICSR)", "Literature monitoring",
                                   "PSUR", "PBRER", "Signal management", "Risk management plan",
                                   "Good pharmacovigilance practices (GVP)", "EudraVigilance", "Medical Affairs",
                                   "Medical information"],
                    "hasOfferCatalog": {
                        "@type": "OfferCatalog",
                        "name": t("Pharmacovigilance services", "Servizi di farmacovigilanza"),
                        "itemListElement": [
                            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": name,
                                                               "url": c.abs("services")}}
                            for name in [
                                t("Full pharmacovigilance system outsourcing", "Sistema di farmacovigilanza completo in outsourcing"),
                                t("EU-QPPV and PSMF", "EU-QPPV e PSMF"),
                                t("Case processing", "Gestione dei casi"),
                                t("Medical assessment", "Valutazione medica"),
                                t("Literature monitoring", "Monitoraggio della letteratura"),
                                t("Aggregate reports (PSUR in PBRER format)", "Report aggregati (PSUR in formato PBRER)"),
                                t("Signal management", "Signal management"),
                                t("Clinical trial safety", "Sicurezza nelle sperimentazioni"),
                                t("Audits and gap assessments", "Audit e gap assessment"),
                                t("Medical information", "Informazione medica"),
                            ]
                        ],
                    },
                },
                {
                    "@type": "WebSite",
                    "@id": "https://www.med-af-consulting.com/#website",
                    "url": "https://www.med-af-consulting.com/",
                    "name": "Medical Affairs Consulting",
                    "inLanguage": ["en", "it"],
                    "publisher": {"@id": "https://www.med-af-consulting.com/#organization"},
                },
            ],
        },
        "body": body,
        "close": close,
        # The hero enters once on load; without script it simply stands.
        "head": "\n  <script>document.documentElement.classList.add('m-enter');setTimeout(()=>document.documentElement.classList.add('m-enter-done'),900)</script>",
    }
