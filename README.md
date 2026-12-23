![Ankit Raj — Software Engineer at Blue Yonder, focused on backend systems](./assets/ankit-raj.svg)

**[Experience](#experience)** &nbsp; · &nbsp; **[Projects](#selected-projects)** &nbsp; · &nbsp; **[Tech stack](#tech-stack)** &nbsp; · &nbsp; **[Algorithms](#algorithms)** &nbsp; · &nbsp; [LinkedIn](https://www.linkedin.com/in/ankit-raj-427510216/) &nbsp; · &nbsp; [Portfolio source](https://github.com/ankitraj6767/ankitraj_portfolio)

I build **Java 21 and Spring Boot** services for enterprise analytics at **Blue Yonder**. Outside work, I build web and mobile products with PostgreSQL, React and Flutter.

The problems I enjoy most hide behind ordinary actions. An analyst reopens a report. A customer taps **Pay** twice. A shop owner records an expense while offline. In each case, the backend has to remember exactly what happened and decide what can safely happen next.

| If you’re interested in… | Start here |
| :--- | :--- |
| Java services and tenant isolation | [Eduverse](#eduverse) · Two schools, one database connection |
| Distributed systems | [NovaMart](#novamart) · What happens after an order commits |
| Payments and inventory | [Bites Box](#bites-box) · [NonVeg Junction](#nonveg-junction) · [ShopHub](#shophub) |
| Mobile data and API design | [LedgerPro](#ledgerpro) · [Nexora](#nexora) |

## Experience

### Blue Yonder · Software Engineer

**Multi-Dimensional Analytics Platform** &nbsp; · &nbsp; July 2024 – present

Imagine an analyst expanding a region into individual stores, filtering to a product family and adding a calculated measure. When they reopen the report, the right numbers are only part of the result. They also need the view they spent time building.

My work spans the services that query, save and export those views.

- **Pivot and chart APIs.** I design REST endpoints and OpenAPI contracts for search, filtering, sorting, session management and the context shared across requests.
- **Saved views.** I’ve worked on restoring expanded rows, user preferences, anchor filters and calculated measures so analysts can continue from where they stopped.
- **Excel workflows.** I use Apache POI for imports and exports, including grouping values by their intersection in the data model, handling blank-cell updates and preserving metadata.
- **Performance.** I’ve worked on reducing response payloads and improving cache behaviour. A useful question in a large pivot view is how much of the underlying data the client actually needs for the current interaction.
- **Testing and delivery.** I use JUnit 5, Mockito and WireMock for service tests, Playwright for browser workflows and Azure for deployment, configuration and monitoring.

**Software Development Engineer Intern** &nbsp; · &nbsp; January – June 2024

I started on the backend integration team, contributing to Java and Spring services and maintaining JSON and YAML configurations for logical models. That work taught me to trace a change from a metadata definition through the API to the view an analyst sees.

## Selected projects

### Eduverse

**School management** &nbsp; / &nbsp; Java 21 · Spring Boot · PostgreSQL · Keycloak

[Repository](https://github.com/ankitraj6767/Eduverse) · [OpenAPI contract](https://github.com/ankitraj6767/Eduverse/blob/main/contracts/openapi/school-directory.yaml) · [Connection reuse test](https://github.com/ankitraj6767/Eduverse/blob/main/apps/api/src/test/java/com/eduverse/TenantConnectionReuseTest.java)

**Can one school inherit another school’s database session?** Eduverse supports school-specific roles, guardian relationships, attendance and admissions. A public school lookup can return branding, while staff operations need the correct school context and permissions.

A connection pool makes this subtle. The request ends, but the PostgreSQL connection stays alive. A test that happens to get a fresh connection every time can miss a cleanup bug.

I constrained the HikariCP pool to **one connection** and checked the PostgreSQL backend ID across requests. The test checks that school context clears after success, rollback and permission revocation. It uses simulated identity claims so it can focus on database isolation. The project is still in development.

### NovaMart

**Multi-vendor marketplace** &nbsp; / &nbsp; PostgreSQL · Event-driven architecture

[Repository](https://github.com/ankitraj6767/novamart) · [Transactional outbox design](https://github.com/ankitraj6767/novamart/blob/main/docs/adr/0005-transactional-outbox.md) · [Inventory locking design](https://github.com/ankitraj6767/novamart/blob/main/docs/adr/0006-inventory-pessimistic-locking.md)

**What if checkout succeeds just before the notification service goes down?** The buyer has an order, but the seller may never hear about it. NovaMart’s design puts the order, stock update and record of the event in one database transaction.

```mermaid
flowchart TD
    A[Checkout] --> B[Lock and check stock]
    B -->|Insufficient| C[Reject reservation]
    B -->|Available| D[Commit order, inventory and outbox event]
    D --> E[Worker claims event]
    E --> F{Published?}
    F -->|Yes| G[Mark published]
    F -->|Retryable failure| H[Schedule retry]
    H --> E
    F -->|Attempts exhausted| I[Dead letter]
```

The worker can retry publication independently of checkout. There’s still a failure window if it publishes successfully and stops before recording success. That’s why consumers need to recognise duplicate events.

### Bites Box

**Restaurant ordering and delivery** &nbsp; / &nbsp; Flutter · Next.js · Supabase · Razorpay

[Repository](https://github.com/ankitraj6767/bitesbox) · [Architecture](https://github.com/ankitraj6767/bitesbox/blob/main/docs/architecture.md) · [Payment replay tests](https://github.com/ankitraj6767/bitesbox/blob/main/supabase/tests/050_payments_and_idempotency.test.sql)

A customer, a kitchen worker and a delivery partner see different parts of the same order. PostgreSQL calculates prices, discounts, taxes and delivery fees, and checks which actions each role can take.

Two retries can arrive from completely different places.

| Retry | Expected behaviour |
| :--- | :--- |
| The customer submits checkout again after a timeout | The same idempotency key returns the existing order. |
| Razorpay delivers the same webhook again | The provider event ID identifies the original event. The duplicate count increases without storing another payment payload. |

Keeping these cases separate lets the system distinguish a repeated customer request from a repeated payment notification.

### NonVeg Junction

**Local delivery marketplace** &nbsp; / &nbsp; Flutter · PostgreSQL · Supabase

[Repository](https://github.com/ankitraj6767/non-veg-junction) · [Reservation lifecycle](https://github.com/ankitraj6767/non-veg-junction/blob/main/docs/INVENTORY_LOCKING.md) · [Inventory tests](https://github.com/ankitraj6767/non-veg-junction/blob/main/supabase/tests/02_inventory_locking_test.sql)

A shop has three units left. Two are already reserved. What should the next customer see?

| Action | On hand | Reserved | Available |
| :--- | ---: | ---: | ---: |
| Start with three units | 3 | 0 | 3 |
| Reserve two | 3 | 2 | 1 |
| Reject a request for two more | 3 | 2 | 1 |
| Reserve the final unit | 3 | 3 | 0 |
| First customer pays for two | 1 | 1 | 0 |
| Last reservation expires | 1 | 0 | 1 |

The key calculation is **available = on hand − reserved**. The reservation function locks the inventory row with `SELECT … FOR UPDATE`, checks availability and updates the reserved quantity in the same transaction. Payment consumes a reservation. Cancellation or expiry releases it.

### ShopHub

**E-commerce storefront** &nbsp; / &nbsp; React · Redux · Express · MongoDB

[Repository](https://github.com/ankitraj6767/ShopHub) · [Flash sale controller](https://github.com/ankitraj6767/ShopHub/blob/main/backend/controllers/flashSaleController.js) · [Payment controller](https://github.com/ankitraj6767/ShopHub/blob/main/backend/controllers/paymentController.js)

ShopHub brings product comparison, time-limited offers, cart management and checkout into one storefront. The two controllers above are a useful way to follow a purchase through the backend.

The flash sale controller handles live offers and purchase requests. The payment controller takes different paths for Stripe payment intents and Razorpay orders, then handles confirmations, provider webhooks and refunds. The interesting part is how both providers map back to the store’s own order record.

### LedgerPro

**Offline ledger** &nbsp; / &nbsp; Flutter · Riverpod · Drift · Supabase

[Repository](https://github.com/ankitraj6767/ledgerpro) · [Sync service](https://github.com/ankitraj6767/ledgerpro/blob/main/lib/core/sync/offline_sync_service.dart) · [Retry tests](https://github.com/ankitraj6767/ledgerpro/blob/main/test/core/sync/offline_sync_service_test.dart) · [Sync limitations](https://github.com/ankitraj6767/ledgerpro/blob/main/docs/sync_architecture.md)

A locally saved entry and a remotely confirmed write are two different states. LedgerPro keeps pending changes in Drift so the sync service can track each write separately.

1. Select pending changes and failed changes whose retry delay has elapsed.
2. Mark each write `inFlight` before calling the remote API.
3. On success, mark it `synced` and clear the previous error.
4. On failure, record the error and attempt count. Use that count to delay the next attempt.

The tests use an in-memory database and a fake remote writer. That makes it possible to reproduce a failed write and check the retry timing without depending on a real network outage.

### Nexora

**Social platform** &nbsp; / &nbsp; API design · Mobile and web clients

[Repository](https://github.com/ankitraj6767/nexora) · [API specification](https://github.com/ankitraj6767/nexora/blob/main/docs/api/API_SPEC.md) · [Development status](https://github.com/ankitraj6767/nexora/blob/main/TODO.md)

**What should a mobile client know about pagination?** In Nexora’s API contract, the client receives a list of items and an opaque `nextCursor`. It passes that value back to continue browsing without having to reconstruct the server’s sort order.

The contract binds the cursor to the user and endpoint that issued it. A different user presenting that cursor receives `400 INVALID_CURSOR`. This gives mobile and web clients a precise error they can handle when an account changes.

## Tech stack

| Area | Tools I use |
| :--- | :--- |
| Backend services | Java 21, Spring Boot, Spring Data, Node.js, Express, REST, OpenAPI |
| Storage and messaging | PostgreSQL, MongoDB, Redis, Caffeine, Kafka, Supabase |
| Web and mobile | TypeScript, React, Next.js, Redux, Flutter, Dart, Riverpod, Drift |
| Testing | JUnit 5, Mockito, WireMock, Postman, Playwright, pgTAP |
| Build and delivery | Azure, Docker, GitHub Actions, Gradle, Maven, Git |

<details>
<summary><strong>Explore the language breakdown across my repositories</strong></summary>

GitHub measures the size of files by language. The chart reflects repository contents, so a large mobile app can outweigh several smaller services.

![Language distribution and frameworks detected in my repositories](./assets/language-snapshot.svg)

[Snapshot data](./assets/language-snapshot.json) · [Generator](./scripts/generate_language_snapshot.py)

</details>

## Algorithms

I studied Computer Science and Engineering at **NIT Silchar** and practise competitive programming on [LeetCode](https://leetcode.com/u/smartwinner/), where I earned the **Knight** badge.

I usually start with a straightforward solution in C++, identify the repeated work and then look for a better representation. Two questions I carry over into backend work are *what must stay true after each operation?* and *what happens when the input grows?* For inventory, the first question gives me a rule to test after every reservation. The second tells me to look for contention when many customers want the same item.

---

**Want to talk about Java services, PostgreSQL or offline-first apps?** [Connect on LinkedIn](https://www.linkedin.com/in/ankit-raj-427510216/) · [Browse my repositories](https://github.com/ankitraj6767?tab=repositories)
