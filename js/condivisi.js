/* Shared files page: lists what is in the repository folder condivisi/ and gives every file its own link.
   The list comes from the public GitHub API, so a new upload shows up without rebuilding the site. */
(function () {
  var API = 'https://api.github.com/repos/teoteogo/sito-mac/contents/condivisi?ref=main';
  var BASE = 'https://www.med-af-consulting.com/condivisi/';
  var list = document.getElementById('files');
  var status = document.getElementById('files-status');

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text) e.textContent = text;
    return e;
  }

  function size(bytes) {
    if (bytes < 1024 * 1024) return Math.max(1, Math.round(bytes / 1024)) + ' KB';
    return (bytes / 1024 / 1024).toFixed(1).replace('.', ',') + ' MB';
  }

  function row(file) {
    var url = BASE + encodeURIComponent(file.name);
    var ext = (file.name.match(/\.([^.]+)$/) || ['', 'file'])[1];
    var li = el('li', 'share__item');

    var thumb = el('div', 'share__thumb');
    if (/^(png|jpe?g|gif|webp|svg)$/i.test(ext)) {
      var img = el('img');
      img.src = url;
      img.alt = '';
      img.loading = 'lazy';
      thumb.appendChild(img);
    } else {
      thumb.textContent = ext.toUpperCase();
    }

    var info = el('div', 'share__info');
    info.appendChild(el('h2', 'share__name', file.name));
    var link = el('a', 'share__url', url);
    link.href = url;
    link.target = '_blank';
    link.rel = 'noopener';
    info.appendChild(link);
    info.appendChild(el('span', 'share__size', size(file.size)));

    var copy = el('button', 'btn btn--outline', 'Copia link');
    copy.type = 'button';
    copy.setAttribute('aria-label', 'Copia il link di ' + file.name);
    copy.addEventListener('click', function () {
      navigator.clipboard.writeText(url).then(function () {
        copy.textContent = 'Link copiato';
        status.textContent = 'Link di ' + file.name + ' copiato.';
        setTimeout(function () { copy.textContent = 'Copia link'; }, 2000);
      }, function () {
        status.textContent = 'Copia non riuscita: selezionate il link e copiatelo a mano.';
      });
    });

    li.appendChild(thumb);
    li.appendChild(info);
    li.appendChild(copy);
    return li;
  }

  fetch(API)
    .then(function (r) {
      if (!r.ok) throw new Error('HTTP ' + r.status);
      return r.json();
    })
    .then(function (items) {
      var files = items.filter(function (f) { return f.type === 'file' && f.name[0] !== '.'; });
      files.sort(function (a, b) { return a.name.localeCompare(b.name, 'it'); });
      files.forEach(function (f) { list.appendChild(row(f)); });
      status.textContent = files.length ? '' : 'Nessun file caricato.';
    })
    .catch(function () {
      status.textContent = 'Elenco non disponibile in questo momento. I link già inviati continuano a funzionare. Riprovate più tardi.';
    });
})();
