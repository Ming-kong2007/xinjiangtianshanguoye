import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# The new comprehensive applyLanguage function
new_func = r'''function applyLanguage(lang) {
  const dict = I18N[lang];
  if (!dict) return;

  // === Lang buttons ===
  document.querySelectorAll('.lang-btn').forEach(function(btn) {
    btn.classList.toggle('active', btn.dataset.lang === lang);
  });

  // === Page title ===
  document.title = dict['page.title'];

  // === NAV ===
  var navLinks = document.querySelectorAll('.nav-link');
  var navKeys = ['nav.home','nav.about','nav.raw','nav.products','nav.production','nav.history','nav.contact'];
  navLinks.forEach(function(link, i) { if (i < navKeys.length) link.textContent = dict[navKeys[i]]; });

  // === LOGO ===
  var logoText = document.querySelector('.logo-text');
  var sm = logoText ? logoText.querySelector('small') : null;
  if (logoText && logoText.firstChild && logoText.firstChild.nodeType === 3) logoText.firstChild.textContent = dict['logo.text'];
  if (sm) sm.textContent = dict['logo.subtitle'];

  // === HERO ===
  var slides = document.querySelectorAll('.hero-slide');
  var heroData = [
    {h1:'hero.slide1.title', sub:'hero.slide1.subtitle', tags:['hero.slide1.tag1','hero.slide1.tag2','hero.slide1.tag3'], btns:['hero.slide1.btn1','hero.slide1.btn2']},
    {h1:'hero.slide2.title', sub:'hero.slide2.subtitle', tags:[], btns:['hero.slide2.btn1','hero.slide2.btn2']},
    {h1:'hero.slide3.title', sub:'hero.slide3.subtitle', tags:[], btns:['hero.slide3.btn1','hero.slide3.btn2']}
  ];
  slides.forEach(function(slide, i) {
    if (i >= heroData.length) return;
    var hd = heroData[i];
    var h1 = slide.querySelector('h1'); if (h1) h1.textContent = dict[hd.h1];
    var sub = slide.querySelector('.subtitle'); if (sub) sub.textContent = dict[hd.sub];
    var tags = slide.querySelectorAll('.tag');
    tags.forEach(function(t, j) { if (j < hd.tags.length) t.textContent = dict[hd.tags[j]]; });
    var btns = slide.querySelectorAll('.btn');
    btns.forEach(function(b, j) {
      if (j < hd.btns.length) {
        var icon = b.querySelector('i');
        var iconHtml = icon ? icon.outerHTML + ' ' : '';
        b.innerHTML = iconHtml + dict[hd.btns[j]];
      }
    });
  });

  // === SECTION HEADERS ===
  var el = document.querySelector('#about .section-header h2');
  if (el) el.textContent = dict['about.title'];
  el = document.querySelector('#about .section-header p');
  if (el) el.textContent = dict['about.subtitle'];
  el = document.querySelector('#raw-material .section-header h2');
  if (el) el.textContent = dict['raw.title'];
  el = document.querySelector('#raw-material .section-header p');
  if (el) el.textContent = dict['raw.subtitle'];
  el = document.querySelector('#products .section-header h2');
  if (el) el.textContent = dict['products.title'];
  el = document.querySelector('#products .section-header p');
  if (el) el.textContent = dict['products.subtitle'];
  el = document.querySelector('#production .section-header h2');
  if (el) el.textContent = dict['prod.title'];
  el = document.querySelector('#production .section-header p');
  if (el) el.textContent = dict['prod.subtitle'];
  el = document.querySelector('#history .section-header h2');
  if (el) el.textContent = dict['history.title'];
  el = document.querySelector('#history .section-header p');
  if (el) el.textContent = dict['history.subtitle'];
  el = document.querySelector('#contact .section-header h2');
  if (el) el.textContent = dict['contact.title'];
  el = document.querySelector('#contact .section-header p');
  if (el) el.textContent = dict['contact.subtitle'];

  // Honors & Culture section headers
  var allSectionH2s = document.querySelectorAll('#about .section-header h2');
  allSectionH2s.forEach(function(h2) {
    if (h2.textContent.indexOf('荣誉') >= 0 || h2.textContent.indexOf('Honors') >= 0) h2.textContent = dict['honors.title'];
    if (h2.textContent.indexOf('文化') >= 0 || h2.textContent.indexOf('Culture') >= 0) h2.textContent = dict['culture.title'];
  });
  var allSectionPs = document.querySelectorAll('#about .section-header p');
  allSectionPs.forEach(function(p) {
    if (p.textContent.indexOf('100余项') >= 0 || p.textContent.indexOf('100+') >= 0) p.textContent = dict['honors.subtitle'];
  });

  // === ABOUT SECTION ===
  var badge = document.querySelector('.about-img-badge');
  if (badge) badge.textContent = dict['about.badge'];
  var aboutText = document.querySelectorAll('.about-text h3');
  aboutText.forEach(function(h) { h.textContent = dict['about.heading']; });
  var aboutPs = document.querySelectorAll('.about-text p');
  if (aboutPs[0]) aboutPs[0].innerHTML = dict['about.desc1'];
  if (aboutPs[1]) aboutPs[1].innerHTML = dict['about.desc2'];

  // === STAT LABELS ===
  var statLabels = document.querySelectorAll('.stat-card .label');
  var slKeys = ['about.stat1.label','about.stat2.label','about.stat3.label','about.stat4.label'];
  statLabels.forEach(function(l, i) { if (i < slKeys.length) l.textContent = dict[slKeys[i]]; });

  // === CULTURE CARDS ===
  var cultureCards = document.querySelectorAll('.culture-card h4');
  var cKeys = ['culture.goal','culture.value','culture.dev','culture.spirit','culture.brand'];
  var culturePs = document.querySelectorAll('.culture-card p');
  var cpKeys = ['culture.goal.desc','culture.value.desc','culture.dev.desc','culture.spirit.desc','culture.brand.desc'];
  cultureCards.forEach(function(c, i) { if (i < cKeys.length) c.textContent = dict[cKeys[i]]; });
  culturePs.forEach(function(p, i) { if (i < cpKeys.length) p.innerHTML = dict[cpKeys[i]]; });

  // === HONORS ===
  var honorCards = document.querySelectorAll('.honor-card');
  honorCards.forEach(function(card, i) {
    var h5 = card.querySelector('h5');
    var yr = card.querySelector('.year');
    if (h5 && dict['honors.'+(i+1)]) h5.innerHTML = dict['honors.'+(i+1)].replace(/\\n/g,'<br>');
    if (yr && dict['honors.'+(i+1)+'.year']) yr.textContent = dict['honors.'+(i+1)+'.year'];
  });

  // === PRODUCT TABS ===
  var tabs = document.querySelectorAll('.product-tab');
  var tKeys = ['products.tab.all','products.tab.dry','products.tab.beer','products.tab.puree','products.tab.wine','products.tab.other'];
  tabs.forEach(function(t, i) { if (i < tKeys.length) t.textContent = dict[tKeys[i]]; });

  // === PRODUCT CARDS (names, types, descriptions, prices) ===
  var prodData = PRODUCT_I18N[lang];
  var cards = document.querySelectorAll('#productGrid .product-card');
  cards.forEach(function(card, i) {
    if (i < prodData.length) {
      var pd = prodData[i];
      var h4 = card.querySelector('h4'); if (h4) h4.textContent = pd.name;
      var type = card.querySelector('.p-type'); if (type) type.textContent = pd.type;
      var desc = card.querySelector('.p-desc'); if (desc) desc.textContent = pd.desc;
      var price = card.querySelector('.p-price');
      if (price) {
        if (pd.specs['市场售价']) price.textContent = pd.specs['市场售价'];
        else if (pd.specs['Price']) price.textContent = pd.specs['Price'];
        else price.textContent = 'Enterprise Custom';
      }
    }
  });

  // === RAW MATERIAL ===
  var rawCard = document.querySelector('#raw-material .product-card');
  if (rawCard) {
    var rd = RAW_I18N[lang];
    var rh4 = rawCard.querySelector('h4'); if (rh4) rh4.textContent = rd.name;
    var rt = rawCard.querySelector('.p-type'); if (rt) rt.textContent = rd.type;
    var rd2 = rawCard.querySelector('.p-desc'); if (rd2) rd2.textContent = rd.desc;
  }

  // === PRODUCTION ===
  var prodH3 = document.querySelector('#production h3');
  if (prodH3) prodH3.textContent = dict['prod.heading'];
  var pp = document.querySelectorAll('#production .strength-grid p');
  if (pp[0]) pp[0].innerHTML = dict['prod.desc1'];
  if (pp[1]) pp[1].innerHTML = dict['prod.desc2'];
  var plines = document.querySelectorAll('.pline-card h5');
  var plKeys = ['prod.line1','prod.line2','prod.line3','prod.line4','prod.line5','prod.line6'];
  plines.forEach(function(p, i) { if (i < plKeys.length) p.textContent = dict[plKeys[i]]; });
  var exhH3 = document.querySelector('.exhibition-content h3');
  if (exhH3) exhH3.textContent = dict['prod.exhibition'];
  var exhLis = document.querySelectorAll('.exhibition-content ul li');
  var exhKeys = ['prod.exh1','prod.exh2','prod.exh3','prod.exh4'];
  exhLis.forEach(function(li, i) {
    if (i < exhKeys.length) {
      var strong = li.querySelector('strong');
      if (strong) {
        var colonIdx = dict[exhKeys[i]].indexOf(':');
        if (colonIdx < 0) colonIdx = dict[exhKeys[i]].indexOf('：');
        if (colonIdx > 0) {
          strong.textContent = dict[exhKeys[i]].substring(0, colonIdx + 1);
          li.childNodes[li.childNodes.length-1].textContent = dict[exhKeys[i]].substring(colonIdx + 1);
        } else {
          li.innerHTML = '<i class="fa-solid fa-check-circle"></i> ' + dict[exhKeys[i]];
        }
      } else {
        li.innerHTML = '<i class="fa-solid fa-check-circle"></i> ' + dict[exhKeys[i]];
      }
    }
  });

  // === HISTORY ===
  var tItems = document.querySelectorAll('.timeline-content');
  var tKeys = ['history.1','history.2','history.3','history.4','history.5','history.6'];
  tItems.forEach(function(item, i) {
    if (i < tKeys.length) {
      var year = item.querySelector('.year'); if (year) year.textContent = dict[tKeys[i]+'.year'];
      var h4 = item.querySelector('h4'); if (h4) h4.textContent = dict[tKeys[i]+'.title'];
      var p = item.querySelector('p'); if (p) p.textContent = dict[tKeys[i]+'.desc'];
    }
  });

  // === CONTACT ===
  var conH3 = document.querySelector('.contact-info h3');
  if (conH3) conH3.textContent = dict['contact.heading'];
  var cItems = document.querySelectorAll('.contact-item .ci-text');
  var ciKeys = [
    {h:'contact.phone',p:'contact.phone.val'},
    {h:'contact.addr',p:'contact.addr.val'},
    {h:'contact.company',p:'contact.company.val'},
    {h:'contact.mode',p:'contact.mode.val'}
  ];
  cItems.forEach(function(ci, i) {
    if (i < ciKeys.length) {
      var h5 = ci.querySelector('h5'); if (h5) h5.textContent = dict[ciKeys[i].h];
      var p = ci.querySelector('p'); if (p) p.textContent = dict[ciKeys[i].p];
    }
  });
  var formH3 = document.querySelector('.contact-form h3');
  if (formH3) formH3.textContent = dict['contact.form.title'];
  var formLabels = document.querySelectorAll('.contact-form label');
  var flKeys = ['contact.form.name','contact.form.phone','contact.form.type','contact.form.msg'];
  formLabels.forEach(function(l, i) {
    if (i < flKeys.length) {
      var starHtml = l.querySelector('span') ? ' <span style="color:var(--orange);">*</span>' : '';
      l.innerHTML = dict[flKeys[i]] + starHtml;
    }
  });
  var sel = document.getElementById('formType');
  if (sel) {
    sel.options[0].textContent = dict['contact.form.type'];
    var optKeys = ['contact.form.opt1','contact.form.opt2','contact.form.opt3'];
    for (var oi = 1; oi <= 3 && oi < sel.options.length; oi++) sel.options[oi].textContent = dict[optKeys[oi-1]];
  }
  var fMsg = document.getElementById('formMsg');
  if (fMsg) fMsg.placeholder = dict['contact.form.msg'];
  var fSub = document.querySelector('.form-submit');
  if (fSub) {
    var icon = fSub.querySelector('i');
    var iHtml = icon ? icon.outerHTML + ' ' : '';
    fSub.innerHTML = iHtml + dict['contact.form.submit'];
  }
  var fNote = document.querySelector('.form-note');
  if (fNote) fNote.textContent = dict['contact.form.note'];
  var partners = document.querySelector('.partners h3');
  if (partners) partners.textContent = dict['contact.partners'];

  // === FOOTER ===
  var fh3 = document.querySelector('.footer-brand h3');
  if (fh3) fh3.textContent = dict['footer.company'];
  var feng = document.querySelector('.footer-brand .f-eng');
  if (feng) feng.textContent = dict['footer.eng'];
  var fp = document.querySelector('.footer-brand p:last-of-type');
  if (fp) fp.textContent = dict['footer.desc'];
  var fcols = document.querySelectorAll('.footer-col h4');
  if (fcols[0]) fcols[0].textContent = dict['footer.products'];
  if (fcols[1]) fcols[1].textContent = dict['footer.links'];
  var fcopy = document.querySelector('.footer-bottom span');
  if (fcopy) fcopy.textContent = dict['footer.copy'];
  var footerLinks = document.querySelectorAll('.footer-col ul li a');
  var flTexts = ['Dried Goji Series','Craft Beer Series','Goji Puree Series','Goji Liquor Series','Goji Coffee'];
  var flTextsCN = ['枸杞干果系列','精酿啤酒系列','枸杞原浆系列','枸杞酒系列','枸杞咖啡'];
  var fqlTexts = ['About Us','Production','Milestones','Contact Us'];
  var fqlTextsCN = ['企业简介','生产实力','发展历程','联系我们'];
  footerLinks.forEach(function(a, i) {
    if (i < 5) a.textContent = lang === 'en' ? flTexts[i] : flTextsCN[i];
    else a.textContent = lang === 'en' ? fqlTexts[i-5] : fqlTextsCN[i-5];
  });

  // === MODAL CTA ===
  var mcta = document.querySelector('.modal-body .m-cta .btn');
  if (mcta) {
    var mi = mcta.querySelector('i');
    mcta.innerHTML = (mi ? mi.outerHTML + ' ' : '') + dict['modal.consult'];
  }

  // Store for modal
  window._currentProductData = PRODUCT_I18N[lang];
  window._currentRawData = RAW_I18N[lang];

  // Update modal open function
  window._origOpenModal = function(index) {
    var products = PRODUCT_I18N[lang];
    var raw = RAW_I18N[lang];
    var data = index === -1 ? raw : products[index];
    var overlay = document.getElementById('modalOverlay');
    if (!overlay) return;
    document.getElementById('modalImg').src = data.img || (index >= 0 ? products[index].img : raw.img);
    document.getElementById('modalType').textContent = data.type;
    document.getElementById('modalName').textContent = data.name;
    document.getElementById('modalDesc').textContent = data.desc;
    var specsHTML = '';
    for (var k in data.specs) {
      specsHTML += '<div class="m-spec"><div class="val">' + data.specs[k] + '</div><div class="lbl">' + k + '</div></div>';
    }
    document.getElementById('modalSpecs').innerHTML = specsHTML;
    var price = data.specs['市场售价'] || data.specs['Price'] || 'Custom';
    document.getElementById('modalPrice').textContent = price;
    overlay.classList.add('active');
    document.body.style.overflow = 'hidden';
  };
  openModal = window._origOpenModal;
}
'''

# Find and replace the applyLanguage function
start_marker = 'function applyLanguage(lang) {'
end_marker = '// Initialize on page load'

start = html.find(start_marker)
end = html.find(end_marker)

if start > 0 and end > start:
    html = html[:start] + new_func + '\n\n' + html[end:]
    print('Replaced applyLanguage function')
    print(f'New function length: {len(new_func)}')
else:
    print(f'NOT FOUND: start={start}, end={end}')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print('Done!')
