"""Request a Callback and Opening Updates forms (Genevieve round 5, item 7).

Front end only: nothing is submitted anywhere. Both forms use onsubmit="return false" so that, even
without JavaScript, no data ends up in a URL. main.js validates and shows a "coming soon, please call
us" message. No medical-history field on either form. No response-time promise.
"""

PHONE_LINK = '<a href="tel:+13692220979">(369) 222-0979</a>'
TIMES = ["Morning", "Afternoon", "No preference"]


def _opts(values):
    return "".join(f'<option value="{v}">{v}</option>' for v in values)


def request_forms(services, status_of):
    """services: [(key, name)] in site order."""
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
