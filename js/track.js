/* ============================================================
   M AVINASH & ASSOCIATES — js/track.js
   Counts the clicks that turn into enquiries: WhatsApp, Call,
   Email and the contact form. Sends each one to Vercel Analytics
   (custom events need a Vercel Pro plan; ignored otherwise) and,
   once GA_ID is filled in, to Google Analytics 4.
   ============================================================ */

(function () {
  'use strict';

  /* Google Analytics 4 measurement ID, e.g. 'G-ABC123XYZ'.
     Empty = Google Analytics is not loaded at all. */
  var GA_ID = '';

  if (GA_ID) {
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
    document.head.appendChild(s);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('js', new Date());
    window.gtag('config', GA_ID, { anonymize_ip: true });
  }

  function track(name, data) {
    data = data || {};
    data.page = location.pathname;
    try { if (window.va) window.va('event', { name: name, data: data }); } catch (e) {}
    try { if (window.gtag) window.gtag('event', name, data); } catch (e) {}
  }
  window.maaTrack = track;

  /* Where on the page the link sits, so reports can tell the
     header button from the floating button from the footer. */
  function placeOf(el) {
    if (el.closest('.sp-float-wa, .wa-float, [class*="float"]')) return 'floating';
    if (el.closest('header, nav, .top-bar, .topbar')) return 'header';
    if (el.closest('footer')) return 'footer';
    if (el.closest('#contact, .contact, address')) return 'contact';
    return 'body';
  }

  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a) return;
    var href = a.getAttribute('href') || '';
    var where = { placement: placeOf(a) };
    if (/wa\.me|whatsapp\.com/i.test(href)) track('whatsapp_click', where);
    else if (/^tel:/i.test(href)) track('phone_call_click', where);
    else if (/^mailto:/i.test(href)) track('email_click', where);
    else if (/google\.[a-z.]+\/maps|maps\.app\.goo\.gl|g\.page/i.test(href)) track('directions_click', where);
  }, true);
})();
