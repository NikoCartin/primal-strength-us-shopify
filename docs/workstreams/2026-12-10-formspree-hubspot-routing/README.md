# Primal Formspree routing and HubSpot workflow access

**Updated:** December 14, 2026. **Owner:** Lead Dev. **Status:** In progress; the public scope remains one Sales Hub Professional seat at the displayed USD90/month, while full checkout approval is pending. Preserve existing access pending a private review of all current seats, including whether any people can be removed or moved to View-only to lower the bill. Mapping, Lead workflow implementation and acceptance tests remain pending. Latest authenticated account and checkout inspection was December 14.

Nico's emails explicitly explain the original workflow: Primal submissions pass through Formspree, create or update HubSpot Contacts, then receive market-segment-based owner assignment. At the December 10 inspection, HubSpot locked the Workflows tool behind an upgrade screen and Account and Billing listed Starter Customer Platform. Permanent deletion of the original workflow has not been verified. [1] [2] [3] [4]

**December 14 latest checkpoint:** HubSpot support was reported to have confirmed that one Professional seat is sufficient to create the workflows. Matched HubSpot properties can carry commercial-form information into Leads. The one-seat scope at the displayed USD90/month remains subject to full checkout approval. Authenticated billing remains Starter; the final checkout may also affect existing Core seats and include required onboarding.

A private approval overview has been prepared for review of all current seats, including whether any people can be removed or moved to View-only to lower the bill. It has not been emailed. Detailed invoice figures remain outside this public repository. Existing access is preserved pending that decision. Full checkout approval is pending; this supersedes the earlier recommendation to seek a revised provider quote.

Next implementation work is field/property mapping, approved fixed-owner branches, associated Lead creation and end-to-end tests with repeat-inquiry safeguards. No purchase, subscription, quantity, user, seat-assignment, payment-method, workflow, CRM or store change was made. P341 remains In progress. See the [updated requirements record](SEAT_REQUIREMENTS.md). Historical Enterprise-approval and pending-approval statements below describe earlier checkpoints.

**December 10, 17:40 UTC acceptance update:** Four user-authorized labeled inquiries created HubSpot Contacts through the existing native route. Formspree reports main commercial-mailbox delivery for Sales, product Quote and generic Contact; the Support rule delivered to Randy. Product/company/quantity mapping and source attribution remain open. Contact Sales rapid double-submit protection failed, while the product fallback guard passed. Workflow access is still locked; associated sales Lead creation and automatic owner routing are not accepted. The Sales test later showed John Sweeney ownership and a reply, but its assignment mechanism was not verified. No subscription, integration setting, owner or theme source was changed. See the [controlled test record](../2026-12-10-form-delivery-tests/README.md). Earlier zero-submission and pending-receipt statements below describe the original inspection and release checkpoints.

## Emails explaining the workflow

The July 24 planning email separates Formspree's per-form OAuth contact integration from HubSpot's property-triggered routing workflows. On August 31, Nico wrote that submissions would be routed to the appropriate individual by market segment. He explicitly stated that he created the workflow that day. [5] [1]

On October 13, Nico confirmed that Primal and commercial submissions are added as HubSpot Contacts and routed to owners. He clarified that the integration does not create separate Lead records. The December 4 evening reply says the existing routing remained configured and unchanged, while distinguishing a forwarded Shopify notification from a verified Formspree submission. [2] [6]

The recovered design is:

1. The website collects required inquiry information and a market segment.
2. Formspree receives the submission and creates or updates a HubSpot Contact through its native action.
3. A HubSpot workflow uses a submitted property to assign the contact owner.
4. Formspree sends email notifications separately from CRM ownership.

The emails recover the design, but not the original HubSpot workflow ID, exact enrollment filters, internal property mapping, individual-owner branch actions or re-enrollment settings. Those require the retained workflow configuration or provider recovery.

## Approved ownership basis

Logan's North America ownership chart was the stated basis for both Primal and Echelon categories. Lou's September 2 instruction was to follow Logan. The chart assigns channels to owner pairs; it does not choose one HubSpot owner within each pair. [7] [8]

Commercial Dealer belongs to Logan Lentine and Joshua Voss. Its categories are Multifamily, Education, Corporate Wellness, Recreation, Local Government and Sports Performance. Commercial Direct belongs to John Sweeney and Lauren Foundos. Its categories are Fitness, Hospitality, YMCA & Non-Profit, Enterprise Fitness, Higher Education, Healthcare, Enterprise Corporate Wellness, Clubs, Federal Government and Sports. International was explicitly separate. [7]

November correspondence also requested Home inquiries for Randy. The accompanying diagram explains two Formspree notification paths: all submissions reach the main commercial mailbox, with additional segment-specific personal alerts. That diagram covers Echelon Commercial form `mkoaqjny`, not Primal's Contact form. Shared-mailbox membership was not supposed to be removed. [9] [10]

## Current Primal Formspree configuration

Direct read-only My Browser inspection verified both native HubSpot actions enabled, with Overwrite Contact on. Primal sales form `xdaqyvop`, named PRIMAL STORE, uses Lead Status New and lifecycle Lead. Contact Support form `mdenkadn` uses Lead Status New and lifecycle Customer. The Sales configured email action names `commercialsales@echelonfit.com`; Support's configured backend recipient is `rgarrison@echelonfit.com`. Saved rules determine actual notification delivery, so the configured Sales action alone does not establish shared-mailbox receipt. These settings were not changed. No new submission or end-to-end receipt test was performed. [11] [12]

Primal sales still has six saved email rules against `market_segment`. Their literal conditions and keyword values were inspected on December 10 at approximately 01:33 UTC: [13]

- `aramsbott@echelonfit.com`: field contains `International`.
- `jsweeney@echelonfit.com`: field does not contain `Multifamily, education, corporate wellness, recreation, local government, international, sports performance, home`.
- `jvoss@echelonfit.com`: field contains `Multifamily, education, corporate wellness, recreation, local government, sports performance`.
- `lfoundos@echelonfit.com`: field does not contain the same keyword string used for John Sweeney.
- `loganlentine@echelonfit.com`: field contains the same keyword string used for Joshua Voss.
- `rgarrison@echelonfit.com`: field contains `Home`.

These are email rules, not HubSpot owner actions. The comma-separated keyword strings are recorded literally; no live matching test was run. Runtime matching for the newly approved dropdown values and notification recipients remains a backend acceptance item. The chart does not replace the saved executable rule map.

## Starter plan and expired Professional trial

Account and Billing currently lists Starter Customer Platform, with Starter core seats. The documented Workflows link redirects to `workflows-locked-nav-item` and requests Sales Hub Professional. The workflow inventory, historical actions and Deleted view are inaccessible through that route. [3] [4]

HubSpot's Dan Sally described the account's Sales Hub Pro trial on September 3. His September 16 email says the Sales Hub trial had expired. This documents a Professional trial expiration, not cancellation of a paid Enterprise subscription. The exact expiration date and subsequent entitlement history remain unknown. [14]

HubSpot's official paid-downgrade policy says that removing all Professional and Enterprise subscriptions switches workflows off and removes access. It says those workflows are deleted after 90 days. The exact application of this policy to the expired trial needs HubSpot confirmation. The current lock verifies the entitlement blocker, not permanent deletion. [15]

Enterprise is not universally required. HubSpot lists Professional and Enterprise subscriptions for the Workflows tool. Its round-robin owner action is included in Sales Hub or Service Hub Professional and Enterprise. The original workflow's exact actions must be recovered before choosing a plan. [16] [17]

The December 10 [seat-requirements verification](SEAT_REQUIREMENTS.md) separates capture, fixed-owner assignment and native rotation. Fixed Contact ownership does not require a paid Sales seat for every recipient; native workflow branching still requires a qualifying Professional or Enterprise subscription. Native rotation requires an eligible paid Sales or Service seat for each recipient. No plan or seat change was made. The [copy-ready workflow context](BREEZE_REPLY.md) preserves the recovered owner pairs without inventing individual assignments.

The latest request extends the historical Contact-only workflow to create associated sales Lead records and asks whether one Sales Professional seat for Nico is enough. Native Lead creation requires Sales Hub Professional or Enterprise and uses Create record in a Contact-based workflow. One Sales Professional seat can cover the sole administrator; it does not grant Sales Workspace access to other reps. Core users can manage Leads through the CRM index with appropriate permissions. The linked seat note includes current published starting terms and the separate account-specific cost question. No Lead creation, object activation, purchase or routing change was performed.

## Immediate decision boundary

HubSpot's account administrator or support needs to confirm the original workflow's retained/deleted status, entitlement-loss date and recovery eligibility for portal `48922039`. No subscription purchase, trial activation, workflow restoration or replacement was performed.

At the user's subsequent direction, a reply was sent directly to Lou and John in John's forwarded Contact-page thread on December 10 at approximately 01:41 UTC. It asks them to confirm whether to proceed with HubSpot Enterprise before restoring owner-assignment routing. That was the pending business decision at the December 10 checkpoint; the December 14 one-seat approval and quote boundary supersede it as current status. The reply explains the existing native Formspree contact route, current Starter workflow lock and unconfirmed deletion status. It proposes recovery checks, exact routing recovery and both-form testing after their decision. [19]

The missing storefront tracking loader does not explain the absence of the existing server-side contact integration. Adding non-HubSpot collection would not restore the locked owner-assignment workflow. The earlier documentation implication that Primal lacked a HubSpot route has been corrected. No second collection route, real form submission or owner change was made. [11] [12] [18]

At explicit user approval, the three frontend email and segment corrections were deployed separately at 01:53:03 UTC and passed live desktop/mobile checks with intercepted requests. The [live release record](../2026-12-10-contact-page-follow-up/README.md) and tracker P341 record that completed frontend scope. A concise follow-up was sent directly to Lou and John at 01:55 UTC with the live page and pending Enterprise/backend tests. Actual email delivery, HubSpot receipt and owner assignment remain untested. [20]

## References

[1]: https://mail.google.com/mail/?authuser=ncartinreyes%40echelonfit.com#all/1a0595700922d6e0 "Nico August 31 confirmation of market-segment workflow creation"
[2]: https://mail.google.com/mail/?authuser=ncartinreyes%40echelonfit.com#all/1a13565b25981b39 "Nico October 13 explanation of Contacts, owners and separate Lead records"
[3]: https://app.hubspot.com/account-and-billing/48922039/overview "Current HubSpot Starter Customer Platform subscription, read-only inspection"
[4]: https://app.hubspot.com/pricing/48922039/upgrade/locked-nav-item?upgradeSource=workflows-locked-nav-item "Authenticated HubSpot workflow entitlement lock"
[5]: https://mail.google.com/mail/?authuser=ncartinreyes%40echelonfit.com#all/19f949fa50655994 "Nico July 24 native Formspree contact action and property-triggered HubSpot routing plan"
[6]: https://mail.google.com/mail/?authuser=ncartinreyes%40echelonfit.com#all/1a243ae266f60978 "Nico December 4 evening existing routing and fallback alignment clarification"
[7]: https://mail.google.com/mail/?authuser=ncartinreyes%40echelonfit.com#all/1a05db6eaeae7b61 "Logan North America market ownership chart and Primal category basis"
[8]: https://mail.google.com/mail/?authuser=ncartinreyes%40echelonfit.com#all/1a06229409c974b1 "Lou September 2 instruction to follow Logan"
[9]: https://mail.google.com/mail/?authuser=ncartinreyes%40echelonfit.com#all/1a1b13ba004b3f29 "Nico November 6 diagram separating shared mailbox and personal alerts"
[10]: https://mail.google.com/mail/?authuser=ncartinreyes%40echelonfit.com#all/1a1b1238a88f2cbe "John Santo shared mailbox retention and category routing clarification"
[11]: https://formspree.io/forms/xdaqyvop/workflow "Existing Primal sales native HubSpot action"
[12]: https://formspree.io/forms/mdenkadn/workflow "Existing Primal support native HubSpot action"
[13]: https://formspree.io/forms/xdaqyvop/rules "Current saved Primal sales email rules"
[14]: https://mail.google.com/mail/?authuser=ncartinreyes%40echelonfit.com#all/1a0ab4dd07029471 "HubSpot September 16 Sales Hub trial expiration email, quoting September 3 Pro trial"
[15]: https://knowledge.hubspot.com/account-management/downgrade-a-paid-subscription "Official HubSpot workflow effects after paid subscription downgrade"
[16]: https://knowledge.hubspot.com/workflows/delete-and-restore-workflows "HubSpot Professional and Enterprise workflow access and restoration requirements"
[17]: https://knowledge.hubspot.com/workflows/choose-your-workflow-actions "HubSpot record editing and owner rotation workflow actions"
[18]: https://us.primalstrength.com/pages/contact "Primal Contact page frontend checked December 10 at 01:17 UTC"
[19]: https://mail.google.com/mail/?authuser=ncartinreyes%40echelonfit.com#all/1a25d9cd49ddaf60 "Authorized reply sent to Lou and John requesting Enterprise confirmation"
[20]: https://mail.google.com/mail/?authuser=ncartinreyes%40echelonfit.com#all/1a25da9522c8c078 "Authorized live Contact-page deployment follow-up sent to Lou and John"
