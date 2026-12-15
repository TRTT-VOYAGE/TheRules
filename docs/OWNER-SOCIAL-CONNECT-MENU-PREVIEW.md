# Owner Social Connect Menu — Preview

**Status:** Design preview only. This file documents the proposed navigation pattern; it does not implement a live website menu.

![TRTT Voyage Owner Social Connect Menu](../assets/brand/owner-social-connect-menu.svg)

## Proposed placement

Add a compact **Social Connect** item to the existing website's primary navigation. Activating it opens an accessible dropdown/panel. Keep product navigation and primary calls to action first; social destinations stay grouped in this secondary menu.

## Public destinations

- [LinkedIn](https://www.linkedin.com/in/trttvoyage787950/) — professional profile
- [Facebook](https://www.facebook.com/profile.php?id=61595319351601) — community and updates
- [Pinterest](https://pin.it/6HmlpBGuS) — ideas and inspiration
- [Telegram](https://t.me/TRTTVoyage) — direct contact
- [Telegram News Channel](https://t.me/trttnews24bd) — news and updates
- [WhatsApp Channel](https://whatsapp.com/channel/0029Vb8co9VDeONEz0B5e51M) — broadcast updates
- [Email](mailto:engrtaher2017@gmail.com) — business and collaboration

## Interaction and accessibility requirements for a future implementation

- Use a real button for the menu trigger, with `aria-expanded` and `aria-controls`.
- Support keyboard operation: Tab, Enter/Space, Escape, and sensible focus return.
- Provide visible focus states, descriptive accessible names, and sufficient contrast.
- On small screens, use a touch-friendly panel that does not cover essential navigation.
- External destinations should open safely; email should use a `mailto:` link.
- Do not expose personal phone or mobile-wallet identifiers in this menu.
- Verify every destination and rendered layout before marking implementation PASS.

## Identity boundary

**ABU TAHER — ASHES KING** is the human Founder/Owner and final decision-maker. **DIAMOND KING** is the AI assistant-builder persona only; it is not the Owner or merge authority.

## Evidence boundary

- SVG asset committed to this TheRules PR branch.
- This is a static design preview, not interactive HTML/CSS/JavaScript.
- Website integration, responsive browser rendering, keyboard testing, screen-reader testing, and live link verification: **NOT TESTED / NOT VERIFIED**.
- Each eligible public website requires its own authorized repository PR. This TheRules PR does not modify or deploy other repositories.
