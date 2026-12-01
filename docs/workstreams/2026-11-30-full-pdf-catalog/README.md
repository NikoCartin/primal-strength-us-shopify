# Primal full-PDF catalog purchase implementation: November 30, 2026

**Status: Purchase implementation live; four identity exceptions and content/fulfillment acceptance pending.**

This workstream supersedes the [earlier partial quote-template conversion](../2026-11-30-quote-template-conversion/README.md) for the qualified PDF catalog scope. Its former 161 quote-product and 30 Draft-product holds are historical, not current acceptance gates for this scope. There is no remaining Draft-authorization gate for the PDF implementation. This is not a claim of 100% source coverage, complete public product content or completed fulfillment acceptance.

## Scope and verified implementation

The final Admin readback verified the following sanitized aggregate results. Source-record coverage and canonical physical variants are different measures because confirmed aliases can resolve to one physical choice.

| Measure | Verified result |
|---|---|
| Qualified PDF source records | 572 |
| Source records represented | 568 |
| Canonical physical variants representing those records | 566 |
| ACTIVE products published to Online Store | 370 |
| Product templates within that published scope | 309 `six-week-delivery`, 61 default |
| New products | 83 total: 76 bulk-created families, six other missing exact listings and one distinct Stoltman farmers model |
| Bulk creation | 76 families covering 94 source SKUs; all 76 SpecialOrder and published, with no creation errors |
| Source variants added to existing families | 17 |
| Genuine source-identity exceptions | Four records, detailed below |

The PDF stock date is October 6, 2026, the source-price date is October 7, and the print date is November 30. Historical PDF stock did not overwrite live quantities. The latest authorization included custom-template assignments for PDF-listed Primal products. Unrelated Echelon products, out-of-PDF prices and unrelated template assignments were outside scope. The specialized creation side effect and its repair are documented under preservation.

**Public storefront readback: 370 products, 566 canonical variants and 568 represented source records verified.**

Every mapped variant was present, available for purchase and matched its applicable source MAP/MSRP. Ten initial HTTP 429 responses were resolved by reading the exact public product JSON through the live browser; all ten returned HTTP 200 with correct prices and availability. No unresolved public availability or pricing errors remain within the represented scope. Alias price-precedence exceptions below still apply.

## Technical mechanism

The reusable [`six-week-delivery` product template](../../../templates/product.six-week-delivery.json) uses the US default product layout, normal purchase forms and the existing `primal-variant-stock` helper with `show_dispatch_promise: false`. It does not reuse the historical UK enquiry layout.

Mixed-stock families use the default template and the product-level `SpecialOrder` label. Positive inventory for the selected variant takes precedence over that label and displays In Stock. Zero-stock PDF source choices with inventory policy `CONTINUE` remain purchasable and display the requested six-week policy. This is selected-variant behavior, not permission to fabricate stock or apply one availability message to every choice in a family. Six weeks is the requested policy, not a verified supplier ETA.

Two non-PDF zero-price options remain `DENY` and were rejected by cart-add requests with HTTP 422. They were not enabled as a shortcut to catalog coverage.

## Physical identity and source-price precedence

### Preserved CPU bumper identities

Four CPU bumper SKU corrections were made on the preserved variant IDs according to physical weight. Physical weights and quantities were unchanged.

| Physical weight | Previous SKU | Corrected SKU |
|---|---|---|
| 25 lb | `USWD2121` | `USWD2120` |
| 35 lb | `USWD2122` | `USWD2121` |
| 45 lb | `USWD2123` | `USWD2122` |
| 55 lb | `USWD2124` | `USWD2123` |

Downstream warehouse and ShipDuo historical SKU mappings require synchronization **by physical weight**, not blind reassignment by the old SKU string. Preserved Shopify variant IDs do not make historical external SKU mappings automatically correct.

### Confirmed aliases and distinct models

| Source identity | Confirmed operational identity or boundary |
|---|---|
| Folding `PSTM2807` | Alias of operational `PSTM0807` |
| Leg `PSSS2208` | Alias of `PSSS0208`; the current leg price explicitly supersedes the old source row |
| `PSSS0273` | Alias of `PSSS2273` |
| `PSPR0006a` / `PSPR0006b` | Normalize to `PSPR0006A` / `PSPR0006B` |
| Red `PSAC0026` | Physical alias of current `PSAC2026`; old and current source prices diverge, so this is a disclosed price-precedence exception, not literal equality with every source row |

New `PSSS2154` hack squat, `PSSS3250` V2 sled, `PSST2104` rack and `PSBA2036` Stoltman handles are distinct models, not legacy substitutions. New hip `PSPR2083` and rope `PSPR2087` source choices were added to existing families.

For the separate price-source reconciliation record, see [pricing reconciliation](../2026-11-30-pricing-reconciliation/README.md). This workstream documents physical identity and purchase implementation, not a blanket assertion that every historical price row equals the current listing.

## Actual storefront QA

These are supplied results from actual storefront and native cart/checkout-entry tests, not mockups. Prices below are public USD selling prices and compare-at displays, not dealer prices.

| Test | Observed result | Acceptance limit |
|---|---|---|
| [Austin Olympic Power Bar](https://us.primalstrength.com/products/primal-strength-austin-olympic-power-bar?pb=0) | $590 selling / $779 compare-at; In Stock, Ships in 24 Hours, ChargeAfter display and Add to Cart | Actual live display and public price readback, not a completed order |
| [Commercial Pilates Reformer](https://us.primalstrength.com/products/commercial-pilates-reformer?variant=44397503709283&pb=0) | $3,464 selling / $4,572 compare-at, six-week message and ChargeAfter; actual PDP Add to Cart, cart and checkout entry passed | No shipping address, payment or order |
| New standing abductor `PSSS0289` | Native Add to Cart, cart and fully loaded checkout passed; $3,422 base, $2,908.70 after the existing 15% BFCM discount | No order, address or payment |
| Bulk-created hack squat `PSSS2154` | Native Add to Cart, cart and fully loaded checkout passed with quantity two at $6,125 each and the existing 15% BFCM discount; no availability error | No order, address or payment |
| New monitor `PSRM0111` | Cart API HTTP 200, public price 18900 cents ($189) | API cart-add acceptance, not full checkout acceptance |
| Two non-PDF zero-price options | Cart API HTTP 422; `DENY` retained | Intentionally unavailable |

The original Sandbox cart was restored and verified after QA. No shipping address was entered. These checks do **not** validate shipping-rate acceptance, taxes, payment, a completed order or financing approval. ChargeAfter display is not financing approval. Fulfillment and shipping acceptance remain separate from purchase-entry success; see [shipping dimensions](../2026-11-30-shipping-dimensions/README.md).

### Supplied live captures

These are actual provided public storefront captures, copied without alteration. They document the visible UI, not a new test or a guarantee that every displayed value matches the final readback.

**In-stock Austin bar:** the final live capture shows the selected SKU, $590 / $779, In Stock / Ships in 24 Hours, financing display and native Add to Cart.

![Actual Austin bar storefront capture with in-stock dispatch message, financing display and Add to Cart](screenshots/Primal_In_Stock_Live.webp)

**Six-week reformer:** the capture shows the selected SKU, $3,464 / $4,572, Special Order / Allow 6 Weeks for Delivery and financing display. The separate actual interaction test established cart and checkout entry.

![Actual reformer storefront capture with six-week special-order message and financing display](screenshots/Primal_Six_Week_Live.webp)

## Exceptions and acceptance boundary

Four qualified source records have no verified represented physical identity:

| Source SKU | Unresolved distinction |
|---|---|
| `USSS0207` | Standalone two 220 lb weight stacks, not the full rack with two 200 lb stacks |
| `USSS2077` | Leg extension with no verified alias or new-revision proof linking it to `USSS0077` |
| `PSAC2027` | Black 22 mm option with no verified current price and physical identity against the old codes |
| `PSAC2028` | Purple 32 mm option with no verified current price and physical identity against the old codes |

Six new CPU set choices, `USWD9325`, `USWD9331`, `USWD9326`, `USWD9330`, `USWD9332` and `USWD9334`, **are sellable**. Their exact contents are unresolved. They retain contents-unconfirmed options and source-specific range, count and increment warnings; sellability does not verify the composition of a set.

Seventy-four new source-only families have no verified exact images or packaging specifications. No images, packaging specifications or other product content were invented to fill those gaps. Public PDP content completeness is not claimed. Final public storefront audit results, physical-identity exceptions, exact set contents, content and fulfillment acceptance remain distinct from the live purchase implementation.

## Preservation and rollback

The final preservation audit detected that Shopify's specialized create operation removed the original `Default Title` legacy variants `PSPR0083` and `PSPR0087` when the new source choices were added. Both legacy SKUs were restored at their old selling price, null compare-at, `DENY` policy and zero stock. Replacement variant and inventory IDs were unavoidable.

| Historical legacy identity | Restored technical identity | Required follow-up |
|---|---|---|
| Original `PSPR0083` variant / inventory IDs | Replacement variant / inventory IDs with the same legacy SKU and restored fields | Recheck historical variant links and integration references against the replacement identity |
| Original `PSPR0087` variant / inventory IDs | Replacement variant / inventory IDs with the same legacy SKU and restored fields | Recheck historical variant links and integration references against the replacement identity |

This is a SKU-to-replacement-identity mapping, not a claim that all IDs remained unchanged. Exact historical and replacement identifier mappings belong in the release owner's private preservation record, not in this public document. Warehouse and ShipDuo reconciliation for the CPU corrections remains a separate physical-weight mapping task.

Any rollback must use the recorded pre-change state and account for subsequent orders and integrations. Restore only the intended product assignments, policies, labels, publication and source-price changes; review new products and variants individually rather than blindly deleting families. Never restore live quantities from the historical PDF or delete a template while products still use it. Legacy variant field restoration cannot recover the deleted original IDs, so historical links and integrations require explicit rechecking even after restoration.

No dealer prices, raw inventory counts, private email content, Admin receipts, tokens, credentials or private rollback evidence are included here. This documentation update does not perform operational changes.

## Related records

- [Historical partial quote-template conversion](../2026-11-30-quote-template-conversion/README.md), preserved as dated evidence and superseded for this PDF scope.
- [Pricing reconciliation](../2026-11-30-pricing-reconciliation/README.md), separate price-source workstream.
- [Shipping dimensions](../2026-11-30-shipping-dimensions/README.md), separate packaging and shipping acceptance workstream.
- [Repository index](../../../README.md).
