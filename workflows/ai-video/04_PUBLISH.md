# Step 4: Packaging, G3, publish

1. **Packager agent:** write `content/<ID>/<lang>/publish.json` for en, hi and te:
   - a YouTube title that leads with the searchable names ("Arjuna vs Karna …");
   - a description, tags and playlist (*Mahabharata Battles*);
   - `synthetic: true`, Made for Kids: No;
   - an Instagram caption that opens with the question and the episode tag, plus `is_ai_generated: true`.

   Then run `pipeline package-lint <ID>`.
2. **Slots:** propose them to the owner and agree each time. The constraints:
   - weekdays only;
   - not 17:00–20:00 IST;
   - Instagram from 20:00, and the Mac must be awake;
   - no clash with that day's Ramayana slots;
   - the YouTube cap of 6 per 24 h. Ramayana uses 4 a day, so put an AI video on a non-Ramayana day, or upload one language early with its publishAt set.
3. **G3:** the owner approves in chat and records `approve <ID> publish --platform youtube|instagram --langs en,hi,te --at …` in their own terminal.
4. **Publish:** the owner runs `/publish <ID>`. YouTube goes through `publish-queue add` (never `publish-queue run` by hand). Instagram uses its launchd jobs, staged through GitHub releases (`AyushmanKS/reel-staging`).
5. **After publishing:** record the URLs in PROJECT_CONTEXT §22 and in STATUS.md. Pinned comments are added by hand in Studio. Doctor alerts arrive on Telegram.
