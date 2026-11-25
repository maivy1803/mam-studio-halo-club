# Seedance 2.5 / seedance2ai.io: evaluation (2026-11-09)

Nothing installed, no config changed yet. Waiting for the user to choose.

## seedance2ai.io = unofficial reseller
- Its footer and Terms say: "independent... not affiliated with ByteDance". The Terms name no company, no address and no governing law. Contact is support@seedance2ai.io only.
- Domain registered 2026-02-06 (about 9 months old), registrant redacted, transferred 2026-04-10.
- Resells many models (Seedance, Kling, Veo, Wan, Nano Banana, GPT Image...) for credits. Payment goes through Stripe.
- Free tier: Seedance 2.0 Mini only, 1 video a day, 480p, ≤5 s.
- Seedance 2.5 needs a previous purchase. The pricing table lists it only on Standard and above ($24.90/mo, billed annually at $298.80).
- One-time packs: $3.99 for 200 credits, up to $2,499.
- Seedance 2.5 on this site: 5 s at 720p 9:16 = 80 credits ≈ $0.6–2.3, depending on the plan.
- Red flags:
  - A fake countdown timer: "Price held for 29 MIN".
  - The Black Friday discounted annual plans are NOT refundable.
  - The refund window is 7 days, and only if the purchased credits are unused.
  - Claims "native 4K" for 2.5, but its own MCP page says "up to 2K". Official 2.5 is 480p/720p (fal, Ark).
- Few Trustpilot reviews. Similar seedance-* sites get "scam / hard to cancel" reviews.
- Has a remote MCP server: `https://www.seedance2ai.io/api/mcp` (OAuth, credits).
  - The page also says "Let a coding agent read mcp-guide.txt and set it up". Not followed.

## Official / reputable routes
- ByteDance launched Seedance 2.5 around 2026-07-31. The API is on BytePlus ModelArk (intl) and Volcengine Ark (CN).
- fal.ai has `bytedance/seedance-2.5/{text-to-video,image-to-video,reference-to-video}`. Pay as you go:
  - $0.0214 per 1k tokens ≈ $0.47/s at 720p, ≈ $0.22/s at 480p, with audio.
  - fal hosts an MCP server: `https://mcp.fal.ai/mcp`.
- OpenMontage (`C:\Users\PC\tools\OpenMontage`) ALREADY has adapters:
  - `seedance_video`: fal; `model_version: "2.5"`; needs `FAL_KEY` in `.env`.
  - `seedance_ark`: Ark direct, `ARK_API_KEY`. Defaults to the cn-beijing endpoint; for BytePlus intl set `ARK_BASE_URL`.
  - `seedance_replicate`: Replicate; needs `REPLICATE_API_TOKEN`.
  - Read seedance_ark.py: only talks to ARK_BASE_URL plus downloads the result. Clean, with dry_run/cost estimates.

## UPDATE: the user chose kie.ai (they already have an account and 2 API keys)
- kie.ai = API aggregator. Operator reported as NEXUSAI SERVICES LLC (Colorado). Real company; reviews are mixed on reliability.
- Billing: pay as you go, 1 credit ≈ $0.005, credits never expire, failed tasks are not charged.
- Seedance 2.5: model `bytedance/seedance-2-5` (plus a Draft variant, 480p only). Price from $0.085/s (17 credits/s).
- API flow:
  - Submit: `POST https://api.kie.ai/api/v1/jobs/createTask` with header `Authorization: Bearer $KIE_API_KEY` and body `{model, input:{prompt, first_frame_url | reference_image_urls, aspect_ratio "9:16", resolution 480p/720p/1080p, duration 4-30, generate_audio}}`.
  - Poll: `GET /api/v1/jobs/recordInfo?taskId=` until `state` is success or fail; the files are in `data.response.resultUrls`, kept 14 days.
  - Local files: upload first to `https://kieai.redpandaai.co/api/file-stream-upload` (URL kept 24 h).
- Official agent skill: `npx skills add https://kie.ai`. It serves `https://kie.ai/.well-known/agent-skills/kie-models.tar.gz`, sha256 f6247b73…22f.
  - Downloaded and read it: just SKILL.md (Chinese) and references/en.md. Docs only, no scripts, only kie.ai hosts.
  - Staged at `%TEMP%\kie-skill-dl\x`.
- Not recommended: `kie-chat-agents` / docs "Claude Code" page. They reroute Claude Code's own LLM through kie.ai (ANTHROPIC_BASE_URL), which is unrelated to video.
- Waiting on the user to approve copying kie-models into `C:\Users\PC\.claude\skills\kie-models`. Key: user runs `setx KIE_API_KEY ...` themselves.
