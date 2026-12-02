"""Careers — footer page. Italian uses the informal "tu" here (and only here).

Roles come from data/ruoli.json. There are no job ads: every application is spontaneous."""
from urllib.parse import quote

import build


def render(c):
    t, I, L = c.t, c.icon, c.lang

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

    # ---- roles (data/ruoli.json) and the open positions that point to them ----
    R = build.roles()
    jobs_mail = R["email"]
    by_id = {r["id"]: r for r in R["ruoli"]}
    level = {
        "entry": t('Entry level', 'Ingresso'), "junior": 'Junior', "senior": 'Senior',
        "specialist": t('Specialist', 'Specialista'),
    }
    draft = (" " + c.draft("ruoli, attività, requisiti dello stage e percorso: da confrontare con le job description")) if R.get("bozza") else ""

    def ul(items, cls):
        return f'<ul class="{cls}">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>"

    def role(r):
        rid = r["id"]
        title = r["titolo"][L]
        areas = "".join(f"<li>{R['aree'][a][L]}</li>" for a in r["aree"])
        nxt = by_id.get(r.get("poi") or "")
        next_html = (f'<p class="role__next"><span class="hm-label">{t("Next step", "Il passo successivo")}</span> '
                     f'<a href="#role-{nxt["id"]}">{nxt["titolo"][L]}</a></p>') if nxt else ""
        subj = quote(t(f"Spontaneous application: {title}", f"Candidatura spontanea: {title}"))
        cta = (f'<a href="mailto:{jobs_mail}?subject={subj}" class="hm-link">'
               f'{t("Apply for this role", "Candidati per questo ruolo")} {I["arrow"]}</a>')
        return f"""
      <article class="role" id="role-{rid}" aria-labelledby="role-{rid}-title">
        <div class="role__head">
          <p class="role__level role__level--{r['livello']}">{level[r['livello']]}</p>
          <h3 class="hm-h3" id="role-{rid}-title">{title}</h3>
          <p class="role__brief">{r['in_breve'][L]}</p>
          <ul class="role__areas" aria-label="{t('Areas', 'Aree')}">{areas}</ul>
        </div>
        <div class="role__body">
          <div>
            <p class="hm-label">{t('What you do', 'Cosa fai')}</p>
            {ul(r['attivita'][L], 'role__list')}
          </div>
          <div>
            <p class="hm-label">{t('What you need', 'Cosa serve')}</p>
            {ul(r['requisiti'][L], 'role__list role__list--req')}
          </div>
          <div class="role__foot">{next_html}{cta}</div>
        </div>
      </article>"""

    roles_html = "".join(role(r) for r in R["ruoli"])

    # the path: follow "poi" from the first entry role
    path, cur = [], next((r for r in R["ruoli"] if r["livello"] == "entry"), None)
    while cur and cur not in path:
        path.append(cur)
        cur = by_id.get(cur.get("poi") or "")
    path_html = c.steps([(f'<a href="#role-{r["id"]}">{r["titolo"][L]}</a>', r["in_breve"][L]) for r in path],
                        "pv-steps hm-steps--4")
    specialists = [r for r in R["ruoli"] if r["livello"] == "specialist"]
    spec_links = t(" and ", " e ").join(f'<a href="#role-{r["id"]}">{r["titolo"][L]}</a>' for r in specialists)

    apply_lead = t(
        'We do not publish job ads: we read every spontaneous application and get in touch when a role that fits you opens.',
        'Non pubblichiamo annunci: leggiamo ogni candidatura spontanea e ti contattiamo quando si apre un ruolo adatto a te.')

    body = c.page_header(
        t('Careers', 'Lavora con noi'),
        t('Work in pharmacovigilance, with a team that trains you', 'Lavora nella farmacovigilanza, con un team che ti forma'),
        t('We look for physicians, pharmacists, biologists and quality professionals who want to grow in drug safety.',
          'Cerchiamo medici, farmacisti, biologi e professionisti della qualità che vogliono crescere nella drug safety.'),
        toc=[('growth', t('How you grow here', 'Come cresci qui')),
             ('roles', t('The roles at MAC', 'I ruoli in MAC')),
             ('path', t('The path', 'Il percorso')),
             ('apply', t('Apply', 'Candidati'))],
    ) + f"""

  <!-- GROWTH: three numbered columns -->
  <section class="hm-section hm-section--white hm-section--fit" id="growth" aria-labelledby="why-mac">
    <div class="wrap hm-wrap">
      <h2 class="hm-h2" id="why-mac">{t('How you grow here', 'Come cresci qui')}</h2>
      <ol class="hm-cols">{vals}
      </ol>
    </div>
  </section>

  <!-- ROLES: one row per role, what you do and what you need on the split line -->
  <section class="hm-section" id="roles" aria-labelledby="roles-title">
    <div class="wrap hm-wrap">
      <div class="hm-split">
        <h2 class="hm-h2" id="roles-title">{t('The roles at MAC', 'I ruoli in MAC')}</h2>
        <div>
          <p class="hm-lead">{t(
              'Our roles cover the whole pharmacovigilance system: cases, literature, periodic reports, signals, medical assessment and quality. For each one: what you do, what you need and where it leads.',
              'I nostri ruoli coprono tutto il sistema di farmacovigilanza: casi, letteratura, report periodici, segnali, valutazione medica e qualità. Per ognuno: cosa fai, cosa serve e dove porta.')}{draft}</p>
          <p class="hm-note">{t('For every role: a scientific or clinical degree, knowledge of EU/EEA pharmacovigilance legislation and MS Office.',
                                'Per ogni ruolo: laurea scientifica o clinica, conoscenza della normativa UE/SEE di farmacovigilanza e MS Office.')}</p>
        </div>
      </div>
      <div class="roles">{roles_html}
      </div>
    </div>
  </section>

  <!-- PATH: the entry roles in order, the specialist roles beside them -->
  <section class="hm-section hm-section--white hm-section--fit" id="path" aria-labelledby="path-title">
    <div class="wrap hm-wrap">
      <h2 class="hm-h2" id="path-title">{t('The path', 'Il percorso')}</h2>
      {path_html}
      <p class="hm-note path__spec">{t(f'Physicians and quality professionals with experience join as specialists: {spec_links}.',
                                       f'Medici e professionisti della qualità con esperienza entrano come specialisti: {spec_links}.')}</p>
    </div>
  </section>

  <!-- APPLY: the page's one dark band -->
  <section class="hm-section hm-section--band hm-section--fit" id="apply" aria-labelledby="apply-title">
    <div class="wrap hm-wrap hm-split">
      <h2 class="hm-h2" id="apply-title">{t('Want to apply?', 'Vuoi candidarti?')}</h2>
      <div>
        <p class="hm-lead">{apply_lead}</p>
        <div class="hm-actions"><a href="mailto:{jobs_mail}" class="btn btn--primary btn--lg">{jobs_mail} {I['arrow']}</a></div>
        <p class="hm-note">{t('Attach your CV as a PDF and write the role in the subject line. We handle your data as described in the',
                              'Allega il CV in PDF e scrivi il ruolo nell\'oggetto. Trattiamo i tuoi dati come descritto nell\'')}
          <a href="{c.url('privacy-candidates')}">{t('privacy notice for candidates', 'informativa privacy per i candidati')}</a>.</p>
      </div>
    </div>
  </section>
{c.cta(t('Curious about who you would work with?', 'Vuoi sapere con chi lavoreresti?'),
       t('Meet the team', 'Conosci il team'), href=c.url('about'))}"""

    return {
        "title": t("Careers in pharmacovigilance · MAC", "Lavorare nella farmacovigilanza · MAC"),
        "desc": t("Roles, training, career path and how to apply to Medical Affairs Consulting, a pharmacovigilance team in Saronno, near Milan.",
                  "Ruoli, formazione, percorso di crescita e come candidarsi a Medical Affairs Consulting, un team di farmacovigilanza a Saronno, vicino a Milano."),
        "body": body,
    }
