# HubSpot seats for Primal sales Lead routing

**Updated:** December 14, 2026. **Author:** Lead Dev. **Status:** One Sales Hub Professional seat at the displayed USD90/month remains the public one-seat scope. Full checkout approval remains pending. Existing access is preserved pending a private review of all current seats, including whether any people can be removed or moved to View-only to lower the bill. Field mapping, Lead workflow implementation and acceptance tests remain pending. No purchase or access change was made.

One Sales Hub Professional seat can cover Nico as the sole workflow administrator for fixed market-segment routing and creation of associated Lead records. It does not grant Sales Workspace access to the rest of the sales team. The subscription must actually include Sales Hub Professional; a Starter Core seat or a free Developer seat is not equivalent. [1] [2] [3] [4]

## HubSpot support confirmation, December 14

The team reported a meeting with HubSpot support. Support confirmed one Professional seat is enough to create the intended workflows. Support also confirmed that matching HubSpot properties to fields on the Primal and Echelon commercial forms will allow HubSpot to create Leads carrying that information. The seat-count concern is closed on this basis. This records Nico's direct report; the support transcript or ticket was not independently retrieved in this task.

The remaining implementation is to agree the property keys, types and segment options; map the form fields; and configure Contact-based workflow enrollment, associated Lead creation and the approved fixed owner. Product, Quantity and Company / Gym Name must survive the full route, with inquiry context retained on repeat submissions. Matching properties does not replace the workflow action that creates the separate Lead record.

The December 10 controlled Primal tests already verified four Contact receipts and the tested email routes. They reproduced downstream quote-field mapping gaps, Offline attribution and a Contact Sales rapid-submit gap. See the [test record](../2026-12-10-form-delivery-tests/README.md). Separate Lead creation and automated ownership remain unaccepted until tested. Echelon's current forms and properties have not been changed or newly audited in this update.

A follow-up approval request for one Professional seat at USD90/month was sent on December 14, and approval was subsequently reported. The actual account total and existing Core-seat treatment remain separate from the confirmed seat count. No subscription purchase, activation, CRM or storefront change was performed. This supersedes the earlier pending-approval wording below while preserving that dated checkpoint.

## Latest account and approval checkpoint, December 14

A one-seat Sales Hub Professional scope at the displayed USD90/month was reported as approved; the approval email was not independently retrieved. Dan and HubSpot support had already confirmed that one Professional seat enables the intended fixed-owner, Contact-based associated sales Lead workflow. Property mapping and testing remain pending.

Authenticated inspection still shows the existing Starter subscription. The final Professional checkout includes an upgrade of existing Core seats and required one-time onboarding, beyond the approved single Sales seat. Existing access should be preserved pending a private review of all current seats. The review asks whether any people can be removed or moved to View-only to lower the bill, so no permanent seat-count assumption is made.

At the latest direction, a private approval overview was prepared for the approvers. It includes all current seats for review and asks whether any people can be removed or moved to View-only to lower the bill. Detailed invoice and approval materials remain outside this public repository. The overview was not emailed. This supersedes the earlier recommendation to request a revised provider quote.

Approval for the complete checkout is still required before purchase. No purchase, subscription or quantity change, user removal, seat assignment, payment method change, workflow or CRM/store change was made. P341 remains In progress. Sources: December 14 direction and authenticated account/checkout inspection.

## Requested workflow

The latest requirement is separate HubSpot sales Lead records, not just a Contact with lifecycle Lead or Lead Status New. Formspree continues to create or update the Contact. A Contact-based workflow branches on Market Segment, sets the approved owner, then uses Create record → Lead and associates the Lead to that Contact. Each Lead requires a primary Contact or Company association. Native creation of Lead records requires Sales Hub Professional or Enterprise. Marketing Hub Professional alone does not cover this action. [1] [2] [5]

The workflow can assign the new Lead to a specific user or inherit the enrolled Contact's owner. Lead owner and Contact owner are independent by default, so ownership inheritance or synchronization must be intentionally configured. This is not the paid-seat native rotation action. Duplicate prevention and repeat-inquiry enrollment rules are required before activation. [1] [6]

The historical Primal workflow assigned Contact owners. The Lead-creation step is a newly requested extension, not a recovered feature of the old workflow. The exact owner within each recovered channel pair remains pending approval or workflow recovery.

## Is one Professional seat enough?

For one administrator building and testing the deterministic workflow, a single Sales Professional seat can provide the required feature access, with Workflows Edit and Publish permissions. Lead-object activation also requires Super Admin access. The published Sales Professional package includes one Sales seat. [1] [2] [3] [4]

The other users do not require a Sales seat merely for fixed record ownership. HubSpot permits View-only, Core, Sales or Service users to own records when they have the appropriate object-view permission. View-only users cannot edit Leads or conduct normal CRM sales work. [4] [7]

Core-seat users with appropriate Lead permissions can manage Leads through CRM → Leads. HubSpot's Lead-index documentation specifies Edit/Super Admin permissions for this access, separately from Sales Workspace. A rep who needs Sales Workspace requires an assigned Sales seat. Do not describe one administrator seat as full sales-team access. [4] [8]

If native Rotate record to owner is used instead of fixed assignments, each recipient must have an eligible paid Sales or Service Professional/Enterprise seat. Buying a single seat for Nico does not make other users eligible for that action. [9]

## Published pricing versus account cost

The current public catalog lists Sales Hub Professional starting at USD 100/month per Sales seat and including one Sales seat. It lists USD 1,500 required one-time onboarding and additional Core seats at USD 50/month. These are published starting terms, not the incremental quote for Echelon's current account. [3]

Core seats are priced at the highest purchased subscription tier. Upgrading a mixed Starter account can therefore affect the price of existing Core seats, not just the newly purchased Sales seat. Confirm the account's existing paid-seat count, contract terms, discounts, included seats and onboarding charges before presenting a total cost change to Lou and John. [4] [10]

Enterprise is not technically required for this fixed Lead-creation design. Sales Hub Professional qualifies. No upgrade, trial, seat reassignment or new routing has been activated. The full account-specific checkout is awaiting business approval.

## Formspree capture and ownership through APIs

Formspree's native HubSpot plugin creates or updates Contacts and requires Formspree Professional or Business. Those plan names do not mean HubSpot Professional is required for Contact capture. The existing enabled integration is documented in the [routing investigation](README.md). Four post-release Primal Contact receipts and the tested email delivery routes were verified on December 10; automatic ownership and separate Lead creation remain pending acceptance. [5]

HubSpot's Owners API returns owner IDs that integrations can use for CRM ownership updates. A server-side Contact-routing integration can avoid the native rotation action. This Contact-ownership alternative does not establish that the separately licensed Lead object is available on Starter, and it is not the workflow-based Lead solution now requested. [7] [11]

The [copy-ready Breeze explanation](BREEZE_REPLY.md) includes the new Lead requirement and the one-seat question. P341 remains In progress. The [Contact-page frontend release](../2026-12-10-contact-page-follow-up/README.md) is complete and separate.

## References

[1]: https://knowledge.hubspot.com/workflows/create-records-with-workflows "HubSpot Create record action, Sales Hub requirement for Leads and owner/association setup"
[2]: https://knowledge.hubspot.com/records/create-leads "HubSpot Lead creation, primary associations, activation and seat requirements"
[3]: https://legal.hubspot.com/hubspot-product-and-services-catalog/products "Published Sales Hub Professional included seat and starting/onboarding prices"
[4]: https://knowledge.hubspot.com/account-management/manage-seats "HubSpot seat types, access, permissions and billing commitments"
[5]: https://help.formspree.io/articles/plugins/use-hubspot-to-create-leads-and-contacts "Formspree plugin plans and Contact create/update behavior"
[6]: https://knowledge.hubspot.com/object-settings/sync-lead-ownership-and-activities "Lead versus Contact ownership and synchronization settings"
[7]: https://knowledge.hubspot.com/records/how-to-set-a-record-owner "Basic ownership eligibility and fixed-owner versus rotation assignment"
[8]: https://knowledge.hubspot.com/records/manage-leads "Lead-index permissions and separate Sales Workspace seat requirement"
[9]: https://knowledge.hubspot.com/workflows/assign-and-rotate-record-owners-using-workflows "Native rotation's per-recipient paid-seat eligibility"
[10]: https://legal.hubspot.com/hubspot-product-and-services-catalog "Core-seat pricing at the highest purchased subscription tier"
[11]: https://developers.hubspot.com/docs/api/crm/owners "HubSpot owner IDs for assignment through integrations"

## Approval request sent, December 14 at 16:36 UTC

A follow-up approval request was sent on December 14 for the public one-seat scope at the account-displayed USD90/month, with final charges to be confirmed before activation. No subscription purchase, activation or workflow change was made. The earlier pending-approval statement is historical and superseded.

The private approval communication and detailed account materials are intentionally not linked from this public record. This supersedes the earlier unsent-communication checkpoint above.

## Visual approval draft checkpoint, December 14 at 17:28 UTC

A visual approval email was saved as an unsent Gmail draft for the two approvers. It uses cost callouts, a checkout breakdown, a review of the current seats and a decision request. Full checkout approval remains pending. P341 remains In progress, with no purchase, seat, user, access, subscription, payment, workflow, CRM or store change. The historical previously-sent scope email remains separate and unchanged.

The draft status and private materials are intentionally not linked from this public record.

## Purchase hold and lowest-cost configuration review, December 14, 2026

The current recommendation is to hold the purchase and obtain an account-specific, lowest-cost HubSpot configuration that preserves the required access. Before any approval, clarify how the existing Core seats would be repriced, whether the current Core-to-Sales substitution is required, the minimum seat count and timing for any reduction, whether onboarding can be waived, and the itemized proration plus renewal amount and date. No purchase, access, seat, subscription, payment, workflow, CRM or storefront change was made.

An existing rich-text Gmail draft revision was successfully saved and independently verified at 21:50 UTC for John and Lou only. It remains unsent. Its full roster and visual formatting remain private and are not reproduced here.
