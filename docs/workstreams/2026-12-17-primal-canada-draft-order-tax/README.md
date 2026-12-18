# Primal Canada draft-order tax review

**Author:** Nicolas Cartin Reyes, Lead Dev. **Date:** December 17, 2026. **Status:** Read-only diagnosis complete; Finance confirmation and Canadian collection setup pending. Tracker P99 remains In progress.

Primal Strength US currently has no Canadian tax collection region configured. Shopify Settings > Taxes and duties lists Canada as **Not collecting**. The Canada detail page shows Shopify Tax active, an empty collection-region section and no shipping or product overrides. This is the verified collection-configuration blocker for the reported draft-order tax issue.

## Draft and tax checks

A saved draft matches the reported product, approved discount, freight charge and total. Its shipping and billing address is in Ontario, Canada. The draft still displays Estimated tax: Not calculated. Its Charge taxes checkbox is checked, and the popover says taxes are automatically calculated. There is no arbitrary tax-amount field in that popover. Shopify's draft-order guidance confirms taxes use the store's tax settings and shipping address, with billing address as the fallback. [1]

The linked customer profile says Collect tax. The exact product is physical and its Charge tax toggle is enabled. ShipDuo freight is already present on the draft. These checks establish that an absent address, disabled draft tax switch or disabled product taxability is not the identified blocker.

The draft's existing timeline records that an invoice was sent before this inspection. This investigation did not resend it, accept payment or alter the financial record. Customer identity, street address, contact details, draft identifiers, financial amounts and private Shopify screenshots are intentionally excluded from this repository.

## Gmail confirms an unresolved Canadian setup item

The complete Canadian requirements and Primal sales-tax threads were reviewed on December 17. On October 8, the business direction was to use the existing Primal store for Canada and charge the proper tax, rather than require a separate Canadian store. The same correspondence said the Canadian tax issue needed resolution before accepting Canadian orders.

On October 9, Logistics described the normal Canadian fulfillment model as a Mississauga, Ontario warehouse with fixed shipping rates. Its reply referred Canadian tax registration and rates to Accounting. A same-day follow-up specifically requested the Accounting contact, Canadian registration details, province-specific taxes and confirmation of Shopify collection. The requirements thread contains no subsequent Accounting answer or completed Canadian setup confirmation. The historical warehouse model needs confirmation for the current draft; it is not evidence of its actual fulfillment origin.

The October 28 and 29 Finance instructions concerned United States collection and US registration IDs. They do not provide a Canadian GST/HST registration. The November 6 completion email expressly reported the live US checkout correction and left a Quebec draft and registration-related work unresolved. The acknowledgment that taxes appeared fixed followed that US-specific completion message, not a Canadian checkout acceptance test.

This is a previously raised setup dependency, not a new request for Randy to calculate tax manually. Shopify can calculate the applicable Canadian tax automatically after the confirmed registrations and collection regions are configured. Product and draft tax switches alone do not enable Canadian collection. [1] [2] No confirmed Canadian registration or completed Canadian tax setup was found in the reviewed correspondence. Exact Gmail message links and full private source messages remain outside this public repository.

## Required Finance decision

Finance must confirm the selling entity's applicable Canadian GST/HST and provincial registrations, the fulfillment origin and who is responsible for import taxes or duties under the shipping terms. The current absence of Shopify collection setup does not establish that the sale is exempt or determine whether Primal must collect tax.

If Finance confirms seller collection is required and the applicable registration details, an authorized administrator can configure the confirmed Canadian region in Settings > Taxes and duties > Canada. The same draft then needs a tax recalculation and review before any revised invoice or payment action. Shopify instructs merchants to determine obligations and register with the relevant agencies before configuring collection. [2]

The USD invoice currency does not resolve the Canadian collection question. No Canadian tax rate was guessed, no tax registration was submitted and no custom tax item or charge was created. If Finance determines import taxes will be collected separately, the appropriate customer communication needs confirmation rather than a fabricated sales-tax line.

## Current Accounting owner requested

After the user authorized activation, the Canadian collection dialog was inspected without saving a collection region. Registration and collection confirmation remained outstanding. The user then authorized a follow-up to Customer Care and the business decision-makers, asking who currently handles Canadian registrations and tax guidance.

The follow-up was sent on December 17, copying the decision-makers and the existing active Finance contact. It explained the verified configuration blocker and October history, requested the current Accounting owner, selling entity and GST/HST or pending-application details, provincial collection requirements, freight treatment and current fulfillment origin. It also asked how to handle the invoice already issued before any revised invoice or additional collection. The initially proposed recipient list was corrected at user direction before sending; the earlier send proposal was not sent.

Exact recipients, the sent Gmail link and email content are retained privately. The email contains no personal GitHub references or attachments. Canadian collection remains unactivated pending the current Accounting owner's confirmation, and the existing tax-reconciliation task remains In progress.

## December 18: existing Avalara account is the proposed path

The business reply identified the active Finance contact and requested alignment with Echelon. At the user's request, Echelon Canada was inspected read-only. Its active tax provider is Avalara Tax Compliance, used for all countries and regions except temporary unavailability. Its native Shopify tax-region list is marked Backup only. Those backup entries are not a verified record of the company's live Avalara registrations.

Avalara's official Shopify documentation supports managing multiple storefronts and companies under a centralized solution. The proposed path is therefore to connect Primal to the existing Avalara account, with the correct company selected, rather than create a new independent account or copy native backup rates. Existing account access, company mapping and contract entitlement have not yet been verified. The GST/HST registration belongs to the legal entity, so sharing the provider account alone does not establish that a different seller can use the same registration. [3] [4] [5]

Opening Echelon Canada's existing Avalara app displayed a data-access update consent screen before exposing the account and company configuration. That update was not approved and the working connection was left unchanged. Primal's installed-app search for Avalara returned no results. No app was installed, no new charges accepted and no tax provider switched during this comparison.

An Avalara activation would be an all-countries provider change, not a Canada-only checkbox. Before activation, confirm the current account and correct AvaTax company, applicable Canadian registration coverage, and any contractual requirement. Validate both the existing US tax behavior and the Canadian draft calculation after authorized configuration. Do not resend an invoice or collect additional payment during validation. The user and Accounting still need to resolve the existing invoice treatment.

### Earlier sandbox attempt blocked by Shopify verification

The user subsequently explicitly approved the Echelon Canada Avalara data-access update. At the resumed attempt, Shopify stopped at a connection-verification challenge before the access-update control was available. The visible human-verification checkbox was attempted, but the page returned to verification rather than showing the consent screen. No Update button was clicked and successful application of the permission update has not been verified. The approval remains valid for this exact access update; browser verification is the immediate blocker, not a new request for business approval. Account/company inspection remains unfinished. No Primal activation, charge, email, tax-setting change or financial-record change occurred during this attempt.

### Access update completed in My Browser; existing company identified

At the user's explicit request, browser routing switched to My Browser. The Shopify consent screen matched the already-approved scope. Update was clicked once, and Shopify returned to the existing Avalara app with its account details accessible. This completed the authorized data-access update without a new account, subscription or provider activation.

The existing mapping displays company **Echelon Fitness Multimedia, LLC**, company code **DEFAULT**, **Production**, status **Active**. The account identifier and private source evidence are retained outside this repository. This verifies the reference storefront's mapping, not that Primal's legal seller can automatically use that same company.

Despite the Active label, the app displays **Problem with your AvaTax credential** and instructs re-onboarding through Edit connection details. It also displays a historical incomplete-address transaction warning. These are app-reported warnings, not independently verified failed orders, a confirmed live outage, or evidence of when the credential problem began. Neither warning was dismissed or marked resolved; connection details and environment were not changed.

The Tax registrations tab offers View registration status and Purchase registrations. Only the status-view action was used; it opened the separate Avalara account sign-in. No logged-in registration list was available. Existing-account login and credential validation remain the next prerequisites to verifying coverage and deciding how Primal should connect. No credentials were guessed or reset, no registrations purchased, no support case or email sent, and no Primal app, tax, draft, invoice or payment change occurred.

### Monitored reply: administrator access requested from Finance

The full email thread was reread following the next monitored reply. It includes a subsequent user-sent request for full administrator access to Avalara and confirmation of the selling entity, Canadian registrations, freight treatment, fulfillment/import responsibility and existing-invoice handling. The business decision-maker then directly asked the Finance contact to grant access. This is an access-grant request, not confirmation that an invitation was sent, accepted or effective. No Finance response or registration/invoice guidance appears in the thread at this checkpoint. The monitor only read and summarized the reply; it did not send email or make store, credential or tax changes. P99 remains In progress pending actual access and verification.

### Accounting reply: owner confirmed; registrations and seller still unresolved

The next full-thread read confirmed Accounting accepted ownership and copied the Controller to validate registrations before activation. Accounting describes Echelon Canada's Canadian market as CAD, tax-exclusive pricing with tax added at checkout, and taxable product plus freight. For the Ontario draft, its stated treatment is 13% HST on both product and ShipDuo freight. This is Accounting's reference guidance, not a completed Primal setup or approval to change the draft's currency.

Accounting supplied registration values on file for the reference store, but flagged Manitoba and Quebec as possible placeholders and requested Controller confirmation of valid registrations or whether registration exists at all. Exact values remain private. It also said a different Primal selling entity would need its own registrations. The email refers to Echelon Fitness Canada, Inc., while the earlier Avalara app displayed Echelon Fitness Multimedia, LLC; the correct seller and company mapping must be reconciled, not assumed equivalent.

Accounting referred fulfillment origin and duties to Logistics. Actual Avalara access grant, Controller registration confirmation, fulfillment/import responsibility and handling of the already-sent invoice remain unanswered. Its provincial chart lists Nova Scotia at 15%; CRA confirms Nova Scotia's total HST decreased to 14% effective April 1, 2025, so that chart must not be copied blindly. [6] No email, registration, credential, currency, tax-setting, draft, invoice or payment change was made by this monitoring run. P99 remains In progress.

### Signed distributor letter found and forwarded at user request

The user separately authorized finding the distributor letter in email and forwarding it to the Accounting contact. The original November 26 source email was located, and its linked signed, one-page PDF was downloaded without changing sharing or modifying the document. The October 23, 2026 letter was read in full, including the signature. It confirms Echelon Fitness Multimedia, LLC as Primal's authorized distributor and brand representative in both the United States and Canada, including Amazon.com and Amazon.ca. Its addressees and detailed permissions concern Amazon brand registration and seller services. The territory is therefore broader than the user's initial US description.

The original PDF was forwarded to the Accounting contact only in the existing Canadian-tax thread, together with the original source email text and Drive link. Gmail send result and full-thread readback verified the sent message and PDF attachment on December 18. The concise context notes that the named entity matches the existing Avalara company's displayed name and can help Accounting and the Controller reconcile the selling entity and registrations. Distribution authorization does not itself prove valid Canadian tax registrations or settle which legal entity is the seller. No personal GitHub references were included in the email.

The original letter, signatures, private email links and exact recipient details remain outside this public repository. This was an explicitly authorized forward, not an automatic monitored reply. The existing summary-only monitor was not duplicated or changed. No store, tax, registration, credential, provider, draft, invoice or payment changes occurred as part of this step. Actual Avalara access, registration validation, seller eligibility, fulfillment/import responsibility and existing-invoice treatment remain open; P99 stays In progress.

### Latest email assessment: useful guidance, not Avalara access

At the user's request, the complete thread was checked again. The latest Accounting message remains the earlier reference guidance; no subsequent Controller validation or effective Avalara access grant appears. A new business reply directs that the guidance be applied. That direction is recorded separately from unresolved factual confirmation and is not evidence that implementation has occurred. No automatic reply or store change was made during this assessment.

Accounting's email provides usable tax-exclusive and Ontario product/freight treatment guidance, plus registration values on file for the reference store. It does not supply an Avalara login or resolve whether those registrations belong to Primal's actual seller. The letter and Avalara label name Echelon Fitness Multimedia, LLC, while the Accounting email refers to Echelon Fitness Canada, Inc. Manitoba and Quebec remain explicitly unconfirmed. Those separate provincial questions need not delay an Ontario-only setup once the actual seller's GST/HST registration eligibility is confirmed.

There are two distinct technical routes. Shopify's own Canadian collection can be configured in the existing Shopify admin without an Avalara login, using the applicable confirmed registration and collection regions. Shopify's official setup steps were reread and support that direct-admin route. [2] Reusing Echelon's Avalara account, as proposed to match its provider, instead requires authenticated authorized account access or assistance from its existing administrator to establish the proper company connection and investigate the app-reported credential problem. Full administrator access was requested earlier, but personal full-admin access is not the only possible way to have the existing administrator complete that work. The email does not replace that technical connection work. No provider route was selected or activated in this assessment; P99 remains In progress.

### Authenticated Avalara access verified; Canada nexus exists

The user next requested configuration using available information. My Browser confirmed Primal still uses Shopify Tax and has no Canadian collection regions. The add-region dialog's selector remained disabled and empty, including after one refresh. No region or tax number was entered and Collect taxes was not clicked. When the user reported full Avalara access and provided its home-page link, the unsaved native form was canceled without changes.

The user-directed Avalara home page now opens in an authenticated session with Echelon Fitness Multimedia, LLC / DEFAULT, matching the reference Shopify mapping. This supersedes the earlier login-access blocker. The home page displays that the account may be inactive or need updating; that warning is not independent proof of cancellation, service failure or a specific subscription state. The exact account and company identifiers remain private. A full administrator role has not been separately audited.

The Registrations page presents a US registration-services offer, not proof that no registrations exist. Settings and tools > Where you report tax exposes the existing company nexus: Canada country GST and 13 provincial/territorial entries, including Ontario HST, with no displayed expiration dates. The Canada page has I collect GST in Canada checked and explicitly says this also enables HST calculation in applicable provinces. These are stored calculation/collection settings, not independent validation of government registrations. Its Tax ID field is blank and displays Your tax ID is required for accurate reporting. Established in Canada and importer-of-record options are already checked; none was altered.

No Avalara Save, registration purchase, tax-region addition/deletion, credential reset, company change, Primal provider activation or financial-record action occurred. Accounting's different Canadian entity name, the applicable actual-seller GST/HST registration, missing company tax ID and account/credential health still require resolution before deciding the connection configuration. The queued monitored event was the already-reviewed business instruction to apply the guidance, not a newer registration confirmation. No email was sent and the summary-only monitor was unchanged. P99 remains In progress, with authenticated access now verified rather than listed as wholly unavailable.

### User confirms registration applicability; account restriction blocks integration

The user confirmed that Accounting's supplied GST/HST registration applies to Primal. That confirmation is accepted as the operating input for the requested configuration, rather than repeating the same applicability question; it is not described as an independent government-registration audit. The earlier entity-name difference and blank reference-company tax-ID field remain documented, and unrelated Echelon settings were left unchanged.

Opening Avalara Integrations in the authenticated existing account exposes an account-level restriction that blocks integration management. The detailed provider warning and account-resolution contact are retained privately, including its financial-account information. Login access is no longer the immediate blocker; restoring usable integration access is. No Primal connection was installed or activated, no existing integration was changed, no credentials reset, no payment attempted and no email sent. The user is being consulted on Accounting escalation versus troubleshooting native Shopify Tax as a different interim path. The native selector's earlier empty/disabled state has not been resolved, and no workaround success is claimed. P99 stays In progress.

### Accounting confirms administrator grant; escalation email not sent

The next full-thread read includes Accounting's explicit confirmation that full Avalara administrator access was granted to the user. This supersedes the earlier correspondence checkpoints with no confirmed grant; authenticated company and nexus access had already been independently verified in My Browser. It does not establish that the account-level integration restriction has been lifted or that Primal tax activation is complete.

The user separately authorized an escalation email to Accounting and the Controller, copying the business decision-maker. The proposed email acknowledged restored login access, described the provider restriction, and asked Accounting to coordinate restoration and confirm usable integration access. The Gmail send operation was interrupted before completion when the monitored reply arrived, with no success result or sent-message identifier. A fresh complete-thread read at 18:53 UTC confirms no suspension-escalation message appears and the administrator-grant reply remains latest. The exact unsent text is retained privately and will not be automatically resent from the summary-only monitor. Gmail draft creation was not independently audited. No personal GitHub references were included. No tax, integration, credential, payment, draft-order, invoice or store change occurred. P99 remains In progress.

### Blocker follow-up sent and verified after renewed user request

The user explicitly directed sending the follow-up again. Gmail now confirms the escalation was sent in the existing Canadian-tax thread on December 18 at 19:16 UTC to Accounting and the Controller, copying the business decision-maker. A separate complete-thread readback verifies the sender, exact recipients, body, sent status and message identifier. This supersedes the earlier unsent escalation status without erasing that interrupted-attempt history.

The email thanks Accounting for administrator access, confirms working login, quotes the provider's integration-blocking warning, and asks Accounting to coordinate account restoration and provide expected timing and confirmation of restored integration access. It explains that Primal's connection and Canadian tax validation remain unfinished, and explicitly includes the copied decision-maker for visibility. Exact recipient addresses, private account identifiers, financial-account warning, provider contact and sent Gmail link remain private; no personal GitHub reference or attachment was emailed. This was a renewed direct user-authorized send, not an automatic monitored reply. The existing summary-only monitor is unchanged. No payment, credential, existing Echelon connection, tax setting, draft-order, invoice or store change occurred. P99 remains In progress pending restored integration access and subsequent implementation/validation.

### Monitored business reply: outreach reported, restoration unconfirmed

The next complete-thread read includes the business decision-maker's 19:43 UTC reply reporting that another contact was emailed in response to the blocker escalation. The brief reply does not identify that contact's role, provide the separate email or its outcome, confirm provider restoration, or supply an expected restoration time. It is evidence of reported outreach, not completed account recovery or Primal tax activation. Exact wording, contact name and source identifiers remain private. The monitor only read and summarized the reply; no email, store, provider, credential, payment, draft-order or invoice change occurred. Existing monitor unchanged; P99 remains In progress pending usable integration access and implementation/validation.

## Change boundary and task history

The original inspection changed documentation only; the subsequent authorized follow-up and Echelon Canada Avalara data-access update were completed as recorded above. The permission update is the sole Shopify configuration change in this investigation. No product, customer, draft, order, invoice, payment, inventory, fulfillment, shipping rate, market, tax registration or tax provider was changed. Memberships, cart and financing functionality were left untouched.

This is a follow-up to the existing Primal tax-reconciliation task, not closure of its historical registration, draft-review or included-tax reconciliation items. [Tracker P99](https://docs.google.com/spreadsheets/d/1G6y-j6zifFepKyy4PQ7irN9DoKcS_Nxto9_xKoEAyPU/edit#gid=493767023&range=A130:J130) retains its existing history and In progress status.

## References

[1]: https://help.shopify.com/en/manual/fulfillment/managing-orders/create-orders/create-draft "Shopify: Creating draft orders"
[2]: https://help.shopify.com/en/manual/taxes/canada/canada-tax-setup "Shopify: Setting up Canadian taxes"
[3]: https://www.avalara.com/us/en/products/integrations/shopify.html "Avalara: Shopify tax compliance and multiple storefronts"
[4]: https://www.avalara.com/us/en/blog/managing-taxes-multiple-shopify-stores.html "Avalara: Managing taxes across multiple Shopify stores"
[5]: https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/2-4/branches-divisions.html "CRA: GST/HST registration for branches and divisions"
[6]: https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/rc4022/general-information-gst-hst-registrants.html "CRA: General Information for GST/HST Registrants, Nova Scotia HST rate change"
