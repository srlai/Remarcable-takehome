# Decisions

The choices behind the project that the [README](../README.md) doesn't explain. Last updated 2026-12-30.

## Where the product rules are checked

| Rule | Checked by |
|---|---|
| An active product needs at least one category | Admin |
| A category in use can't be deleted, even if its products are inactive | Admin |
| Tag names are locked once created | Admin |
| A category's slug stays the same after a rename, because links use it | Model |
| Category and tag names are unique, ignoring case | Database |
| Price and stock can't be negative | Database |

"Admin" means a script or the Django shell can skip the rule. That is fine while admin is the only place we edit data. If another way to edit is added, it has to check these rules too.

## Product links

A link looks like `blue-cotton-shirt-<public_id>`. Only the public ID at the end is used to find the product, so old links still work after a rename. The API never shows the internal id.

## API

- **No login check:** every endpoint is public and read-only. One that changes data would need a check.
- **`/api/v0/`:** the version lets us change the API later without breaking apps that use it. `v0` means it may still change.
- **Paging:** 20 per page. Categories and tags skip it, because a filter list needs every option.
- **Several categories:** the API accepts more than one, but our page offers one at a time, because that is how people browse a shop.
- **Sorting:** products that tie always keep the same order, so none repeat or go missing between pages.
- **SimpleRouter, not DefaultRouter:** both create the same product URLs. `DefaultRouter` adds a page that lists every endpoint, which `/api/docs/` already does, and links like `/products.json`, which we don't need.

## Left out

| What | Why |
|---|---|
| Creating, updating and deleting through the API | Admin already does it |
| Product variations | Sizes and colours are more than this demo needs |

## Known gaps we accepted

- A staff user who can delete categories but not view products would still see product names on the delete page.
- If the admin account loses its superuser rights, startup doesn't fix it or warn you.
- The JavaScript on the pages has no automated tests.
