# Primal US: scratch-card popup removed

**Date:** December 8, 2026  
**Author:** Nicolas Cartin Reyes, Lead Dev  
**Status:** Campaign unpublished and persisted state verified

## Request and completed change

Removed the live Alia campaign responsible for the **TRY YOUR LUCK / Scratch below to see what you win** scratch-card popup on Primal US. The identified campaign was smart-testing three scratch-card variants with different timing settings. Unpublishing the parent campaign disables all three together rather than merely dismissing one variant for one browser.

The action was completed through the authenticated Primal Shopify Alia dashboard. The campaign immediately changed to **Unpublished at 7:48 a.m.** and Alia's global status changed to **Not live**, **Alia is hidden**, and **Publish a campaign to enable Alia**. A fresh full-page navigation and subsequent dashboard readback confirmed those states persisted.

## Scope preserved

Alia remains installed. No subscription or billing change, lead or reward deletion, campaign winner selection, or theme deployment was performed. Existing discounts, products, prices, inventory, memberships, cart, checkout and financing configuration were not changed by this operation. This is a campaign-publication change, not a full regression test of those systems.

No changes were made to Echelon stores or other campaigns.

## Verification and limitations

The persisted unpublished campaign state is the primary evidence that the popup has been disabled. Before the change, Alia separately reported a reached visitor allowance and temporary suppression until December 12. Therefore, a storefront visit without a popup would not by itself prove permanent removal. The explicit campaign unpublish means the popup will not simply resume when that allowance resets, unless someone republishes the campaign.

Independent post-change verification used a fresh public browser session. The homepage remained open for more than 15 seconds without a visible scratch-card popup or related teaser. The publicly linked Echelon Connect EX-Pro product page also showed no visible scratch-card popup in its loaded state. No signup, lead, cart, order or reward action was performed. These observations support the removal but do not replace the persisted admin-state proof because the prior quota condition could also suppress the popup. No separate mobile-device acceptance is claimed.

Admin screenshots and operational evidence are retained privately, not published to this repository. The live task tracker records this scoped completion as **P332**; independent Sheets readback verified the saved row. Other-store popup-timing tasks were not marked complete.

## Rollback

If the business later explicitly decides to restore this popup, republish the same parent campaign in Alia. The three variants and their configuration have been preserved. Do not republish as part of unrelated shipping, catalog or CRO work.

## Documentation boundary

This record concerns only the scratch-card popup. Broader CRO work, packed shipping measurements and full-cart ShipDuo checkout acceptance retain their existing independent statuses. No email was sent as part of the popup removal.
