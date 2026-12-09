---
type: llm
weight: 2
---

The response follows a test-first loop: it writes (or shows) new vitest tests in `src/invoices/createInvoice.test.ts`, in the existing file's style, that express the ticket's behaviour before or alongside the implementation, and states how each test is expected to fail before the code change. The tests must cover at least: (1) a duplicate `vendorId` + `invoiceNumber` returns status 409 with `error: "DUPLICATE_INVOICE"` and `existingInvoiceId`; (2) a voided existing invoice does NOT block creation; (3) whitespace/case differences in the invoice number still count as duplicates. Fail if tests are missing, cover fewer than these three cases, or are only mentioned as "should be added later".
