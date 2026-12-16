Dr. Unslopovich's diagnosis
Verdict: Honest numbers in a tidy receipt; it just fell apart when people made the text bigger or pressed Back.
Stack: Vite + TS in Capacitor WebView (not yet wrapped); iOS + Android
Reviewed: Rechner, Objekte list + detail, Angebote, Pro dialog. Running app in Chromium (390, 320 wide; root font 32px ≈ 200%), keyboard tab order. Not on a device.
Score (before): 15/24 Admitted  Task path 3 · Truth 2 · Native fit ~2 · States ~2 · Access ~2 · Specificity 4
Score (after fixes): 19/24 Outpatient  Task path 3 · Truth 3 · Native fit ~3 · States ~3 · Access ~3 · Specificity 4
Performance: Not profiled. Static leads: none (no lists >20 rows, 21 kB JS).

Critical (fixed)
- src/ui/objekte.ts "Bereich löschen" removed a filled area with no confirm or undo -> confirm when Fläche > 0.
- src/styles.css bon rows + tab labels clipped at 200% text ("1.046,7", "Einstel") -> rows wrap, numbers nowrap right; tab labels capped at 12px with ellipsis.
- src/ui/dom.ts invalid number became 0 silently and showed only red text (wrong price, color-only meaning) -> keep last valid value, visible error text, role=alert, aria-describedby.

Noticeable (fixed)
- src/main.ts hand-built back only: Android back gesture / browser back left the app -> detail is a history entry, popstate returns to list.
- src/styles.css select arrow removed -> chevron restored (inline SVG).
- src/styles.css no Dynamic Type -> html uses -apple-system-body on iOS.

Noticeable (open, v0.2)
- src/ui/pro.ts "Kauf wird in Kürze freigeschaltet" + disabled "Käufe wiederherstellen": a coming-soon state; must not ship (Apple 2.1). Real IAP in v0.2.
- src/ui/angebote.ts "PDF-Angebot" opens the paywall although the PDF does not exist yet. v0.2.
- src/ui/rechner.ts result sits above the inputs; editing lower fields scrolls the price out of view -> sticky one-line total. Ask first (layout change).
- Pro dialog is a centered modal; on a phone a bottom sheet fits better. Minor.

Waived: tracked-caps-label, glow-shadow, focus-removed (see chart).
Worth keeping: receipt result, numbers in mono, one honest example object, empty states with a next step, no popups in the task path, 0 external requests.
Not checked: real devices, VoiceOver/TalkBack, iOS Dynamic Type on device, performance profiling.
