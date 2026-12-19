# PharmacyOS ERD Gallery

## Purpose

A local HTML gallery for viewing the complete PostgreSQL ERD
and the five domain-level schema diagrams.

## Open

Open `index.html` in a modern web browser.

## Features

- Dark visual theme.
- Overall schema overview.
- Five domain-level ERD previews.
- PNG and SVG links.
- Table, column, and relationship metrics.
- Links to the schema inventories and documentation.

## Dependencies

No web server, external dashboard service, or JavaScript package
is required. Diagram assets are loaded from local relative paths.

## Source

The gallery presents the diagrams stored in the sibling
`diagrams/` directory. It does not create or modify database objects.
