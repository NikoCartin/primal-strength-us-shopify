# Primal checkout shipping and PXD2 variant follow-up

**Date:** December 9, 2026 local / December 10 UTC. **Owner:** Nicolas Cartin Reyes, Lead Dev. **Status:** In progress. Heavy-product and mixed-cart shipping acceptance failed; variant fields were subsequently completed, not yet rate-accepted.

USPR0151 offered Free Shipping on its own. A mixed cart containing that heavy product offered only $18.41. Neither result is accepted as a correct complete freight charge. The original cart was restored; no order, payment or financing application was submitted.

## Four sequential checkout cases

Testing used main theme `142304510051`, not a separate unpublished theme. One public business destination in Chattanooga, Tennessee was used. Contact email, telephone and payment fields were left blank. Private evidence retains the full rate observations; checkout tokens, cart attributes and contact details are excluded here.

The original cart, three PSST2037 units and one PSBA2009, offered LTL No LiftGate for $116.52 and LTL LiftGate for $159.32. Selecting LiftGate updated the shipping line and total. These observations verify option selection, not the accuracy of every package specification.

One PSAC0147 offered UPS Ground at $12.72 and FedEx Ground at $17.10. Express Saver, FedEx 2Day and UPS 3 Day Select were also shown. Some displayed transit estimates did not align with their service names and need provider review.

One USPR0151, the 220 lb option, offered only Free Shipping with a five-to-eight-business-day label. Its configured gross shipping weight is 338.4 lb. No membership or discount was present in that test. A targeted Gmail approval search for the SKU/family and free-shipping language returned no matching threads. No SKU-specific free-shipping approval was established.

The mixed cart held one USPR0151 and two PSAC0147 units. Checkout displayed all three units but offered only a generic Shipping line for $18.41, without an LTL choice. Complete heavy-product package coverage and the origin of that rate remain unresolved.

## Both PXD2 variants checked and updated separately

Product `15511436165219` contains PSPR0151, variant `68043449598051`, and USPR0151, variant `68043449630819`. Before this correction, each already required shipping, had native weight 338.4 lb and stored `custom.dimension = 87.8x12.4x12`. Neither had saved route-mode overrides.

The supplier workbook identifies each SKU separately with carton dimensions 223 x 31.5 x 30.5 cm and gross weight 153.5 kg. The December 8 applied workbook also lists both exact variants separately at 87.8 x 12.4 x 12 inches and 338.4 lb. The US row explicitly records one carton per unit; carton-count cells on the kg row are blank. No carton count was copied between SKUs or divided from a bulk weight.

Following the user's explicit requirement to fill each variant, both were saved with these established variant metafields:

- `custom.dimension`: `87.8x12.4x12`.
- `custom.route_mode_ltl`: `direct_pallet`.
- `custom.route_mode_sp`: `as_is`.

The LTL setting uses the supplied manufacturer packaging envelope without an extra boxing step before palletization. The small-parcel setting preserves that envelope rather than choosing another box. Native gross weight and the physical-shipping flag were retained. Separate fresh API reads verified all three values on each variant.

ShipDuo's public guide allows blank route modes as automatic defaults. The correction therefore makes the user's selected per-variant handling explicit; it is not evidence that blank overrides caused Free Shipping. Dimension, Route Mode LTL and Route Mode SP definitions are pinned to the variant owner type in Shopify, not to the parent product. A separate Shipifi Routing definition was not present in the complete variant-definition read. No undocumented namespace/key or arbitrary duplicate weight field was created. [1]

The post-update 100 kg cart reached checkout entry, but a browser session interruption prevented a new rate observation. No post-correction shipping pass is claimed. Original cart contents, order, quantities, properties, note, attributes and subtotal were restored and verified with key-order-independent comparisons.

## Why the product is active without images

The November 30 catalog expansion explicitly authorized purchase availability for PDF-listed products, including zero-stock special orders using the six-week template. The creation input intentionally set this product ACTIVE and both variants to CONTINUE at zero inventory. Shopify events attribute creation and Online Store publication to Manus at December 1, 00:36:32 and 00:39:42 UTC respectively. Those times fall on November 30 locally. The current template remains `six-week-delivery`.

The import plan explicitly recorded `no_verified_media_supplied`. Its submitted product input contained no image files, and the saved initial public record already had an empty gallery. This was omitted media, not a failed Shopify image upload. Purchase publication was not gated on content completeness. Exact product imagery remains an unfinished catalog requirement in P283. The original catalog record documents the source-only content gaps. [2]

Focused UK manufacturer checks found no exact PXD2 stack product image for either SKU. The shroud and two 90 kg multi-rack stacks were rejected as different products. At the user's request, an image request was sent to Jenn Dalgleish and Mark Carragher, copying Lou Lentine and John Santo. It requests original stack-only images and confirmation of which images apply to each kg/lb SKU. The user subsequently approved a seven-day reply monitor, now enabled through December 17 at 01:14:48 UTC. It summarizes replies only, with no automatic replies or follow-ups. The sent receipt is retained privately.

## Remaining shipping work

Trace the heavy and mixed carts through their Shopify shipping-profile assignment and ShipDuo request/package/rate logs. Confirm the source of the free rate and correct it without extending free shipping or guessing a freight price. Retest both variants individually and the mixed cart after any supported rate/profile correction. Verify the separate Shopify backup configuration and preserve approved membership shipping rules.

Sandbox Shopify Admin and ShipDuo dashboard access currently require login; the authorized Shopify connector provided the product and variant evidence above. No rate, profile, discount, inventory quantity, price, product status or theme change was made during this verification. The only catalog writes were the two variants' stated ShipDuo metafields. Image sourcing remains pending with Primal. Tracker P98 and P283 remain In progress.

## John Santo's latest Primal request, checked December 10 at 01:17 UTC

John forwarded Lou's Contact-page request at December 10, 00:40 UTC, asking Nico to handle it. The user requested a review of that message. No changes or reply were authorized or performed in this review. [3]

The request has four parts:

1. Change the top Get in touch email from `cs@echelonfit.com` to `commercialsales@echelonfit.com`.
2. Replace `cs@echelonfit.com` with `primalsupport@echelonfit.com` in both Support form error branches. Preserve the Sales error destination, `commercialsales@echelonfit.com`.
3. In both forms, change segment values to `Education (K-12)`, `Higher Education (Colleges)` and `YMCA & Non-profit`. Add `Other`; retain all remaining values.
4. Add the HubSpot loader for portal `48922039` once before the theme's closing body tag. Keep Formspree as the existing submission route. Lou will enable non-HubSpot form collection and asks for a note when live, followed by one capture test per form.

The live Contact-page top email is still `cs@echelonfit.com`. Both Support error branches still use that inbox. Both required segment dropdowns retain the old values and omit Other. No HubSpot loader appears in the fetched page HTML. ContactSupportForm still posts to Formspree `mdenkadn`; ContactSalesForm posts to `xdaqyvop`. These verify the requested frontend differences, not absent HubSpot integration. No form was submitted. [4]

Correction after the user's clarification: direct read-only My Browser inspection confirmed existing enabled native HubSpot actions on both forms. Both have Overwrite Contact enabled. Sales uses Lead Status New and lifecycle Lead; Support uses Lead Status New and lifecycle Customer. These actions create/update Contacts through Formspree. Frontend error-copy addresses are separate from backend notification recipients. Adding a storefront loader is not a prerequisite for this existing server-side contact route. No second collection route was added. [5] [6]

HubSpot portal `48922039` currently lists Starter Customer Platform in Account and Billing. Its documented Workflows link redirects to an upgrade lock, rather than the workflow inventory or Deleted view. Gmail documents a Sales Hub Professional trial that had expired by September 16, not a verified paid Enterprise cancellation. HubSpot's official paid-downgrade policy switches workflows off and removes access when all qualifying plans are removed, then deletes them after 90 days. The exact expiry/deletion state needs provider confirmation; no workflow was restored or recreated. See the [routing investigation](../2026-12-10-formspree-hubspot-routing/README.md). [7] [8] [9]

## References

[1]: https://help.shipduo.com/en/article/how-to-set-up-shipduo-metafields-in-shopify-x6bp37/ "Official ShipDuo variant fields and routing behavior"
[2]: https://github.com/NikoCartin/primal-strength-us-shopify/blob/main/docs/workstreams/2026-11-30-full-pdf-catalog/README.md "Authorized full-PDF purchase catalog and recorded content gaps"
[3]: https://mail.google.com/mail/?authuser=ncartinreyes%40echelonfit.com#all/1a25d655f40e1948 "John Santo's latest Contact page request, forwarding Lou's requirements"
[4]: https://us.primalstrength.com/pages/contact "Primal US Contact page checked December 10, 2026 at 01:17 UTC"
[5]: https://formspree.io/forms/xdaqyvop/workflow "Primal sales native HubSpot action, verified in My Browser"
[6]: https://formspree.io/forms/mdenkadn/workflow "Primal support native HubSpot action, verified in My Browser"
[7]: https://app.hubspot.com/account-and-billing/48922039/overview "HubSpot portal 48922039 current Starter product list"
[8]: https://mail.google.com/mail/?authuser=ncartinreyes%40echelonfit.com#all/1a0ab4dd07029471 "HubSpot September 16 email confirming Sales Hub trial expiry"
[9]: https://knowledge.hubspot.com/account-management/downgrade-a-paid-subscription "Official HubSpot paid-downgrade workflow effects"
