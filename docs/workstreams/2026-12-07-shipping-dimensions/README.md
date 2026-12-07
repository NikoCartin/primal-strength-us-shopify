# Primal shipping dimensions: active-catalog audit

**Date:** December 7, 2026. **Owner:** Nicolas Cartin Reyes, Lead Dev. **Status:** Audit complete; shipping correctness and checkout acceptance remain in progress. Documentation only, no production shipping changes.

The complete current active-catalog read covered nine pages, 853 variants and 528 products. The physical Primal-brand scope was 841 variants across 519 products. Eight Echelon variants and four non-shipping variants were explicitly excluded. This scope does not include draft/archived products and does not assert that every active item is published or purchasable.

All 841 physical Primal variants have three positive numbers in the Dimension field. Of these, 838 have positive native shipping weight and three have zero weight. All 154 variants with positive inventory totals have both numerical dimensions and positive native weight. Numerical presence is not a verified packed shipping specification. No zero-weight replacement was guessed.

Official [ShipDuo routing documentation](https://help.shipduo.com/en/article/how-to-set-up-shipduo-metafields-in-shopify-x6bp37/) confirms that blank LTL and small-parcel route modes are valid automatic-packing defaults. They are not missing mandatory fields. No bulk fill of routing overrides was performed. Store-defined choices and public-guide descriptions are not identical, so provider clarification is required before changing existing values. Saved boxes and pallets are reusable containers, not a full SKU package manifest, as described in [ShipDuo package guidance](https://help.shipduo.com/en/article/how-to-add-a-package-in-shipduo-1lxf0p6/).

Stored product gross-weight/packing metadata conflicts with some variant shipping records. Single-active-variant comparisons were separated from multi-variant product metadata. Neither conflicting catalog field was treated as an automatically approved replacement. Current supplier-confirmed active slam-ball numeric envelopes already match live fields. Bulk supplier records remain pack-size-aware holds, never copied to per-piece shipping records or split arithmetically.

Direct ShipDuo dashboard access works through My Browser. The account menu visibly lists both Primal Strength US and Echelon Fit US, confirming that a switch control now exists. Cross-account configuration isolation and Echelon negotiated-rate acceptance were not retested. The embedded Primal Shopify launch still requests an app update/access approval. Shopify shipping-profile inspection was interrupted by browser artifact timeouts. A [Shopify profile backup rate](https://help.shipduo.com/en/article/how-to-activate-shipduo-checkout-rates-on-your-shopify-shipping-profile-16ukjvv/) is distinct from the fallback configured inside ShipDuo.

A reported abandoned-cart shipping concern remains unresolved. Existing quote-log package fingerprints were compared with the current cart, but checkout association and full-item coverage were not proven. No logged carrier amount is certified as the correct replacement total. Detailed cart, quote, dimensions, supplier correspondence and account evidence are intentionally retained privately in the task, not published here.

## Remaining acceptance gates

1. Obtain supplier-confirmed packed gross weights, dimensions, sellable-unit and multi-package scope for unresolved records, including the three zero-weight items.
2. Have ShipDuo reconcile the complete request and package-building trace, including automatic packing where product envelopes cannot fit saved boxes. Select overrides only when supported by the actual packed shipping unit.
3. Verify the separate Shopify backup configuration through responsive authorized access, without changing shipping policy or fallback amounts by inference.
4. Apply evidence-supported corrections with before/after records and pass the complete-cart quote/checkout test. Do not mark shipping completed based on numeric presence alone.

No product dimensions, weights, routing modes, rates, prices, inventory, permissions, orders, shipments or payments were changed. No emails were sent. Private task artifacts contain the full active audit, review candidates, exact-cart comparisons and supporting evidence. Live tracker task P98 remains In progress. The earlier [November 30 handoff](../2026-11-30-shipping-dimensions/README.md) remains historical context.
