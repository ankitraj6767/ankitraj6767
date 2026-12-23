![Ankit Raj — Software Engineer at Blue Yonder · Java 21, Spring Boot and distributed systems](./assets/ankit-raj.svg)

<p align="center">
<a href="#projects"><strong>Projects</strong></a> &nbsp; · &nbsp; <a href="#experience">Experience</a> &nbsp; · &nbsp; <a href="#tech-stack">Tech stack</a> &nbsp; · &nbsp; <a href="#activity">Activity</a> &nbsp; · &nbsp; <a href="https://www.linkedin.com/in/ankit-raj-427510216/">LinkedIn</a>
</p>

## Competitive programming

<a href="https://codeforces.com/profile/ankitraj803120"><img width="49%" src="./assets/codeforces.svg" alt="Codeforces — peak rating and contest history for ankitraj803120"></a>
<a href="https://leetcode.com/u/smartwinner/"><img width="49%" src="./assets/leetcode.svg" alt="LeetCode — problems solved by difficulty for smartwinner"></a>

<details>
<summary><strong>Contest profiles and problem solving</strong></summary>

[**Codeforces** · ankitraj803120](https://codeforces.com/profile/ankitraj803120) &nbsp; / &nbsp; [Rating history](https://codeforces.com/contests/with/ankitraj803120) &nbsp; · &nbsp; [**LeetCode** · smartwinner](https://leetcode.com/u/smartwinner/)

I studied Computer Science and Engineering at **NIT Silchar**. I reached [**Candidate Master on Codeforces**](https://codeforces.com/profile/ankitraj803120) and earned the [**Knight badge on LeetCode**](https://leetcode.com/u/smartwinner/).

I usually start with a straightforward solution in C++, identify the repeated work and then look for a better representation. Two questions I carry over into backend work are *what must stay true after each operation?* and *what happens when the input grows?* For inventory, the first question gives me a rule to test after every reservation. The second tells me to look for contention when many customers want the same item.

</details>

## Experience

![NIT Silchar, B.Tech in Computer Science, 2024. Blue Yonder intern from January to June 2024 and software engineer since July 2024.](./assets/career.svg)

<details>
<summary><strong>Blue Yonder · Analytics APIs, saved views and Excel workflows</strong></summary>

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

</details>

## Projects

<p align="center">
<a href="https://github.com/ankitraj6767/Eduverse"><img width="49%" src="./assets/projects/eduverse.svg" alt="Eduverse — School management"></a>
<a href="https://github.com/ankitraj6767/novamart"><img width="49%" src="./assets/projects/novamart.svg" alt="NovaMart — Marketplace events"></a><br>
<a href="https://github.com/ankitraj6767/ledgerpro"><img width="49%" src="./assets/projects/ledgerpro.svg" alt="LedgerPro — Offline bookkeeping"></a>
<a href="https://github.com/ankitraj6767/nexora"><img width="49%" src="./assets/projects/nexora.svg" alt="Nexora — Social feeds"></a>
</p>

<details>
<summary><strong>Services and data · Architecture, code and tests</strong></summary>

### Eduverse

**School management** &nbsp; / &nbsp; Java 21 · Spring Boot · PostgreSQL · Keycloak

**Can one school inherit another school’s database session?** Eduverse supports school-specific roles, guardian relationships, attendance and admissions. A public school lookup can return branding, while staff operations need the correct school context and permissions.

[Repository](https://github.com/ankitraj6767/Eduverse) · [OpenAPI contract](https://github.com/ankitraj6767/Eduverse/blob/main/contracts/openapi/school-directory.yaml) · [Connection reuse test](https://github.com/ankitraj6767/Eduverse/blob/main/apps/api/src/test/java/com/eduverse/TenantConnectionReuseTest.java)

**How I tested database connection reuse**

A connection pool makes this subtle. The request ends, but the PostgreSQL connection stays alive. A test that happens to get a fresh connection every time can miss a cleanup bug.

I constrained the HikariCP pool to **one connection** and checked the PostgreSQL backend ID across requests. The test checks that school context clears after success, rollback and permission revocation. It uses simulated identity claims so it can focus on database isolation. The project is still in development.

### NovaMart

**Multi-vendor marketplace** &nbsp; / &nbsp; PostgreSQL · Event-driven architecture

**What if checkout succeeds just before the notification service goes down?** The buyer has an order, but the seller may never hear about it. NovaMart’s design puts the order, stock update and record of the event in one database transaction.

[Repository](https://github.com/ankitraj6767/novamart) · [Transactional outbox design](https://github.com/ankitraj6767/novamart/blob/main/docs/adr/0005-transactional-outbox.md) · [Inventory locking design](https://github.com/ankitraj6767/novamart/blob/main/docs/adr/0006-inventory-pessimistic-locking.md)

**Follow checkout through the transactional outbox**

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

### LedgerPro

**Offline ledger** &nbsp; / &nbsp; Flutter · Riverpod · Drift · Supabase

A locally saved entry and a remotely confirmed write are two different states. LedgerPro keeps pending changes in Drift so the sync service can track each write separately.

[Repository](https://github.com/ankitraj6767/ledgerpro) · [Sync service](https://github.com/ankitraj6767/ledgerpro/blob/main/lib/core/sync/offline_sync_service.dart) · [Retry tests](https://github.com/ankitraj6767/ledgerpro/blob/main/test/core/sync/offline_sync_service_test.dart) · [Sync limitations](https://github.com/ankitraj6767/ledgerpro/blob/main/docs/sync_architecture.md)

**Inspect the sync queue and retry rules**

1. Select pending changes and failed changes whose retry delay has elapsed.
2. Mark each write `inFlight` before calling the remote API.
3. On success, mark it `synced` and clear the previous error.
4. On failure, record the error and attempt count. Use that count to delay the next attempt.

The tests use an in-memory database and a fake remote writer. That makes it possible to reproduce a failed write and check the retry timing without depending on a real network outage.

### Nexora

**Social platform** &nbsp; / &nbsp; API design · Mobile and web clients

**What should a mobile client know about pagination?** In Nexora’s API contract, the client receives a list of items and an opaque `nextCursor`. It passes that value back to continue browsing without having to reconstruct the server’s sort order.

[Repository](https://github.com/ankitraj6767/nexora) · [API specification](https://github.com/ankitraj6767/nexora/blob/main/docs/api/API_SPEC.md) · [Development status](https://github.com/ankitraj6767/nexora/blob/main/TODO.md)

**How the API handles a reused cursor**

The contract binds the cursor to the user and endpoint that issued it. A different user presenting that cursor receives `400 INVALID_CURSOR`. This gives mobile and web clients a precise error they can handle when an account changes.

</details>

<p align="center">
<a href="https://github.com/ankitraj6767/bitesbox"><img width="49%" src="./assets/projects/bites-box.svg" alt="Bites Box — Restaurant payments"></a>
<a href="https://github.com/ankitraj6767/non-veg-junction"><img width="49%" src="./assets/projects/nonveg-junction.svg" alt="NonVeg Junction — Inventory reservations"></a><br>
<a href="https://github.com/ankitraj6767/ShopHub"><img width="49%" src="./assets/projects/shophub.svg" alt="ShopHub — Online shopping"></a>
<a href="https://github.com/ankitraj6767/restaurant"><img width="49%" src="./assets/projects/savoria.svg" alt="Savoria — Table reservations"></a><br>
<a href="https://github.com/ankitraj6767/Sai-enterprise"><img width="49%" src="./assets/projects/sai-enterprises.svg" alt="Sai Enterprises — Order management"></a>
<a href="https://github.com/ankitraj6767/weatherApplication"><img width="49%" src="./assets/projects/forecastx.svg" alt="ForecastX — Weather and air quality"></a>
</p>

<details>
<summary><strong>Commerce and location services · Architecture, code and tests</strong></summary>

### Bites Box

**Restaurant ordering and delivery** &nbsp; / &nbsp; Flutter · Next.js · Supabase · Razorpay

A customer, a kitchen worker and a delivery partner see different parts of the same order. PostgreSQL calculates prices, discounts, taxes and delivery fees, and checks which actions each role can take.

[Repository](https://github.com/ankitraj6767/bitesbox) · [Architecture](https://github.com/ankitraj6767/bitesbox/blob/main/docs/architecture.md) · [Payment replay tests](https://github.com/ankitraj6767/bitesbox/blob/main/supabase/tests/050_payments_and_idempotency.test.sql)

**Compare the two retry paths**

Two retries can arrive from completely different places.

| Retry | Expected behaviour |
| :--- | :--- |
| The customer submits checkout again after a timeout | The same idempotency key returns the existing order. |
| Razorpay delivers the same webhook again | The provider event ID identifies the original event. The duplicate count increases without storing another payment payload. |

Keeping these cases separate lets the system distinguish a repeated customer request from a repeated payment notification.

### NonVeg Junction

**Local delivery marketplace** &nbsp; / &nbsp; Flutter · PostgreSQL · Supabase

A shop has three units left. Two are already reserved. What should the next customer see?

[Repository](https://github.com/ankitraj6767/non-veg-junction) · [Reservation lifecycle](https://github.com/ankitraj6767/non-veg-junction/blob/main/docs/INVENTORY_LOCKING.md) · [Inventory tests](https://github.com/ankitraj6767/non-veg-junction/blob/main/supabase/tests/02_inventory_locking_test.sql)

**Trace six inventory changes**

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

ShopHub brings product comparison, time-limited offers, cart management and checkout into one storefront. The two controllers above are a useful way to follow a purchase through the backend.

[Repository](https://github.com/ankitraj6767/ShopHub) · [Flash sale controller](https://github.com/ankitraj6767/ShopHub/blob/main/backend/controllers/flashSaleController.js) · [Payment controller](https://github.com/ankitraj6767/ShopHub/blob/main/backend/controllers/paymentController.js)

**Follow a purchase through both controllers**

The flash sale controller handles live offers and purchase requests. The payment controller takes different paths for Stripe payment intents and Razorpay orders, then handles confirmations, provider webhooks and refunds. The interesting part is how both providers map back to the store’s own order record.

### Savoria

**Restaurant reservations** &nbsp; / &nbsp; Next.js · Express · MongoDB

A dinner booking can mean “any table for four” or “that table by the window.” Savoria handles those as separate requests. When a guest chooses a table, the controller checks that table for a conflicting booking. For an open request, it compares reservations with the number of suitable tables.

[Repository](https://github.com/ankitraj6767/restaurant) · [Reservation controller](https://github.com/ankitraj6767/restaurant/blob/main/backend/controllers/reservationController.js)

**What changes between browsing and booking**

The same controller supplies time slots to the booking screen. The useful distinction here is between showing possible times and checking availability again when the guest confirms.

### Sai Enterprises

**Online retail** &nbsp; / &nbsp; React · Express · MongoDB

An earlier e-commerce project that brought together catalogue management, checkout and order tracking. The order controller separates a customer’s order history from administrative operations across orders. It also shows where stock changes enter the order workflow.


[Repository](https://github.com/ankitraj6767/Sai-enterprise) · [Order controller](https://github.com/ankitraj6767/Sai-enterprise/blob/master/backend/controllers/orderControllers.js)

### ForecastX

**Weather and air quality** &nbsp; / &nbsp; Next.js · TypeScript

A city name is useful to a person, but coordinates are a better way to keep several data requests pointed at the same place. ForecastX uses latitude and longitude to request current conditions, forecasts and air quality.

[Repository](https://github.com/ankitraj6767/weatherApplication) · [Weather API client](https://github.com/ankitraj6767/weatherApplication/blob/main/src/lib/weather-api.ts)

**How location affects display times**

The client also handles reverse geocoding, wind directions and time conversion. When someone in Hyderabad looks up another city, the location’s timezone offset determines how local times appear.

</details>

<p align="center">
<a href="https://github.com/ankitraj6767/translator"><img width="49%" src="./assets/projects/real-time-translator.svg" alt="Real-time Translator — Progressive text"></a>
<a href="https://github.com/ankitraj6767/ankitraj_portfolio"><img width="49%" src="./assets/projects/engineering-portfolio.svg" alt="Engineering portfolio — Systems simulations"></a><br>
<a href="https://github.com/ankitraj6767/partofspeech"><img width="49%" src="./assets/projects/parts-of-speech.svg" alt="Parts of Speech — Interactive lessons"></a>
<a href="https://github.com/ankitraj6767?tab=repositories"><img width="49%" src="./assets/projects/all-repositories.svg" alt="All repositories — Explore the source"></a>
</p>

<details>
<summary><strong>Web and learning · Architecture, code and tests</strong></summary>

### Real-time Translator

**Language tools** &nbsp; / &nbsp; Next.js · TypeScript · Server-sent events

The translator supports language detection, terminology preferences and local translation history. I separated the translation request from how the result appears on screen.

[Repository](https://github.com/ankitraj6767/translator) · [Translation route](https://github.com/ankitraj6767/translator/blob/main/src/app/api/translate/route.ts) · [Streaming route](https://github.com/ankitraj6767/translator/blob/main/src/app/api/translate-stream/route.ts)

**How the text reaches the browser**

The streaming route gets the completed translation, divides it into words and sends those segments as server-sent events. That gives the reader progressive text on screen. The wait for the translation provider still happens before the first word appears.

### Engineering portfolio

**Interactive systems lab** &nbsp; / &nbsp; Next.js · TypeScript

The portfolio includes two small simulations that make backend behaviour visible one operation at a time.

[Repository](https://github.com/ankitraj6767/ankitraj_portfolio) · [Simulation models](https://github.com/ankitraj6767/ankitraj_portfolio/blob/main/src/app/lab/models.ts) · [Browser tests](https://github.com/ankitraj6767/ankitraj_portfolio/blob/main/tests/site.spec.ts)

**Try two example inputs**

- **LRU cache.** With capacity two, read A, B, A, then C. The second read of A makes it the most recently used key, so C evicts B. The model records each hit, miss and eviction.
- **Token bucket.** Requests spend tokens. Once the bucket empties, the next request is blocked. Advancing the clock replenishes tokens up to the configured capacity.

### Parts of Speech

**Interactive learning** &nbsp; / &nbsp; HTML · CSS · JavaScript

I split a grammar course into individual lesson pages and gave them a shared quiz script. Each module supplies its own content, while the same JavaScript handles the interaction. That keeps a new lesson small and makes a change to quiz behaviour available across the course.


[Repository](https://github.com/ankitraj6767/partofspeech) · [Quiz logic](https://github.com/ankitraj6767/partofspeech/blob/main/js/quiz.js)

</details>

## Tech stack

![Java, Spring Boot, PostgreSQL, Kafka, React, Flutter, automated testing and Azure delivery](./assets/stack.svg)

<details>
<summary><strong>Tools by engineering area</strong></summary>

| Area | Tools I use |
| :--- | :--- |
| Backend services | Java 21, Spring Boot, Spring Data, Node.js, Express, REST, OpenAPI |
| Storage and messaging | PostgreSQL, MongoDB, Redis, Caffeine, Kafka, Supabase |
| Web and mobile | TypeScript, React, Next.js, Redux, Flutter, Dart, Riverpod, Drift |
| Testing | JUnit 5, Mockito, WireMock, Postman, Playwright, pgTAP |
| Build and delivery | Azure, Docker, GitHub Actions, Gradle, Maven, Git |

</details>

## Activity

[![Total, public and private repository counts, recent public pushes and language shares](./assets/language-snapshot.svg)](./assets/language-snapshot.json)

<details>
<summary><strong>Private work by category and dashboard coverage</strong></summary>

### Private projects

My **40 private repositories** span the following areas as of 23 December 2026.

| Area | Projects |
| --- | --- |
| Education | School management, admissions, career guidance and classroom tools |
| Healthcare | Clinic administration, hospital management and patient relationship management |
| Commerce and operations | Store billing, restaurant management, local delivery and manufacturing |
| Mobility | Transport and fleet management |
| Developer tools | Messaging, AI assistants and full-stack experiments |
| Web and personal apps | Business websites, portfolios, productivity and learning tools |

<sub>Public count refreshed hourly · Push dates and code size cover public work excluding forks and this profile · [Run history](https://github.com/ankitraj6767/ankitraj6767/actions/workflows/update-language-snapshot.yml)</sub>

</details>

<details>
<summary><strong>Browse all 20 public repositories</strong></summary>

- [Ankit-PortFolio](https://github.com/ankitraj6767/Ankit-PortFolio)
- [ankitraj_portfolio](https://github.com/ankitraj6767/ankitraj_portfolio)
- [ankitraj6767](https://github.com/ankitraj6767/ankitraj6767) (profile)
- [bitesbox](https://github.com/ankitraj6767/bitesbox)
- [CI-CD-learning](https://github.com/ankitraj6767/CI-CD-learning)
- [covid19_tracker](https://github.com/ankitraj6767/covid19_tracker)
- [Eduverse](https://github.com/ankitraj6767/Eduverse)
- [Interview_DS_Algo](https://github.com/ankitraj6767/Interview_DS_Algo) (fork)
- [ledgerpro](https://github.com/ankitraj6767/ledgerpro)
- [nexora](https://github.com/ankitraj6767/nexora)
- [non-veg-junction](https://github.com/ankitraj6767/non-veg-junction)
- [novamart](https://github.com/ankitraj6767/novamart)
- [partofspeech](https://github.com/ankitraj6767/partofspeech)
- [restaurant](https://github.com/ankitraj6767/restaurant)
- [Sai-enterprise](https://github.com/ankitraj6767/Sai-enterprise)
- [saiEnterprise](https://github.com/ankitraj6767/saiEnterprise)
- [ShopHub](https://github.com/ankitraj6767/ShopHub)
- [snakegame](https://github.com/ankitraj6767/snakegame)
- [translator](https://github.com/ankitraj6767/translator)
- [weatherApplication](https://github.com/ankitraj6767/weatherApplication)


### Early projects and notes

- [CI/CD learning notes](https://github.com/ankitraj6767/CI-CD-learning) · Build, test and deployment workflows.
- [COVID-19 tracker](https://github.com/ankitraj6767/covid19_tracker) · An earlier React data visualisation project.
- [Snake](https://github.com/ankitraj6767/snakegame) · Browser game in JavaScript.
- [Earlier portfolio](https://github.com/ankitraj6767/Ankit-PortFolio) · React and Vite.

</details>

[![Connect with Ankit Raj on LinkedIn](./assets/contact.svg)](https://www.linkedin.com/in/ankit-raj-427510216/)
