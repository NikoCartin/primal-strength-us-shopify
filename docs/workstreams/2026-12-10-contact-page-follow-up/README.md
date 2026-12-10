# Primal Contact-page follow-up

**Date:** December 9, 2026 local / December 10 UTC. **Owner:** Nicolas Cartin Reyes, Lead Dev. **Status:** Frontend fixes live and desktop/mobile-tested. HubSpot Enterprise decision and backend acceptance pending. Tracker P341 remains In progress for those remaining items.

The three frontend parts of Lou's request were deployed to live theme `142304510051` at 01:53:03 UTC on December 10, following explicit user approval. Both Contact forms passed live desktop and mobile checks with intercepted submissions. Only the reviewed Contact template was uploaded. No HubSpot loader, non-HubSpot collection, CRM owner setting or Formspree rule was changed.

[Live Contact page](https://us.primalstrength.com/pages/contact) | [Original tested preview](https://us.primalstrength.com/pages/contact?preview_theme_id=190343086179) | [Tracker P341](https://docs.google.com/spreadsheets/d/1G6y-j6zifFepKyy4PQ7irN9DoKcS_Nxto9_xKoEAyPU/edit#gid=493767023&range=A369:J369)

## Deployed frontend changes

The top Get in touch email is now `commercialsales@echelonfit.com`. Both Support JavaScript error branches now direct the visitor to `primalsupport@echelonfit.com`. The Sales error destination remains `commercialsales@echelonfit.com`.

Both inline forms use the requested option values and labels: `Education (K-12)`, `Higher Education (Colleges)` and `YMCA & Non-profit`. Both also include `Other`. All other choices remain unchanged.

Only `templates/page.contact-us.json` was uploaded to preview. The patch changes exactly three JSON settings: the top contact email, Support popup HTML and Sales popup HTML. Existing Formspree endpoints remain `mdenkadn` for Support and `xdaqyvop` for Sales. Required-field validation, hidden source fields and form handlers are preserved. The preview upload used an explicit one-file allowlist and prevented deletion of other theme files.

## Preview verification

Fresh Shopify CLI reads matched the prepared preview template byte-for-byte and confirmed the live template still matches its pre-edit baseline. An independent source review verified only the requested differences and passed JavaScript syntax checks for all four inline scripts.

Browser QA checked the rendered Contact page at desktop 1280 px and mobile 390 px. It verified the preview theme ID, top email link, all requested option values and no horizontal page overflow. Empty required fields, missing segment and invalid email remained blocked.

For each form at each viewport, all four changed or added values were transmitted to the preserved endpoint in intercepted requests. HTTP and network errors displayed the correct form-specific email. The forms remained retryable, and mocked successful responses showed the success message. There were 24 intercepted requests and zero real submissions. These checks do not verify Formspree notification recipients, HubSpot receipt or CRM owner assignment.

## Live release and follow-up

A fresh live template was pulled immediately before release. The guarded merge confirmed the three reviewed settings had not changed and preserved every unrelated setting. The one-file push used `--allow-live`, `--only templates/page.contact-us.json` and `--nodelete`. The existing live theme stayed published; the development theme was not published. Shopify returned success with no issues.

Fresh live readback matched the merged release byte-for-byte. Independent source review found exactly the three allowlisted setting changes, matching the reviewed preview, and passed inline JavaScript syntax checks. Live desktop 1280 px and mobile 390 px acceptance passed for both forms, including the top email, dropdown payloads, required validation, preserved endpoints, both error paths, retry and mocked success. Live QA used another 24 intercepted requests and zero real submissions. [Live acceptance evidence](contact-live-qa.json) and [independent release review](live-independent-source-review.json) are saved with this record.

The authorized concise follow-up was sent directly to Lou and John in the existing Contact-page thread at 01:55 UTC. It linked the live page, listed the three completed frontend corrections, distinguished frontend tests from actual backend delivery, and asked them to confirm Enterprise before owner-workflow restoration. Gmail message `1a25da9522c8c078`, thread `1a25d655f40e1948`. [Sent follow-up](https://mail.google.com/mail/?authuser=ncartinreyes%40echelonfit.com#all/1a25da9522c8c078).

At subsequent user approval, a seven-day reply watch was enabled on this exact thread at 02:02 UTC. It summarizes replies in the current task and does not send emails or follow-ups. Trigger `oLWaVrMJpSnLfut3ZyjBzz` expires December 17 at 01:55:07 UTC. No store or routing changes are authorized by the watch itself.

## Routing and deployment boundaries

The existing native Formspree-to-HubSpot Contact actions remain enabled. HubSpot's current Starter plan locks access to the separate owner-assignment workflow. At user direction, a reply was sent directly to Lou and John asking them to confirm Enterprise before restoration work. The [routing investigation](../2026-12-10-formspree-hubspot-routing/README.md) records the original emails, current settings and recovery question.

Formspree's current sales rules contain literal comma-separated keyword strings. Its documentation describes keyword-based matching but does not establish how those particular strings behave as option groups. It also says creating rules changes notification-delivery behavior. No backend matching or notification test was performed. Dropdown payload compatibility therefore remains a separate backend acceptance item, not a reason to add a second HubSpot capture route. [1]

Actual Formspree email delivery and HubSpot receipt require controlled backend testing. Owner-workflow restoration awaits Lou and John's Enterprise decision and provider recovery confirmation. Rollback consists of restoring only the saved pre-release live `page.contact-us.json` template, or reversing those three settings against a fresh live copy if another change intervened. Do not publish the older development theme or upload its unrelated files.

## References

[1]: https://help.formspree.io/articles/advanced-features/form-rules "Official Formspree notification rules and keyword matching guidance"
