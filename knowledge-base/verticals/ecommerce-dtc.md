# Klaviyo Strategy: Ecommerce & DTC Brands

## Overview

Ecommerce and Direct-to-Consumer (DTC) brands are Klaviyo's core use case. The platform's real-time event tracking, deep Shopify/WooCommerce integrations, and revenue attribution make it the default choice for brands selling physical products online. For these clients, Klaviyo is best positioned as both a **retention engine** and a **revenue recovery tool**.

---

## Business Goals Klaviyo Serves

| Goal | Klaviyo Capability |
|---|---|
| Recover abandoned revenue | Abandoned cart & browse abandon flows |
| Increase repeat purchase rate | Post-purchase flows, loyalty campaigns |
| Grow email/SMS list | Signup forms, pop-ups, lead capture |
| Reduce churn / lapsing customers | Win-back flows, sunset flows |
| Drive seasonal revenue | Campaign calendar, segmented sends |
| Personalise at scale | Dynamic content, product recommendations |

---

## Priority Flows (in order of implementation)

### Tier 1 — Launch Day (Non-negotiable)
1. **Welcome Series** — 3–5 emails introducing the brand, setting expectations, and driving first purchase
2. **Abandoned Cart** — 2–3 step sequence for users who add to cart but don't purchase
3. **Post-Purchase (First-Time Buyer)** — Thank you + onboarding + review request + upsell/cross-sell

### Tier 2 — Within First 30 Days
4. **Browse Abandonment** — Retarget visitors who viewed a product but didn't add to cart
5. **Winback / Re-engagement** — Target lapsed purchasers (90–180 days no purchase)
6. **Back-in-Stock** — Notify waitlisted subscribers when a product returns

### Tier 3 — Optimisation Phase
7. **Post-Purchase (Repeat Buyer)** — Different messaging for loyal customers
8. **Replenishment Reminder** — For consumable products (e.g., supplements, skincare)
9. **VIP Flow** — Reward top spenders with early access, exclusives
10. **Sunset Flow** — Clean unengaged subscribers before they hurt deliverability

---

## Segmentation Strategy

### Core Segments to Build First

| Segment | Definition | Use |
|---|---|---|
| Active Subscribers | Opened/clicked in last 90 days | Broad campaign sends |
| Engaged Non-Purchasers | Active + never purchased | Conversion campaigns |
| One-Time Buyers | Purchased exactly once | Repeat purchase nurture |
| Loyal / VIP Customers | 3+ purchases or top 10% LTV | Exclusives, early access |
| Lapsed Customers | Purchased 90–180+ days ago, no return | Win-back campaigns |
| Unengaged | No open/click in 180+ days | Sunset / suppression |

### RFM Segmentation (Advanced)
For mature accounts, implement RFM (Recency, Frequency, Monetary) segmentation using Klaviyo's predictive analytics:
- **Champions**: Recent + frequent + high spend → Reward and retain
- **At Risk**: Previously frequent but going quiet → Re-engage urgently
- **Hibernating**: Long lapsed, low activity → Last-chance win-back or suppress

---

## Campaign Calendar Best Practices

### Send Frequency Guidelines
- **Active list (engaged subscribers):** 2–4x per week is sustainable for most brands
- **Broad list:** 1–2x per week to protect deliverability
- **Segmented/personalised sends:** Higher frequency is acceptable with relevance

### Key Campaign Types
- **Promotional campaigns:** Sales, discounts, limited-time offers
- **Content/value campaigns:** Tips, how-tos, brand storytelling (improves engagement ratios)
- **Product launches:** Announce new arrivals to engaged and VIP segments first
- **Replenishment campaigns:** Timed sends based on average order cycle

### Seasonal Calendar (Southern Hemisphere focus)
| Month | Key Event |
|---|---|
| Jan–Feb | Post-Christmas clearance, New Year |
| Mar | Easter / Autumn sales |
| Jun | End of financial year (EOFY) |
| Jul | EOFY follow-up, mid-year refresh |
| Aug | Father's Day (AU) |
| Sep | Spring launch, Father's Day (US/UK) |
| Oct | Halloween, pre-BFCM warm-up |
| Nov | Black Friday / Cyber Monday (BFCM) |
| Dec | Christmas, Boxing Day |

---

## SMS Strategy

SMS should complement, not duplicate, email:
- Use SMS for **time-sensitive** sends: flash sales, abandoned cart nudges, back-in-stock alerts
- Maintain a **separate SMS consent list** — never assume email subscribers have opted in to SMS
- Recommended frequency: **2–4 SMS per month** maximum
- Always include a clear **opt-out mechanism** (STOP keyword)
- Keep messages under 160 characters when possible to avoid message splitting costs

---

## Deliverability Best Practices

1. **Authenticate your domain** — SPF, DKIM, DMARC records must be set before sending
2. **Warm up sending reputation** — For new accounts, start with small engaged segments and scale gradually
3. **Suppress hard bounces immediately** — Klaviyo handles this automatically
4. **Sunset unengaged subscribers** — Anyone who hasn't engaged in 180+ days should be sunset or suppressed
5. **Monitor sender score** — Use Google Postmaster Tools alongside Klaviyo's deliverability hub
6. **Avoid spam trigger words** — FREE, GUARANTEED, CLICK HERE in subject lines hurt inbox placement
7. **Maintain list hygiene** — Run a re-engagement campaign before any major send to a large list

---

## Integration Stack (Typical Ecommerce)

| Integration | Purpose |
|---|---|
| Shopify / WooCommerce | Order, product, and browse event data |
| Yotpo / Okendo / Stamped | Review request triggers |
| LoyaltyLion / Smile.io | Loyalty point events and VIP triggers |
| ReCharge / Skio | Subscription lifecycle events |
| Gorgias / Zendesk | Support ticket events, post-resolution follow-ups |
| Meta Ads / Google Ads | Audience sync for retargeting suppression |

---

## Key Performance Benchmarks (Ecommerce)

| Metric | Good | Strong |
|---|---|---|
| Email open rate | 30–40% | 45%+ |
| Click-through rate | 2–4% | 5%+ |
| Revenue per recipient | $0.05–$0.15 | $0.20+ |
| Flow revenue % of total email revenue | 30–40% | 50%+ |
| List growth rate (monthly) | 3–5% | 8%+ |
| Unsubscribe rate per campaign | <0.3% | <0.1% |

---

## Common Client Mistakes to Avoid

- ❌ Sending to the full list every time (destroys deliverability)
- ❌ No segmentation — treating all subscribers the same
- ❌ Welcome series with only 1 email
- ❌ Abandoned cart flow with only 1 email
- ❌ Ignoring SMS consent compliance
- ❌ Not suppressing unengaged subscribers before major sends
- ❌ Skipping domain authentication
- ❌ No post-purchase flow — missing the highest-intent moment

---

## Quick Wins for New Ecommerce Accounts

1. Set up domain authentication on day 1
2. Connect Shopify and enable all standard tracking events
3. Enable the Klaviyo signup form pop-up with a welcome discount
4. Activate welcome series, abandoned cart, and post-purchase flows immediately
5. Create Active Subscribers and VIP segments before first campaign send
6. Schedule a monthly review of flow performance metrics
