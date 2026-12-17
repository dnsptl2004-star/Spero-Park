# Open Questions and Assumptions

## 1. Template Labels Excluded from Build
The supplied client module list contained e-commerce, catalogue, styling/tailoring, and fit-page terms that do not belong to a park and visitor management system. These were treated as template labels and **NOT built**:
- Product Catalogue / SKU / Inventory
- Shopping Cart / Checkout / Online Payment Gateway
- Styling / Tailoring / Alterations
- Fit-Page / Size Guide / Measurements

*Client Confirmation Needed:* Please confirm these template labels can be permanently removed from scope.

## 2. Assumed Modules (M01–M20)
All 20 modules (M01 Home through M20 Site Settings & Audit Log) are **assumed, pending client approval**.

## 3. Open Questions for Client
1. **Legacy Platform Export:** What is the current website's CMS/platform, and can data be exported as CSV/JSON?
2. **Park Timings & Fees:** Are seasonal timings different for summer/winter? Should activity fees be displayed as informational text only?
3. **Group Size Limits:** What is the maximum group size allowed per online visit registration (M11)?
4. **Media Assets:** When will official park photographs and the trail map image be delivered?
5. **Domain & Hosting:** Where will the production Django app be hosted, and what `ALLOWED_HOSTS` domain will be used?
