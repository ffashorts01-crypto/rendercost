Page image: https://docs.grok.com/api/og?t=eyJ0aXRsZSI6Ik1vZGVscyAmIHByaWNpbmciLCJ2IjoiOCIsInNjb3BlIjoiZ3Jvay1idWlsZCIsInNlY3Rpb24iOiJHcm9rIEJ1aWxkIn0.A7UbkmfbgGNpe4yUjlfFsJIY5dUanLqwg-UHPWWKn10

Models & pricing | SpaceXSI Docs

#### Models

# Models & pricing

Grok Build supports frontier models from Anthropic, Google, SpaceXSI, and more. Grok Build is sold as part of The X Subscription, one subscription for Grok, Grok Build, and X. Paid plans include a weekly pool of usage for included models, shared across Grok and Grok Build. Third-party models aren't included; on Premium and above you can use them at API list price, paid from prepaid credit.

On Pro, Pro+, Ultra, Start, or a Teams Standard or Premium seat? Those are legacy plans. They keep working as they are, with two monthly usage pools and on-demand usage.

## Plans

| Plan | Included usage | Third-party models |
| --- | --- | --- |
| Free | Limited | Not available |
| Plus | Base | Not available |
| Premium | 4x Plus | API list price, from prepaid credit |
| Super | 15x Plus | API list price, from prepaid credit |
| Ultra | 50x Plus | API list price, from prepaid credit |
| Teams | Matches the seat's tier | API list price plus the Grok Build Token Rate on eligible models |
| Enterprise | Pooled | API list price plus the Grok Build Token Rate on eligible models |

See The X Subscription pricing for monthly and annual prices, which exclude tax.

- Free. Agent and Chat with limited usage.
- Plus. Agent with Grok Build's own models (Grok 4.7, Grok 4.6, Grok 4.5, and Composer 2.5) at fixed settings: Fast is off, effort is medium, and Grok 4.7 uses the 256k context window. Also Grok Chat, Voice, Imagine, Build, and Grok API access. No Auto, Cloud Agents, Automations, Bugbot, Origin, third-party models, or your own API keys.
- Premium. Everything in Plus, with 4x the usage. Adds Cloud Agents and Automations, code hosting on Origin, code review with Bugbot, third-party models at API list price, and Grok Bot.
- Super. Everything in Premium, with 15x Plus usage and priority model access at peak times.
- Ultra. Everything in Super, with 50x Plus usage and earliest access to new products and models.

Premium suits new Agent users, Super suits daily Agent users, and Ultra suits power users running several agents or Automations. See grok.com/pricing for the full feature comparison, including Grok and X benefits.

## Included usage

Each paid plan includes one pool of usage for included models. The pool is shared across everything on your subscription: Agent in the editor, the Grok Build TUI, Cloud Agents, Grok Bot, and the Grok apps. It refreshes weekly, so one heavy day doesn't use up your month.

Different models draw from the pool at different rates. Your remaining usage and next reset date are shown in your editor settings and under Usage at grok.com/dashboard.

### Included models

The pool covers Grok 4.7, Grok 4.6, Grok 4.5, and Composer 2.5. On Teams and Enterprise plans, Grok Build Router picks among included models and third-party models for each Balance or Intelligence request based on your optimization mode; a third-party route bills as third-party usage.

| Name | Provider | Input | Cache write | Cache read | Output | US data residency |
| --- | --- | --- | --- | --- | --- | --- |
| Composer 2.5 | SpaceXSI | $0.5 | - | $0.2 | $2.5 | Yes |
| Composer 2.5 (Fast) | SpaceXSI | $3 | - | $0.5 | $15 | Yes |
| Grok 4.5 | SpaceXSI | $2 | - | $0.5 | $6 | Yes |
| Grok 4.5 (Fast) | SpaceXSI | $4 | - | $1 | $18 | Yes |
| Grok 4.6 | SpaceXSI | $2 | - | $0.5 | $6 | Yes |
| Grok 4.6 (Fast) | SpaceXSI | $4 | - | $1 | $12 | Yes |
| Grok 4.7 | SpaceXSI | $2 | - | $0.5 | $6 | Yes |
| Grok 4.7 (Fast) | SpaceXSI | $4 | - | $1 | $12 | Yes |
| Grok 4.7 500k | SpaceXSI | $4 | - | $1 | $12 | Yes |
| Grok 4.7 500k (Fast) | SpaceXSI | $6 | - | $1.5 | $18 | Yes |

- Grok 4.7, Grok 4.7 (Fast), Grok 4.7 500k, Grok 4.7 500k (Fast): Long context (>256k input tokens) is billed at 2x standard rates, up to 500k
- Grok 4.7, Grok 4.7 (Fast), Grok 4.7 500k, Grok 4.7 500k (Fast): Fast mode is available at 2x pricing
- Grok 4.7, Grok 4.7 (Fast), Grok 4.7 500k, Grok 4.7 500k (Fast): Fast mode for long context (>256k) is billed at 3x standard rates

These rates apply when you buy additional usage beyond the weekly pool.

## Third-party models

Third-party models like Claude and Gemini aren't part of the included pool. On Premium and above, they're available in Grok Build at the model's API list price from the first request, paid from your prepaid credit. Plus and Free don't include third-party models.

### Model pricing

All prices are per million tokens:

| Name | Provider | Input | Cache write | Cache read | Output | US data residency |
| --- | --- | --- | --- | --- | --- | --- |
| Claude Fable 5.2 | Anthropic | $8 | $10 | $0.2 | $40 | Yes |
| Claude Haiku 5.5 | Anthropic | $0.1 | $0.125 | $0.01 | $0.5 | Yes |
| Claude Opus 5.5 | Anthropic | $4 | $5 | $0.2 | $20 | Yes |
| Claude Sonnet 5.5 | Anthropic | $2 | $2.5 | $0.1 | $10 | Yes |
| Gemini 3.1 Pro | Google | $2 | - | $0.2 | $12 | No |
| Gemini 3.8 Flash | Google | $0.75 | - | $0.075 | $3.75 | Yes |
| Gemini 4 Argon | Google | $4 | - | $0.2 | $20 | Yes |
| Gemini 4 Carbon | Google | $4 | - | $0.2 | $20 | Yes |
| Gemini 4 Hydrogen | Google | $1.5 | - | $0.075 | $7.5 | Yes |
| Gemini 4 Neon | Google | $3 | - | $0.15 | $15 | Yes |
| GPT-6 Astra | OpenAI | $10 | $12.5 | $1 | $50 | Yes |
| GPT-6 Luna | OpenAI | $0.1 | $0.125 | $0.01 | $0.5 | Yes |
| GPT-6 Sol | OpenAI | $2 | $2.5 | $0.2 | $10 | Yes |
| GPT-6.1 Sol | OpenAI | $2 | $2.5 | $0.1 | $10 | Yes |
| GPT-6.1 Terra | OpenAI | $1 | $1.25 | $0.05 | $5 | Yes |
| GPT-6.2 Astra | OpenAI | $8 | $10 | $0.4 | $40 | Yes |
| GPT-6.2 Sol | OpenAI | $2 | $2.5 | $0.1 | $10 | Yes |
| Muse Ember 1.1 | Meta | Free | - | Free | Free | No |
| Muse Wonder | Meta | $4 | - | $0.2 | $20 | No |

- Claude Fable 5.2: Requires data retention approval for Enterprise customers, Teams and individual customers with Privacy Mode enabled
- Claude Fable 5.2: Anthropic stores agent input and output data for harm-prevention processes; this data is not used to train or improve Anthropic models or products
- Claude Fable 5.2: Requests that trip a security guardrail are automatically routed to Claude Opus
- Claude Fable 5.2: 20% cheaper than Claude Fable 5.1 on input and output
- Claude Fable 5.2: About 2x the cost of Claude Opus 5.5 on input and output
- Claude Fable 5.2, Claude Haiku 5.5, Claude Opus 5.5, Claude Sonnet 5.5, GPT-6 Astra, GPT-6 Luna, GPT-6 Sol, GPT-6.1 Sol, GPT-6.1 Terra, GPT-6.2 Astra, GPT-6.2 Sol: Requires Max Mode on legacy request-based plans
- Claude Haiku 5.5: Requests above 100k input tokens bill at 5x the standard rates ($0.50/M input, $0.625/M cache write, $0.05/M cache read, $2.50/M output)
- Claude Haiku 5.5: 90% cheaper than Claude 4.5 Haiku on input and output for requests up to 100k input tokens
- Claude Opus 5.5: Fast mode (`claude-opus-5-5-fast`) requires Max Mode on legacy request-based plans
- Claude Opus 5.5: 20% cheaper than Claude Opus 5 on input and output
- Claude Opus 5.5: Prompt-cache reads are $0.20/M (0.05x input), down from 0.10x input on Claude Opus 5
- Claude Opus 5.5: Regional and US-only endpoints are priced 10% higher ($4.40/M input, $22/M output)
- Claude Opus 5.5, Claude Sonnet 5.5: Up to 1M tokens with extended context at the same per-token rates (no long-context surcharge)
- Claude Sonnet 5.5: Same input and output rates as Claude Sonnet 5, with cache reads at $0.10/M instead of $0.20/M
- Claude Sonnet 5.5: US-only endpoints are priced 10% higher ($2.20/M input, $11/M output)
- GPT-6 Astra, GPT-6 Luna, GPT-6 Sol, GPT-6.1 Sol, GPT-6.1 Terra, GPT-6.2 Astra, GPT-6.2 Sol: Agentic and reasoning capabilities
- GPT-6 Astra, GPT-6 Luna, GPT-6 Sol, GPT-6.1 Sol, GPT-6.1 Terra, GPT-6.2 Astra, GPT-6.2 Sol: Fast mode is available at 2x pricing
- GPT-6 Astra, GPT-6 Luna, GPT-6 Sol, GPT-6.1 Sol, GPT-6.1 Terra, GPT-6.2 Astra, GPT-6.2 Sol: Long context supports up to 1M tokens (>272k input tokens bills at 2x input/cache and 1.5x output)
- GPT-6 Astra, GPT-6 Luna, GPT-6 Sol, GPT-6.1 Sol, GPT-6.1 Terra, GPT-6.2 Astra, GPT-6.2 Sol: Fast mode is available for long context (>272k) at 2x Fast input/cache and 1.5x Fast output pricing
- GPT-6 Astra, GPT-6 Luna, GPT-6 Sol, GPT-6.1 Sol, GPT-6.1 Terra, GPT-6.2 Astra, GPT-6.2 Sol: Cache writes are billed at 1.25x the uncached input rate
- GPT-6 Astra, GPT-6 Luna, GPT-6 Sol, GPT-6.1 Sol, GPT-6.1 Terra, GPT-6.2 Astra, GPT-6.2 Sol: Regional and US-only endpoints are priced 10% higher
- GPT-6 Luna: Smallest GPT-6 variant, optimized for cost and speed
- GPT-6.1 Terra: Mid-tier GPT-6 variant between Sol and Luna
- Muse Ember 1.1: Free promotional pricing through December 15, 2026 at 4:00 PM PST. After December 15, 2026: $0.07 input, $0.002 cache read, $0.35 output per 1M tokens
- Muse Ember 1.1, Muse Wonder: Up to 1M tokens in Max Mode at the same per-token rates (no long-context surcharge)
- Muse Wonder: Cached input is billed at $0.20 per million tokens with no separate cache-write charge

Opting in to regional data residency incurs a 10% uplift on Model pricing for eligible Models. See Privacy and Data Governance for details on supported regions, Models, functions and data residency policies.

### Older models

These third-party models no longer appear in the model list. Some are retired, and some you can still pick in the model picker. A model you can still pick bills at these rates, the same way as the models above. All prices are per million tokens:

- Claude 4 Sonnet Anthropic

Input

$3

Cache write

$3.75

Cache read

$0.3

Output

$15

- Thinking variant counts as 2 requests in legacy pricing
- Claude 4 Sonnet 1M Anthropic

Input

$6

Cache write

$7.5

Cache read

$0.6

Output

$22.5

- Thinking variant counts as 2 requests in legacy pricing
- This model can be very expensive due to the large context window
- The cost is 2x when the input exceeds 200k tokens
- Claude 4.5 Haiku Anthropic

Input

$1

Cache write

$1.25

Cache read

$0.1

Output

$5

- Bedrock/Vertex: regional endpoints +10% surcharge
- Cache: writes 1.25x, reads 0.1x
- Claude 4.5 Opus Anthropic

Input

$5

Cache write

$6.25

Cache read

$0.5

Output

$25

- Requires Max Mode on legacy request-based plans
- Claude 4.5 Sonnet Anthropic

Input

$3

Cache write

$3.75

Cache read

$0.3

Output

$15

- Requires Max Mode on legacy request-based plans
- Up to 1M tokens with extended context at the same per-token rates (no long-context surcharge)
- Claude 4.6 Opus Anthropic

Input

$5

Cache write

$6.25

Cache read

$0.5

Output

$25

- Requires Max Mode on legacy request-based plans
- Up to 1M tokens with extended context at the same per-token rates (no long-context surcharge)
- Claude 4.6 Sonnet Anthropic

Input

$3

Cache write

$3.75

Cache read

$0.3

Output

$15

- Requires Max Mode on legacy request-based plans
- Up to 1M tokens with extended context at the same per-token rates (no long-context surcharge)
- Claude 4.7 Opus Anthropic

Input

$5

Cache write

$6.25

Cache read

$0.5

Output

$25

- Requires Max Mode on legacy request-based plans
- Up to 1M tokens with extended context at the same per-token rates (no long-context surcharge)
- Claude Fable 5 Anthropic

Input

$10

Cache write

$12.5

Cache read

$1

Output

$50

- Requires data retention approval for Enterprise customers, Teams and individual customers with Privacy Mode enabled
- Anthropic stores agent input and output data for harm-prevention processes; this data is not used to train or improve Anthropic models or products
- Requests that trip a security guardrail are automatically routed to Claude Opus
- About 2x the cost of Claude Opus 5
- Requires Max Mode on legacy request-based plans
- Claude Fable 5.1 Anthropic

Input

$10

Cache write

$12.5

Cache read

$0.25

Output

$50

- Requires data retention approval for Enterprise customers, Teams and individual customers with Privacy Mode enabled
- Anthropic stores agent input and output data for harm-prevention processes; this data is not used to train or improve Anthropic models or products
- Requests that trip a security guardrail are automatically routed to Claude Opus
- Prompt-cache reads are $0.25/M, 75% below the standard cache-read rate
- About 2.5x the cost of Claude Opus 5.5 on input and output
- Requires Max Mode on legacy request-based plans
- Claude Opus 4.7 (fast mode) Anthropic

Input

$30

Cache write

$37.5

Cache read

$3

Output

$150

- Requires Max Mode on legacy request-based plans
- Limited research preview
- Up to 1M tokens with extended context at the same per-token rates as shorter context
- Claude Opus 4.8 Anthropic

Input

$5

Cache write

$6.25

Cache read

$0.5

Output

$25

- Requires Max Mode on legacy request-based plans
- Fast mode (`claude-opus-4-8-fast`) requires Max Mode on legacy request-based plans
- Fast mode is 3x lower per-token pricing than Opus 4.7 fast mode
- Up to 1M tokens with extended context at the same per-token rates (no long-context surcharge)
- Claude Opus 5 Anthropic

Input

$5

Cache write

$6.25

Cache read

$0.5

Output

$25

- Requires Max Mode on legacy request-based plans
- Fast mode (`claude-opus-5-fast`) requires Max Mode on legacy request-based plans
- Up to 1M tokens with extended context at the same per-token rates (no long-context surcharge)
- Claude Sonnet 5 Anthropic

Input

$2

Cache write

$2.5

Cache read

$0.2

Output

$10

- Requires Max Mode on legacy request-based plans
- Up to 1M tokens with extended context at the same per-token rates (no long-context surcharge)
- Uses an updated tokenizer, so the same input can map to more tokens
- DeepSeek V4.1 Flash 1017 DeepSeek

Input

$0.3

Cache write

-

Cache read

$0.006

Output

$1.2
- Gemini 2.5 Flash Google

Input

$0.3

Cache write

-

Cache read

$0.03

Output

$2.5
- Gemini 3 Flash Google

Input

$0.5

Cache write

-

Cache read

$0.05

Output

$3
- Gemini 3 Pro Google

Input

$2

Cache write

-

Cache read

$0.2

Output

$12
- Gemini 3 Pro Image Preview Google

Input

$2

Cache write

-

Cache read

$0.2

Output

$12

- Native image generation model optimized for speed, flexibility, and contextual understanding
- Text input and output priced the same as Gemini 3 Pro
- Image output: $120/1M tokens (~$0.134 per 1K/2K image, ~$0.24 per 4K image)
- Preview models may change before becoming stable and have more restrictive rate limits
- Gemini 3.5 Flash Google

Input

$1.5

Cache write

-

Cache read

$0.15

Output

$9
- Gemini 3.5 Flash Lite Google

Input

$0.3

Cache write

-

Cache read

$0.03

Output

$2.5

- Used only for the Auto-review classifier. It is not selectable as a chat or agent model
- Gemini 3.6 Flash Google

Input

$1.5

Cache write

-

Cache read

$0.15

Output

$7.5
- Gemini 3.7 Flash Google

Input

$0.75

Cache write

-

Cache read

$0.075

Output

$3.75
- GLM 5.2 Z.ai

Input

$1.4

Cache write

-

Cache read

$0.26

Output

$4.4
- GLM 5.3 Z.ai

Input

$1.4

Cache write

-

Cache read

$0.26

Output

$4.4

- Same per-token rates as GLM 5.2
- GLM 5.3 Flash Z.ai

Input

$0.15

Cache write

-

Cache read

$0.029

Output

$0.5
- Kimi K2.7 Code Moonshot

Input

$0.95

Cache write

-

Cache read

$0.19

Output

$4
- Kimi K3 Moonshot

Input

$3

Cache write

-

Cache read

$0.3

Output

$15

- Requires Max Mode on legacy request-based plans
- Up to 1M tokens with extended context at the same per-token rates (no long-context surcharge)
- No separate cache-write fee
- Muse Spark 1.3 Meta

Input

$1.25

Cache write

-

Cache read

$0.15

Output

$4.25

- Requires Max Mode on legacy request-based plans
- Up to 1M tokens in Max Mode at the same per-token rates (no long-context surcharge)
- Cached input is billed at $0.15 per million tokens with no separate cache-write charge

| Name | Provider | Input | Cache write | Cache read | Output |
| --- | --- | --- | --- | --- | --- |
| Claude 4 Sonnet | Anthropic | $3 | $3.75 | $0.3 | $15 |
| Claude 4 Sonnet 1M | Anthropic | $6 | $7.5 | $0.6 | $22.5 |
| Claude 4.5 Haiku | Anthropic | $1 | $1.25 | $0.1 | $5 |
| Claude 4.5 Opus | Anthropic | $5 | $6.25 | $0.5 | $25 |
| Claude 4.5 Sonnet | Anthropic | $3 | $3.75 | $0.3 | $15 |
| Claude 4.6 Opus | Anthropic | $5 | $6.25 | $0.5 | $25 |
| Claude 4.6 Sonnet | Anthropic | $3 | $3.75 | $0.3 | $15 |
| Claude 4.7 Opus | Anthropic | $5 | $6.25 | $0.5 | $25 |
| Claude Fable 5 | Anthropic | $10 | $12.5 | $1 | $50 |
| Claude Fable 5.1 | Anthropic | $10 | $12.5 | $0.25 | $50 |
| Claude Opus 4.7 (fast mode) | Anthropic | $30 | $37.5 | $3 | $150 |
| Claude Opus 4.8 | Anthropic | $5 | $6.25 | $0.5 | $25 |
| Claude Opus 5 | Anthropic | $5 | $6.25 | $0.5 | $25 |
| Claude Sonnet 5 | Anthropic | $2 | $2.5 | $0.2 | $10 |
| DeepSeek V4.1 Flash 1017 | DeepSeek | $0.3 | - | $0.006 | $1.2 |
| Gemini 2.5 Flash | Google | $0.3 | - | $0.03 | $2.5 |
| Gemini 3 Flash | Google | $0.5 | - | $0.05 | $3 |
| Gemini 3 Pro | Google | $2 | - | $0.2 | $12 |
| Gemini 3 Pro Image Preview | Google | $2 | - | $0.2 | $12 |
| Gemini 3.5 Flash | Google | $1.5 | - | $0.15 | $9 |
| Gemini 3.5 Flash Lite | Google | $0.3 | - | $0.03 | $2.5 |
| Gemini 3.6 Flash | Google | $1.5 | - | $0.15 | $7.5 |
| Gemini 3.7 Flash | Google | $0.75 | - | $0.075 | $3.75 |
| GLM 5.2 | Z.ai | $1.4 | - | $0.26 | $4.4 |
| GLM 5.3 | Z.ai | $1.4 | - | $0.26 | $4.4 |
| GLM 5.3 Flash | Z.ai | $0.15 | - | $0.029 | $0.5 |
| Kimi K2.7 Code | Moonshot | $0.95 | - | $0.19 | $4 |
| Kimi K3 | Moonshot | $3 | - | $0.3 | $15 |
| Muse Spark 1.3 | Meta | $1.25 | - | $0.15 | $4.25 |

- Claude 4 Sonnet, Claude 4 Sonnet 1M: Thinking variant counts as 2 requests in legacy pricing
- Claude 4 Sonnet 1M: This model can be very expensive due to the large context window
- Claude 4 Sonnet 1M: The cost is 2x when the input exceeds 200k tokens
- Claude 4.5 Haiku: Bedrock/Vertex: regional endpoints +10% surcharge
- Claude 4.5 Haiku: Cache: writes 1.25x, reads 0.1x
- Claude 4.5 Opus, Claude 4.5 Sonnet, Claude 4.6 Opus, Claude 4.6 Sonnet, Claude 4.7 Opus, Claude Fable 5, Claude Fable 5.1, Claude Opus 4.7 (fast mode), Claude Opus 4.8, Claude Opus 5, Claude Sonnet 5, Kimi K3, Muse Spark 1.3: Requires Max Mode on legacy request-based plans
- Claude 4.5 Sonnet, Claude 4.6 Opus, Claude 4.6 Sonnet, Claude 4.7 Opus, Claude Opus 4.8, Claude Opus 5, Claude Sonnet 5, Kimi K3: Up to 1M tokens with extended context at the same per-token rates (no long-context surcharge)
- Claude Fable 5, Claude Fable 5.1: Requires data retention approval for Enterprise customers, Teams and individual customers with Privacy Mode enabled
- Claude Fable 5, Claude Fable 5.1: Anthropic stores agent input and output data for harm-prevention processes; this data is not used to train or improve Anthropic models or products
- Claude Fable 5, Claude Fable 5.1: Requests that trip a security guardrail are automatically routed to Claude Opus
- Claude Fable 5: About 2x the cost of Claude Opus 5
- Claude Fable 5.1: Prompt-cache reads are $0.25/M, 75% below the standard cache-read rate
- Claude Fable 5.1: About 2.5x the cost of Claude Opus 5.5 on input and output
- Claude Opus 4.7 (fast mode): Limited research preview
- Claude Opus 4.7 (fast mode): Up to 1M tokens with extended context at the same per-token rates as shorter context
- Claude Opus 4.8: Fast mode (`claude-opus-4-8-fast`) requires Max Mode on legacy request-based plans
- Claude Opus 4.8: Fast mode is 3x lower per-token pricing than Opus 4.7 fast mode
- Claude Opus 5: Fast mode (`claude-opus-5-fast`) requires Max Mode on legacy request-based plans
- Claude Sonnet 5: Uses an updated tokenizer, so the same input can map to more tokens
- Gemini 3 Pro Image Preview: Native image generation model optimized for speed, flexibility, and contextual understanding
- Gemini 3 Pro Image Preview: Text input and output priced the same as Gemini 3 Pro
- Gemini 3 Pro Image Preview: Image output: $120/1M tokens (~$0.134 per 1K/2K image, ~$0.24 per 4K image)
- Gemini 3 Pro Image Preview: Preview models may change before becoming stable and have more restrictive rate limits
- Gemini 3.5 Flash Lite: Used only for the Auto-review classifier. It is not selectable as a chat or agent model
- GLM 5.3: Same per-token rates as GLM 5.2
- Kimi K3: No separate cache-write fee
- Muse Spark 1.3: Up to 1M tokens in Max Mode at the same per-token rates (no long-context surcharge)
- Muse Spark 1.3: Cached input is billed at $0.15 per million tokens with no separate cache-write charge

## Top-ups and spending caps

Top-ups add prepaid credit to your subscription. Credit pays for two kinds of additional usage:

- Third-party models in Grok Build, from the first request, at API list price.
- included models beyond your weekly pool, at the rates in the table above.

Buy credit when you choose, or turn on Auto Top-up to refill when your balance drops below a threshold you set. A monthly additional usage limit caps how much paid additional usage you can consume each month, regardless of how much credit you hold. Manage all three under Additional usage credits at grok.com/dashboard/billing. On Teams, admins manage a shared prepaid balance and one cap for the whole team.

### What happens when I reach my limit?

When your weekly pool runs out, you can:

- Wait for the reset. Your pool refreshes weekly.
- Use prepaid credit. Keep working at the same per-model rates with top-ups or Auto Top-up.
- Upgrade your plan. Move to a higher tier for a larger weekly pool.

Requests are never downgraded in quality or speed. See Usage and limits for how to check usage and what the limit notification means.

## Teams

Teams are priced per seat. Each member gets a Premium, Super, or Ultra seat at the same price and with the same weekly usage as the matching individual plan, and you can mix seat tiers on one team. Plus isn't available for teams.

Team plans add centralized billing and administration, a team marketplace for internal rules, skills, and plugins, usage analytics, team-wide privacy mode enforcement, custom Chat data retention, and SAML/OIDC SSO. Enterprise adds pooled usage across Grok and Grok Build, invoicing, SCIM, granular spend controls, and advanced security controls.

Grok Build recommends Teams for any customer that is happy self-serving and Enterprise for customers that need priority support, pooled usage, invoicing, SCIM, or advanced security controls. Learn more about Team pricing.

## Grok Build token rate

On Teams and Enterprise plans, eligible third-party model requests include a Grok Build Token Rate of $0.25 per million tokens. This rate applies on top of model API pricing for additional usage and BYOK usage. Individual plans don't pay it.

The rate applies when you select an eligible third-party model directly, and when Grok Build Router (Balance or Intelligence) routes to one. It applies to input tokens, output tokens, and cached tokens.

The Grok Build Token Rate does not apply to included models, including Grok and Composer, or to Cost mode requests.

The Grok Build Token Rate also does not apply to third-party models whose cache-read price is strictly below $0.10 per million tokens across every pricing tier. This exemption also applies when you use your own API key.

## Auto modes

Auto has three modes: Cost, Balance, and Intelligence. See Grok Build Router for how these modes work.

Cost mode (classic Auto) bills as an included-model request and draws from your weekly pool whatever model serves it. On Teams and Enterprise with Grok Build Router on, Balance and Intelligence bill at the routed model's list price: a route to an included model draws from the weekly pool, and a route to a third-party model is third-party usage paid from prepaid credit. Individual plans have Cost mode only. See Model pricing for per-model rates. On Teams and Enterprise, a Balance or Intelligence route to a third-party model also incurs the Grok Build Token Rate unless its cache-read price is strictly below $0.10 per million tokens across every pricing tier. Cost mode does not.

## Legacy plans

Hobby, Start, Pro, Pro+, Ultra, and Teams Standard and Premium seats continue for existing customers. They include two monthly usage pools, Included Models and Other Models, and use on-demand usage instead of top-ups. See Legacy plans for how they work and how they map to The X Subscription.

## Legacy request-based pricing

### Max mode

Max Mode is available only on legacy request-based plans. It extends a model's context window beyond the default limit and is billed at the model's API rate plus 20%. See Max Mode on legacy plans for details.

## FAQ

Is my weekly pool shared with Grok?

Yes. Grok Chat, Imagine, Voice, Grok Bot, and Grok Build all draw from the same weekly pool for included models. Usage rates vary by product. The Grok API is billed separately and doesn't draw from the pool.

Can I use third-party models on Plus?

No. Plus includes Grok Build's own models only (Grok 4.7, Grok 4.6, Grok 4.5, and Composer 2.5), at fixed settings. Upgrade to Premium or higher to use third-party models, billed at API list price from prepaid credit, and to choose Fast mode and effort levels.

Which models skip the Grok Build Token Rate?

On Teams and Enterprise, third-party models whose cache-read price is strictly below $0.10 per million tokens across every pricing tier are exempt, including when you use your own API key. included models and Cost mode requests are also exempt. Individual plans don't pay the rate.

Where are models hosted?

Models are hosted by the model provider, a trusted partner, or Grok Build. See the list of sub-processors for details.

Where can I find pricing terms?

For enterprise pricing details, billing terms, and fee calculations, see the Pricing Policy.

Last updated November 23, 2026