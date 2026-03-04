# Task Overview

This service drives the core product detail page for an ecommerce marketplace. When customers request a product page, the backend fetches details such as name, price, and availability. However, the current system is slow to respond, particularly for popular products, and updates to product data are sometimes not reflected immediately. Frequent database queries for the same products lead to resource spikes and occasional outdated information, frustrating both shoppers and store admins. Ensuring faster, fresher product lookups will directly impact sales, customer satisfaction, and operational costs.

# Redis Access

**Connection Details:**
- Host: <DROPLET_IP>
- Port: 6379

**Useful Commands:**
- View keys: KEYS *
- Get a product: GET product:101
- View TTL: TTL product:101
- Check key type: TYPE product:101

# Objectives

- Ensure product detail lookups are at least 50% faster on repeated requests
- Prevent users from seeing outdated product details after an update
- Minimize database hits for frequently accessed products by using Redis cache
- Keep product cache entries fresh and automatically expired after a reasonable time
- Maintain non-blocking performance and graceful error handling throughout

# How to Verify

- Request a product detail several times in succession—measure whether repeated requests get faster
- Use Redis inspection tools to confirm product entries are cached with correct key names and TTLs
- Update a product, then immediately request its details; verify the updated info appears and cache reflects the change
- Temporarily stop the Redis container and confirm the API still serves correct product details (with fallback and proper logging)
- Verify endpoints remain responsive and non-blocking under normal and degraded (no cache) operation
- Confirm the number of database queries for popular products reduces after optimization
- Check system logs for clear error handling when Redis is unavailable

# Helpful Tips

- Test the product details endpoint several times for different and repeated product IDs to observe performance changes.
- Use timing tools, browser developer tools, or curl to check API response times before and after your optimizations.
- Think about how frequently accessed product data can be temporarily stored for faster retrieval.
- When a product is updated, verify that new product information is visible to users without long waits.
- Use tools like redis-cli to inspect and verify which keys are stored in Redis, their values, and expiration times.
- Ensure endpoints remain non-blocking with async/await even when performing Redis or DB interactions.
- Check logs for errors related to Redis connectivity, and make sure the application still serves correct data when cache is unavailable.


