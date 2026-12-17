

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# Owner Social Connect Menu — Placement & Navigation Preview

**Status:** Static design and governance preview for TheRules PR #185. It does not implement or deploy a live website menu.

![TRTT Voyage Diamond-first Social Connect navigation](../assets/brand/owner-social-connect-menu.svg)

## Three Live Diamond layout views

Each view below contains its own animated SVG Diamond (orbit motion and a pulsing light ring). These are visual assets for PR review; they do not imply a deployed website.

### 1. Desktop header — Social Connect dropdown
![Desktop header with Live Diamond](../assets/brand/social-connect/header-live-diamond.svg)

### 2. Diamond identity — Social Connect directly underneath
![Social Connect directly below the Live Diamond](../assets/brand/social-connect/diamond-below-live.svg)

### 3. Footer — social directory and Owner information
![Footer with Live Diamond and Social Connect directory](../assets/brand/social-connect/footer-live-diamond.svg)

## Required placement — all navigation surfaces

The Social Connect directory must not be limited to a standalone preview or a single desktop header button. On each eligible, verified-public, Owner-controlled website, adapt the following pattern to the existing design system:

1. **Desktop header menu:** include a clearly labelled **Social Connect** entry. Activating it opens the complete channel directory. Keep product navigation and the primary product action first.
2. **Mobile / compact navigation menu:** include the same **Social Connect** entry and the same approved destinations. Do not hide these links on small screens or require hover.
3. **Diamond identity area:** place the **Social Connect** block directly underneath the existing approved Diamond emblem/artwork. The Diamond remains the visual identity anchor; the contact directory follows beneath it. Preserve the existing Diamond asset and do not replace or redraw protected artwork.
4. **Footer menu:** include a persistent **Social Connect** group with the same channel destinations, alongside compact project navigation and Owner Profile / TheRules links where appropriate.

The header, mobile menu, Diamond section and footer must remain consistent. Do not make the header/footer links decorative; each item must be a semantic, keyboard-accessible link to its intended destination when implemented.

## Approved public destinations

- [LinkedIn](https://www.linkedin.com/in/trttvoyage787950/) — professional profile
- [Facebook](https://www.facebook.com/profile.php?id=61595319351601) — community and updates
- [Pinterest](https://pin.it/6HmlpBGuS) — ideas and inspiration
- [Telegram](https://t.me/TRTTVoyage) — direct contact
- [Telegram News Channel](https://t.me/trttnews24bd) — news and updates
- [WhatsApp Channel](https://whatsapp.com/channel/0029Vb8co9VDeONEz0B5e51M) — broadcast updates
- [Email](mailto:engrtaher2017@gmail.com) — business and collaboration

Use the same approved destination set in desktop, mobile and footer menus. A layout may use a compact visual grouping, but it must not silently omit a channel on one navigation surface.

## Interaction and accessibility requirements for a future implementation

- Use a real button for each expandable menu trigger, with `aria-expanded` and `aria-controls`.
- Use semantic anchors for destinations; support Tab, Enter/Space, Escape and sensible focus return.
- Provide visible focus states, descriptive accessible names and sufficient contrast.
- On small screens, use a touch-friendly menu that exposes the complete channel directory without horizontal overflow.
- External destinations should open safely; email should use a `mailto:` link.
- Do not expose personal phone or mobile-wallet identifiers in these repeated menus.
- Verify every destination and rendered layout before marking implementation PASS.

## Identity boundary

**ABU TAHER — ASHES KING** is the human Founder/Owner and final decision-maker. **DIAMOND KING** is the AI assistant-builder persona only; it is not the Owner or merge authority. Preserve the approved Diamond emblem and place the Social Connect block below it; do not merge or confuse the two identities.

## Evidence boundary

- Updated SVG and this placement specification are intended for the TheRules PR #185 branch.
- The SVG is a static concept preview, not interactive HTML/CSS/JavaScript.
- Actual website integration, responsive browser rendering, keyboard testing, screen-reader testing, destination click-tests and per-site visual review: **NOT TESTED / NOT VERIFIED**.
- Each eligible public website requires its own authorized repository PR. This TheRules PR does not modify or deploy other repositories.
