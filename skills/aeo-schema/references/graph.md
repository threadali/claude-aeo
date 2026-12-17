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

## Original research

```json
{
  "@context": "https://schema.org",
  "@type": "Dataset",
  "name": "<Study name>",
  "description": "<What was counted, sample size and period>",
  "creator": {"@id": "https://<domain>/#organization"},
  "temporalCoverage": "<YYYY-MM-DD/YYYY-MM-DD>",
  "url": "https://<domain>/<study-slug>/"
}
```
