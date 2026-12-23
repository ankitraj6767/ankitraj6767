![Ankit Raj — Software Engineer at Blue Yonder, focused on backend systems](./assets/ankit-raj.svg)

[LinkedIn](https://www.linkedin.com/in/ankit-raj-427510216/) &nbsp; · &nbsp; [LeetCode](https://leetcode.com/u/smartwinner/) &nbsp; · &nbsp; [Portfolio source](https://github.com/ankitraj6767/ankitraj_portfolio)

I build **Java 21 and Spring Boot** services for analytics at Blue Yonder. One problem I work on is keeping a pivot table exactly as an analyst left it, from the filters they chose to the rows they expanded.

In my own projects, I like to start with a question that’s easy to miss on the first pass. What happens when a request runs twice, a connection gets reused or a phone goes offline?

## Four backend problems I’ve worked on

### [Eduverse](https://github.com/ankitraj6767/Eduverse) &nbsp; / &nbsp; Can two schools safely share a connection pool?

A database connection can outlive the request that borrowed it. To test tenant isolation, I limited the pool to **one PostgreSQL connection** and checked that the next request inherited no school context after a successful operation, a rollback or a permission revocation.

[Read the Spring Boot integration test →](https://github.com/ankitraj6767/Eduverse/blob/main/apps/api/src/test/java/com/eduverse/TenantConnectionReuseTest.java)

| Project | Edge case | Test scenario |
| :--- | :--- | :--- |
| [**Bites Box**](https://github.com/ankitraj6767/bitesbox) | A customer retries checkout or Razorpay sends a duplicate event. | [Replay the request and check for one order and one event.](https://github.com/ankitraj6767/bitesbox/blob/main/supabase/tests/050_payments_and_idempotency.test.sql) |
| [**NonVeg Junction**](https://github.com/ankitraj6767/non-veg-junction) | Two of a shop’s three units are already reserved. | [Request two more, verify the rejection, then reserve the last one.](https://github.com/ankitraj6767/non-veg-junction/blob/main/supabase/tests/02_inventory_locking_test.sql) |
| [**LedgerPro**](https://github.com/ankitraj6767/ledgerpro) | A ledger entry fails to sync. | [Simulate a failed write and check that the app waits before retrying.](https://github.com/ankitraj6767/ledgerpro/blob/main/test/core/sync/offline_sync_service_test.dart) |

## Beyond the backend

[**ShopHub**](https://github.com/ankitraj6767/ShopHub) uses React and Redux on the frontend, with Express and MongoDB on the backend. It covers product comparison, flash sales and checkout. The [payment controller](https://github.com/ankitraj6767/ShopHub/blob/main/backend/controllers/paymentController.js) shows how the store handles Stripe and Razorpay.
