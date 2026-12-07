# ShipDuo: Primal and Echelon store-switch requirement

**Latest:** The [December 7 active shipping audit](../2026-12-07-shipping-dimensions/README.md) confirms direct dashboard access and a visible two-account switch. Dimensions are numerically populated, but packed-data conflicts, zero-weight records and complete-cart checkout acceptance remain open. Blank routing fields are valid automatic defaults. The checkpoint below retains its November 30 date and scope.

**Checkpoint:** November 30, 2026. **Status:** Source-data reconciliation and provider handoff in progress. No production data or shipping configuration was changed by this review.

Primal's ShipDuo account is already configured and working, as confirmed by Nico. The next requirement is to complete the equivalent Echelon Fit US setup and make both accounts accessible from a single ShipDuo dashboard with a store switch similar to Lucky Orange's multi-store navigation.

The switch should let the team move between Primal Strength US and Echelon Fit US to manage each store's products, orders and shipping configuration separately. Existing Primal settings must be preserved. The request is not to recreate Primal, merge the stores' data or duplicate their connections. Quotes should use the appropriate negotiated Echelon FedEx rates, not general public rates.

The supplier handoff uses separate brand-specific shipping workbooks. Each preserves source attribution and flags missing measurements, conflicting values, SKU aliases and multi-carton details. Numerically complete source rows are not automatically ready for import. Lou's Echelon Source of Truth takes precedence as instructed; his authorization to use C and D records is preserved while their confidence labels remain visible.

A specific permission update was displayed when launching ShipDuo from Primal Shopify. Jenn from Primal can approve the pending app update or arrange the required access. This is a launch-path issue, not evidence that the existing Primal setup is absent or globally broken. Direct ShipDuo dashboard access is available through My Browser.

Next: ShipDuo confirms the shared-dashboard/store-switch workflow, completes Echelon setup, imports only suitable reconciled data and verifies Quick Quotes handling-unit prefilling. Existing route modes and carton structure require confirmation. Shipping remains open until the applicable quote and checkout acceptance tests pass.

Detailed supplier workbooks, account-specific snapshots, source emails and private evidence are intentionally excluded from this public repository. They remain available in the task and the authorized supplier email handoff. Prices, inventory, orders and checkout settings were not changed.
