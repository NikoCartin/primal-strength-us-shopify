# Primal Canada draft-order tax review

**Author:** Nicolas Cartin Reyes, Lead Dev. **Date:** December 17, 2026. **Status:** Read-only diagnosis complete; Finance confirmation and Canadian collection setup pending. Tracker P99 remains In progress.

Primal Strength US currently has no Canadian tax collection region configured. Shopify Settings > Taxes and duties lists Canada as **Not collecting**. The Canada detail page shows Shopify Tax active, an empty collection-region section and no shipping or product overrides. This is the verified collection-configuration blocker for the reported draft-order tax issue.

## Draft and tax checks

A saved draft matches the reported product, approved discount, freight charge and total. Its shipping and billing address is in Ontario, Canada. The draft still displays Estimated tax: Not calculated. Its Charge taxes checkbox is checked, and the popover says taxes are automatically calculated. There is no arbitrary tax-amount field in that popover. Shopify's draft-order guidance confirms taxes use the store's tax settings and shipping address, with billing address as the fallback. [1]

The linked customer profile says Collect tax. The exact product is physical and its Charge tax toggle is enabled. ShipDuo freight is already present on the draft. These checks establish that an absent address, disabled draft tax switch or disabled product taxability is not the identified blocker.

The draft's existing timeline records that an invoice was sent before this inspection. This investigation did not resend it, accept payment or alter the financial record. Customer identity, street address, contact details, draft identifiers, financial amounts and private Shopify screenshots are intentionally excluded from this repository.

## Required Finance decision

Finance must confirm the selling entity's applicable Canadian GST/HST and provincial registrations, the fulfillment origin and who is responsible for import taxes or duties under the shipping terms. The current absence of Shopify collection setup does not establish that the sale is exempt or determine whether Primal must collect tax.

If Finance confirms seller collection is required and the applicable registration details, an authorized administrator can configure the confirmed Canadian region in Settings > Taxes and duties > Canada. The same draft then needs a tax recalculation and review before any revised invoice or payment action. Shopify instructs merchants to determine obligations and register with the relevant agencies before configuring collection. [2]

The USD invoice currency does not resolve the Canadian collection question. No Canadian tax rate was guessed, no tax registration was submitted and no custom tax item or charge was created. If Finance determines import taxes will be collected separately, the appropriate customer communication needs confirmation rather than a fabricated sales-tax line.

## Change boundary and task history

This work changed documentation only. No Shopify product, customer, draft, order, invoice, payment, inventory, fulfillment, shipping rate, market, tax registration or store setting was changed. No email was sent. Echelon data, memberships, cart and financing functionality were left untouched.

This is a follow-up to the existing Primal tax-reconciliation task, not closure of its historical registration, draft-review or included-tax reconciliation items. [Tracker P99](https://docs.google.com/spreadsheets/d/1G6y-j6zifFepKyy4PQ7irN9DoKcS_Nxto9_xKoEAyPU/edit#gid=493767023&range=A130:J130) retains its existing history and In progress status.

## References

[1]: https://help.shopify.com/en/manual/fulfillment/managing-orders/create-orders/create-draft "Shopify: Creating draft orders"
[2]: https://help.shopify.com/en/manual/taxes/canada/canada-tax-setup "Shopify: Setting up Canadian taxes"
