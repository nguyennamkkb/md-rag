---
title: Test Document
tags: [test, fixture, frontmatter]
date: 2024-01-15
author: NamNL
---

# Test Document

This is a test document with frontmatter for unit testing our markdown parser and frontmatter extractor. It includes multiple sections with enough content to test chunking boundaries.

## Section One

Content for section one. This section has enough text to meet the minimum token threshold for chunking. Adding more text here to make sure the section is long enough for proper testing of heading tree chunking and metadata extraction.

## Section Two

Content for section two. Similarly, this section needs enough text to stand alone as a chunk. The chunker should split on H2 headings and create separate chunks for each section with correct heading chains pointing back to the document name.
