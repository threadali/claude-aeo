# Where the markup comes from, and how to change it

Find the printer before you write a block. Adding a good block beside a bad one leaves two answers to the same question.

## Find the source

1. View the raw source and search for `ld+json`. Count the blocks.
2. Look at the class or comment on each script tag. Plugins usually sign theirs.
3. Search the source for `itemscope` and `typeof` too. Old themes mark up the HTML itself, and the script in this skill does not read that.
4. Compare the raw source with the page after scripts ran. A block that appears only in the second comes from a tag manager or an app.
5. If the source is still unclear, ask for a copy of the site and turn off one plugin at a time there. Never on the live site.

## Change it, by platform

Names of menus move between versions. Confirm each on the site in front of you.

| Platform | Usually prints | Change it here | Watch for |
|---|---|---|---|
| WordPress with Yoast | One graph with Organization, WebSite, WebPage, Article, breadcrumb | Site representation settings, then the `wpseo_schema_graph` filter | Extra blocks from the theme for the same article |
| WordPress with Rank Math | One graph, type chosen per post type | Titles and meta for defaults, Schema tab per page, `rank_math/json_ld` filter | A default type of Article on service pages |
| WooCommerce | Product and Offer | `woocommerce_structured_data_product` filter, or let the SEO plugin take over | Both printing Product |
| Shopify | Product from the theme, more from review apps | Theme files that hold `ld+json` or the `structured_data` filter | A review app adding a second Product to carry its rating |
| Webflow | Whatever sits in the Schema markup field of Page settings, on paid plans | That field first, or custom code in the page or collection template | A quote inside a rich text field breaking the block |
| Wix | Automatic markup for some page types | The page's advanced SEO settings, up to five blocks a page under 7,000 characters each | Automatic markup that stays on beside yours |
| Squarespace | Its own markup for blog posts, events, products, the organization, local business and website. It cannot be edited | Code injection per page | The built in block that stays beside yours |
| Next.js and similar | Only what you write | A script tag in the server rendered component | Escape `<` as `\u003c` in values that come from users |
| Tag manager | Whatever was pasted once | The tag itself | Nobody remembers it is there. Move it into the page |

## Choose who prints

| Situation | Decision |
|---|---|
| The plugin's graph is right but thin | Keep it, fill its settings, extend through its filter |
| The plugin prints a wrong type on some templates | Turn off that type there, keep the rest |
| The theme and a plugin print the same type | Keep the one fed by live fields. Usually the shop or SEO plugin |
| Nothing prints | One small block per template, fed by fields |
| Values are typed by hand on each page | Move them to fields, or they will be wrong within a season |

## Change it safely

1. Save the current blocks per template, with the date.
2. Change one template on a copy of the site, or on one unimportant page.
3. Run the script and both validators on that page.
4. Roll out to the template, purge caches, fetch three pages logged out.
5. Look at Search Console's reports for the type after Google has had time to recrawl, ideally one to three weeks.

**If something goes wrong**

| What you see | Likely cause | Do |
|---|---|---|
| Items drop to zero in the report | The block no longer parses, or moved behind a script | Compare raw source with the saved copy, restore |
| New warnings, same number of items | Optional fields are missing | Not a fault. Fill those you have, invent none |
| Stars disappear | The rating was removed, or was never allowed | Expected after removing a false rating. Tell the owner before, not after |
| A manual action for structured data | Marked up text that visitors cannot see, or fake reviews | Remove it on every template, then ask for review with a plain list of what changed |
| The panel in search still shows old facts | Other sources say so | `entity-building`, since markup is only one voice |

## What to tell the owner about AI and markup

- Whether any assistant reads JSON-LD when it writes an answer is not settled in public. Treat every claim about it, for or against, as untested.
- To test it on your own site, change markup alone on a few pages, leave similar pages alone, change nothing else, and log both groups with `citation-tracking` for at least two runs. A handful of pages gives a hint, not proof.
- The safe reasons to do the work stay true either way. The facts get checked, the duplicates go, and the types Google still shows remain eligible.
