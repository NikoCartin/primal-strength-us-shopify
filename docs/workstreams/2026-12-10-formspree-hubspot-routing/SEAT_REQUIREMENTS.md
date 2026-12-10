# HubSpot seats for Primal sales Lead routing

**Verified:** December 10, 2026. **Author:** Nicolas Cartin Reyes, Lead Dev. **Status:** Requirements verified; no plan, seat, integration or owner changes made.

One Sales Hub Professional seat can cover Nico as the sole workflow administrator for fixed market-segment routing and creation of associated Lead records. It does not grant Sales Workspace access to the rest of the sales team. The subscription must actually include Sales Hub Professional; a Starter Core seat or a free Developer seat is not equivalent. [1] [2] [3] [4]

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

Enterprise is not technically required for this fixed Lead-creation design. Sales Hub Professional qualifies. No upgrade, trial, seat reassignment or new routing has been activated; Lou and John's business decision remains pending.

## Formspree capture and ownership through APIs

Formspree's native HubSpot plugin creates or updates Contacts and requires Formspree Professional or Business. Those plan names do not mean HubSpot Professional is required for Contact capture. The existing enabled integration is already documented in the [routing investigation](README.md); actual post-release receipt and email delivery remain pending controlled testing. [5]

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
