# Primal shipping dimensions: active-catalog audit and corrections

**Date:** December 7, 2026. **Owner:** Nicolas Cartin Reyes, Lead Dev. **Status:** Targeted physical-product corrections verified live; overall shipping correctness and checkout acceptance remain In progress.

## Afternoon correction checkpoint

Following explicit authorization to use AI-assisted estimates when shipping weights are unavailable, three physical accessories with zero native weight received positive provisional packed weights. Each was labeled `estimated_not_measured` in the variant-level `custom.shipping_weight_estimate` JSON metafield before the native weight was changed. The labels retain assumptions, source references, confidence, unchanged/unverified dimensions and replacement instructions. One estimate uses same-product sibling records; two use conservative component-plus-packaging models. These are operational estimates, not manufacturer-measured weights.

A physical kettlebell was also found incorrectly marked as not requiring shipping. Its flag was corrected to require shipping, while its existing weight and dimensions were preserved. The earlier audit scope incorrectly excluded this physical variant based on that flag.

An independent eight-product readback covered 19 variants and verified all four target corrections, all three estimate labels and unchanged dimensions. Three installation-service variants and three digital membership variants remain non-shipping. No nonphysical zero weight was filled as if it were a physical item.

The corrected morning baseline contains **842 physical Primal variants across 519 products**, all with positive native weights and numerical dimension triples. The full baseline remains 853 active variants across 528 products, with eight Echelon-brand variants outside the Primal-brand scope and three Primal service variants excluded as nonphysical. The three digital memberships are already included in the eight Echelon exclusions, not an additional subtraction. These counts derive from the morning snapshot plus targeted correction readback, not a fresh whole-catalog scan. Numerical presence does not establish packed accuracy.

No dimensions, routing modes, rates, prices, inventory quantities, permissions, orders, shipments or payments were changed in the afternoon correction. No email was sent during that correction phase. Private task evidence retains the before/after snapshots, mutation receipts, model calculations and corrected CSVs. Customer/cart details and supplier exports are not published here.

**Follow-up sent at user request, December 7, 20:38 UTC:** Replied in the existing shipping thread to ShipDuo technical owners and the packaging/app-update owners, copying internal stakeholders. Included a correction CSV with estimates clearly identified as provisional. Requested complete-cart package/rate validation, confirmed packed measurements and carton scope, app-update status, and an owner/completion date for each remaining item. This communication does not establish provider resolution or checkout acceptance; P98 remains In progress. Email receipt and detailed contents are retained privately.

## Morning audit, historical context

The complete morning active-catalog read covered nine pages, 853 variants and 528 products. Its original physical scope was 841 variants with 838 positive weights. It excluded the physical kettlebell incorrectly and found the three zero weights now filled above. The morning statements that no live shipping data changed apply only to that audit, not the afternoon correction checkpoint. Active does not necessarily mean published or purchasable; draft and archived products were not included.

Official [ShipDuo routing documentation](https://help.shipduo.com/en/article/how-to-set-up-shipduo-metafields-in-shopify-x6bp37/) confirms that blank LTL and small-parcel modes are valid automatic-packing defaults. They are not missing mandatory fields. No bulk fill of routing overrides was performed. Store-defined choices and public-guide descriptions differ, so existing values should not be changed by inference. Saved boxes and pallets are reusable containers, not a full SKU package manifest, as described in [ShipDuo package guidance](https://help.shipduo.com/en/article/how-to-add-a-package-in-shipduo-1lxf0p6/).

Stored product gross-weight/packing metadata conflicts with some variant records. Single-active-variant comparisons were separated from multi-variant metadata. Neither conflicting field was treated as automatically authoritative. Supplier-confirmed active slam-ball numeric envelopes already match live fields. Bulk records were not copied to per-piece packages or split arithmetically.

Direct ShipDuo access works through My Browser. Its menu visibly lists Primal Strength US and Echelon Fit US, confirming a switch control exists, not verified cross-account isolation or negotiated Echelon-rate acceptance. The embedded Primal Shopify launch still requests an app update/access approval. Shopify shipping-profile inspection was interrupted by browser timeouts. A [Shopify profile backup rate](https://help.shipduo.com/en/article/how-to-activate-shipduo-checkout-rates-on-your-shopify-shipping-profile-16ukjvv/) is distinct from ShipDuo's internal fallback.

The reported abandoned-cart concern remains unresolved. Existing package fingerprints were compared with current cart contents, but exact checkout association and complete coverage were not proven. No logged amount is certified as the correct replacement rate.

## Remaining acceptance work

1. Validate actual packed dimensions, gross weights and sellable-unit/multi-package scope for unresolved records. Replace the three provisional estimates when actual packed measurements become available; the user-authorized estimates are already applied, not blocked pending supplier approval.
2. Reconcile the complete ShipDuo request and package-building trace, including automatic packing where product envelopes cannot fit saved boxes. Select overrides only when supported by the packed shipping unit.
3. Verify the separate Shopify backup configuration through responsive authorized access, without inferring policy or fallback changes.
4. Pass complete-cart quote and customer-checkout testing, plus Echelon negotiated-rate and account-isolation acceptance. Do not close shipping on numeric presence alone.

Live tracker task P98 remains In progress. The earlier [November 30 handoff](../2026-11-30-shipping-dimensions/README.md) remains historical context.
