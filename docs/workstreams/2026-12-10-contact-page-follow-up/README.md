# Primal Contact-page follow-up

**Date:** December 9, 2026 local / December 10 UTC. **Owner:** Nicolas Cartin Reyes, Lead Dev. **Status:** Frontend fixes prepared and preview-tested; live deployment pending approval. HubSpot Enterprise decision pending Lou and John.

The three frontend parts of Lou's request are ready in the existing unpublished theme `190343086179`. Both Contact forms passed desktop and mobile checks with intercepted submissions. The live theme `142304510051` is unchanged. No HubSpot loader, non-HubSpot collection, CRM owner setting or Formspree rule was changed.

[Contact-page preview](https://us.primalstrength.com/pages/contact?preview_theme_id=190343086179)

## Prepared frontend changes

The top Get in touch email is now `commercialsales@echelonfit.com` in preview. Both Support JavaScript error branches now direct the visitor to `primalsupport@echelonfit.com`. The Sales error destination remains `commercialsales@echelonfit.com`.

Both inline forms use the requested option values and labels: `Education (K-12)`, `Higher Education (Colleges)` and `YMCA & Non-profit`. Both also include `Other`. All other choices remain unchanged.

Only `templates/page.contact-us.json` was uploaded to preview. The patch changes exactly three JSON settings: the top contact email, Support popup HTML and Sales popup HTML. Existing Formspree endpoints remain `mdenkadn` for Support and `xdaqyvop` for Sales. Required-field validation, hidden source fields and form handlers are preserved. The preview upload used an explicit one-file allowlist and prevented deletion of other theme files.

## Preview verification

Fresh Shopify CLI reads matched the prepared preview template byte-for-byte and confirmed the live template still matches its pre-edit baseline. An independent source review verified only the requested differences and passed JavaScript syntax checks for all four inline scripts.

Browser QA checked the rendered Contact page at desktop 1280 px and mobile 390 px. It verified the preview theme ID, top email link, all requested option values and no horizontal page overflow. Empty required fields, missing segment and invalid email remained blocked.

For each form at each viewport, all four changed or added values were transmitted to the preserved endpoint in intercepted requests. HTTP and network errors displayed the correct form-specific email. The forms remained retryable, and mocked successful responses showed the success message. There were 24 intercepted requests and zero real submissions. These checks do not verify Formspree notification recipients, HubSpot receipt or CRM owner assignment.

## Routing and deployment boundaries

The existing native Formspree-to-HubSpot Contact actions remain enabled. HubSpot's current Starter plan locks access to the separate owner-assignment workflow. At user direction, a reply was sent directly to Lou and John asking them to confirm Enterprise before restoration work. The [routing investigation](../2026-12-10-formspree-hubspot-routing/README.md) records the original emails, current settings and recovery question.

Formspree's current sales rules contain literal comma-separated keyword strings. Its documentation describes keyword-based matching but does not establish how those particular strings behave as option groups. It also says creating rules changes notification-delivery behavior. No backend matching or notification test was performed. Dropdown payload compatibility therefore remains a separate backend acceptance item, not a reason to add a second HubSpot capture route. [1]

Live release has not been performed. Before release, re-read the current live template and merge only the three reviewed settings if it changed. Do not publish the older development theme or upload its unrelated files. Rollback consists of restoring only the prior live `page.contact-us.json` template, or reversing those settings against a fresh live copy if another change intervened.

## References

[1]: https://help.formspree.io/articles/advanced-features/form-rules "Official Formspree notification rules and keyword matching guidance"
