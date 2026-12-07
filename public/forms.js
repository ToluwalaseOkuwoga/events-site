// Sends the site's forms straight to info@whataboutisms.org through Web3Forms (free plan).
// If the service can't be reached, it falls back to opening the visitor's email app.
(function () {
  var KEY = "19d641a7-d7ba-4c64-9031-693919c02660";
  var TO = "info@whataboutisms.org";

  function status(form, text, ok) {
    var p = form.parentNode.querySelector(".form-status[data-for='" + form.id + "']");
    if (!p) {
      p = document.createElement("p");
      p.className = "form-status";
      p.setAttribute("data-for", form.id);
      p.setAttribute("role", "status");
      form.insertAdjacentElement("afterend", p);
    }
    p.textContent = text;
    p.classList.toggle("is-error", ok === false);
  }

  // fields: { "Label": "value", ... } in the order they should appear in the email.
  window.waiSend = function (form, subject, fields, replyto, thanks) {
    var hp = form.querySelector('input[name="botcheck"]');
    if (hp && hp.checked) { form.reset(); status(form, thanks, true); return; } // a bot filled the hidden box
    var btn = form.querySelector('button[type="submit"]');
    var label = btn ? btn.textContent : "";
    if (btn) { btn.disabled = true; btn.textContent = "Sending…"; }
    status(form, "", true);

    var data = { access_key: KEY, subject: subject, from_name: "Whataboutisms website" };
    if (replyto) data.replyto = replyto;
    Object.keys(fields).forEach(function (k) { data[k] = fields[k] || "—"; });

    fetch("https://api.web3forms.com/submit", {
      method: "POST",
      headers: { "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify(data)
    })
      .then(function (r) { return r.json(); })
      .then(function (res) {
        if (!res.success) throw new Error(res.message || "failed");
        form.reset();
        status(form, thanks, true);
      })
      .catch(function () {
        var NL = String.fromCharCode(10);
        var body = Object.keys(fields).map(function (k) { return k + ": " + (fields[k] || ""); }).join(NL);
        status(form, "That didn't send. We've opened your email app instead, or write to " + TO + ".", false);
        window.location.href = "mailto:" + TO + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
      })
      .finally(function () { if (btn) { btn.disabled = false; btn.textContent = label; } });
  };
})();
