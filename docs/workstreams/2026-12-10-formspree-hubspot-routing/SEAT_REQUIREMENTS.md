# HubSpot seats for Primal sales Lead routing

**Updated:** December 14, 2026. **Author:** Lead Dev. **Status:** Hold purchase and obtain the lowest-cost itemized HubSpot configuration that preserves existing access. The review must cover account-wide Core repricing, whether Nico's Core seat can be substituted with the required Sales seat, the minimum seat count and timing for any reduction, workflow publishing and the permissions needed for Core recipients to manage Leads and Contacts, onboarding waiver or mandatory scope, itemized proration due now, and the exact existing commitment, renewal amount and date, discounts, and decision deadlines. No purchase, subscription, seat, access, payment, workflow, CRM or storefront change was made.

One Sales Hub Professional seat can cover Nico as the sole workflow administrator for fixed market-segment routing and creation of associated Lead records. It does not grant Sales Workspace access to the rest of the sales team. The subscription must actually include Sales Hub Professional; a Starter Core seat or a free Developer seat is not equivalent. [1] [2] [3] [4]

## HubSpot support confirmation and purchase hold, December 14

HubSpot support confirmed that one Professional seat is enough to create the intended workflows. Matching HubSpot properties to fields on the Primal and Echelon commercial forms will allow HubSpot to create Leads carrying that information. A follow-up was sent to the HubSpot support contact only. No broader approval was requested or recorded, and no subscription or seat change was authorized.

The remaining implementation is to agree the property keys, types and segment options; map the form fields; and configure Contact-based workflow enrollment, associated Lead creation and the approved fixed owner. Product, Quantity and Company / Gym Name must survive the full route, with inquiry context retained on repeat submissions. Matching properties does not replace the workflow action that creates the separate Lead record.

The December 10 controlled Primal tests already verified four Contact receipts and the tested email routes. They reproduced downstream quote-field mapping gaps, Offline attribution and a Contact Sales rapid-submit gap. See the [test record](../2026-12-10-form-delivery-tests/README.md). Separate Lead creation and automated ownership remain unaccepted until tested. Echelon's current forms and properties have not been changed or newly audited in this update.

The current request is for a lowest-cost, itemized configuration that preserves access, not for an immediate upgrade. Confirm whether account-wide Core repricing applies, whether Nico's Core seat can be replaced by the required Sales seat, the minimum seat count and reduction timing, workflow publishing and recipient permissions, onboarding waiver or mandatory scope, proration due now, the existing commitment and renewal terms, discounts, and all decision deadlines. No purchase, activation, access change or configuration change was made.

## Current account and approval checkpoint, December 14

Authenticated inspection still shows the existing Starter subscription. Any Professional configuration may reprice existing Core seats and may include onboarding, so the provider must return an itemized account-specific configuration before approval. Existing access must be preserved while the private seat review determines whether any reduction is permissible.

Only the required HubSpot support follow-up was sent. No broader upgrade was approved. No purchase, subscription or quantity change, user removal, seat assignment, payment method change, workflow or CRM/store change was made. P341 remains In progress.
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

Core seats are priced at the highest purchased subscription tier. Upgrading a mixed Starter account can therefore affect the price of existing Core seats, not just the newly purchased Sales seat. Confirm the account's existing paid-seat count, contract terms, discounts, included seats and onboarding charges before presenting a total cost change to decision-makers. [4] [10]

Enterprise is not technically required for this fixed Lead-creation design. Sales Hub Professional qualifies. No upgrade, trial, seat reassignment or new routing has been activated. The full account-specific configuration is awaiting business approval.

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

## Purchase hold and lowest-cost configuration review, December 14, 2026

The current direction is to hold the purchase and obtain an account-specific, lowest-cost HubSpot configuration that preserves required access. The provider must clarify account-wide Core repricing, the possible Core-to-Sales substitution, minimum seat count and timing for any reduction, workflow publishing and Core recipient Lead/Contact permissions, onboarding waiver or mandatory scope, itemized proration due now, the exact existing commitment and renewal amount/date, discounts, and decision deadlines.

The only confirmed follow-up was sent to the HubSpot support contact. No broader upgrade was approved. No purchase, subscription, seat, access, payment, workflow, CRM or storefront change was made. Private approval materials and any unsent visual communication are not part of this public record.
