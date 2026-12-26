# Markup checks, one by one

Mark every line pass, fault, not applicable or not checked. A fault needs the exact value, the page and the block it sits in. "Not applicable" needs the reason. Run the groups that match the page, and always run the first and the last.

Google's requirements move. Where a line leans on Google's documentation it says so, and the page for that type should be opened before you promise a visible result.

## Whole page and graph

| No. | Check | Fault | Fix |
|---|---|---|---|
| G1 | Each block parses as JSON | Trailing comma, curly quotes pasted from a document, an unescaped quote inside an answer | Build the block with the platform's JSON function, never by joining text |
| G2 | `@context` is `https://schema.org` | Missing, or a second vocabulary nobody uses | Add it once per block |
| G3 | One main thing per page, named by `mainEntity` or by being the only large node | Product, Article and Service all claim the page | Keep the one the title is about |
| G4 | Every `{"@id"}` pointer leads to a node defined on this page or at that address | A pointer to an id that no page defines | Define it on its home page, or define it here |
| G5 | Ids are full addresses with a fragment | `"@id": "organization"` or a random string that changes on each load | `https://<domain>/#organization` |
| G6 | An id is used for one thing only | The Person and the ProfilePage share one id | `#person` for the person, the address for the page |
| G7 | One spelling of the domain in all ids and addresses | `www` in one block and bare domain in another | Use the version the site redirects to |
| G8 | Page address in the markup equals the canonical | Tracking parameters, an old slug, the paginated address | Print the canonical field |
| G9 | Text values hold no HTML entities or shortcodes | `&amp;`, `[caption]`, `%%title%%` | Decode before printing |
| G10 | Empty properties are left out | `"telephone": ""`, `"image": null` | Print the property only when the field has a value |
| G11 | Language is right on translated pages | English description on the German page | Print from the translated field, add `inLanguage` |

## Organization

| No. | Check | Fault | Fix |
|---|---|---|---|
| I1 | `name` is the name people use | Tagline, keywords or the city added to it | The trading name only |
| I2 | `legalName` is the registered name, and only when it is public on the site | A guess with "Ltd" added | Copy it from the terms page or the registry |
| I3 | `description` equals the approved sentence | Three versions on three templates | One field, printed everywhere it is needed |
| I4 | `logo` opens, shows the current logo and is a real image file | Old logo, a white logo on nothing, a page address | Google asks for at least 112 by 112 pixels |
| I5 | `sameAs` holds only profiles about this organisation, each open and current | A founder's personal page, a partner, a dead account | Move the founder's link to the Person node |
| I6 | Each listed profile links back to the site | Profile links to an old domain | Correct the profile, then keep the link |
| I7 | `foundingDate` agrees with the about page and the registry | Copyright year used as founding year | Ask when two differ |
| I8 | `contactPoint` names a type and a number that is answered | The web agency's number from launch | The public support or sales number |
| I9 | Parent, brand and product company are separate nodes when they are separate things | One node with all three names | `parentOrganization`, `subOrganization` or `brand` |
| I10 | The subtype is true | "MedicalBusiness" for a wellness shop | The broader type that is certainly right |
| I11 | No rating of the business by itself on its own site | `aggregateRating` in the Organization or LocalBusiness block | Remove. Google treats these as self serving and does not show them |

## People and authorship

| No. | Check | Fault | Fix |
|---|---|---|---|
| P1 | Author is a Person with a name, or an Organization when the firm really signs its work | `"author": "admin"` as a plain string | A Person node with a page address |
| P2 | `author.name` holds the name alone | "By Dr Jane Smith, Editor" | Name in `name`, role in `jobTitle`, title in `honorificPrefix` |
| P3 | Several authors are several nodes | "Jane Smith and Omar Khan" in one name | A list with two Person nodes |
| P4 | The person's page exists, opens and names their experience | The address leads to an empty archive | Write the page first |
| P5 | `sameAs` belongs to this person | Another person of the same name | Open each and match the photo or employer |
| P6 | `knowsAbout` lists subjects the page or their work proves | Fifteen keywords | Ideally three to six |
| P7 | A reviewer is marked as reviewer | Reviewer listed as second author | `reviewedBy` on the WebPage, with the review date visible |
| P8 | A person who has left is still shown truthfully | `worksFor` for someone who left | Remove `worksFor`, keep authorship |

## Articles

| No. | Check | Fault | Fix |
|---|---|---|---|
| A1 | `headline` equals the visible title | The SEO title with the brand on the end | Print the H1 field |
| A2 | `datePublished` never moves | It changes on each edit | Print the first publish date |
| A3 | `dateModified` moves only when content changes | It equals today on every page | Print a field the editor sets |
| A4 | Dates carry a time zone when they carry a time | `2026-03-02 09:00` | `2026-03-02T09:00:00+00:00`, or the date alone |
| A5 | `image` is on this page and shows the subject | Site logo on every article | The main picture |
| A6 | The subtype fits | NewsArticle for an evergreen guide | Article or BlogPosting |
| A7 | Paid pages say so | Hidden text and nothing in the markup | `isAccessibleForFree` with the section that is closed, as Google describes it for paywalls |

## Questions and steps

| No. | Check | Fault | Fix |
|---|---|---|---|
| F1 | Every question is on the page | Extra questions only in the markup | Add to the page, or delete |
| F2 | The answer is whole | A teaser that ends in "read more" | The visible answer, word for word |
| F3 | One FAQPage node | The plugin and the accordion block both print one | Turn off one source |
| F4 | FAQPage is used where the site writes the answers | A forum thread or a product question box marked FAQPage | QAPage, when visitors can post answers |
| F5 | The same block is not printed on every page | Five sitewide questions in the footer template | Keep it on the page that owns the questions |
| F6 | No advertising inside an answer | "Call now for 10 percent off" | Remove it from the page as well |
| F7 | HowTo steps equal the visible steps, in order | Steps merged or renamed | Print from the same list |

## Products and offers

| No. | Check | Fault | Fix |
|---|---|---|---|
| O1 | `name` is the product, without the shop name or sales words | "Buy cheap running shoes online" | Brand, model and what it is |
| O2 | `price` is digits with a full stop for decimals | "$1,299" or "1.299,00" | `1299.00`, with `priceCurrency` as three letters |
| O3 | The price is the one a visitor sees before choosing options | Lowest variant price on every variant | Print the selected variant, or use AggregateOffer with low and high |
| O4 | `availability` follows the stock system | InStock typed into the template | Print from the stock field, including preorder and discontinued |
| O5 | `gtin` has 8, 12, 13 or 14 digits and belongs to this variant | The internal code in the barcode field | `sku` for your code, `gtin` for the barcode, `mpn` for the maker's number |
| O6 | Variants sit in a ProductGroup | Twelve separate products with one name | `productGroupID`, `variesBy` and `hasVariant` |
| O7 | Rating count and value equal what the page shows | Markup says 4.9 from 312, the page shows 4.6 from 40 | One source for both |
| O8 | Reviews belong to this product | The shop's reviews on every product | Remove from products |
| O9 | `priceValidUntil` is in the future, or absent | Last year's date | Remove it, or print from the campaign |
| O10 | Return and delivery terms match the policy page | 30 days in the markup, 14 in the policy | Ask which is right, correct both |
| O11 | Size and weight describe the product | Carton size | Net figures. Name the unit |
| O12 | Properties buyers compare are listed in `additionalProperty` | Only in a picture | Name, value and unit for each |

## Services, places and events

| No. | Check | Fault | Fix |
|---|---|---|---|
| L1 | One LocalBusiness node per real place, each with its own page and id | One node with three addresses | A page and a node for each |
| L2 | Address equals the main map listing | "Suite 4" in one, "Unit 4" in the other | One spelling everywhere |
| L3 | Coordinates point at the door | City centre | Copy from the map listing. Google asks for at least five decimals |
| L4 | Hours are true, split by day, with holidays handled | "9-5", or open all hours for a phone line | `openingHoursSpecification`, with special days dated |
| L5 | `areaServed` names places really served | A copied list of 80 towns | The places with jobs to show |
| L6 | The Service names its provider by id | A second, slightly different company | Point at the Organization |
| L7 | Past events, jobs and offers are gone | A job from two years ago still marked open | Remove the node, or print `validThrough` |

## Data, video and software

| No. | Check | Fault | Fix |
|---|---|---|---|
| D1 | A Dataset has data behind it that a reader can open | A blog post with one statistic | Article only |
| D2 | The Dataset description says what was counted, how many and when | "Our big survey" | Google asks for 50 to 5,000 characters |
| D3 | VideoObject has a name, thumbnail and upload date, and the video plays on this page | Markup for a video that was removed | Remove, or restore the video |
| D4 | Duration follows the standard form | "2:30" | `PT2M30S` |
| D5 | A transcript in the markup is also on the page or in the captions | Markup only | Put it on the page |
| D6 | Software lists the real price, including free as `0` | Price missing with a rating beside it | Offer from the price page |

## Delivery

| No. | Check | Fault | Fix |
|---|---|---|---|
| V1 | The block is in the raw HTML | It appears only after scripts run | Print on the server. Google can read injected markup, others are not known to |
| V2 | Only one system prints each type | Theme, SEO plugin and shop plugin each print Product | See `platforms.md` for where to turn one off |
| V3 | The cached page holds the new block | Old markup for visitors who are not logged in | Purge, then fetch logged out |
| V4 | A page with no product, FAQ or author prints no empty node | `"mainEntity": []` | Wrap the block in a condition |
| V5 | Staging and test shops do not feed live ids | `staging.` in an image or id | Print the domain from the live setting |
| V6 | Every template was looked at, not only the home page | Two of nine templates checked | List the rest as "not checked" |
