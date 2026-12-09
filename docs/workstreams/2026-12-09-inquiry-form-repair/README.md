# Primal US inquiry form repair, December 9, 2026

**Author:** Nicolas Cartin Reyes, Lead Dev

The gym-planning consultation form is restored on the live Primal US storefront. The urgent routing repair was uploaded at 17:27 UTC. The wider inquiry-form repair was uploaded at 17:46 UTC. Both releases targeted the existing live theme `142304510051`; no development theme was published.

## Why the gym-planning form stopped opening

The Formspree implementation was still present. The hero button opened a legacy popup whose configured form HTML was blank. Three other consultation buttons referenced generated section IDs from a different template namespace. The finance inquiry button had the same stale-ID problem. Those targets did not match the actual rendered gym-design and leasing modals.

The repair disables the empty gym-planning popup and points the consultation buttons to the existing gym-design form through `gym-design-popup`. The separate finance target is `gym-planning-leasing-popup`. Both retain their existing Formspree destination. Shared generated-section targets now resolve against the current template namespace, including the FAQ's direct trigger. Prefixed block-based IDs are preserved rather than rewritten.

This identifies the configuration failure. The available theme history does not establish who introduced it or when.

## Other repaired inquiry forms

Gym-design, leasing and inline contact sales/support handlers now enforce their required fields before sending. Native validation is enabled where `novalidate` previously bypassed it. Phone inputs accept ordinary international and US formatting. Required Market Segment uses the existing 18 choices.

Blank configured inquiry popups now receive a validated Formspree fallback instead of opening without fields. This covers the leasing hero and aftercare report, support and sales popups. The inline text/image popup ID now matches its trigger. The hero render loop reads each slide's own settings. Media banners with a blank inline form are no longer suppressed, covering configured case-study and PXD inquiry banners.

Both published FIBO lead/trade pages used legacy HubSpot embed scripts that were corrupted by the page renderer's inserted line-break tags. These two pages now render the validated Formspree inquiry format. Their stored page content is unchanged for rollback.

Product bulk and request-quote branches now use Formspree rather than the native Shopify contact fallback. They require name, email, phone, company/gym name, quantity and Market Segment. Product title, selected SKU, variant ID, source and page URL are retained. The existing custom quote branch keeps its destination and gains required-field and duplicate-submission guards. HTTP and network failures retain inputs and allow retry.

The leasing confirmation now sits outside the form so hiding submitted fields does not hide the success message. Generic gym-design success handling tolerates absent analytics functions and a missing section ancestor, preventing accepted submissions from being displayed as errors.

## Submission destinations and unchanged functions

General sales, gym-design and leasing use Formspree `xdaqyvop`. Support/report inquiries use `mdenkadn`. The existing generic gym-design branch retains `xjvleyzq`. Product quote inquiries use the existing PDP destination `xrendkpy`.

The disabled exit-intent capture remains disabled. Its separate `xgeqonll` destination was not changed. The orphaned sales-contact snippet was not given a new public route. Nonblank configured embeds and product override branches are preserved. Active product template overrides inspected for this repair were blank.

Account authentication, native search/localization, cart, checkout, memberships, financing integrations, prices and inventory were not rerouted or modified. No Formspree dashboard automation or recipient settings were changed.

## Verification and release evidence

Seven standalone form sources and the two inline contact forms were reviewed. The public source inventory covered 174 page/blog-index URLs. Initial HTTP rate limiting affected 72 URLs; a throttled browser follow-up inspected those and the previously identified failures with no remaining fetch blocks. This inventory is not a claim that every product and article URL received an individual browser test.

Development QA used the copied theme `190343086179`. The consolidated result contains 28 successful page/viewport checks across 14 URLs at desktop 1280 px and mobile 390 px. It includes 40 popup trigger checks and 46 AJAX form cases. The checks cover empty required fields, missing Market Segment, invalid email, formatted phone acceptance, payload fields, HTTP/network retry and visible mocked success. One product-page navigation timed out and passed on its focused recheck. Bulk and custom quote branches also passed isolated rendering and mocked-submission tests.

Post-deployment QA passed 12 desktop/mobile page checks on the live theme across gym planning, leasing, contact, aftercare, FAQ and the representative product page. It verified the live theme ID before testing. The [live QA evidence](live-qa.json) records the checks.

All Formspree requests in submission QA were intercepted or mocked. No real test lead was sent, and backend receipt, downstream CRM delivery and email notification delivery were not verified by these tests. This distinction applies to both preview and post-deployment QA.

A fresh production comparison passed before release. Independent Shopify CLI readback matched all 20 allowlisted release files byte-for-byte. The manifest records exact pre-release and deployed SHA256 hashes. The first three routing files already contained the urgent repair at the time of the wider comparison.

The regression scripts in this directory are manual checks, not scheduled automation. `test-inquiry-forms.py` requires Python Playwright, Chromium at `/usr/bin/chromium`, and a theme ID. All its Formspree submissions are intercepted. The public inventory is GET-only; use low concurrency to avoid storefront rate limiting.

## Deployment scope and rollback

The [release manifest](release-manifest.json) lists the complete allowlist. It includes two new reusable snippets, `primal-inquiry-form.liquid` and `primal-product-inquiry-form.liquid`, plus the scoped existing Liquid and JSON edits. The [Liquid patch](inquiry-forms-liquid.patch) records source changes without publishing full theme JSON configuration. Private baseline copies and both edited JSON files are retained in the operational workspace.

Rollback must restore only these files from the matching pre-release baseline. For the wider release, the baseline preserves the already-restored gym-planning routing. Reverting to the original full-theme snapshot would reintroduce that incident and should not be done to undo an unrelated follow-up issue. Roll back references before removing either new snippet. Do not publish an older development theme or overwrite unrelated live changes.

A concise follow-up was sent in the original consultation email thread at 17:42 UTC. It confirmed the gym-planning restoration and accurately stated that the wider checks were still underway at the time. No automatic reply monitoring or additional follow-up email was enabled.
