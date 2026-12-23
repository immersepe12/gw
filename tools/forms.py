"""Request a Callback and Opening Updates forms (Genevieve round 5, item 7).

Front end only: nothing is submitted anywhere. Both forms use onsubmit="return false" so that, even
without JavaScript, no data ends up in a URL. main.js validates and shows a "coming soon, please call
us" message. No medical-history field on either form. No response-time promise.
"""

PHONE_LINK = '<a href="tel:+13692220979">(369) 222-0979</a>'
PHONE_HREF = "tel:+13692220979"

# Pre-launch (Dec 2026): no form sends anywhere yet, so every form is hidden and replaced by a call
# button. Set True to bring the forms (and the "When Online Requests Open" block) back unchanged.
FORMS_ENABLED = False


def call_btn(label, track=""):
    t = f' data-track="{track}"' if track else ""
    return f'<a class="btn btn--primary" href="{PHONE_HREF}"{t}>{label}</a>'
TIMES = ["Morning", "Afternoon", "No preference"]


def _opts(values):
    return "".join(f'<option value="{v}">{v}</option>' for v in values)


def request_forms(services, status_of):
    """services: [(key, name)] in site order."""
    if not FORMS_ENABLED:
        return request_calls(services, status_of)
    available = [n if k != "physical-therapy" else "Adult Physical Therapy" for k, n in services if status_of(k) == "available"]
    planned = [n for k, n in services if status_of(k) != "available"]
    planned_boxes = "\n".join(
        f'''            <label class="check"><input type="checkbox" name="services" value="{n}"> {n}</label>''' for n in planned)
    return f'''
    <section class="section" aria-label="Request forms">
      <div class="container">
        <p class="form-msg" role="note"><strong>Online requests are coming soon.</strong> For now, please call {PHONE_LINK} to schedule or to join an opening list. These forms do not send your information yet.</p>
        <div class="forms-grid mt-8">
          <div id="callback">
            <h2>Request a Callback</h2>
            <p>For appointment questions about services accepting appointments now. Please do not include medical details.</p>
            <form class="gw-form" data-gw-form="callback" onsubmit="return false;" novalidate>
              <div class="field">
                <label for="cb-name">Name <span class="req" aria-hidden="true">*</span><span class="visually-hidden">(required)</span></label>
                <input type="text" id="cb-name" name="name" autocomplete="name" required>
              </div>
              <div class="field">
                <label for="cb-phone">Phone <span class="req" aria-hidden="true">*</span><span class="visually-hidden">(required)</span></label>
                <input type="tel" id="cb-phone" name="phone" autocomplete="tel" inputmode="tel" required>
              </div>
              <div class="field">
                <label for="cb-email">Email <span class="opt">(optional)</span></label>
                <input type="email" id="cb-email" name="email" autocomplete="email">
              </div>
              <div class="field">
                <label for="cb-service">Service interest</label>
                <select id="cb-service" name="service">
                  <option value="">Choose a service</option>{_opts(available + ["Not sure yet"])}
                </select>
              </div>
              <div class="field">
                <label for="cb-time">Preferred contact time <span class="opt">(optional)</span></label>
                <select id="cb-time" name="time"><option value="">Choose a time</option>{_opts(TIMES)}</select>
              </div>
              <label class="check"><input type="checkbox" name="consent" required> <span>I agree that Generations Wellness may contact me by phone, or by email if I gave one, about this request. <span class="req" aria-hidden="true">*</span><span class="visually-hidden">(required)</span></span></label>
              <p class="hint"><span class="req" aria-hidden="true">*</span> Required</p>
              <button type="submit" class="btn btn--primary">Request a Callback</button>
              <div class="form-msg" data-form-msg role="status" aria-live="polite" hidden></div>
            </form>
          </div>
          <div id="opening-updates">
            <h2>Receive Opening Updates</h2>
            <p>For services that are planned and not yet accepting appointments. Give a phone number or an email, or both.</p>
            <form class="gw-form" data-gw-form="opening" onsubmit="return false;" novalidate>
              <div class="field">
                <label for="ou-name">Name <span class="req" aria-hidden="true">*</span><span class="visually-hidden">(required)</span></label>
                <input type="text" id="ou-name" name="name" autocomplete="name" required>
              </div>
              <div class="field">
                <label for="ou-phone">Phone <span class="opt">(optional if you give an email)</span></label>
                <input type="tel" id="ou-phone" name="phone" autocomplete="tel" inputmode="tel" aria-describedby="ou-either">
              </div>
              <div class="field">
                <label for="ou-email">Email <span class="opt">(required if you leave phone blank)</span></label>
                <input type="email" id="ou-email" name="email" autocomplete="email" aria-describedby="ou-either">
              </div>
              <p class="hint" id="ou-either">We need at least one way to reach you: a phone number or an email.</p>
              <fieldset>
                <legend>Service interest <span class="opt">(choose any)</span></legend>
{planned_boxes}
              </fieldset>
              <div class="field">
                <label for="ou-time">Preferred contact time <span class="opt">(optional)</span></label>
                <select id="ou-time" name="time"><option value="">Choose a time</option>{_opts(TIMES)}</select>
              </div>
              <label class="check"><input type="checkbox" name="optin" required> <span>Yes, Generations Wellness may contact me with opening updates for the services I chose. <span class="req" aria-hidden="true">*</span><span class="visually-hidden">(required)</span></span></label>
              <p class="hint"><span class="req" aria-hidden="true">*</span> Required</p>
              <button type="submit" class="btn btn--primary">Receive Opening Updates</button>
              <div class="form-msg" data-form-msg role="status" aria-live="polite" hidden></div>
            </form>
          </div>
        </div>
      </div>
    </section>
'''


TBC = f'<span class="tbc">Call {PHONE_LINK} for details</span>'


def _tbc_list(items, cls="tbc-list"):
    return f'<ul class="{cls}">' + "".join(f"<li><strong>{i}</strong> {TBC}</li>" for i in items) + "</ul>"


def form_tbc():
    """Item 14: what happens after a form is sent. All unconfirmed, so all placeholders."""
    if not FORMS_ENABLED:
        return ""
    return f'''
    <section class="section section--card-bg"><div class="container">
        <div class="prose mt-8" id="form-handling">
          <h3>When Online Requests Open</h3>
          <p>These details will be confirmed before any form starts sending information:</p>
        </div>
        {_tbc_list(["Confirmation message you will see", "Response timeframe", "Primary recipient at the clinic", "Backup recipient"])}
      </div></section>'''


def referral_tbc():
    """Item 14: referral workflow fields, all to be confirmed."""
    if not FORMS_ENABLED:
        return (f'<p class="mt-6">Call {PHONE_LINK} to start a referral; our team will explain how to send '
                'records securely.</p>')
    return _tbc_list(["Referral contact", "Secure transmission method", "Acknowledgment timeframe",
                      "Follow-up on incomplete referrals"], "tbc-list mt-6")


def _price_table(caption, rows):
    trs = "".join(f'<tr><th scope="row">{r}</th><td>{TBC}</td></tr>' for r in rows)
    return (f'<div class="table-wrap"><table class="price-table"><caption>{caption}</caption>'
            f'<thead><tr><th scope="col">Item</th><th scope="col">Amount</th></tr></thead><tbody>{trs}</tbody></table></div>')


def pricing_tables(which):
    """Item 13: tables prepared, every amount To be confirmed. Assessment fees are their own rows."""
    if which == "hbot":
        return _price_table("HBOT self-pay pricing (call for current amounts)",
                            ["Physician assessment fee", "Single HBOT session", "HBOT session package"])
    return _price_table("Adult physical therapy self-pay pricing (call for current amounts)",
                        ["Initial evaluation (assessment) fee", "Follow-up treatment visit", "Re-evaluation fee"])


def circle_form(pillars):
    """Item 9: Join the GW Wellness Circle. Front end only, like the other forms. No medical history."""
    if not FORMS_ENABLED:
        return (f'\n            <p>Call {PHONE_LINK} and ask to join the GW Wellness Circle.</p>\n'
                f'            <p>{call_btn("Call to Join", "circle_call")}</p>')
    boxes = "\n".join(f'                <label class="check"><input type="checkbox" name="pillars" value="{s}"> {n}</label>'
                      for s, n in pillars)
    return f'''
            <form class="gw-form" data-gw-form="circle" onsubmit="return false;" novalidate>
              <div class="field">
                <label for="wc-name">Name <span class="req" aria-hidden="true">*</span><span class="visually-hidden">(required)</span></label>
                <input type="text" id="wc-name" name="name" autocomplete="name" required>
              </div>
              <div class="field">
                <label for="wc-email">Email <span class="opt">(or give a phone number)</span></label>
                <input type="email" id="wc-email" name="email" autocomplete="email" aria-describedby="wc-either">
              </div>
              <div class="field">
                <label for="wc-phone">Phone <span class="opt">(or give an email)</span></label>
                <input type="tel" id="wc-phone" name="phone" autocomplete="tel" inputmode="tel" aria-describedby="wc-either">
              </div>
              <p class="hint" id="wc-either">We need one way to reach you: an email or a phone number.</p>
              <div class="field">
                <label for="wc-zip">ZIP code <span class="opt">(optional)</span></label>
                <input type="text" id="wc-zip" name="zip" autocomplete="postal-code" inputmode="numeric" maxlength="10">
              </div>
              <fieldset>
                <legend>Pillars of interest <span class="opt">(choose any)</span></legend>
{boxes}
              </fieldset>
              <label class="check"><input type="checkbox" name="optin"> <span>Yes, send me updates from the GW Wellness Circle: Live the Nine and Nine Pillars education, community event invitations once events are scheduled, and news when new services open. <span class="opt">(optional)</span></span></label>
              <p class="hint">Please don't share health information here. <span class="req" aria-hidden="true">*</span> Required</p>
              <button type="submit" class="btn btn--primary">Join the GW Wellness Circle</button>
              <div class="form-msg" data-form-msg role="status" aria-live="polite" hidden></div>
            </form>'''


def request_calls(services, status_of):
    """Forms hidden: the /request/ page offers the two calls instead."""
    available = [n if k != "physical-therapy" else "adult physical therapy" for k, n in services if status_of(k) == "available"]
    planned = [n for k, n in services if status_of(k) != "available"]
    return f'''
    <section class="section" aria-label="Call to schedule or join the opening list">
      <div class="container">
        <div class="forms-grid">
          <div id="callback">
            <h2>Schedule an Appointment</h2>
            <p>{" and ".join(available).capitalize()} are accepting appointments now. Call our office to schedule; our team will tell you what to bring and what happens first.</p>
            <p>{call_btn("Call to Schedule", "request_call")}</p>
          </div>
          <div id="opening-updates">
            <h2>Join the Opening List</h2>
            <p>These services are planned and not yet accepting appointments: {", ".join(planned)}. Call and ask to be added to the opening list, and we will call you when appointments open.</p>
            <p>{call_btn("Call to Join", "opening_call")}</p>
          </div>
        </div>
        <p class="mt-8">Prefer to talk first? Call {PHONE_LINK}.</p>
      </div>
    </section>
'''
