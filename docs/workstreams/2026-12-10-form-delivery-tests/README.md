# Primal form delivery tests before Lou's HubSpot reply

**Checked:** December 10, 2026, 17:32-17:40 UTC. **Owner:** Nicolas Cartin Reyes, Lead Dev. **Tracker:** P341. **Status:** Contact capture verified; field mapping, attribution, duplicate safeguards and workflow acceptance remain open.

Four clearly labeled internal inquiries were submitted through the existing Primal US live forms at the user's request. All four created HubSpot Contacts. Sales and product-quote notifications show delivered to `commercialsales@echelonfit.com` in Formspree. This verifies capture and those notification paths, not completion of the requested owner-routing and separate sales Lead workflow.

No theme source, Formspree integration setting, CRM owner, subscription, cart, membership, financing, product data or shipping setting was changed. The test Contacts and Formspree submissions were retained. The email to Lou remains unsent at this checkpoint.

## Controlled submissions and receipts

Each inquiry used a unique reserved-domain test email and the marker `PRIMAL-QA-20261210-1730`. Messages explicitly stated that these were internal tests, not sales opportunities, with no customer follow-up, payment or fulfillment required. There were no repeated real submissions for these identities.

| Route | Formspree result | HubSpot result | Notification result |
| --- | --- | --- | --- |
| Contact Sales popup | HTTP 200, `ok:true`; submission 179162312 | [Sales test Contact](https://app.hubspot.com/contacts/48922039/record/0-1/269297046352?utm_source=app_38507797_mcp&utm_medium=ai_agent&utm_campaign=search): message, company, Market Segment Other and lifecycle Lead retained | Main commercial mailbox delivered; Lauren rule delivered; John Sweeney rule opened |
| Contact Support popup | HTTP 200, `ok:true`; submission 179162357 | [Support test Contact](https://app.hubspot.com/contacts/48922039/record/0-1/269291149232?utm_source=app_38507797_mcp&utm_medium=ai_agent&utm_campaign=search): message, Other and lifecycle Customer retained | Randy's rule delivered; primary Randy action processed. Commercial-mailbox delivery is not claimed for Support |
| Product Request Quote fallback | HTTP 200, `ok:true`; submission 179162396 | [Quote test Contact](https://app.hubspot.com/contacts/48922039/record/0-1/269295932256?utm_source=app_38507797_mcp&utm_medium=ai_agent&utm_campaign=search): message, Fitness and lifecycle Sales Qualified Lead retained; company did not map | Main commercial mailbox delivered; Lauren rule delivered; John Sweeney rule processed |
| Generic Contact form | Native POST returned HTTP 302; exactly one real POST; submission 179163030 | [Generic test Contact](https://app.hubspot.com/contacts/48922039/record/0-1/269298595086?utm_source=app_38507797_mcp&utm_medium=ai_agent&utm_campaign=search): message, Fitness and lifecycle Lead retained | Main commercial mailbox, John Sweeney and Lauren rules all delivered |

The Sales test initially had no owner. By 17:35 UTC its owner was John Sweeney. Its Contact timeline also shows John Sweeney's `received` email reply at 17:34 UTC. The assignment mechanism was not verified, so this is not recorded as an automated workflow pass. This task did not assign the owner or send that reply.

## Frontend and submission checks

Fresh live rendering confirmed theme `142304510051`. Contact Sales, Contact Support and the product Request Quote fallback passed six page/viewport cases across desktop 1280 px and mobile 390 px. Those cases covered empty required fields, missing Market Segment, invalid email, mocked HTTP/network errors, retry and success UI. All error-path requests were intercepted, with 18 mocked POSTs and no external submissions from those cases.

Separate mocked rapid-submission checks sent two requests from Contact Sales for two immediate submit events, on both widths. Its in-flight duplicate guard is therefore missing. The product Request Quote fallback sent one request for the same rapid events and allowed retry after an intercepted error. It blocked quantities 0, -1 and 1.5 on both widths. No real duplicate inquiry was created.

The historical custom-quote ID was not present on the sampled Pin-Loaded Lat Pulldown/Seated Row page. That branch was not counted as tested or repaired. Other product-specific embedded overrides and a complete sitewide form matrix were not part of this acceptance pass.

## Reproduced mapping and attribution gaps

The product test retained all of the following in Formspree: Product, Product SKU, Variant ID, Product URL, Quantity Required 2, Company / Gym Name, page title/type, source and the current page URL including the test UTM parameters. The hidden product context is therefore not dropped before Formspree.

The product form uses `Company / Gym Name`, while Contact Sales uses the HubSpot-compatible `company` key. Company populated for Contact Sales but was absent from the product test Contact. The full Contact schema returned 334 property definitions and no dedicated Product or Quantity property. Product and quantity are not available as structured Contact properties in this setup. Property creation/mapping or another deliberate CRM representation remains open; a subscription upgrade alone does not repair those mappings.

The requested portal `48922039` tracking loader was absent from the inspected rendered pages. A separate HubSpot form-embed script was present, but that is not the requested site tracking loader. Sales, Support and Quote test Contacts showed Original Traffic Source Offline after processing. Their record source was Integration. The test page's UTM-bearing URL was retained in Formspree for the product inquiry, but website attribution was not established in HubSpot. No second non-HubSpot capture route was enabled.

The four approved segment corrections are live on both Contact popups: Education (K-12), Higher Education (Colleges), YMCA & Non-profit and Other. Generic Contact, gym-planning and product fallback forms still use older segment values in the inspected source/rendering. The Contact-page release was not a sitewide dropdown update.

## Workflow and one-seat decision

The authenticated Workflows route still redirected to a Professional upgrade screen. The connector schema returned Contacts but no available separate Lead type. Native owner-workflow execution, original-workflow recovery and associated sales Lead creation were not tested through a subscription change or manual workaround.

The original design, documented in August and October, was Formspree Contact create/update followed by a HubSpot Market Segment owner workflow. Formspree notifications were separate. The current requested design adds associated sales Lead creation and fixed owner assignment. It does not require round-robin rotation. See the [recovered routing context](https://github.com/NikoCartin/primal-strength-us-shopify/blob/main/docs/workstreams/2026-12-10-formspree-hubspot-routing/README.md) and [verified seat requirements](https://github.com/NikoCartin/primal-strength-us-shopify/blob/main/docs/workstreams/2026-12-10-formspree-hubspot-routing/SEAT_REQUIREMENTS.md).

The proposed meeting with HubSpot Sales is to confirm exactly one Sales Hub Professional administrator seat at the account's displayed USD 90/month and the permissions needed for the fixed-owner Contact-to-Lead workflow. Enterprise is not technically required for that design. The USD 90 figure is not an approved incremental account total. A written quote must cover any seat minimum, retained Core seats, one-time onboarding, proration and contract terms before Lou/John approve a purchase.

## Remaining work

1. Map the product inquiry's company, product and quantity into an agreed CRM representation, preserving repeated inquiry context.
2. Resolve site tracking and attribution while keeping the existing native Formspree integration and preventing duplicate capture.
3. Apply the approved segment vocabulary where required outside the two Contact popups and verify the backend rule map.
4. Add the missing Contact popup duplicate safeguard in a development theme and seek approval before live deployment.
5. Confirm the one-seat quote, original-workflow recovery, individual owner/fallback rules and recipient access. Then test associated Lead creation, ownership, duplicate eligibility and re-enrollment.

## Evidence and scope

The private workspace contains the live inspection JSON, real request/response log, nine primary test cases, supplementary quantity/duplicate tests, private CRM observations and Formspree browser receipts. Customer submission tables and raw CRM responses are not published to GitHub. The independent source review checked saved release files and was supplemented by fresh live rendering and real receipt tests in this task.

[Live Primal US Contact page](https://us.primalstrength.com/pages/contact) · [Sales Formspree submissions](https://formspree.io/forms/xdaqyvop/submissions) · [Support submissions](https://formspree.io/forms/mdenkadn/submissions) · [Product Quote submissions](https://formspree.io/forms/xrendkpy/submissions) · [Tracker P341](https://docs.google.com/spreadsheets/d/1G6y-j6zifFepKyy4PQ7irN9DoKcS_Nxto9_xKoEAyPU/edit#gid=493767023&range=A369:J369)

## Follow-up communication, December 10 at 18:13 UTC

The revised follow-up was confirmed sent by Gmail to Lou Lentine and John Santo, copying Lauren Foundos, in thread `1a260f69e09c3fde`, message `1a261289b2c3e5a4`. It contains the original Contact-routing context, the proposed one-Sales-Professional-seat USD90/month discussion, verified receipt results and remaining gaps. Personal GitHub links and mentions were removed as requested. Only the two HubSpot test Contact links were included. The user requested a draft update; the Gmail confirmation operation returned Sent and thread readback confirms Sent by user, not a saved draft. No further message was sent. Reply watching is not enabled for this thread.

[Verified follow-up in Gmail](https://mail.google.com/mail/?authuser=ncartinreyes%40echelonfit.com#all/1a261289b2c3e5a4).
