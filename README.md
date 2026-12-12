# Paystack payments

Set `PAYSTACK_SECRET_KEY` in the server environment. In the Paystack dashboard,
configure the webhook URL as `https://<your-domain>/orders/payment/webhook/`
and enable the `charge.success` event.

The callback verifies transactions with Paystack, and the webhook verifies
Paystack's HMAC signature. Both paths validate the transaction reference,
amount, and NGN currency before marking an order paid. Stock is checked during
checkout without being reserved, then deducted once when payment succeeds.
If payment succeeds after the ordered quantity is no longer available, the
order is marked paid but remains pending for manual review; this is logged.

# Supabase Storage

The app can use Supabase Storage's S3-compatible API for uploaded media and
collected static files. Create two **public** buckets in Supabase Storage,
`nexra-media` and `nexra-static` (or set different bucket names below). Public
buckets allow anyone with an asset URL to read those files. Keep uploads that
must be private in a separate private bucket.

In Supabase project settings, generate S3 access keys and copy the S3 endpoint
and region from the Storage S3 configuration page. Set these server environment
variables:

```text
SUPABASE_STORAGE_ENABLED=true
SUPABASE_URL=https://<project-ref>.supabase.co
SUPABASE_S3_ENDPOINT_URL=https://<project-ref>.storage.supabase.co/storage/v1/s3
SUPABASE_S3_REGION=<region-from-supabase-s3-settings>
SUPABASE_S3_ACCESS_KEY_ID=<generated-s3-access-key-id>
SUPABASE_S3_SECRET_ACCESS_KEY=<generated-s3-secret-access-key>
SUPABASE_STATIC_BUCKET=nexra-static
SUPABASE_MEDIA_BUCKET=nexra-media
```

Use the generated S3 credentials, not a Supabase `service_role` or anon key.
The S3 credentials grant server-side storage access; do not expose them in
frontend code or commit them to the repository. When Supabase storage is
disabled, Django uses its normal local file storage.

After deploying the settings and credentials, upload the existing local media
files to the media bucket and run:

```sh
python manage.py collectstatic
```

`collectstatic` uploads static assets to the static bucket. Both buckets must
be public for the generated asset URLs to work.

# Google Analytics

To enable Google Analytics 4:

1. Create a GA4 property and add a web data stream for your deployed website in
   Google Analytics.
2. Copy the stream's Measurement ID (it begins with `G-`).
3. Set `GA_MEASUREMENT_ID=G-XXXXXXXXXX` in the server environment and restart
   the application.

The site does not load Google Analytics until a visitor accepts analytics in
the consent prompt. Visitors can decline or reopen the prompt from the footer's
Cookie preferences control. Leave `GA_MEASUREMENT_ID` unset to keep analytics
disabled. Update your Google Analytics data-retention and privacy settings as
appropriate for your business and the regions you serve.

With analytics consent, the storefront records GA4 ecommerce events for
`view_item`, `add_to_cart`, `view_cart`, `remove_from_cart`, `begin_checkout`,
and `purchase`. Purchase events are sent only for confirmed paid orders and
include product/order totals, not customer contact details.

# Store policies

The Privacy Policy, Terms of Service, and Shipping & Returns pages are linked
from the site footer. The returns page currently contains a proposed 7-day
change-of-mind return policy; confirm that it matches your actual operations
and have the policies reviewed for the markets where you sell before launch.
Add a business address when you have one and update the policy pages if your
contact, shipping, or returns practices change.

# Checkout price validation

Checkout totals are calculated from active product variant prices, server-side
shipping rates, and the server-side service fee. If a cart's displayed item
price no longer matches the current catalog price, checkout updates that
cart's price and asks the customer to review the revised total before
initializing payment. Paystack's confirmed amount is checked against the
persisted order total before an order is marked paid.
