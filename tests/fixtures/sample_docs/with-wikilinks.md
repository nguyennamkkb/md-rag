# Wikilinks Test

This file has various wiki-style links and standard markdown links for testing our link extractor. The extractor should correctly identify and resolve all link types.

## Internal Links Section

- Link to [[Another Page]] which should resolve to Another Page.md in the workspace
- Link with display [[Target Page|Display Text]] showing custom display text
- Link with heading [[Note#Section One]] targeting a specific section
- Link with both anchor and display [[Note#Section Two|See Note Section]]

## Standard Links Section

- Relative link: [Getting Started](./getting-started.md) for cross-document navigation
- External link: [GitHub](https://github.com) which should be skipped by the extractor
- Anchor link: [Configuration](./config.md#features) with section reference
- Image reference: ![Diagram](./diagram.png) with alt text
