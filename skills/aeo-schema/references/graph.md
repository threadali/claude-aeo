# Linked graph templates

Replace every value in angle brackets. Delete any property you cannot fill truthfully.

## Sitewide identity (home page)

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://<domain>/#organization",
      "name": "<Brand>",
      "url": "https://<domain>/",
      "logo": "https://<domain>/<logo>.png",
      "description": "<One positioning sentence: what it does, for whom, how it differs>",
      "sameAs": ["<official profile url>", "<official profile url>"]
    },
    {
      "@type": "WebSite",
      "@id": "https://<domain>/#website",
      "url": "https://<domain>/",
      "name": "<Brand>",
      "publisher": {"@id": "https://<domain>/#organization"}
    }
  ]
}
```

## Author (bio page)

```json
{
  "@context": "https://schema.org",
  "@type": "Person",
  "@id": "https://<domain>/about/<name>/#person",
  "name": "<Full name>",
  "jobTitle": "<Role>",
  "worksFor": {"@id": "https://<domain>/#organization"},
  "knowsAbout": ["<topic>", "<topic>"],
  "sameAs": ["<public profile url>", "<public profile url>"]
}
```

## Answer page with FAQ

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Article",
      "@id": "https://<domain>/<slug>/#article",
      "headline": "<Visible title>",
      "author": {"@id": "https://<domain>/about/<name>/#person"},
      "publisher": {"@id": "https://<domain>/#organization"},
      "datePublished": "<YYYY-MM-DD>",
      "dateModified": "<YYYY-MM-DD>",
      "isPartOf": {"@id": "https://<domain>/#website"}
    },
    {
      "@type": "FAQPage",
      "@id": "https://<domain>/<slug>/#faq",
      "mainEntity": [
        {
          "@type": "Question",
          "name": "<Visible question>",
          "acceptedAnswer": {"@type": "Answer", "text": "<Visible answer, word for word>"}
        }
      ]
    }
  ]
}
```

Refer to the author and the organisation by id only when those ids are defined in full on the pages they name. If the site cannot do that yet, define them inside this graph.

## Service page

```json
{
  "@context": "https://schema.org",
  "@type": "Service",
  "@id": "https://<domain>/<service>/#service",
  "name": "<Service as named on the page>",
  "serviceType": "<Plain category>",
  "description": "<First sentence of the page>",
  "provider": {"@id": "https://<domain>/#organization"},
  "areaServed": [{"@type": "City", "name": "<Place really served>"}],
  "offers": {"@type": "Offer", "price": "<Number shown on the page>", "priceCurrency": "<GBP>"}
}
```

Leave `offers` out when the page shows no price.

## Product page

```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "@id": "https://<domain>/<product>/#product",
  "name": "<Product name, not the SEO title>",
  "brand": {"@type": "Brand", "name": "<Brand>"},
  "sku": "<SKU>",
  "gtin": "<Barcode number, only when it exists>",
  "image": "https://<domain>/<photo>.jpg",
  "description": "<Visible description>",
  "offers": {
    "@type": "Offer",
    "url": "https://<domain>/<product>/",
    "price": "<Number>",
    "priceCurrency": "<USD>",
    "availability": "https://schema.org/InStock"
  }
}
```

Add `aggregateRating` only when the same rating is visible and comes from real customers.

## Author page as a profile

```json
{
  "@context": "https://schema.org",
  "@type": "ProfilePage",
  "url": "https://<domain>/about/<name>/",
  "mainEntity": {"@id": "https://<domain>/about/<name>/#person"}
}
```

Place it in one `@graph` with the Person node above.

## Original research

```json
{
  "@context": "https://schema.org",
  "@type": "Dataset",
  "name": "<Study name>",
  "description": "<What was counted, sample size and period>",
  "creator": {"@id": "https://<domain>/#organization"},
  "temporalCoverage": "<YYYY-MM-DD/YYYY-MM-DD>",
  "url": "https://<domain>/<study-slug>/",
  "license": "<Address of the licence, if you grant one>"
}
```

## Fields people fill wrongly

| Field | Wrong | Right |
|---|---|---|
| `name` on Organization | "Best Plumber Leeds, Acme" | "Acme Plumbing" |
| `url` on Person | The home page | The person's bio page |
| `sameAs` | A page that only mentions the brand | A page that is about the brand |
| `price` | "From $20" | "20" |
| `dateModified` | Today, printed by the template on every load | The day the content last changed |
| `openingHours` | "9-5" | `Mo-Fr 09:00-17:00` |
| `acceptedAnswer` | A teaser with a link | The full visible answer |
