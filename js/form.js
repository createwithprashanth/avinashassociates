/* ============================================================
   M AVINASH & ASSOCIATES — js/form.js
   Contact form validation and submit handling
   ============================================================ */

'use strict';

(function initForm() {
  const WHATSAPP_NUMBER = '919100130773';
  const FIRM_EMAIL      = 'avinashca153@gmail.com';

  const form       = $('#contactForm');
  const submitBtn  = $('#submitBtn');
  const successDiv = $('#formSuccess');
  if (!form) return;

  const fields = {
    'f-name':    { validate: v => v.trim().length >= 2,                         msg: 'Please enter your full name (at least 2 characters).' },
    'f-email':   { validate: v => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v.trim()), msg: 'Please enter a valid email address.' },
    'f-phone':   { validate: v => /^[\+]?[\d\s\-\(\)]{8,15}$/.test(v.trim()),  msg: 'Please enter a valid phone number.' },
    'f-service': { validate: v => v !== '',                                      msg: 'Please select a service.' }
  };

  function showError(fieldId, msg) {
    const input = $('#' + fieldId);
    const err   = $('#err-' + fieldId.replace('f-', ''));
    if (!input || !err) return;
    input.classList.add('error');
    err.textContent = msg;
    err.classList.add('show');
  }

  function clearError(fieldId) {
    const input = $('#' + fieldId);
    const err   = $('#err-' + fieldId.replace('f-', ''));
    if (!input || !err) return;
    input.classList.remove('error');
    err.textContent = '';
    err.classList.remove('show');
  }

  function validateField(fieldId) {
    const def   = fields[fieldId];
    const input = $('#' + fieldId);
    if (!def || !input) return true;
    if (def.validate(input.value)) { clearError(fieldId); return true; }
    showError(fieldId, def.msg);
    return false;
  }

  /* Blur + live validation */
  Object.keys(fields).forEach(id => {
    const input = $('#' + id);
    if (!input) return;
    input.addEventListener('blur', () => validateField(id));
    input.addEventListener('input', () => { if (input.classList.contains('error')) validateField(id); });
  });

  function setLoading(on) {
    submitBtn.disabled = on;
    const btnText    = submitBtn.querySelector('.btn-submit-text');
    const btnLoading = submitBtn.querySelector('.btn-submit-loading');
    if (btnText)    btnText.style.display    = on ? 'none' : '';
    if (btnLoading) btnLoading.style.display = on ? 'flex' : 'none';
  }

  const COPY = {
    sent: {
      title: 'Message sent',
      lines: ['Our CA will contact you the same working day (Mon–Sat, 11 AM – 5:30 PM IST).', 'For anything urgent, WhatsApp us.'],
      wa: 'Chat on WhatsApp'
    },
    whatsapp: {
      title: 'Almost done — tap Send in WhatsApp',
      lines: ['We\'ve opened WhatsApp with your details filled in. Press Send there and our CA will reply shortly.', 'WhatsApp didn\'t open? Use the button below, or email us instead.'],
      wa: 'Open WhatsApp again'
    },
    failed: {
      title: 'We couldn\'t send that — please use WhatsApp',
      lines: ['Something went wrong sending your message. Your details are ready to send on WhatsApp or by email.'],
      wa: 'Send on WhatsApp'
    }
  };

  function showSuccess(mode, waUrl, mailUrl) {
    const c = COPY[mode];
    if (!successDiv) return;
    const title = successDiv.querySelector('.success-title');
    const txts  = successDiv.querySelectorAll('.success-txt');
    const waBtn = successDiv.querySelector('.success-wa');
    if (title) title.textContent = c.title;
    txts.forEach((p, i) => { p.textContent = c.lines[i] || ''; p.style.display = c.lines[i] ? '' : 'none'; });
    if (waBtn) {
      waBtn.href = waUrl;
      const label = [...waBtn.childNodes].reverse().find(n => n.nodeType === 3 && n.textContent.trim());
      if (label) label.textContent = ' ' + c.wa;
    }
    let mail = successDiv.querySelector('.success-mail');
    if (!mail) {
      mail = document.createElement('a');
      mail.className = 'success-mail';
      successDiv.appendChild(mail);
    }
    mail.href = mailUrl;
    mail.textContent = 'Or email ' + FIRM_EMAIL;
    form.style.display = 'none';
    successDiv.style.display = 'block';
  }

  /* Submit */
  form.addEventListener('submit', e => {
    e.preventDefault();

    const allValid = Object.keys(fields).map(validateField).every(Boolean);

    if (!allValid) {
      form.classList.add('shake');
      setTimeout(() => form.classList.remove('shake'), 500);
      const firstErr = form.querySelector('.f-input.error');
      if (firstErr) firstErr.focus();
      return;
    }

    const data = {
      name:    $('#f-name').value.trim(),
      email:   $('#f-email').value.trim(),
      phone:   $('#f-phone').value.trim(),
      service: $('#f-service').selectedOptions[0].textContent.trim(),
      message: ($('#f-msg') ? $('#f-msg').value.trim() : '')
    };

    const summary =
      'Hi, I would like a free consultation.\n\n' +
      'Name: ' + data.name + '\n' +
      'Phone: ' + data.phone + '\n' +
      'Email: ' + data.email + '\n' +
      'Service: ' + data.service +
      (data.message ? '\n\n' + data.message : '');

    const waUrl   = 'https://wa.me/' + WHATSAPP_NUMBER + '?text=' + encodeURIComponent(summary);
    const mailUrl = 'mailto:' + FIRM_EMAIL +
      '?subject=' + encodeURIComponent('Consultation request — ' + data.service) +
      '&body=' + encodeURIComponent(summary);

    /* Email delivery via Web3Forms when a key is configured on the form
       (data-web3forms-key="..."); otherwise hand the enquiry to WhatsApp. */
    if (window.maaTrack) window.maaTrack('generate_lead', { service: data.service });

    const key = form.dataset.web3formsKey;
    if (key) {
      setLoading(true);
      fetch('https://api.web3forms.com/submit', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({
          access_key: key,
          subject: 'Website enquiry — ' + data.service + ' — ' + data.name,
          from_name: 'www.avinashassociates.com',
          replyto: data.email,
          botcheck: form.querySelector('[name="botcheck"]') ? form.querySelector('[name="botcheck"]').checked : false,
          ...data
        })
      })
        .then(r => r.json())
        .then(res => {
          if (!res.success) throw new Error(res.message || 'Submission failed');
          showSuccess('sent', waUrl, mailUrl);
        })
        .catch(() => showSuccess('failed', waUrl, mailUrl))
        .finally(() => setLoading(false));
      return;
    }

    /* No email backend yet: open WhatsApp with the enquiry typed out.
       window.open must run synchronously inside the submit handler, or
       browsers block it as a pop-up. */
    window.open(waUrl, '_blank', 'noopener');
    showSuccess('whatsapp', waUrl, mailUrl);
  });
})();
