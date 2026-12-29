# Provider landscape

[Home](../README.md) / Provider landscape

This page compares 241 voice agent products in nine categories, from managed
platforms and speech models to phone carriers and testing tools. Every row was
checked against the vendor's own pages on December 23, 2026, and most prices,
models and dates were read again on December 29. The
[research notes](#how-this-was-researched) list what could not be read. Prices and products change often, so follow the links before you rely on a
number.

![The voice agent stack by category: a caller reaches telephony and transport, then turn detection and audio cleanup, then either a cascade of streaming speech-to-text, a language model and text-to-speech, or a single speech-to-speech model. Orchestration frameworks wire the pieces together, managed platforms bundle them, and testing tools watch the whole thing.](../assets/diagrams/provider-landscape.svg)

**On this page:** [How to choose](#how-to-choose) ·
[What it costs per minute](#what-it-costs-per-minute) ·
[What changed recently](#what-changed-recently) ·
[Upcoming dates](#upcoming-dates) ·
[How to read the product tables](#how-to-read-the-product-tables) ·
[Skills for these providers](#skills-for-these-providers) ·
[How this was researched](#how-this-was-researched)

**The nine categories:**

| Category | What it covers | Products |
| --- | --- | ---: |
| [A. Managed voice-agent platforms](#a-managed-voice-agent-platforms) | [Developer and no-code platforms](#developer-and-no-code-platforms) · [Enterprise customer service platforms](#enterprise-customer-service-platforms) · [Cloud provider agent builders](#cloud-provider-agent-builders) | 36 |
| [B. Speech-to-speech and realtime models](#b-speech-to-speech-and-realtime-models) | [Hosted realtime voice APIs](#hosted-realtime-voice-apis) · [Open speech-to-speech models you run yourself](#open-speech-to-speech-models-you-run-yourself) | 28 |
| [C. Orchestration frameworks](#c-orchestration-frameworks) | Code frameworks and runtimes that connect the speech, model and phone pieces, most of them open source. | 16 |
| [D. Streaming speech-to-text](#d-streaming-speech-to-text) | [Hosted speech-to-text services](#hosted-speech-to-text-services) · [Cloud provider speech-to-text](#cloud-provider-speech-to-text) · [Open speech-to-text models you run yourself](#open-speech-to-text-models-you-run-yourself) · [Hosted open speech-to-text models](#hosted-open-speech-to-text-models) | 37 |
| [E. Low-latency text-to-speech](#e-low-latency-text-to-speech) | [Hosted voice specialists](#hosted-voice-specialists) · [Cloud provider text-to-speech](#cloud-provider-text-to-speech) · [Open text-to-speech models you run yourself](#open-text-to-speech-models-you-run-yourself) · [Shut down](#shut-down) | 43 |
| [F. Telephony and transport](#f-telephony-and-transport) | [Phone networks and programmable voice](#phone-networks-and-programmable-voice) · [SIP trunking](#sip-trunking) · [WebRTC and browser transport](#webrtc-and-browser-transport) | 21 |
| [G. Turn detection, VAD and noise](#g-turn-detection-vad-and-noise) | [Voice activity detection](#voice-activity-detection) · [Turn detection](#turn-detection) · [Noise suppression and echo cancellation](#noise-suppression-and-echo-cancellation) | 24 |
| [H. Testing, evals and observability](#h-testing-evals-and-observability) | [Voice agent testing tools](#voice-agent-testing-tools) · [Testing built into a platform or framework](#testing-built-into-a-platform-or-framework) · [General LLM tracing and evals](#general-llm-tracing-and-evals) | 21 |
| [I. Language models](#i-language-models) | [Model makers](#model-makers) · [Fast inference hosts](#fast-inference-hosts) | 15 |

## How to choose

No single provider fits everyone. The right starting point depends on what you
need to control and how much you want to run yourself. This table is general
guidance with pointers into the rest of this page. It is not a vendor claim.

| If this is you | Start with | Watch for |
| --- | --- | --- |
| You need a phone agent soon and don't want to run servers | A managed platform ([A](#a-managed-voice-agent-platforms)) | Pass-through costs, concurrency caps, prompts and flows that live in the vendor's tool, and consolidation: in 2026 Aircall bought Vogent, Inworld bought Ultravox, Deepgram bought Daily (maker of Pipecat) and Salesforce agreed to buy Cresta |
| You want control of turn-taking, tools, telephony or where data lives, or your volume makes per-minute platform fees matter | An open-source framework ([C](#c-orchestration-frameworks)) plus provider APIs | You run it yourself. Some frameworks add license terms: the TEN Framework has extra conditions, and self-hosting jambonz needs a paid license key after a one-month trial |
| A natural flow from one end-to-end model matters more than choosing each piece | A speech-to-speech API ([B](#b-speech-to-speech-and-realtime-models)) | Less control over the voice, speech-to-text and language model pieces. Builders report weaker tool use, so many keep phone and tool-heavy agents on a cascade ([common problems](common-problems.md#12-speech-to-speech-or-a-cascade)). Re-billed context raises the cost of long calls. Models and APIs retire: Hume shut down its EVI API on November 13, 2026, OpenAI removes its older realtime models on January 20, 2027, and AssemblyAI retires its Voice Agent API on February 1, 2027 |
| You already have a SIP trunk or carrier | A framework with SIP support, such as LiveKit SIP, jambonz or Pipecat (its own SIP transport or Daily) ([C](#c-orchestration-frameworks), [F](#f-telephony-and-transport)) | Media-streaming add-ons (Twilio Media Streams is $0.0044/min), number rental and toll-free surcharges |
| You must self-host models | Open-weight speech-to-text, text-to-speech and language models with a framework ([D](#d-streaming-speech-to-text), [E](#e-low-latency-text-to-speech), [I](#i-language-models)) | Read each license. Some weights are non-commercial or carry conditions, such as Voxtral TTS (CC BY-NC 4.0), Fish Audio and Higgs TTS 3. Many open text-to-speech projects have had no pushes for months |
| You are about to ship | Testing ([H](#h-testing-evals-and-observability)) and turn detection ([G](#g-turn-detection-vad-and-noise)), early | Several testing tools publish prices, for example Cekura and Future AGI at $0.25 per voice testing minute and Roark at $0.15/min plus provider costs. Hamming is sales only |

A reasonable order of decisions:

1. Pick the call path: a phone number, or a web or mobile app.
2. Choose a managed platform, a framework or a single speech-to-speech model.
3. Pick the speech and language model pieces by measured latency on your own audio, not by list price.
4. Add turn detection and testing before you scale.

The getting started guide has a longer version in
[Pick a starting path](getting-started.md#pick-a-starting-path). The
[stack selection skill](../plugins/voice-foundations/skills/voice-stack-selection/SKILL.md)
walks a coding agent through the same decision with you.

## What it costs per minute

All figures are US dollars per minute of live conversation, worked out from list
prices on the vendors' pages on December 23, 2026. None of them is a quote.
Volume tiers, promotions, free allowances, regions and currency all change the
result.

**Assumptions for the estimates.** The cascade arithmetic
uses the defaults in LiveKit's published pricing calculator: 3,000 language
model input tokens, 175 output tokens and 600 text-to-speech characters per
minute. The speech-to-speech rows derived from token prices use OpenAI's stated
audio rates (10 user and 20 assistant tokens per second). The cascade defaults come from LiveKit's docs MCP server (its `get_pricing_info` tool),
read on September 30, 2026. They describe a short conversation. Real agents
re-send a growing history, so the language model line is a floor. Turn taking,
silence billing, minimum billing increments and recording are not modeled.

| Approach | Typical range per minute, at list prices | What it leaves out |
| --- | --- | --- |
| Managed platform | $0.03 to $0.44 pay-as-you-go for the platforms tabled below that have a price on a live page (vendor-published; what each figure includes differs) | Telephony on some, the language model on some, concurrency add-ons, HIPAA and SLA tiers |
| Assembled cascade | $0.018 to $0.124, mid stack about $0.055 (estimate; the low figure is about $0.021 with AssemblyAI's voice-agent speech-to-text model) | Your engineering and operations time, language model growth as history is re-sent, recording, free tiers and volume discounts, and self-hosted compute in the low case |
| Speech-to-speech API | $0.016 to $0.096 for the audio alone (estimate, a floor) | Telephony, backend model and tool calls, re-billed context and any platform markup |

### Managed platforms

Vendor-published figures. They are not like-for-like: the third column shows
what each one covers.

| Platform | Published per-minute figure | What the figure includes |
| --- | --- | --- |
| [Cartesia Managed Agents](https://www.cartesia.ai/pricing) | $0.03/min through December 31, 2026; the page shows $0.06 as the previous price | Runtime, transcription and voices; the language model is billed separately and a phone number adds $0.014/min |
| [Plivo Voice AI Agents](https://www.plivo.com/pricing) | $0.03/min | Voice models, transcription and orchestration; telephony from $0.0028/min inbound is extra |
| [Fish Audio Voice Agents](https://docs.fish.audio/agents/pricing) | $0.035/min through December 31, 2026, then $0.07/min | Speech recognition, voice, basic language models and knowledge base; phone calls add $0.01/min |
| [Telnyx AI Assistants](https://telnyx.com/pricing/voice-ai-agents) | $0.0596/min (vendor example: voice engine $0.05 + telephony $0.0032 + language model $0.0064, local inbound US). The page also lists a $0.002/min Voice API fee on phone calls and rounds each call up to a full minute | Voice engine (orchestration, speech-to-text, text-to-speech), telephony, and a language model on Telnyx-hosted models |
| [Deepgram Voice Agent API](https://deepgram.com/pricing) | $0.050 (bring your own LLM and TTS) to $0.163 (Advanced tier) per minute on Pay As You Go; Standard $0.075 | Speech-to-text and orchestration, plus the language model and text-to-speech depending on tier; telephony not listed |
| [Twilio Conversation Relay](https://www.twilio.com/en-us/products/conversational-ai/pricing) | $0.07/min + $0.0085/min inbound US local voice = $0.0785/min before your language model and hosting | Relay with speech-to-text and text-to-speech (itemization not published); voice billed separately; the language model and app hosting are yours |
| [Vapi](https://vapi.ai/pricing) | $0.05/min hosting fee; vendor calculator example (Deepgram + OpenAI + ElevenLabs, Vapi telephony/SIP) $0.082-$0.129/min | Hosting fee plus pass-through speech-to-text, language model and text-to-speech; PSTN carrier not included in the example |
| [ElevenAgents](https://elevenlabs.io/pricing/agents) | $0.080/min beyond plan-included minutes | Agent platform minutes; the language model (passed through) and telephony (at cost) are extra |
| [Bland AI](https://www.bland.ai/pricing) | $0.14/min (Start) or $0.12/min (Build, plus $299/month) | Language model, speech-to-text and text-to-speech included; telephony billed separately |
| [Retell AI](https://www.retellai.com/pricing) | $0.07-$0.44/min vendor-stated range | Voice infrastructure, text-to-speech and language model; telephony $0.015/min extra on Retell numbers |
| [Bolna](https://www.bolna.ai/pricing) | Pay-as-you-go from 4 cents/min (Value rate; the Standard rate is 6 cents/min); Pilots plan from 4.2 cents/min | Speech-to-text, language model, text-to-speech and platform fee when the agent uses Bolna's bundled models, plus telephony [for calls in India only](https://www.bolna.ai/docs/pricing/call-pricing) (bring-your-own keys supported) |
| [Dasha](https://dasha.ai/pricing) | $0.08 per connected minute, pay as you go (free trial: $10 credit) | Speech recognition, voices and turn-taking; language model tokens and phone carrier minutes extra |
| [Smallest.ai Voice Agents](https://smallest.ai/pricing) | $0.09-$0.21/min, depending on the models | Speech-to-text, language model, text-to-speech and a $0.01/min hosting fee; phone numbers extra |
| [AssemblyAI Voice Agent API (launched April 29, 2026)](https://www.assemblyai.com/changelog) | $4.50/hr all-in = $0.075/min (derived: $4.50 / 60) | Speech understanding, language model reasoning and voice generation on AssemblyAI's own models; telephony not stated. Deprecated October 28, 2026 and retires February 1, 2027; it runs until then for existing customers, and AssemblyAI's [model reference](https://www.assemblyai.com/llms/models.md) says not to recommend it for new builds |
| [PolyAI](https://poly.ai/pricing) | Pay as you go from 9.5c/min; Essentials ($49/month), Plus ($199/month) and Scale ($299/month per location) plans include minutes, then 30c, 25c and 20c/min | The 9.5c is platform 5c, Dialog-RSN-1 3c and standard voice 1.5c, per the page; telephony not stated; Enterprise rates are not published |

**Range.** Pay-as-you-go figures in this table run from $0.03/min (Cartesia
Managed Agents, until December 31, and Plivo) to $0.44/min (the top of Retell
AI's stated range). The low figures cover less: Cartesia's leaves out the
language model and the phone line, and Plivo's leaves out the phone line. The
lowest figure that already includes telephony and a language model is Bolna's
$0.04/min Value rate, but only for calls in India; elsewhere Bolna adds telephony
at the carrier's cost. Telnyx's own example is $0.0596/min.

Some connectivity fees in section A are lower still, such as Millis AI at
$0.02/min and Voximplant at $0.004/min, because they cover only the connection.
Three platforms price by result or session: Fin Voice at $1.99 per outcome,
Genesys at $0.50 or $1.20 per interaction, and Google CX Agent Studio at $0.50
per voice session. Sales-only platforms publish no per-minute price and are left
out. So is Mistral's Voice Agents API, whose price is no longer on a live page.

### Assembled cascade

Your own speech-to-text, language model, text-to-speech, telephony and runtime.
Each cell shows the per-minute cost and the product it comes from.

| Line item | Low | Mid | High |
| --- | --- | --- | --- |
| Speech-to-text | $0.005: [AssemblyAI-STT-3.7-Realtime](https://www.assemblyai.com/pricing) | $0.0077: [Deepgram Nova-3 monolingual streaming, regular price](https://deepgram.com/pricing) | $0.01667: [Azure Speech real-time standard](https://azure.microsoft.com/en-us/pricing/details/speech/) |
| Language model | $0.0011: [gpt-oss-120b on GroqCloud](https://console.groq.com/docs/models) | $0.00039: [OpenAI gpt-6-luna](https://developers.openai.com/api/docs/pricing) | $0.031: [OpenAI gpt-6.3-astra](https://developers.openai.com/api/docs/pricing) |
| Text-to-speech | $0.009: [Deepgram Aura-1 (Pay As You Go)](https://deepgram.com/pricing) | $0.024: [ElevenLabs Flash v2.5 / Turbo row](https://elevenlabs.io/pricing/api) | $0.048: [ElevenLabs Eleven v4, list price](https://elevenlabs.io/pricing/api) |
| Telephony | $0.0032: [Telnyx SIP trunk, inbound US local](https://telnyx.com/pricing/elastic-sip) | $0.0129: [Twilio inbound US local $0.0085 + Media Streams $0.0044](https://www.twilio.com/en-us/voice/pricing/us) | $0.0184: [Twilio outbound US local $0.014 + Media Streams $0.0044](https://www.twilio.com/en-us/voice/pricing/us) |
| Runtime | not priced (self-hosted compute is not counted) | $0.01: [LiveKit Cloud agent session, beyond included minutes](https://livekit.com/pricing) | $0.01: [LiveKit Cloud agent session](https://livekit.com/pricing) |
| **Total per minute (estimate)** | **$0.018** | **$0.055** | **$0.124** |

Arithmetic: language model = 3,000 x input price per token + 175 x output price
per token; text-to-speech = 600 characters x price per character; speech-to-text
= hourly price / 60; telephony lines are the per-minute carrier rates as
displayed. Low uses low-priced streaming components from vendors tabled in this
study, not the cheapest listed for every line, and no runtime charge. Mid uses
common list-price components with LiveKit Cloud's $0.01/min agent session fee as
the runtime. High uses higher-priced components: Azure real-time speech-to-text,
OpenAI's flagship model, ElevenLabs Eleven v4 and Twilio outbound. Deepgram
Nova-3's promotional price is left out on purpose.

Two notes on the lines:

- **Speech-to-text, Low.** AssemblyAI says STT-3.7-Realtime is not a voice agent
  model and names STT-3.7-Realtime-Agent ($0.45/hr, $0.0075/min) as its default
  for agents ([model reference](https://www.assemblyai.com/llms/models.md)). With
  the Agent model the Low total is about $0.021.
- **Language model, High.** This line moved from gpt-6-astra ($10 / $50 per 1M
  tokens) to gpt-6.3-astra ($8 / $40), OpenAI's current flagship, on December 23,
  2026. That took the High total from $0.132 to $0.124.

### Speech-to-speech APIs

Audio-token or per-minute pricing.

| Model or API | Per minute | Basis |
| --- | --- | --- |
| [PolyAI Dialog-RSN-1 model API](https://poly.ai/pricing) | $0.02 | Vendor-stated price per connected minute, billed per second, plus text tokens at $2.00 input / $0.20 cached input / $5.00 output per 1M ([API limits page](https://docs.poly.ai/api-reference/dialog-rsn-1/limits.md)); the text tokens are not in the $0.02 |
| [Boson AI Higgs Realtime](https://docs.boson.ai/pricing.md) | $0.016 | Vendor estimate: $0.0023/min audio in + $0.014/min audio out |
| [Meta Muse Realtime Voice](https://dev.meta.ai/docs/pricing-rate-limits) | $0.02 | Vendor-stated price per minute of session time, silence included; delegated model calls extra |
| [Fish Realtime (realtime-1-mini)](https://docs.fish.audio/api-reference/endpoint/websocket/realtime) | $0.02 | Vendor-stated $1.20 per session hour, silence included |
| [Gemini Live: gemini-live-1, gemini-4-live and gemini-3.8-live](https://aistudio.google.com/docs/pricing) | $0.023 | Vendor-stated per-minute figures, the same for all three models: $0.005/min in + $0.018/min out |
| [Resia Fullplex-1](https://www.resia.ai/pricing) | $0.025 | Vendor-stated price per session minute; task model tokens extra |
| [Soniox Omnio v1](https://soniox.com/pricing) | $0.04 | Vendor-stated $2.40 per connected hour, with a text token allowance |
| [OpenAI GPT-Live (gpt-live-1.2)](https://developers.openai.com/api/docs/pricing) | $0.05 | Vendor-stated flat price when active ($0.07 while the caller shares video, $0.02 on standby), billed per second; backend model and tool usage extra |
| [Phonic (Phonic-1.1)](https://phonic.ai/pricing) | $0.07 | Vendor-stated Starter rate ($0.065/min on Pro with $200/month minimum); no separate LLM token pass-through |
| [Rime Prism](https://www.rime.ai/pricing) | $0.08 | Vendor-stated Flex rate ($0.064/min on Scale) |
| [xAI Grok Speech to Speech](https://docs.grok.com/developers/pricing) | $0.08 | Vendor-stated flat per-minute price; the page also lists $0.004 per text input |
| [Gemini Live Duplex 1 (beta)](https://aistudio.google.com/docs/pricing) | $0.09 | Vendor-stated price per minute ($0.105 with video, $0.02 on standby); thinking tokens extra |
| [OpenAI gpt-realtime-2.1-mini (audio tokens only)](https://developers.openai.com/api/docs/pricing) | $0.03 | Derived lower bound: 600 user tokens per minute x $10/1M + 1,200 assistant tokens per minute x $20/1M (OpenAI states 1 token per 100 ms of user audio and per 50 ms of assistant audio in its [voice cost guide](https://developers.openai.com/api/docs/guides/voice-latency-cost)) |
| [OpenAI gpt-realtime-2.1 (audio tokens only)](https://developers.openai.com/api/docs/pricing) | $0.096 | Derived lower bound: 600 x $32/1M + 1,200 x $64/1M |
| [Azure Voice Live Pro, native audio (audio tokens only)](https://azure.microsoft.com/en-us/pricing/details/cognitive-services/speech-services/) | $0.096 | Derived lower bound: 600 x $32/1M + 1,200 x $64/1M (same token rates as OpenAI) |
| [ElevenLabs Realtime v1 Mini and v1 Max](https://elevenlabs.io/pricing/api) | $0.08 | Vendor-stated per-minute price, plus the Realtime model's tokens: v1 Mini $0.20 input / $6.00 output per 1M, v1 Max $1.80 / $9.00 per 1M (no cached-input rate listed). Minutes above the plan's concurrency limit cost $0.16. Seen October 30, 2026 |

**Range.** $0.016 to $0.096 per minute for the audio itself. These leave out
telephony (add about $0.0032 to $0.0184/min from the carrier lines above),
backend model and tool calls, and conversation context: OpenAI and Google both
state that the conversation is re-billed on each turn, so long sessions cost more
per minute than the floor. The derived rows assume both sides speak for the whole
minute. Two models are left out: Amazon Nova Sonic ($3.00 in / $12.00 out per 1M
speech tokens), because AWS gives no per-minute figure on the pages opened, and
Microsoft MAI Realtime 1 ($0.01/min announced), because its preview is not billed
yet.

**Why real bills run higher.** The language model reads the conversation again
on every turn. If the cascade above re-sent ten times as many input tokens
(output unchanged), its three language model lines would go from $0.0011,
$0.00039 and $0.031 to $0.0100, $0.00309 and $0.247 per minute (estimate).
Telephony, recording, concurrency, minimum billing increments and add-ons come
on top. Builders report the same gap between headline price and invoice in
[Cost: headline price versus the invoice](common-problems.md#5-cost-headline-price-versus-the-invoice).
To work out your own number, use the
[cost estimation skill](../plugins/voice-foundations/skills/voice-cost-estimation/SKILL.md).

## What changed recently

These changes touch products listed on this page, each with a source. Where a
date is a range or rests on one source, the bullet says so.

**Shut down or closing**

- **Azure Communication Services** ([F](#f-telephony-and-transport)). Microsoft
  announced on September 23, 2026 that it retires the service as a standalone
  offering on September 30, 2028. New customers have not been able to get phone
  numbers since October 23, 2026. After the retirement date, call control and
  audio streaming work only with Teams services
  ([Microsoft](https://learn.microsoft.com/en-us/azure/communication-services/acs-retirement-and-breaking-changes-guide)).
- **Hume EVI and Octave text-to-speech** ([B](#b-speech-to-speech-and-realtime-models),
  [E](#e-low-latency-text-to-speech)). Hume shut down both APIs on November 13,
  2026. Its [retirement page](https://dev.hume.ai/home/support/retired-voice-apis)
  points builders to Pipecat or LiveKit with other speech providers. Hume now
  sells an [Audio Decisions API](https://dev.hume.ai/audio-decisions/changelog)
  that scores call audio and does not generate speech.
- **Resemble AI's hosted voices** ([E](#e-low-latency-text-to-speech)). The
  company's CEO wrote on August 13, 2026 that it supports existing voice
  customers but takes no new ones. It now sells deepfake detection. Its open
  Chatterbox models stay public without support
  ([Resemble](https://www.resemble.ai/resources/why-a-former-voice-ai-company-went-all-in-on-deepfake-detection)).
- **AssemblyAI Voice Agent API** ([D](#d-streaming-speech-to-text)). Deprecated
  on October 28, 2026; it runs until February 1, 2027 for existing customers.
  AssemblyAI points voice agent builders to LiveKit or Pipecat reference
  implementations that use its Realtime-Agent speech-to-text
  ([changelog](https://www.assemblyai.com/changelog),
  [model reference](https://www.assemblyai.com/llms/models.md)).
- **PlayHT / PlayAI** ([E](#e-low-latency-text-to-speech)). Meta bought the
  company in July 2025
  ([TechCrunch](https://techcrunch.com/2025/07/13/meta-acquires-voice-startup-play-ai/)),
  and archived copies of its sites from January 2026 say the service has been
  shut down
  ([archived play.ht](https://web.archive.org/web/20260106201747id_/https://play.ht/)).
  Sources disagree on whether the API went offline in July or December 2025.
- **LMNT** ([E](#e-low-latency-text-to-speech)). Its website and docs show only
  a shutdown message on September 30, 2026. Archived copies place the change
  between August 3 and September 1, 2026. No acquirer or migration notice was
  found ([lmnt.com](https://www.lmnt.com/)).

**Acquired or re-homed**

- **Kotoba** (not listed). ElevenLabs closed its purchase of the Japanese voice
  AI lab on December 17, 2026
  ([ElevenLabs](https://elevenlabs.io/blog/kotoba)).
- **Cresta** ([A](#a-managed-voice-agent-platforms)). Salesforce signed an
  agreement to buy Cresta on November 2, 2026, for about $2.7 billion in cash. It
  expects to close between February and April 2027. Cresta stays listed as active
  until then
  ([Salesforce](https://www.salesforce.com/news/stories/salesforce-signs-definitive-agreement-to-acquire-cresta/),
  [10-Q](https://www.sec.gov/Archives/edgar/data/1108524/000110852426000260/R20.htm)).
- **Vogent** ([A](#a-managed-voice-agent-platforms)). Aircall announced the
  acquisition on May 6, 2026. The announcement does not say whether Vogent stays
  a standalone developer platform
  ([Aircall](https://aircall.io/blog/news/aircall-vogent/)).
- **Ultravox** ([B](#b-speech-to-speech-and-realtime-models)). Inworld announced
  on September 30, 2026 that it acquired Ultravox. Existing agents keep running.
  Ultravox's site carries the same notice
  ([Inworld blog](https://inworld.ai/blog/inworld-acquires-ultravox),
  [Ultravox](https://www.ultravox.ai/pricing)).
- **Vocode** ([C](#c-orchestration-frameworks)). Two staff bios on OpenEvidence's
  About page read "Founder @ Vocode (Acquired by OpenEvidence)", and Y
  Combinator's directory lists Vocode as acquired. Neither gives a date or terms
  ([OpenEvidence](https://www.openevidence.com/about),
  [Y Combinator](https://www.ycombinator.com/companies/vocode)). Its hosted API
  host names no longer resolve, and no shutdown notice was found.
- **Langfuse** ([H](#h-testing-evals-and-observability)). ClickHouse announced
  the acquisition on January 16, 2026. Langfuse says it stays open source and
  self-hostable
  ([ClickHouse](https://clickhouse.com/blog/clickhouse-raises-400-million-series-d-acquires-langfuse-launches-postgres)).
- **Gladia** ([D](#d-streaming-speech-to-text)). OVH Groupe's press release of
  July 31, 2026 says it completed the acquisition of Gladia that day, after
  announcing the deal on June 11
  ([OVH Groupe](https://corporate.ovhcloud.com/en/newsroom/news/ovh-group-gladia-closing-acquisition-voice-ai/)).
  Gladia's post of September 21, 2026 says it keeps its brand and API
  ([Gladia](https://www.gladia.io/blog/gladia-joins-ovh-groupe)).
- **Groq** ([D](#d-streaming-speech-to-text), [I](#i-language-models)). On
  December 24, 2025 Nvidia took a non-exclusive license to Groq's inference
  technology and hired its founder. Groq says GroqCloud continues
  ([Groq](https://groq.com/newsroom/groq-and-nvidia-enter-non-exclusive-inference-technology-licensing-agreement-to-accelerate-ai-inference-at-global-scale)).
- **Daily and Pipecat** ([C](#c-orchestration-frameworks),
  [F](#f-telephony-and-transport)). Deepgram announced on October 29, 2026 that
  it was buying Daily, and its llms.txt file says the deal has closed. Daily says
  Pipecat stays open source and vendor neutral under an independent Pipecat
  Foundation. No page checked on December 23 confirms that the foundation exists
  yet
  ([Deepgram](https://deepgram.com/blog/daily-pipecat-deepgram),
  [Daily](https://www.daily.co/blog/deepgram-is-acquiring-daily-and-establishing-an-independent-pipecat-foundation),
  [Deepgram llms.txt](https://deepgram.com/llms.txt)).
- **Arize Phoenix** ([H](#h-testing-evals-and-observability)). Dynatrace's press
  release dated October 1, 2026 says it completed its acquisition of Arize.
  Arize will keep supporting Phoenix (open source) and AX (enterprise), and its
  capabilities will be integrated into Dynatrace over time
  ([Dynatrace](https://www.dynatrace.com/news/press-release/dynatrace-completes-acquisition-of-arize/)).

**Renamed or folded in**

- **ElevenLabs** ([A](#a-managed-voice-agent-platforms)). Its changelog for the
  week of February 9, 2026 lists the Agents Platform as renamed ElevenAgents
  ([changelog](https://elevenlabs.io/docs/changelog/2026/2/9)).
- **VideoSDK AI Agents** ([C](#c-orchestration-frameworks)) is now Zero Runtime
  AI, according to notices on VideoSDK's docs and pricing pages read on
  September 30, 2026
  ([VideoSDK docs](https://docs.videosdk.live/ai_agents/introduction)).
- **xAI** ([B](#b-speech-to-speech-and-realtime-models),
  [I](#i-language-models)). SpaceX acquired xAI in an all-stock deal on
  February 2, 2026
  ([Slashdot, citing CNBC](https://slashdot.org/story/26/02/03/0346252/spacex-acquires-xai-in-125-trillion-all-stock-deal)).
  On July 6, 2026 the company's X account announced the name SpaceXAI
  ([Not a Tesla App](https://www.notateslaapp.com/news/4410/spacex-unveils-new-xai-logo)).
  Its developer docs now say [SpaceXSI](https://docs.grok.com/llms.txt).
  The docs moved to docs.grok.com and now name only api.grok.com as the API
  host. No page says whether api.x.ai will stop
  ([docs index](https://docs.grok.com/llms.txt)).
- **Stream Agents** ([C](#c-orchestration-frameworks)). Stream's Vision Agents
  project is now called Stream Agents and moved to Go in version 0.7.
  visionagents.ai redirects to the new site, so the Python framework's docs are
  gone from that address
  ([GitHub](https://github.com/GetStream/Agents),
  [Stream](https://getstream.io/agents/)).
- **Dialogflow CX** ([A](#a-managed-voice-agent-platforms)). It still runs, but
  Google files it under legacy conversational agents and presents CX Agent Studio
  as its successor
  ([Google Cloud](https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio)).

**New models, products and prices, November 16 to December 29, 2026**

- **OpenAI** ([B](#b-speech-to-speech-and-realtime-models),
  [I](#i-language-models)). gpt-live-1.2 (December 18) adds live video input at
  $0.07 per minute; audio stays at $0.05. The text lineup is now gpt-6.3-astra,
  gpt-6.2-sol, gpt-6.1-terra and gpt-6-luna
  ([changelog](https://developers.openai.com/api/docs/changelog), [pricing](https://developers.openai.com/api/docs/pricing)).
- **Google** ([A](#a-managed-voice-agent-platforms),
  [B](#b-speech-to-speech-and-realtime-models),
  [D](#d-streaming-speech-to-text), [I](#i-language-models)). gemini-live-1
  became generally available on December 16, and gemini-live-duplex-1, which
  listens and speaks at once, is in beta. Gemini Transcribe Live 1 (December 10)
  handles streaming speech-to-text, and gemini-helium (December 18) is the newest
  text model ([changelog](https://aistudio.google.com/docs/changelog), [pricing](https://aistudio.google.com/docs/pricing)).
- **Anthropic** ([I](#i-language-models)). Claude Sonnet 5.6 and Opus 5.6 launched
  on December 21 at the prices of the 5.5 models. Sonnet 5.6 always thinks: a request
  that turns thinking off returns an error, so a plain model-name swap can break calls
  ([release notes](https://platform.claude.com/docs/en/release-notes/overview)).
- **Decision models** ([I](#i-language-models)). A decision model answers a yes-or-no,
  choice or score question about the conversation and writes no reply, which suits checks
  on every turn. LiveKit added Google, Microsoft and OpenAI decision models to LiveKit
  Inference on December 21, with a `DecisionGuardrail` helper that checks each turn before
  the agent speaks ([LiveKit](https://livekit.com/blog/decision-models-livekit-inference)).
  Gemini Decision 2 costs $0.10 per 1M input tokens
  ([pricing](https://aistudio.google.com/docs/pricing)).
- **Microsoft** ([A](#a-managed-voice-agent-platforms),
  [B](#b-speech-to-speech-and-realtime-models)). Voice agents in Foundry Agent
  Service became generally available on November 18
  ([Microsoft](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/voice-agents-in-microsoft-foundry-agent-service-now-generally-available/4573013)),
  and MAI Realtime 1 entered a limited preview on November 17
  ([Microsoft AI](https://microsoft.ai/news/introducing-mai-realtime-1/)).
- **Meta** ([B](#b-speech-to-speech-and-realtime-models)). Muse Realtime Voice
  launched on December 17 at $0.02 per session minute
  ([Meta](https://dev.meta.ai/docs/muse-realtime-voice)).
- **Deepgram** ([D](#d-streaming-speech-to-text),
  [E](#e-low-latency-text-to-speech)). Flux speech-to-text v1.5 (December 17)
  goes from 10 to 55 languages, and Flux text-to-speech now speaks more than 40
  ([changelog](https://developers.deepgram.com/changelog/2026/12/17),
  [product page](https://deepgram.com/product/text-to-speech)).
- **Fish Audio** ([A](#a-managed-voice-agent-platforms),
  [B](#b-speech-to-speech-and-realtime-models),
  [D](#d-streaming-speech-to-text)). It launched hosted voice agents
  (November 18), Transcribe Stream 2 (December 2) and a speech-to-speech model
  (December 14)
  ([changelog](https://docs.fish.audio/developer-guide/getting-started/changelog)).
- **Agora** ([C](#c-orchestration-frameworks)). A new Conversational AI Platform
  became generally available on December 21. Apps on the older engine are not
  moved automatically ([release notes](https://docs.agora.io/en/ai/release-notes)).
- **Pipecat** ([C](#c-orchestration-frameworks)). Version 1.17.0 (November 22)
  added its own SIP transport
  ([changelog](https://github.com/pipecat-ai/pipecat/blob/main/CHANGELOG.md)).
- **LiveKit** ([G](#g-turn-detection-vad-and-noise),
  [H](#h-testing-evals-and-observability)). Turn detector v1.1 and an open-weight
  v1.1-mini arrived on November 20. Simulations now have a price, and production
  Evals are free through January 31
  ([blog](https://livekit.com/blog/turn-detector-v1-1),
  [pricing](https://livekit.com/pricing)).
- **Twilio** ([C](#c-orchestration-frameworks)). Agent Connect, Conversation
  Orchestrator, Conversation Memory and Conversation Intelligence joined its HIPAA
  Eligible Services list on December 18
  ([list](https://www.twilio.com/content/dam/twilio-com/global/en/other/hipaa/pdf/HIPAA-Eligible-Services.pdf)).
- **Price changes.** Down: Gladia real-time to EUR 0.35 and 0.43 per hour, and
  ElevenLabs Scribe to $0.20 (files) and $0.22 (live) per hour. Up: Future AGI
  voice simulation from $0.08 to $0.25 per minute, now with models included, and
  Smallest.ai Lightning, where the retired V3.1 is served and billed as V3.1 Pro
  (about $0.195 per 10K characters)
  ([Gladia](https://www.gladia.io/pricing),
  [ElevenLabs](https://elevenlabs.io/docs/changelog/2026/11/17),
  [Future AGI](https://futureagi.com/pricing/),
  [Smallest.ai](https://docs.smallest.ai/changelog/lightning-v-3-1/2026/12/17)).
- **gpt-oss-120b** ([I](#i-language-models)) left two serverless APIs: Fireworks
  on November 20 and Together on December 9. Groq raised its price to $0.33 input
  and $0.71 output per 1M tokens
  ([Fireworks](https://docs.fireworks.ai/updates/changelog),
  [Together](https://docs.together.ai/docs/deprecations),
  [Groq](https://console.groq.com/docs/models)).

**Dates that have passed**

These rows left the upcoming dates table. Where the result could not be confirmed
on a vendor page, the bullet says what was scheduled.

- **December 2026.** OpenAI shut down gpt-5, gpt-5-mini, gpt-5-nano, gpt-5-pro,
  o3 and o3-pro on December 11
  ([deprecations page](https://developers.openai.com/api/docs/deprecations)). Vapi began charging $0.005 per evals
  turn on December 15, in place of a per-run fee
  ([Vapi](https://docs.vapi.ai/observability/evals-pricing)). Fish Audio's
  drama-3 launch price ended on December 14. ElevenLabs was to start moving
  gpt-4.1 and gpt-4o agent traffic to gpt-6-luna on December 15; its changelog
  does not say that the step happened. Rime scheduled Mist v1 and v2 to retire on
  December 3 and does not report the result
  ([Rime](https://docs.rime.ai/docs/migrate-legacy-mist)).
- **November 2026.** Claude Sonnet 4.5 retired on November 30
  ([deprecations page](https://platform.claude.com/docs/en/about-claude/model-deprecations)).
- **October 2026.** gpt-4.1-nano shut down on October 23. Cartesia scheduled
  sonic-2, sonic-turbo and the sonic-3-2025-10-27 snapshot to stop after October
  20 ([older models page](https://docs.cartesia.ai/build-with-cartesia/tts-models/older-models)).
  The Amazon Chime SDK SIP Media Application closed to new customers on October 29
  ([AWS](https://docs.aws.amazon.com/chime-sdk/latest/ag/sip-applications-maintenance-mode.md)).

### Upcoming dates

Dates to plan around, sorted by day. All were still ahead on December 29, 2026.

| Date | What changes | Source |
| --- | --- | --- |
| Dec 31, 2026 | Fonoster turns off its old version (app.fonoster.com and api.fonoster.com). The new version at fonoster.ai does not work with the old one, and nothing moves over automatically. | [Fonoster upgrade guide](https://docs.fonoster.com/upgrade) |
| Dec 31, 2026 | Fish Audio retires s1 and transcribe-1. After that date requests that name s1 are served by s3-pro, billed as s3-pro at the same list price, and requests that name transcribe-1 or no model are served by transcribe-2-pro. Its launch prices for transcribe-2-pro ($0.06 per audio hour, then $0.16) and transcribe-stream-2 ($0.12 per session hour, then $0.26) also run through this day. | [Fish Audio changelog](https://docs.fish.audio/developer-guide/getting-started/changelog) |
| Dec 31, 2026 (last day) | Five promotions end: Cartesia Managed Agents at $0.03/min, Fish Audio Voice Agents at half price ($0.035/min), Gradium's free Full-Duplex TTS, Deepgram's Flux text-to-speech credit match, and free use of two Fish Audio models on Telnyx Voice AI. Only Fish Audio says what comes next ($0.07/min). | [Cartesia](https://docs.cartesia.ai/changelog/2026), [Fish Audio](https://docs.fish.audio/agents/pricing), [Gradium](https://docs.gradium.ai/guides/release-notes), [Deepgram](https://deepgram.com/pricing), [Telnyx](https://telnyx.com/release-notes) |
| Dec 31, 2026 | Two model changes: Smallest.ai swaps the voice model behind lightning_v3.1_pro for English, Spanish and Hindi, so those voices can sound different; StepFun turns off four StepAudio 3 preview IDs (Beijing time). | [Smallest.ai](https://docs.smallest.ai/changelog/lightning-v-3-1/2026/12/9), [StepFun](https://platform.stepfun.com/docs/zh/announcements/stepaudio-3-release) |
| January 2027 (no day given) | Speechmatics starts including fillers such as "um" in Melia 1 and Oak 1 transcripts by default. To keep clean transcripts, set transcript_filtering_config.remove_disfluencies to true now. | [Speechmatics release notes](https://docs.speechmatics.com/release-notes) |
| Jan 1, 2027 | Cartesia stops hosting Line SDK agents (moved back from Dec 1, 2026). Managed Agents are the hosted path. Self-hosted agents are not affected. | [migration guide](https://docs.cartesia.ai/agents/migrate-from-line-sdk), [changelog](https://docs.cartesia.ai/changelog/2026) |
| Jan 1, 2027 | Google: paid rates for Gemini 3.8 and 3.6 Flash double (for example 3.8 Flash from $0.75 / $3.75 to $1.50 / $7.50 per 1M tokens). Gemini 3.8 Flash TTS goes from $0.50 / $9.00 to $1.00 / $18.00, and 3.8 Flash-Lite TTS from $0.50 / $6.00 to $1.00 / $12.00. Requests to gemini-3.7-flash and gemini-3.5-flash, deprecated on October 8, 2026, already go to 3.8 Flash and 3.6 Flash. | [Gemini pricing](https://aistudio.google.com/docs/pricing), [changelog](https://aistudio.google.com/docs/changelog) |
| Jan 6, 2027 | OpenAI shuts down tts-1, tts-1-hd and both gpt-4o-mini-tts snapshots. The named replacement, gpt-realtime-2.1-mini, runs on the Realtime API, not on the speech endpoint. | [deprecations page](https://developers.openai.com/api/docs/deprecations), [text-to-speech guide](https://developers.openai.com/api/docs/guides/text-to-speech) |
| Jan 9, 2027 | ElevenLabs sends all ElevenAgents requests that name gpt-4.1, gpt-4.1-mini, gpt-4o or gpt-4o-mini to gpt-6-luna. On Jan 23 it does the same from gemini-3.7-flash to gemini-3.8-flash. | ElevenLabs changelog, [Nov 17](https://elevenlabs.io/docs/changelog/2026/11/17) and [Dec 21](https://elevenlabs.io/docs/changelog/2026/12/21) |
| Jan 11, 2027 | OpenAI ends fast and priority processing with EU data residency for GPT-5.2, GPT-5.4 and GPT-5.4 mini. Standard processing continues. | [deprecations page](https://developers.openai.com/api/docs/deprecations) |
| Jan 12, 2027 | Google starts charging 1.25 times the input rate for cache writes on Gemini 4 models. | [Gemini pricing](https://aistudio.google.com/docs/pricing) |
| Jan 14 to Apr 10, 2027 | Retell AI: move off GPT-4.1 and 4.1 mini before Jan 14. After that Retell keeps only limited capacity, with more errors and slower replies, and on Apr 10 it switches the agents still on them. It also replaces GPT Realtime with the 2.1 models (Jan 19), retires OpenAI text-to-speech voices (Jan 25), drops the old model fields in its API in favor of `model_config` (Jan 31) and ends editing of multi-prompt agents (Feb 1). | [Retell deprecations](https://docs.retellai.com/deprecation-notice/overview), [GPT-4.1 notice](https://docs.retellai.com/deprecation-notice/2027/01-13_model_replacements) |
| Jan 14, 2027 | OpenAI shuts down the GPT-4o (gpt-4o-2024-08-06, gpt-4o-2024-11-20), GPT-4o mini (gpt-4o-mini-2024-07-18), GPT-4.1 (gpt-4.1-2025-04-14) and GPT-4.1 mini (gpt-4.1-mini-2025-04-14) snapshots. The named replacement is gpt-6-luna. | [deprecations page](https://developers.openai.com/api/docs/deprecations) |
| Jan 19, 2027 | Speechify's old API host, api.sws.speechify.com, stops. Use api.speechify.ai. | [Speechify changelog](https://docs.speechify.ai/build/changelog) |
| Jan 20, 2027 | OpenAI removes gpt-realtime, gpt-realtime-mini, gpt-4o-realtime and gpt-4o-mini-realtime (replacements gpt-realtime-2.1 and gpt-realtime-2.1-mini), the audio models gpt-audio, gpt-audio-mini, gpt-4o-audio and gpt-4o-mini-audio (replacement gpt-audio-1.5) and the gpt-4o-mini-transcribe-2025-03-20 snapshot (its named replacement, gpt-4o-mini-transcribe-2025-12-15, is itself removed on Feb 26, so go straight to gpt-live-transcribe or gpt-transcribe). | [deprecations page](https://developers.openai.com/api/docs/deprecations) |
| Jan 22, 2027 | Anthropic retires Claude Opus 4.5. | [deprecations page](https://platform.claude.com/docs/en/about-claude/model-deprecations) |
| Jan 28, 2027 | Google Cloud's Agent Platform retires gemini-3.7-flash and gemini-3.6-flash (replacement gemini-4-hydrogen). Cloud Text-to-Speech drops gemini-2.5-flash-lite-preview-tts and Long Audio Synthesis the same day; its other Gemini-TTS models follow on Feb 28 and Jun 15. | [model versions](https://docs.cloud.google.com/gemini/platform/models/model-versions), [Gemini-TTS](https://docs.cloud.google.com/text-to-speech/docs/gemini-tts) |
| Jan 30, 2027 at the earliest | Google shuts down the Gemini API TTS previews gemini-3.1-flash-tts-preview, gemini-2.5-flash-preview-tts and gemini-2.5-pro-preview-tts (replacement gemini-3.8-flash-tts or gemini-3.8-flash-lite-tts). Moved from Nov 17 and then Dec 18, 2026. | [Gemini deprecations](https://aistudio.google.com/docs/deprecations) |
| Jan 31, 2027 | Deepgram may start serving api.deepgram.com from outside the United States. If your audio must stay in the US, move to api.us.deepgram.com. | [Deepgram changelog](https://developers.deepgram.com/changelog/2026/11/23) |
| Jan 31, 2027 (last day) | LiveKit Cloud Evals are free through this day, then $0.0045/min. | [LiveKit pricing](https://livekit.com/pricing) |
| Feb 1, 2027 | AssemblyAI retires the Voice Agent API, which runs until then for existing customers. AssemblyAI's deprecations page gives the same tentative date for Universal-Streaming English, Universal-Streaming Multilingual and real-time Universal-3.5 Pro (replacements assemblyai-stt-3-7-realtime, and assemblyai-stt-3-7-realtime-agent for Universal-3.5 Pro). The changelog entry for STT-3.7 names only Universal-3.5 Pro Realtime. | [AssemblyAI deprecations](https://www.assemblyai.com/docs/getting-started/model-versions-and-deprecations), [changelog](https://www.assemblyai.com/changelog) |
| Feb 1, 2027 | Synthflow Widgets run only on the websites you list under Allowed websites. A Widget with no websites listed works only until Jan 31. | [Synthflow changelog](https://docs.synthflow.ai/changelog/2026/12/18) |
| Feb 1, 2027 | Soniox removes stt-rt-v5 and stt-async-v5. Requests that name them, or the older v4 names, then route to the v6 models with no API change. | [Soniox models](https://docs.soniox.com/stt/models) |
| Feb 26, 2027 | OpenAI removes whisper-1, gpt-4o-transcribe, gpt-4o-mini-transcribe and gpt-4o-transcribe-diarize (replacement gpt-live-transcribe or gpt-transcribe) and the /v1/audio/translations endpoint (replacement /v1/realtime/translations). | [deprecations page](https://developers.openai.com/api/docs/deprecations) |
| Mar 31, 2027 | Google Cloud's Agent Platform retires gemini-live-2.5-flash-native-audio; the replacement is gemini-3.8-live. Google says listed retirement dates can move later but not earlier; this one moved from Dec 13, 2026. | [model versions](https://docs.cloud.google.com/gemini/platform/models/model-versions) |
| Mar 31, 2027 at the earliest | Google shuts down gemini-2.5-flash-native-audio-preview-12-2025 on the Gemini API (replacement gemini-live-1). | [Gemini deprecations](https://aistudio.google.com/docs/deprecations) |
| Mar 31, 2027 | Twilio starts moving its REST API certificates to AWS Certificate Manager. If your code pins a Twilio certificate, remove the pin first. Apps that use the system trust store need no change. | [Twilio changelog](https://www.twilio.com/en-us/changelog/twilio-api-certificates-moving-to-aws-certificate-manager--acm--) |
| Mar 31, 2027 (tentative) | AssemblyAI retires whisper-rt, its streaming Whisper model, deprecated on Dec 28, 2026 (replacement assemblyai-stt-3-7-realtime). | [AssemblyAI deprecations](https://www.assemblyai.com/docs/getting-started/model-versions-and-deprecations) |
| Apr 1, 2027 | OpenAI shuts down gpt-5.4-nano (replacement gpt-6-luna), gpt-5.1 and gpt-5.3-codex (replacement gpt-6.2-sol). | [deprecations page](https://developers.openai.com/api/docs/deprecations) |
| Apr 30, 2027 | Mistral retires Mistral Large 3 and Mistral Medium 3.5 (alternative Mistral Large 4), Voxtral Mini Transcribe 2 (alternative Voxtral Mini Transcribe 3), Voxtral Mini Transcribe Realtime (alternative Voxtral Mini Transcribe Realtime 3) and Voxtral TTS (alternative Voxtral Mini TTS 3). All five were deprecated on Oct 31, 2026. | [Mistral models](https://docs.mistral.ai/models/overview) |
| May 7, 2027 | Google shuts down gemini-3.1-flash-lite on the Gemini API (replacement gemini-3.5-flash-lite). | [Gemini deprecations](https://aistudio.google.com/docs/deprecations) |
| Jun 1, 2027 | OpenAI shuts down gpt-realtime-2 (replacement gpt-realtime-2.1) and gpt-live-1 (replacement gpt-live-1.1). | [deprecations page](https://developers.openai.com/api/docs/deprecations) |
| Sep 30, 2028 | Microsoft retires Azure Communication Services as a standalone service. | [Microsoft guide](https://learn.microsoft.com/en-us/azure/communication-services/acs-retirement-and-breaking-changes-guide) |

## How to read the product tables

- **Product.** The name links to the vendor's docs or its main official page. A
  label in italics follows the name when a product is not plainly active:
  *acquired*, *renamed*, *deprecated*, *shut down*, *dormant* (an open-source
  project with no pushes in several months and no deprecation notice, which is a
  signal to check and not a verdict) or *status unverified* (the status could
  not be confirmed either way).
- **Price (headline).** The price as the vendor shows it, shortened. A price with
  a number links to the page where it was read. "Sales only" means there is no public
  price. "No vendor price" means open weights
  with nothing to buy from the vendor. "Unverified" means no price was seen.
  Check what each price includes: telephony, model and compute costs are often
  extra.
- **Open source.** "Yes" means the core product's source is published under a
  license that was read. "Partly" means open code around a closed hosted
  service, open weights with conditions, or paid licenses around open code. "No"
  means proprietary. "Unverified" means it could not be determined.
- **MCP server.** MCP lets a coding agent use a vendor's tools or documentation.
  "Official, hosted" means the vendor runs a server. "Official, local" means the
  vendor publishes one you run yourself. "Docs only" means the server only
  searches documentation. "Community only" means only third parties publish one.
  "None found" means the search found none. "Not checked" means no search was
  run or the search could not settle it. "(vendor-wide)" means the server covers
  the vendor's whole platform, not just this product. The link goes to a docs or
  GitHub page about the server where one exists.
- Each product appears once, under its main category, even if it also fits
  another.

## A. Managed voice-agent platforms

Platforms that run the voice agent for you, from developer-first hosts to
enterprise contact center suites.

### Developer and no-code platforms

| Product | What it is | Price (headline) | Open source | MCP server |
| --- | --- | --- | --- | --- |
| [Vapi](https://docs.vapi.ai/quickstart/introduction) | Hosted platform where you pick the speech, language model and phone providers for each agent. | [$0.05/min hosting fee; provider costs extra](https://vapi.ai/pricing) | No | [Official, hosted](https://github.com/VapiAI/mcp-server) |
| [Retell AI](https://docs.retellai.com/general/introduction) | Hosted platform for voice and chat agents, with built-in phone numbers, tools and call analytics. Its own language model, Tell-1 (November 2026), costs $0.035/min. | [$0.07-$0.44/min; telephony $0.015/min on Retell numbers](https://www.retellai.com/pricing) | No | [Official, hosted](https://docs.retellai.com/get-started/mcp-server) |
| [Bland AI](https://docs.bland.ai/welcome-to-bland) | Hosted platform with one per-minute rate that covers the language model, speech-to-text and text-to-speech. | [$0.14/min Start, $0.12/min Build; telephony extra](https://www.bland.ai/pricing) | No | [Official, hosted](https://docs.bland.ai/integrations/mcp/overview) |
| [Synthflow](https://docs.synthflow.ai/getting-started) | Hosted phone agent platform with an agent editor, an API and contact center links, sold on annual contracts. | [Sales only; annual enterprise agreements, no published price](https://synthflow.ai/pricing) | No | [Official, hosted](https://docs.synthflow.ai/mcp-server) |
| [ElevenAgents (ElevenLabs Agents)](https://elevenlabs.io/docs/eleven-agents/overview) | ElevenLabs' hosted platform for voice, chat and text agents, built on its own speech models; Realtime models added Oct 19, 2026 (section B). | [Plans $0 to $990/month; extra minutes $0.080/min](https://elevenlabs.io/pricing/agents) | No | [Official, hosted](https://elevenlabs.io/mcp) |
| [Voiceflow](https://www.voiceflow.com/docs/documentation/introduction) | Visual builder for chat and voice agents, with a knowledge base, tools and analytics. | [Sales only; docs list phone usage at $0.05/min](https://www.voiceflow.com/docs/documentation/account-management/billing/credits-pricing-table) | No | [Official, hosted](https://www.voiceflow.com/docs/mcp) |
| [Air AI (Air.ai)](https://www.ftc.gov/news-events/news/press-releases/2026/03/air-ai-its-owners-will-be-banned-marketing-business-opportunities-settle-ftc-charges-company-misled) *(status unverified)* | Sold as AI phone agents plus a resale package. The FTC sued in Aug 2025; a stipulated settlement order was signed on March 30, 2026, in which the defendants neither admitted nor denied the allegations. | No current public price list | Unverified | None found |
| [Cartesia Line and Managed Agents](https://docs.cartesia.ai/agents/introduction) | Hosted agents on Cartesia speech models, plus the open Line SDK (Cartesia stops hosting Line code Jan 1, 2027, moved from Dec 1, 2026). | [$0.03/min through Dec 31, 2026, voices and transcription included; the language model is extra and a phone number adds $0.014/min. The page shows $0.06/min as the previous price](https://www.cartesia.ai/pricing) | Partly (Line SDK is Apache-2.0) | [Official, hosted](https://github.com/cartesia-ai/cartesia-mcp) |
| [Vogent](https://docs.vogent.ai/introduction) *(acquired by Aircall, May 6, 2026)* | Platform for building and running voice agents through a dashboard and API, with SIP number import. Aircall also sells voice agents inside [its own phone system](https://aircall.io/pricing/). | [$0.09/min standard voices, $0.14/min premium](https://docs.vogent.ai/platform-overview/billing) | No | None found |
| [Dasha (Dasha BlackBox)](https://blackbox.dasha.ai/docs/) | Hosted voice agent API with a dashboard builder, SIP or Twilio phone links and call analytics. | [$0.08 per connected minute, pay as you go; free trial with $10 credit](https://dasha.ai/pricing) | No | None found |
| [Telnyx AI Assistants](https://developers.telnyx.com/docs/inference/ai-assistants/no-code-voice-assistant) | Voice and chat agents that run on Telnyx's own phone network. | [$0.05/min voice engine; language model billed per token](https://telnyx.com/pricing/voice-ai-agents) | No | [Official, hosted](https://developers.telnyx.com/docs/development/mcp/remote-mcp) |
| [Twilio Conversation Relay](https://www.twilio.com/docs/voice/conversationrelay) | Twilio handles the call and the speech, and sends text to your server over a WebSocket. | [From $0.07/min; voice costs billed separately](https://www.twilio.com/en-us/products/conversational-ai/pricing) | No | [Docs only](https://www.twilio.com/docs/ai/mcp) |
| [Plivo Voice AI Agents](https://www.plivo.com/ai-agents/) | Voice agents on Plivo's phone network: a programmable route (WebSocket audio streaming or SIP trunking, with your own speech, language model and voice or Plivo's) and a no-code AI Agent Studio. | [$0.03/min excluding telephony; telephony from $0.0010/min outbound, $0.0028/min inbound](https://www.plivo.com/pricing) | No | [Official, hosted](https://www.plivo.com/docs/mcp/overview) |
| [Mistral Voice Agents API](https://docs.mistral.ai/studio/audio/voice-agents) | Managed voice-agent API built on Voxtral transcription, Mistral text models and Voxtral TTS, launched Oct 20, 2026. Phone calls over SIP are for enterprise customers. | [Unverified: not on the live pricing page. An archive copy dated Nov 1, 2026 shows $0.04/min (Mistral Small 4) and $0.08/min (larger models)](http://web.archive.org/web/20261101130106/https://docs.mistral.ai/inference/pricing) | No | [Official, hosted](https://docs.mistral.ai/resources/mcp) (vendor-wide) |
| [Deepgram Voice Agent API](https://developers.deepgram.com/docs/voice-agent) | One WebSocket API that runs speech-to-text, a language model and text-to-speech for an agent. | [Standard $0.075/min; Advanced $0.163/min; BYO LLM and TTS $0.050/min](https://deepgram.com/pricing) | No | [Official, local](https://github.com/deepgram/mcp) |
| [Voximplant Voice AI (VoxEngine)](https://docs.voximplant.ai/platform/what-you-get-with-voximplant) | Serverless platform where JavaScript scenarios link phone, SIP and WebRTC calls to realtime voice models. | [$0.004/min Voice AI connectivity, plus telephony](https://voximplant.ai/pricing) | No | [Docs only](https://docs.voximplant.ai/_mcp/server) |
| [Bolna](https://www.bolna.ai/docs) | Open-source Python framework for voice agents, plus a hosted platform built on it. | [Hosted from 4 cents/min; telephony outside India extra](https://www.bolna.ai/pricing) | Partly (framework is MIT; hosted APIs are closed) | [Official, hosted](https://mcp.bolna.ai) |
| [Millis AI](https://docs.millis.ai/introduction) *(status unverified)* | Hosted platform that links your choice of speech, model and voice providers, with SIP support. | [$0.02/min base, plus model, voice and speech costs](https://docs.millis.ai/pricing) | No | None found |
| [Fish Audio Voice Agents](https://docs.fish.audio/agents/overview) | Hosted phone and web agents with a no-code builder, an API and simulation tests. Buy a number, bring one over SIP or connect WhatsApp. Generally available since Nov 18, 2026. | [$0.035/min through Dec 31, 2026, then $0.07/min; phone calls add $0.01/min](https://docs.fish.audio/agents/pricing) | No | [Official, hosted](https://docs.fish.audio/overview/mcp) (vendor-wide) |
| [Smallest.ai Voice Agents (Atoms)](https://docs.smallest.ai/voice-agents/overview) | Hosted phone and web agents on Smallest.ai's own speech models, built in a dashboard, an API or a Python SDK. | [$0.09-$0.21/min depending on the models](https://smallest.ai/pricing) | No | [Official, local](https://github.com/smallest-inc/mcp-server) |
| [Sarvam Voice Agents](https://www.sarvam.ai/products/voice-agents) | Hosted voice agents in 11 Indian languages and English. | [INR 3.50/min pay as you go, billed in 60-second steps; telephony extra](https://www.sarvam.ai/products/voice-agents/pricing) | No | Not checked |

### Enterprise customer service platforms

| Product | What it is | Price (headline) | Open source | MCP server |
| --- | --- | --- | --- | --- |
| [Regal](https://developer.regal.ai/docs/what-is-regal) | Contact center platform for AI agents on inbound and outbound calls, SMS and chat. | [Sales only](https://www.regal.ai/pricing) | No | [Official, hosted](https://developer.regal.ai/docs/regal-mcp) |
| [Sierra](https://sierra.ai/product/channels) | Customer service agent for chat, SMS, email and voice, sold to large brands through sales. | [Sales only (outcome-based)](https://sierra.ai/blog/outcome-based-pricing-for-ai-agents) | No | None found |
| [Decagon](https://decagon.ai/product/voice) | Customer support agents for chat, email and voice, sold to enterprises. Its MCP server (December 16, 2026) is for customers. | [Sales only](https://decagon.ai/) | No | [Official, hosted](https://decagon.ai/blog/decagon-mcp) |
| [PolyAI](https://polyai.github.io/adk/) | Voice agent platform for customer service, with self-serve plans and an Enterprise tier for large contact centers. | [Plans $49 and $199/month, and $299/month per location; pay as you go from 9.5c/min; Enterprise custom; Dialog-RSN-1 API $0.02/min (section B)](https://poly.ai/pricing) | No | [Official, hosted](https://docs.poly.ai/mcp/overview) |
| [Parloa](https://www.parloa.com/platform/) | Enterprise platform to build, test and monitor voice and chat agents for customer service. | [Sales only](https://www.parloa.com/platform/pricing/) | No | None found |
| [Genesys Cloud Virtual Agent](https://help.genesys.cloud/articles/about-genesys-virtual-agent/) | Native voice and digital AI virtual agents inside Genesys Cloud CX, with queue routing, handoff and analytics. | [Platform $75-$240/user/mo](https://www.genesys.com/pricing); [Virtual Agent $0.50 and Agentic Virtual Agent $1.20 per interaction](https://help.genesys.cloud/articles/genesys-cloud-experience-units-model/) | No | None found |
| [NICE CXone Mpower and NiCE Cognigy](https://docs.cognigy.com/) | Enterprise voice and chat AI agent suite with SIP Voice Gateway, sold standalone and inside NICE CXone (acquired Sept 2025). | [CXone $110-$249/agent/mo; standalone Cognigy sales only](https://www.nice.com/pricing) | No | [Official, local](https://docs.cognigy.com/ai/for-developers/developers/cognigy-plugin) |
| [Cresta AI Agent (Voice)](https://cresta.com/ai-agent) | Enterprise autonomous voice and chat agents paired with real-time human-agent assist and QA scoring. Salesforce signed an agreement to buy Cresta on Nov 2, 2026 and expects to close between February and April 2027 ([Salesforce](https://www.salesforce.com/news/stories/salesforce-signs-definitive-agreement-to-acquire-cresta/)). | [Sales only](https://cresta.com/) | No | None found |
| [Salesforce Agentforce Voice](https://www.salesforce.com/agentforce/voice/) | Voice agents inside Salesforce, built on your CRM data. | [30 Flex Credits per voice action; Salesforce's example call with four actions uses 120 credits, about $0.60](https://www.salesforce.com/agentforce/pricing/) | No | Not checked |
| [Fin Voice](https://fin.ai/voice) | Customer service voice agent that works with your existing phone system by call forwarding or SIP. | [$1.99 per voice outcome](https://fin.ai/pricing) | No | Not checked |

### Cloud provider agent builders

| Product | What it is | Price (headline) | Open source | MCP server |
| --- | --- | --- | --- | --- |
| [Amazon Connect Customer (agentic voice)](https://docs.aws.amazon.com/connect/latest/adminguide/what-is-amazon-connect.html) | AWS contact center with a no-code builder for AI agents on voice, chat, email and SMS. | [$0.038 per voice minute, plus telephony rates](https://aws.amazon.com/products/connect/customer/pricing/) | No | Not checked |
| [Google Conversational Agents (Dialogflow CX)](https://docs.cloud.google.com/dialogflow/cx/docs/basics) | Google Cloud's older agent builder, with fixed-flow and generative editions, for chat and voice. It still runs, but Google's docs now call it legacy and point to CX Agent Studio (below). | [Voice $0.001/sec (Flows), $0.002/sec (Playbooks)](https://cloud.google.com/dialogflow/pricing) | No | Not checked |
| [Microsoft Copilot Studio (voice agents)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management) | Microsoft low-code agent builder; voice agents are billed in Copilot Credits. | [10, 35 or 75 Copilot Credits/min; pack $200.00/month](https://www.microsoft.com/en-us/copilot/pricing/copilot-studio) | No | [Official, local](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/copilot-studio-mcp) |
| [Google CX Agent Studio](https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio) | Google Cloud's current low-code builder for voice and chat agents, and the successor to Dialogflow CX. | [$0.50 per voice session, then $0.0025/sec after 5 minutes](https://cloud.google.com/products/gemini-enterprise-for-customer-experience/cx-agent-studio/pricing) | No | [Official, hosted](https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/mcp-server) |
| [Voice agents in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) | Managed voice agents on Azure: set the model, voice and tools, then connect by WebRTC, Teams Phone or Twilio. Generally available since Nov 18, 2026; SIP is in preview. | [No per-minute rate; billed by audio tokens and model hosting](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/voice-agent-pricing) | No | [Official, local](https://github.com/microsoft/mcp) (vendor-wide) |

## B. Speech-to-speech and realtime models

Single-model voice APIs that take audio in and return audio out, plus open
models you can run yourself.

### Hosted realtime voice APIs

| Product | What it is | Price (headline) | Open source | MCP server |
| --- | --- | --- | --- | --- |
| [OpenAI Realtime API (gpt-realtime)](https://developers.openai.com/api/docs/guides/realtime) | OpenAI's speech-to-speech API: audio in, audio out, over WebRTC, WebSocket or SIP. | [gpt-realtime-2.1 audio $32.00 in, $64.00 out per 1M tokens](https://developers.openai.com/api/docs/pricing) | No | [Docs only](https://developers.openai.com/learn/docs-mcp) |
| [OpenAI GPT-Live (gpt-live-1.2)](https://developers.openai.com/api/docs/guides/live) | Full-duplex voice model that listens and speaks at once and leaves reasoning to a backend you choose. gpt-live-1.2 (Dec 18, 2026) adds live video input. gpt-live-1 shuts down Jun 1, 2027. | [$0.05/min active ($0.07 with video), $0.02/min standby, billed per second; backend extra](https://developers.openai.com/api/docs/pricing) | No | [Docs only](https://developers.openai.com/learn/docs-mcp) |
| [Google Gemini Live API](https://aistudio.google.com/docs/live-api) | Google's streaming audio-to-audio API for Gemini models, on the Gemini API or Google Cloud. gemini-live-1 (Dec 16, 2026) is the default Google names; gemini-4-live and gemini-3.8-live stay available. gemini-live-duplex-1, in beta, listens and speaks at once. | [gemini-live-1, gemini-4-live and gemini-3.8-live: $0.005/min in, $0.018/min out; gemini-live-duplex-1 $0.09/min](https://aistudio.google.com/docs/pricing) | No | [Docs only](https://developers.google.com/knowledge/mcp) (vendor-wide) |
| [Amazon Nova 2 Sonic / Nova 2.5 Sonic](https://docs.aws.amazon.com/nova/latest/nova2-userguide/using-conversational-speech.html) | Amazon's speech-to-speech models on Bedrock, with streaming audio and tool calling. [Nova 2.5 Sonic](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-nova-2-5-sonic.html) launched Oct 5, 2026; AWS states better reasoning and tool calling (vendor claim). | [Nova 2 and 2.5 Sonic speech: $3.00 in, $12.00 out per 1M tokens (US East)](https://aws.amazon.com/bedrock/pricing/) | No | [Official, hosted](https://github.com/aws/agent-toolkit-for-aws) (vendor-wide) |
| [Azure Voice Live API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live) | Azure API that bundles speech recognition, a model you choose and text-to-speech in one session. It also offers Microsoft's own azure-realtime model, plus GPT-Live and the lower-cost microsoft-realtime-flash-1 in preview. | [Pro native audio: $32 in, $64 out per 1M tokens](https://azure.microsoft.com/en-us/pricing/details/cognitive-services/speech-services/) | No | [Official, local](https://github.com/microsoft/mcp) (vendor-wide) |
| [xAI Grok Speech to Speech API](https://docs.grok.com/developers/model-capabilities/audio/speech-to-speech) | Realtime voice API from xAI that follows the OpenAI Realtime protocol. grok-voice-3.0 replaced the deprecated grok-voice-2.0 in October 2026 at the same price. The docs now live at docs.grok.com and use the api.grok.com host. | [$0.08/min ($4.80/hour)](https://docs.grok.com/developers/pricing) | No | [Docs only](https://docs.grok.com/developers/docs-mcp) |
| [Hume EVI (EVI 3, EVI 4-mini)](https://dev.hume.ai/home/support/retired-voice-apis) *(shut down Nov 13, 2026)* | Former hosted realtime voice API. Hume now sells an [Audio Decisions API](https://dev.hume.ai/audio-decisions/changelog), which scores call audio and does not generate speech. | None (service shut down) | No | None found |
| [Inworld Realtime API](https://docs.inworld.ai/realtime/overview) | OpenAI Realtime-compatible API that joins Inworld speech, a model of your choice and Inworld voices. | [Billed on usage; TTS-2 $20 per 1M characters](https://inworld.ai/pricing) | No | [Official, local](https://docs.inworld.ai/tts/resources/inworld-cli) |
| [ElevenLabs Realtime (v1 Mini, v1 Max)](https://elevenlabs.io/docs/eleven-agents/customization/realtime-models) | ElevenLabs-managed voice agent models, launched Oct 19, 2026, behind an OpenAI Realtime-compatible API. ElevenLabs' FAQ says they are cascaded, not one fused model. | [$0.08/min plus model tokens](https://elevenlabs.io/pricing/api) | No | [Official, hosted](https://elevenlabs.io/mcp) (vendor-wide) |
| [PolyAI Dialog-RSN-1 API](https://docs.poly.ai/dialog-rsn-1/overview) | PolyAI's audio-native dialog model behind a Realtime-style WebSocket API; replies and transcription in many languages. | [$0.02 per connected minute plus text tokens](https://poly.ai/pricing) | No | [Official, hosted](https://docs.poly.ai/mcp/overview) (vendor-wide) |
| [Alibaba Qwen Omni and Qwen-Audio](https://www.alibabacloud.com/help/en/model-studio/realtime) | Multimodal realtime API on Alibaba Cloud, plus open Qwen3-Omni weights. | [Audio $0.93 in, $1.87 out per 1M tokens; qwen-audio-3.1-live about $0.043/min (Singapore)](https://www.alibabacloud.com/help/en/model-studio/model-pricing) | Partly (Qwen3-Omni weights are Apache-2.0) | [Official, hosted](https://api.alibabacloud.com/mcp) (vendor-wide) |
| [StepFun StepAudio](https://platform.stepfun.com/docs/zh/guides/models/stepaudio-3-realtime) | Realtime voice API for Chinese-language agents, plus the open Step-Audio 2 mini model. | [stepaudio-3-realtime 0.65 CNY/min; stepaudio-2.5-realtime 13 CNY in, 90 CNY out per 1M tokens](https://platform.stepfun.com/docs/zh/guides/pricing/details) | Partly (Step-Audio 2 mini weights are Apache-2.0) | None found |
| [Zhipu AI GLM-Realtime](https://docs.bigmodel.cn/cn/guide/models/sound-and-video/glm-realtime) *(status unverified)* | Realtime audio and video call model on Zhipu's BigModel platform, priced per minute. | [Flash 0.18 CNY/min audio; Air 0.3 CNY/min audio](https://docs.bigmodel.cn/cn/guide/models/sound-and-video/glm-realtime) | Partly (GLM-4-Voice code is Apache-2.0; API is closed) | None found |
| [Ultravox](https://docs.ultravox.ai/overview) *(acquired by Inworld, announced Sept 30, 2026)* | Open-weight speech model plus a hosted realtime platform for voice agents. | [$0.05/min after 30 free minutes](https://www.ultravox.ai/pricing) | Partly (MIT model weights) | None found |
| [Mistral Voxtral (versions 3 and 3.1)](https://docs.mistral.ai/studio/audio/overview) | Mistral audio models for a cascade: streaming speech-to-text, an audio-input model and text-to-speech. Version 3.1, in preview since Dec 21, 2026, adds end-of-turn detection at the same prices. | [Realtime $0.008/min; TTS $13 per 1M characters](https://docs.mistral.ai/inference/pricing) | Partly (some weights Apache-2.0; TTS is CC BY-NC 4.0) | [Official, hosted](https://docs.mistral.ai/resources/mcp) |
| [Phonic (Phonic-1.1)](https://docs.phonic.ai/docs/get-started/overview) | Hosted speech-to-speech voice-agent API with mid-utterance tool calling. Phonic-1.1 (Nov 23, 2026) covers 50+ languages. | [$0.07/min Starter; $0.065/min Pro ($200/mo minimum)](https://phonic.ai/pricing) | No | [Official, hosted](https://docs.phonic.ai/docs/get-started/installation/mcp_server) |
| [Rime Prism](https://docs.rime.ai) | Composable speech-to-speech model, launched Oct 28, 2026, that emits an inspectable text checkpoint milliseconds before speaking. | [$0.080/min on Flex; $0.064/min on Scale](https://www.rime.ai/pricing) | No | [Official, hosted](https://mcp.rime.ai) (vendor-wide) |
| [Boson AI Higgs Realtime](https://docs.boson.ai/overview) | Bidirectional WebSocket speech-to-speech API (`wss://api.boson.ai/v1/realtime`) with turn detection and tool calling. | [About $0.0023/min audio in and $0.014/min audio out (vendor estimate)](https://docs.boson.ai/pricing.md) | No | None found |
| [Meta Muse Realtime Voice](https://dev.meta.ai/docs/muse-realtime-voice) | Meta's hosted realtime voice model, released Dec 17, 2026. It can hand work to your own agent or a Muse text model. Sessions last up to 60 minutes. | [$0.02/min of session time; delegated model calls extra](https://dev.meta.ai/docs/pricing-rate-limits) | No | Not checked |
| [Fish Realtime (realtime-1-mini)](https://docs.fish.audio/api-reference/endpoint/websocket/realtime) | Full-duplex speech-to-speech model that follows the OpenAI Realtime protocol, released Dec 14, 2026. | [$1.20 per session hour ($0.02/min)](https://docs.fish.audio/api-reference/endpoint/websocket/realtime) | No | [Official, hosted](https://docs.fish.audio/overview/mcp) (vendor-wide) |
| [Soniox Omnio v1](https://docs.soniox.com/omnio) | Full-duplex realtime model, launched Dec 15, 2026, that tells a short "mm-hm" from an interruption and takes text and app state alongside audio. | [$2.40 per connected hour ($0.04/min), audio included](https://soniox.com/pricing) | No | [Docs only](https://docs.soniox.com) (vendor-wide) |
| [Resia Fullplex-1](https://www.resia.ai/blog/fullplex-1) | Full-duplex voice API in 10 languages with a LiveKit integration, from a new vendor that also sells managed phone agents. | [$0.025/min plus task model tokens; managed phone calls $0.10/min](https://www.resia.ai/pricing) | No | Not checked |
| [Microsoft MAI Realtime 1](https://microsoft.ai/news/introducing-mai-realtime-1/) | Microsoft AI's first speech-to-speech model, in a limited-access preview since Nov 17, 2026. It works with OpenAI Realtime clients. | [$0.01/min announced, plus reasoning tokens; not billed during the preview](https://microsoft.ai/news/introducing-mai-realtime-1/) | No | Not checked |

### Open speech-to-speech models you run yourself

| Product | What it is | Price (headline) | Open source | MCP server |
| --- | --- | --- | --- | --- |
| [Kyutai Moshi](https://github.com/kyutai-labs/moshi) | Open full-duplex speech-to-speech model from a research lab; its model card says it cannot use tools. | Free to self-host (open weights) | Yes (MIT and Apache-2.0 code; CC-BY 4.0 weights) | None found |
| [Kyutai Unmute](https://github.com/kyutai-labs/unmute) | Open-source voice stack that wraps any text model in Kyutai speech-to-text and text-to-speech. | Free to self-host | Yes (MIT code; CC-BY 4.0 speech weights) | None found |
| [NVIDIA PersonaPlex](https://github.com/NVIDIA/personaplex) | Open 7B full-duplex speech-to-speech model, tuned from Moshi, with text and voice prompts for persona. | Free to self-host | Partly (MIT code; NVIDIA Open Model License weights) | None found |
| [NVIDIA NemotronLabs VoiceChat 11B](https://huggingface.co/nvidia/NVIDIA-NemotronLabs-VoiceChat-11B) | Open 11B full-duplex speech model with tool calling; needs NVIDIA data center GPUs. | Free to self-host | Yes (Apache-2.0 code; OpenMDW-1.1 weights) | None found |
| [Liquid AI LFM3-Audio](https://huggingface.co/LiquidAI/LFM3-Audio-2B) | Small open 2B audio model for on-device speech chat with tool calling, in 18 languages. It follows LFM2.5-Audio (1.5B). | [Free to self-host under $10M annual revenue](https://huggingface.co/LiquidAI/LFM3-Audio-2B) | Partly (custom license with a $10M revenue limit) | [Docs only](https://docs.liquid.ai/mcp) |

## C. Orchestration frameworks

Code frameworks and runtimes that connect the speech, model and phone pieces,
most of them open source.

| Product | What it is | Price (headline) | Open source | MCP server |
| --- | --- | --- | --- | --- |
| [LiveKit Agents (with LiveKit Cloud)](https://docs.livekit.io/agents/) | Framework for realtime voice agents in Python and Node.js, plus LiveKit Cloud hosting and phone numbers. | [Build $0 (1,000 min); Ship from $50/mo; Scale from $500/mo](https://livekit.com/pricing) | Yes (Apache-2.0) | [Official, hosted](https://livekit.com/blog/introducing-livekit-mcp-and-cli-3-0) |
| [Pipecat (with Pipecat Cloud)](https://docs.pipecat.ai/overview/introduction) | Python framework that builds voice agents as pipelines, with its own SIP transport since November 2026, plus Pipecat Cloud hosting. Daily, which maintains Pipecat, [was bought by Deepgram](https://www.daily.co/blog/deepgram-is-acquiring-daily-and-establishing-an-independent-pipecat-foundation); Daily says Pipecat stays open source. | [Free framework; Pipecat Cloud from $0.01/min active](https://www.daily.co/pricing/pipecat-cloud/) | Yes (BSD-2-Clause) | [Official, local](https://docs.pipecat.ai/api-reference/context-hub/overview) |
| [TEN Framework and TEN Agent](https://docs.agora.io/en/ai/ten-agent/framework-overview) | Open framework for realtime voice agents with a graph-based runtime; Agora's hosted engine is built on it. | Free; hosted option is the Agora engine below | Partly (Apache-2.0 with extra conditions) | None found |
| [Vocode](https://docs.vocode.dev/welcome) *(acquired; last code push Nov 15, 2024)* | Python library for voice agents. Its hosted API hostnames no longer resolve; the docs still describe it. | Free library; hosted price unverified | Yes (MIT) | None found |
| [Agora Conversational AI Platform (with Agent Studio)](https://docs.agora.io/en/ai) | Agora's hosted platform for voice agents, run through a REST API or the no-code Agent Studio. A new version became the default on Dec 21, 2026; apps on the older v2 Engine have to be moved by hand. | [$0.10/min audio task; first 300 minutes free](https://docs.agora.io/en/ai/reference/pricing) | No | [Docs only](https://docs.agora.io/en/introduction/agora-mcp) |
| [OpenAI Agents SDK (realtime and voice agents)](https://openai.github.io/openai-agents-python/realtime/transport/) | Python and TypeScript SDKs with two voice paths: realtime agents and a chained speech pipeline. | Free SDK; OpenAI model usage billed separately | Yes (MIT) | [Docs only](https://developers.openai.com/learn/docs-mcp) (vendor-wide) |
| [Google Agent Development Kit (ADK)](https://adk.dev/live/index) | Agent framework whose live agents run on Gemini Live, or on an experimental cascade of speech-to-text, any text model and text-to-speech. | Free framework; Gemini usage billed by Google | Yes (Apache-2.0) | [Docs only](https://developers.google.com/knowledge/mcp) |
| [Strands Agents (BidiAgent)](https://strandsagents.com/docs/user-guide/sdk/bidirectional-streaming/) | Open agent SDK from AWS. BidiAgent runs speech-to-speech agents on Nova Sonic, OpenAI Realtime, GPT-Live or Gemini Live. Generally available since Oct 5, 2026. | Free SDK; model usage billed by the provider | Yes (Apache-2.0) | Not checked |
| [Stream Agents (formerly Vision Agents)](https://getstream.io/agents/docs/) *(renamed; date not found)* | Open-source Go backend for text, voice and video agents, defined as a folder plus YAML; self-host it or use Stream's hosted version. The older Python framework's docs are gone: visionagents.ai now redirects here. | [Self-host free; hosted $25 of free usage a month, then $0.002/min runtime plus $0.30 per 1,000 audio minutes](https://getstream.io/agents/pricing/) | Yes (Apache-2.0) | None found |
| [VideoSDK AI Agents (now Zero Runtime AI)](https://docs.zeroruntime.ai/runtime-sdk/introduction) *(renamed to Zero Runtime AI)* | Managed runtime: your agent code runs in your process and the vendor runs the realtime pipeline. | [Agent Cloud $0.005/min; $20 free credits](https://zeroruntime.ai/pricing) | No | [Docs only](https://docs.videosdk.live/ai-tools/mcp-server) |
| [jambonz](https://docs.jambonz.org/welcome) | Open-source telephony gateway that connects SIP carriers and WebRTC to speech and language services. | [Cloud $8/session (5-249 sessions), monthly; self-hosted $7/session](https://jambonz.org/pricing) | Partly (MIT code; self-hosting needs a paid license key after a one-month trial) | [Docs only](https://github.com/jambonz/mcp-server) |
| [Dograh](https://docs.dograh.com/getting-started) | Voice agent platform with a visual workflow builder; self-host it or use the hosted cloud. | [Cloud from 1 cent/min platform fee; self-host free](https://www.dograh.com/pricing) | Yes (BSD-2-Clause) | [Official, hosted](https://docs.dograh.com/integrations/mcp) |
| [Hugging Face speech-to-speech](https://github.com/huggingface/speech-to-speech) | Open voice pipeline that serves the OpenAI Realtime protocol from your own hardware. | Free; you supply hardware | Yes (Apache-2.0) | [Official, hosted](https://huggingface.co/mcp) (vendor-wide) |
| [Cloudflare Agents SDK (Voice)](https://developers.cloudflare.com/agents/agent-class/communication-channels/voice/) | TypeScript voice-agent framework (`withVoice`, in beta) on Cloudflare Workers and Durable Objects. It ships in the `agents` package; the separate `@cloudflare/voice` package is deprecated. | Free SDK; Cloudflare Workers and model calls billed separately | Yes (MIT) | [Official, hosted](https://github.com/cloudflare/mcp) (vendor-wide) |
| [Twilio Agent Connect (TAC)](https://www.twilio.com/docs/conversations/agent-connect) | Python and TypeScript SDK that connects your own LLM application to Twilio Voice and messaging channels, with Conversation Memory and Conversation Orchestrator. It is not PCI compliant. Use version 2.7.0 or later: earlier ones can write request details to error logs, and in TypeScript the API key secret ([Twilio](https://www.twilio.com/en-us/changelog/twilio-agent-connect-error-logging)). It joined [Twilio's HIPAA Eligible Services list](https://www.twilio.com/content/dam/twilio-com/global/en/other/hipaa/pdf/HIPAA-Eligible-Services.pdf) in December 2026 (a signed BAA is required). | [No Agent Connect price found; Twilio service charges not checked](https://www.twilio.com/docs/conversations/agent-connect) | Yes (MIT SDK) | [Docs only](https://www.twilio.com/docs/ai/mcp) (vendor-wide) |
| [Fonoster](https://docs.fonoster.com/introduction) | Open-source Twilio alternative with voice verbs and LLM-driven Autopilot apps. [The old version shuts down on December 31, 2026](https://docs.fonoster.com/upgrade); the new version does not work with it. | [Cloud $25/month for 2,500 credits a month (the page does not say what a credit buys); self-host free](https://fonoster.com/pricing) | Yes (MIT) | None found |

## D. Streaming speech-to-text

Services and models that turn a caller's speech into text while the caller is
still talking.

### Hosted speech-to-text services

| Product | What it is | Price (headline) | Open source | MCP server |
| --- | --- | --- | --- | --- |
| [Deepgram Nova-3 (streaming)](https://developers.deepgram.com/docs/models-languages-overview) | Deepgram's general streaming speech-to-text model. It has no built-in turn detection. | [Nova-3 streaming $0.0048/min (promo; regular $0.0077/min)](https://deepgram.com/pricing) | No | [Official, local](https://github.com/deepgram/mcp) |
| [Deepgram Flux](https://developers.deepgram.com/docs/flux/quickstart) | Deepgram streaming speech-to-text that also signals when a speaker's turn starts and ends. Version 1.5 (Dec 17, 2026) covers 55 languages, up from 10; you have to name it, because the plain model names still serve v1.0. | [Flux English $0.0065/min (promo; regular $0.0077/min)](https://deepgram.com/pricing) | No | [Official, local](https://github.com/deepgram/mcp) |
| [AssemblyAI streaming speech-to-text (STT-3.7)](https://www.assemblyai.com/docs/streaming/select-the-speech-model) | Streaming speech-to-text over a WebSocket, with turn-based transcripts. STT-3.7-Realtime is for live conversations such as meetings and captions; AssemblyAI says it is not tuned for agent turn-taking. STT-3.7-Realtime-Agent is for voice agents. Universal-Streaming is deprecated and no longer on the pricing page. | [STT-3.7-Realtime $0.30/hr; STT-3.7-Realtime-Agent $0.45/hr](https://www.assemblyai.com/pricing) | No | [Official, hosted](https://www.assemblyai.com/docs/mcp-server) |
| [Speechmatics real-time speech-to-text](https://docs.speechmatics.com/speech-to-text/models) | Hosted speech-to-text with a Realtime API and a separate Agent STT API for voice agents (model Linden 1, real-time only). The pricing page also lists Melia 1, a new multilingual model. | [Real-time Melia 1 $0.27/hr; Enhanced $0.54/hr; Standard $0.30/hr; Agent STT (Linden 1) $0.20/hr](https://www.speechmatics.com/pricing) | No | [Docs only](https://docs.speechmatics.com/integrations-and-sdks/ai-tools) |
| [Soniox speech-to-text](https://docs.soniox.com/stt/rt/real-time-transcription) | Hosted real-time (`stt-rt-v6`, Nov 3, 2026) and async speech-to-text with semantic endpointing, translation and agent-text bleed suppression. [The v5 models are deprecated and are removed on February 1, 2027](https://docs.soniox.com/stt/models). | [Real-time $2.00 per 1M audio tokens (page says about $0.12/hour)](https://soniox.com/pricing) | No | Docs only |
| [Gladia real-time speech-to-text (Solaria-1 and Solaria-3)](https://docs.gladia.io/chapters/introduction/models) | Hosted speech-to-text with a live WebSocket endpoint; Solaria-1 supports 100+ languages. The pricing page lists real-time rates for Solaria-3 (29 languages) too, while the docs models page still says Solaria-3 is pre-recorded only. On December 3, 2026 Gladia announced Gladia Connect, a real-time engine with end-of-turn detection. | [Self-serve real-time Solaria-3 EUR 0.35/hr; Solaria-1 EUR 0.43/hr (0-100 hours a month; rates fall with volume)](https://www.gladia.io/pricing) | No | [Official, local](https://github.com/gladiaio/gladia-mcp) |
| [ElevenLabs Scribe (v3, v3 Live and v2)](https://elevenlabs.io/docs/overview/capabilities/speech-to-text) | ElevenLabs speech-to-text: Scribe v3 for files and Scribe v3 Live for streaming voice agents with turn prediction and entity redaction. Since Dec 21, 2026 you can tune when a turn ends and get an early signal for drafting the reply. | [Scribe realtime $0.22/hour; batch $0.20/hour (self-serve and Business plans; cut announced Nov 17, 2026)](https://elevenlabs.io/pricing/api) | No | [Official, hosted](https://elevenlabs.io/mcp) |
| [Cartesia Ink (Ink 2 and Ink-Whisper)](https://docs.cartesia.ai/build-with-cartesia/stt/latest) | Cartesia speech-to-text: ink-2 for streaming with turn events, in English, French, Hindi, Japanese and Spanish; ink-preview in 44 languages, which can change without notice; and the older ink-whisper. | [ink-2: 3 credits/sec; ink-whisper: 1 credit/sec](https://cartesia.ai/pricing) | No | [Official, hosted](https://github.com/cartesia-ai/cartesia-mcp) |
| [OpenAI transcription models](https://developers.openai.com/api/docs/guides/realtime-transcription) | OpenAI speech-to-text models, from streaming transcription to file and token-priced models. The gpt-4o transcription models and whisper-1 shut down on Feb 26, 2027; gpt-live-transcribe and gpt-transcribe replace them. | [Streaming models $0.017/min; gpt-transcribe $0.0045/min](https://developers.openai.com/api/docs/pricing) | No | [Docs only](https://developers.openai.com/learn/docs-mcp) |
| [Rime STT](https://docs.rime.ai/docs/speech-to-text) | Streaming speech-to-text from Rime over a WebSocket or gRPC API or Rime's SDK, with partial and final transcripts and 13 languages. It does not detect the end of speech, so your app has to do its own turn detection. | [Flex $0.002/min; Scale $0.0016/min; $50 of free usage a month (the page still shows "Free until Nov 19"; its FAQ says the prices start Nov 20)](https://www.rime.ai/pricing) | No | Not checked |
| [xAI speech-to-text (grok-voice-transcribe-2.0)](https://docs.grok.com/developers/model-capabilities/audio/speech-to-text) | Hosted speech-to-text: file transcription over REST and real-time streaming over WebSocket, in 38+ languages, with word-level timestamps and keyterm biasing. | [Streaming $0.20/hour; REST $0.10/hour](https://docs.grok.com/developers/pricing) | No | [Docs only](https://docs.grok.com/developers/docs-mcp) (vendor-wide) |
| [Meta Muse Voice Transcribe](https://dev.meta.ai/docs/speech-to-text) | Hosted speech-to-text on Meta's Model API: a WebSocket endpoint for live audio and an upload endpoint for recordings, 25 languages with code-switching, speaker labels and turn detection. It returns turn-level, not word-level, timestamps. | [$3.00 per 1,000 minutes ($0.18/hour)](https://dev.meta.ai/models/muse-voice-transcribe/) | No | Not checked |
| [Rev AI streaming speech-to-text](https://docs.rev.ai/api/streaming/) | Rev AI speech-to-text API with streaming over a WebSocket, plus the Reverb model. | [Reverb $0.20/hour (English); $0.30/hour foreign language](https://www.rev.ai/pricing) | No | Not checked |
| [Sarvam Saaras](https://docs.sarvam.ai/api/api-guides-tutorials/speech-to-text/overview) | Speech-to-text for 22 Indian languages plus English, with streaming and batch endpoints. | [INR 0.49/min for real-time and batch, falling to INR 0.38 on Business](https://docs.sarvam.ai/api/getting-started/pricing) | No | [Official, local](https://docs.sarvam.ai/api/developer-tools/mcp) |
| [Gemini Transcribe Live 1](https://aistudio.google.com/docs/live-api/live-transcribe) | Google's streaming speech-to-text on the Gemini API, released Dec 10, 2026: 88 languages, 8 kHz phone audio and custom vocabulary. A session ends after 10 minutes, so long calls must reconnect. | [About $0.0064/min ($0.38/hr), Google's estimate](https://aistudio.google.com/docs/pricing) | No | [Docs only](https://developers.google.com/knowledge/mcp) (vendor-wide) |
| [Inworld Realtime STT-1.5](https://inworld.ai/blog/introducing-realtime-stt-1-5) | Streaming and file speech-to-text, released Dec 17, 2026, with Inworld's SAVA turn detector built in. | [$0.10/hr on every plan](https://inworld.ai/blog/introducing-realtime-stt-1-5) | No | [Official, local](https://docs.inworld.ai/tts/resources/inworld-cli) (vendor-wide) |
| [Fish Audio Transcribe Stream 2](https://fish.audio/blog/fish-audio-transcribe-2/) | Streaming speech-to-text for voice agents, released Dec 2, 2026. | [$0.12 per session hour through Dec 31, 2026, then $0.26](https://fish.audio/blog/fish-audio-transcribe-2/) | No | [Official, hosted](https://docs.fish.audio/overview/mcp) (vendor-wide) |
| [Reson8 (Rumble-2)](https://reson8.live/pricing) | European speech-to-text for phone calls with turn detection, processed in the EU. Works with LiveKit, Pipecat and Vapi. | [EUR 0.24/hr real-time; EUR 0.21/hr on Scale](https://reson8.live/pricing) | No | Not checked |
| [Smallest.ai Pulse](https://docs.smallest.ai/) | Streaming and file speech-to-text with speaker labels in 22+ languages. | [About $0.004/min real-time](https://smallest.ai/pricing) | No | [Official, local](https://github.com/smallest-inc/mcp-server) (vendor-wide) |
| [Murf Finch](https://murf.ai/api/docs/changelog) | Streaming and file speech-to-text with an Indian-language version and a LiveKit plugin, generally available since Nov 23, 2026. | [$0.12/hr](https://murf.ai/pricing) | No | [Official, local](https://github.com/murf-ai/murf-mcp) (vendor-wide) |
| [Plivo Mayna](https://www.plivo.com/blog/introducing-mayna-speech-to-text/) | Plivo's own real-time model in 14+ languages, released Dec 17, 2026. | [$0.09/hr](https://www.plivo.com/blog/introducing-mayna-speech-to-text/) | No | [Official, hosted](https://www.plivo.com/docs/mcp/overview) (vendor-wide) |

### Cloud provider speech-to-text

| Product | What it is | Price (headline) | Open source | MCP server |
| --- | --- | --- | --- | --- |
| [Google Cloud Speech-to-Text v2 (Chirp)](https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3) | Google Cloud managed speech recognition with gRPC streaming and the Chirp 2 and Chirp 3 models. | [$0.016/min (0-500,000 min/month), falling to $0.004/min above 2M](https://cloud.google.com/speech-to-text/pricing) | No | [Docs only](https://developers.google.com/knowledge/mcp) |
| [Azure Speech (real-time speech to text)](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-to-text) | Microsoft's speech service. Real-time transcription runs through the Speech SDK, CLI or REST. A newer model, Azure Transcribe Streaming, is in preview (December 2026) and takes 8 kHz phone audio. | [Standard real-time $1/hour; batch $0.18/hour (East US)](https://azure.microsoft.com/en-us/pricing/details/speech/) | No | [Official, local](https://github.com/microsoft/mcp) |
| [Amazon Transcribe (streaming)](https://docs.aws.amazon.com/transcribe/latest/dg/streaming.html) | AWS managed speech recognition with streaming over SDKs, HTTP/2 and WebSockets. [Transcribe Turbo](https://aws.amazon.com/about-aws/whats-new/2026/11/transcribe-turbo-preview/), in preview since Nov 25, 2026, adds end-of-turn detection; AWS limits the preview to test traffic. | [Standard streaming $0.01/min (US East)](https://aws.amazon.com/transcribe/pricing/) | No | [Official, hosted](https://github.com/aws/agent-toolkit-for-aws) (vendor-wide) |

### Open speech-to-text models you run yourself

| Product | What it is | Price (headline) | Open source | MCP server |
| --- | --- | --- | --- | --- |
| [OpenAI Whisper (open weights)](https://github.com/openai/whisper) | Open multilingual speech recognition model. It transcribes files, so it is not a streaming model. | No vendor price (open weights) | Yes (MIT) | [Docs only](https://developers.openai.com/learn/docs-mcp) |
| [NVIDIA Parakeet](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3) | NVIDIA open speech recognition models; one checkpoint does English streaming with end-of-utterance. | No vendor price (open weights) | Partly (CC-BY-4.0 and NVIDIA Open Model License, by checkpoint) | None found |
| [NVIDIA Nemotron ASR Streaming](https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b) | NVIDIA open streaming speech recognition models: English, and 40 language-locales in the 3.5 model. | No vendor price (open weights) | Partly (NVIDIA Open Model License; OpenMDW-1.1 for 3.5) | None found |
| [NVIDIA Nemotron 3.5 Transcribe](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B) | NVIDIA open 30B-A4B model (4.3B active parameters) that transcribes recordings of up to one hour in 40 languages. The model card says it is an offline model, not a real-time streaming service. | No vendor price (open weights) | Partly (OpenMDW-1.1) | Not checked |
| [NVIDIA Canary](https://huggingface.co/nvidia/canary-1b-v2) | NVIDIA open models for file transcription and speech translation; no streaming mode documented. | No vendor price (open weights) | Partly (CC-BY-4.0) | None found |
| [Kyutai STT](https://github.com/kyutai-labs/delayed-streams-modeling) *(dormant; no pushes since Jan 26, 2026)* | Open streaming speech-to-text models with a built-in semantic VAD, for English and French. | No vendor price (open weights) | Partly (MIT and Apache-2.0 code; CC-BY 4.0 weights) | None found |
| [Moonshine Voice](https://moonshine-voice.readthedocs.io/en/latest/) | On-device speech-to-text toolkit with streaming models, for phones, desktops and Raspberry Pi. | No vendor price (open weights) | Yes (MIT; a community license covers some legacy models) | None found |
| [Mistral Voxtral open weights](https://docs.mistral.ai/studio/audio/speech-to-text) | Mistral open-weight streaming transcription model for 13 languages, to self-host. The hosted version of this model retires on Apr 30, 2027. | No vendor price (open weights); hosted Voxtral prices are in section B | Yes (Apache-2.0 weights) | [Official, hosted](https://docs.mistral.ai/resources/mcp) |
| [IBM Granite Speech](https://huggingface.co/ibm-granite/granite-speech-5.0-2b) | IBM open-weight speech recognition and automatic speech translation models. Granite Speech 5.0 2B (released October 20, 2026) lists English, French, German, Spanish, Portuguese and Japanese; the 3.3 models are also published. | No vendor price (open weights) | Yes (Apache-2.0) | None found |
| [Qwen3-ASR](https://huggingface.co/Qwen/Qwen3-ASR-1.7B) | Open speech recognition models with language ID for 30 languages and 22 Chinese dialects. | No vendor price (open weights) | Yes (Apache-2.0) | [Official, hosted](https://api.alibabacloud.com/mcp) (vendor-wide) |
| [VibeVoice ASR Streaming (Microsoft)](https://huggingface.co/microsoft/VibeVoice-ASR-Streaming-7B) | Open streaming models (1.5B and 7B) with live speaker labels, in 10 languages. | No vendor price (open weights) | Yes (MIT) | None found |

### Hosted open speech-to-text models

| Product | What it is | Price (headline) | Open source | MCP server |
| --- | --- | --- | --- | --- |
| [Groq (hosted Whisper)](https://console.groq.com/docs/speech-to-text) | Groq's hosted API for OpenAI's Whisper models. It takes files or URLs, not live streaming. | [whisper-large-v3-turbo $0.04/hour; whisper-large-v3 $0.111/hour](https://console.groq.com/docs/speech-to-text) | No | [Official, local](https://github.com/groq/groq-mcp-server) |
| [Together AI (hosted open speech-to-text)](https://www.together.ai/pricing) | Hosted open speech models (Whisper, Parakeet, Nemotron), including streaming variants. | [Whisper Large v3 $0.0015/min; streaming variant $0.0035/min](https://www.together.ai/pricing) | No | [Docs only](https://docs.together.ai/docs/agent-skills) |

## E. Low-latency text-to-speech

Services and models that turn the agent's text into speech fast enough to feel
like conversation.

### Hosted voice specialists

| Product | What it is | Price (headline) | Open source | MCP server |
| --- | --- | --- | --- | --- |
| [ElevenLabs text-to-speech models](https://elevenlabs.io/docs/overview/models) | Hosted text-to-speech API with several model families, from expressive long-form to low-latency. | [Per 1K chars: v4 $0.08; v4 Turbo $0.04; Flash $0.04](https://elevenlabs.io/pricing/api) | No | [Official, hosted](https://elevenlabs.io/mcp) |
| [Cartesia Sonic](https://docs.cartesia.ai/build-with-cartesia/tts-models/latest) | Hosted streaming text-to-speech API over HTTP, SSE and WebSocket, billed in credits. | [About 1 credit per character; plans $0 to $299/mo](https://cartesia.ai/pricing) | No | [Official, hosted](https://github.com/cartesia-ai/cartesia-mcp) |
| [Rime TTS (Coda v2, Mist v3)](https://docs.rime.ai/docs/models) | Hosted and self-hostable text-to-speech API with two model lines, Coda and Mist v3. | [Per minute on Flex: Coda v2 $0.050, Mist v3 $0.030; Scale ($100/month) $0.040 and $0.024; $50 of free usage a month](https://www.rime.ai/pricing) | No | [Official, hosted](https://mcp.rime.ai) |
| [Deepgram TTS (Flux TTS, Aura-2, Aura-1)](https://developers.deepgram.com/docs/tts-models-languages-overview) | Deepgram text-to-speech with three model families. Flux TTS is the recommended one and now speaks 40+ languages (11 with built-in text normalization); Aura-2 and Aura-1 are older. | [Per 1K chars: Flux TTS $0.0450, Aura-2 $0.030, Aura-1 $0.0150](https://deepgram.com/pricing) | No | [Official, local](https://github.com/deepgram/mcp) |
| [Inworld TTS (TTS-2, TTS-2 Flash)](https://docs.inworld.ai/tts/tts-models) | Hosted realtime text-to-speech with two models, TTS-2 and the lower-latency TTS-2 Flash. | [TTS-2 $20 per 1M characters; TTS-2 Flash $15 per 1M characters](https://inworld.ai/pricing) | No | [Official, local](https://docs.inworld.ai/tts/resources/inworld-cli) |
| [AssemblyAI-TTS-1.1](https://www.assemblyai.com/products/text-to-speech) | AssemblyAI text-to-speech with streaming (WebSocket) and HTTP modes. AssemblyAI-TTS-1.1 (Dec 9, 2026) is the default, in 25 languages; AssemblyAI-TTS-1 (Oct 27, 2026) remains for its six languages at the same price. | [$15 per 1M characters](https://www.assemblyai.com/llms/pricing.md) | No | [Official, hosted](https://www.assemblyai.com/docs/mcp-server) (vendor-wide) |
| [Soniox text-to-speech (tts-rt-v2)](https://docs.soniox.com/tts/models) | Hosted real-time text-to-speech from Soniox, in 60+ languages, with audio tags for emotion and delivery and voice cloning. | [$4.00 per 1M input text tokens and $21.50 per 1M output audio tokens (page: about $0.70/hour of generated speech)](https://soniox.com/pricing) | No | [Docs only](https://docs.soniox.com) (vendor-wide) |
| [xAI text-to-speech (Grok voices)](https://docs.grok.com/developers/model-capabilities/audio/text-to-speech) | Hosted text-to-speech API: single requests over REST and a bidirectional WebSocket that streams text in and audio out, in 20 languages, with custom voices cloned from a short clip and inline speech tags. Low-latency streaming is opt-in. | [$15.00 per 1M characters](https://docs.grok.com/developers/pricing) | No | [Docs only](https://docs.grok.com/developers/docs-mcp) (vendor-wide) |
| [Gradium](https://docs.gradium.ai) | Hosted real-time text-to-speech and speech-to-text API with voice cloning, voice design and live translation, plus Phonon, a small open-weight on-device text-to-speech family. | [Free 20k credits a month; XS $8/month (180k credits); S $33 (1M); M $249 (8M); L $667 (22M), shown with yearly billing](https://gradium.ai/pricing) | Partly (hosted API closed; Phonon 31m Apache-2.0; Phonon 40m CC BY-NC) | [Official, hosted](https://docs.gradium.ai) |
| [OpenAI text-to-speech](https://developers.openai.com/api/docs/guides/text-to-speech) *(deprecated; shuts down Jan 6, 2027)* | OpenAI speech endpoint with three models, all deprecated. OpenAI names gpt-realtime-2.1-mini on the Realtime API as the replacement. | [tts-1 $15.00 per 1M characters; tts-1-hd $30.00 per 1M characters](https://developers.openai.com/api/docs/pricing) | No | [Docs only](https://developers.openai.com/learn/docs-mcp) |
| [Murf Falcon 2.1 and Gen3](https://murf.ai/api/docs/introduction/overview) | Hosted text-to-speech API with Falcon 2.1 for voice agents and Gen3 for studio voiceover. | [Falcon 2.1 $0.01 and Gen3 $0.03 per 1,000 characters](https://murf.ai/pricing) | No | [Official, local](https://github.com/murf-ai/murf-mcp) |
| [Smallest.ai Lightning V3.1 Pro](https://docs.smallest.ai/) | Hosted streaming text-to-speech in 31 languages. Requests for the older V3.1 model have been served and billed as Pro [since Dec 17, 2026](https://docs.smallest.ai/changelog/lightning-v-3-1/2026/12/17). | [About $0.195 per 10K characters](https://smallest.ai/pricing) | No | [Official, local](https://github.com/smallest-inc/mcp-server) |
| [Fish Audio API (S3 Pro, Drama 3, Duplex API) and Fish Speech](https://docs.fish.audio/developer-guide/models-pricing/pricing-and-rate-limits) | Hosted text-to-speech and voice design API, a Duplex API for live conversation, plus open Fish Speech, S2 and Drama 3 weights. The older s1 model retires on December 31, 2026. Fish's agents, realtime model and transcription are listed in sections A, B and D. | [s3-pro $15.00 per million UTF-8 bytes of input text; drama-3 $50.00; Duplex live-3 $1.00 per session hour](https://docs.fish.audio/developer-guide/models-pricing/pricing-and-rate-limits) | Partly (Community License v1.0: research and non-commercial use free, limited commercial use under USD 500,000 annual revenue; older weights CC-BY-NC-SA-4.0) | [Official, hosted](https://docs.fish.audio/overview/mcp) |
| [SpeechifyAI API (Simba)](https://docs.speechify.ai/build/guides/welcome) | Hosted streaming text-to-speech API with voice cloning and SSML; not the Speechify reading app. Simba 3.5 (Oct 21, 2026) covers 48 languages, but you have to ask for it by name. The Python and TypeScript SDKs lost support on Dec 22, 2026, so call the HTTP API directly. | [Plans $0 to $499/month; extra characters $15 to $10 per 1M on Simba 3.5, $10 to $6 on 3.0 and 3.2](https://speechify.ai/pricing) | No | [Docs only](https://docs.speechify.ai/build/guides/get-started/connect-mcp) |
| [MiniMax Speech (speech-2.8-turbo, speech-2.8-hd)](https://platform.minimax.io/docs/guides/speech-t2a-websocket) | Hosted multilingual streaming text-to-speech and voice-cloning API with emotion control across 40+ languages. | [speech-2.8-turbo $60 per 1M chars; speech-2.8-hd $100 per 1M chars](https://platform.minimax.io/docs/pricing/overview) | No | [Official, local](https://platform.minimax.io/docs/guides/mcp-guide) |
| [CAMB.AI (MARS 8.1 Flash and Pro)](https://docs.camb.ai/introduction) | Streaming WebSocket text-to-speech, translated speech and live dubbing across 140+ languages. MARS 8.1 Flash is for voice agents. Name the model in each call: the default is still the deprecated mars-pro. | [Free tier (20K credits, one-time); paid plans from $5/month](https://www.camb.ai/pricing) | No | None found |
| [Sarvam Bulbul (v4 Flash, v3)](https://docs.sarvam.ai/api/api-guides-tutorials/models/bulbul) | Hosted streaming text-to-speech for 10 Indian languages and English, with 8 kHz output for phone calls. | [v4 Flash INR 2.00 and v3 INR 3.00 per 1,000 characters](https://docs.sarvam.ai/api/getting-started/pricing) | No | [Official, local](https://docs.sarvam.ai/api/developer-tools/mcp) (vendor-wide) |
| [Qwen-Audio-3.1-TTS (Alibaba Cloud)](https://www.alibabacloud.com/help/en/model-studio/realtime-tts-user-guide) | Alibaba's current hosted text-to-speech, streamed over a WebSocket. Flash is for live conversation. | [Flash $0.23 in / $1.87 out per 1M tokens (Singapore)](https://www.alibabacloud.com/help/en/model-studio/model-pricing) | No | [Official, hosted](https://api.alibabacloud.com/mcp) (vendor-wide) |

### Cloud provider text-to-speech

| Product | What it is | Price (headline) | Open source | MCP server |
| --- | --- | --- | --- | --- |
| [Google Cloud Text-to-Speech](https://cloud.google.com/text-to-speech/docs/chirp3-hd) | Google Cloud text-to-speech with Chirp 3: HD voices and streaming synthesis. Its Gemini-TTS models retire between January and June 2027, and the newer Gemini 3.8 voices are not in this API: use the Gemini API (next row) or Google Cloud's Agent Platform API. | [Chirp 3: HD voices $30 per 1 million characters](https://cloud.google.com/text-to-speech/pricing) | No | [Docs only](https://developers.google.com/knowledge/mcp) |
| [Gemini 3.8 Flash-Lite TTS and Flash TTS](https://aistudio.google.com/docs/models/gemini-3.8-flash-lite-tts) | Google's current text-to-speech models. Flash-Lite is the one aimed at live voice agents, in 101 languages. Google publishes no latency figure, so measure it. | [Flash-Lite $0.50 in / $6.00 out and Flash $0.50 / $9.00 per 1M tokens; both double on Jan 1, 2027](https://aistudio.google.com/docs/pricing) | No | [Docs only](https://developers.google.com/knowledge/mcp) (vendor-wide) |
| [Azure Speech text to speech](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/text-to-speech) | Azure text-to-speech with Neural and Neural HD voices, custom voices and a WebSocket endpoint. MAI-Voice-2-Flash, a low-latency model for voice agents, is in preview. | [Neural / Neural HD Flash $15; Neural HD $22 per 1M characters](https://azure.microsoft.com/en-us/pricing/details/speech/) | No | [Official, local](https://github.com/microsoft/mcp) |
| [Amazon Polly](https://docs.aws.amazon.com/polly/latest/dg/generative-voices.html) | AWS text-to-speech with four engines; its streaming API takes text in pieces over HTTP/2. | [Per 1M characters: Standard $4.00, Neural $16.00, Generative $30](https://aws.amazon.com/polly/pricing/) | No | [Official, hosted](https://github.com/aws/agent-toolkit-for-aws) (vendor-wide) |

### Open text-to-speech models you run yourself

| Product | What it is | Price (headline) | Open source | MCP server |
| --- | --- | --- | --- | --- |
| [Kokoro-82M](https://github.com/hexgrad/kokoro/blob/main/README.md) *(dormant; no pushes since Aug 6, 2025)* | Small open text-to-speech model (82 million parameters) with a Python library. | Free to self-host (compute not included) | Yes (Apache-2.0) | Community only |
| [Orpheus TTS (Canopy Labs)](https://github.com/canopyai/Orpheus-TTS/blob/main/README.md) *(dormant; no pushes since Dec 5, 2025)* | Open speech generation models from Canopy Labs, with a streaming inference example. | Free to self-host (compute not included) | Yes (Apache-2.0) | None found |
| [Chatterbox (Resemble AI)](https://github.com/resemble-ai/chatterbox/blob/master/README.md) *(deprecated; its README says it was retired in August 2026 and is no longer maintained)* | Open text-to-speech model family from Resemble AI, with voice cloning and watermarking. The code and weights stay public under MIT as an archive, with no support or updates. | Free to self-host (compute not included) | Yes (MIT) | [Docs only](https://github.com/resemble-ai/resemble-mcp) |
| [Sesame CSM-1B (open weights)](https://github.com/SesameAILabs/csm/blob/main/README.md) *(dormant; no pushes since May 27, 2025)* | Open 1B conversational speech model that generates speech from text and audio context. | Free to self-host (compute not included) | Yes (Apache-2.0) | None found |
| [Kyutai TTS](https://github.com/kyutai-labs/delayed-streams-modeling/blob/main/README.md) *(dormant; no pushes since Jan 26, 2026)* | Open streaming text-to-speech model with a Rust WebSocket server; it runs Unmute. | Free to self-host (compute not included) | Yes (MIT and Apache-2.0 code; CC-BY-4.0 weights) | None found |
| [Kyutai Pocket TTS](https://github.com/kyutai-labs/pocket-tts) | Open 100M-parameter text-to-speech model that runs on CPU, with streaming audio, voice cloning and seven languages. | Free to self-host (compute not included) | Yes (MIT code; CC BY 4.0 weights; each bundled voice has its own license) | Not checked |
| [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS/blob/main/README.md) *(dormant; no pushes since Mar 17, 2026)* | Open text-to-speech models from the Qwen team; Alibaba Cloud also offers a real-time API. | Free to self-host (compute not included) | Yes (Apache-2.0) | [Official, hosted](https://api.alibabacloud.com/mcp) (vendor-wide) |
| [F5-TTS](https://github.com/SWivid/F5-TTS/blob/main/README.md) | Open flow-matching text-to-speech model; the pretrained weights are non-commercial. | Free to self-host (compute not included) | Partly (MIT code; CC-BY-NC weights) | Not checked |
| [Piper](https://github.com/OHF-Voice/piper1-gpl/blob/main/README.md) | Local neural text-to-speech engine with a CLI, Python and C/C++ APIs and an HTTP server. | Free to self-host (compute not included) | Yes (GPL-3.0) | None found |
| [VibeVoice (Microsoft)](https://github.com/microsoft/VibeVoice/blob/main/README.md) | Microsoft open voice models: realtime text-to-speech, long-form text-to-speech and speech recognition. | Free to self-host (compute not included) | Yes (MIT) | None found |
| [Dia (Nari Labs)](https://github.com/nari-labs/dia/blob/main/README.md) *(dormant; no pushes since Nov 19, 2025)* | Open 1.6B text-to-dialogue model for scripted two-speaker audio; not documented for streaming. Its successor, [Dia2](https://github.com/nari-labs/dia2), has also been quiet since November 2025. | Free to self-host (compute not included) | Yes (Apache-2.0) | Not checked |
| [Higgs TTS 3 and 3.1 (Boson AI)](https://docs.boson.ai/models/higgs-tts/overview) | Boson's hosted API runs Higgs TTS 3.1 (197 languages). Higgs TTS 3 (102 languages) has open weights for research and non-commercial use. | [Hosted API $0.014 per 1,000 characters](https://www.boson.ai/pricing) | Partly (weights under a research and non-commercial license; hosted API closed) | Not checked |
| [Coqui XTTS-v2](https://github.com/idiap/coqui-ai-TTS/blob/dev/README.md) *(deprecated; original repo unmaintained since Aug 2024)* | Multilingual voice-cloning text-to-speech model from Coqui; a community fork is the maintained route. | Free to self-host (compute not included) | Partly (MPL-2.0 code; Coqui Public Model License weights) | Not checked |
| [ZONOS3-Mini (Zyphra)](https://github.com/Zyphra/ZONOS3) | Open streaming text-to-speech with voice cloning in 43 languages, released Nov 9, 2026. It runs on NVIDIA GPUs, Macs, a plain CPU or in the browser, and replaces Zonos-v0.1. A larger model, [ZONOS3-Small](https://huggingface.co/Zyphra/ZONOS3-Small) (Dec 17, 2026), adds speech-to-text and voice design. | Free to self-host (compute not included) | Yes (MIT code; Apache-2.0 weights) | Not checked |
| [Kitten TTS 2 (KittenML)](https://github.com/KittenML/KittenTTS) | Small open models that run on a CPU, from 7M to 82M parameters and up to 16 languages; a newer alternative to Kokoro. Audio streams by chunk, so short replies arrive whole. | Free to self-host (compute not included) | Partly (Apache-2.0 for the small models; the 1.7B model has a revenue limit) | Not checked |
| [Maya 2 Native (Maya Research)](https://huggingface.co/maya-research/maya2-native) | Open streaming text-to-speech for 11 Indian languages and English, published Oct 26, 2026. | Free to self-host (compute not included) | Yes (Apache-2.0) | Not checked |
| [Neuphonic (NeuTTS and hosted API)](https://github.com/neuphonic/neutts) | Small open text-to-speech models that run on a CPU. NeuTTS Mini 1 (Dec 15, 2026) speaks nine languages from an 81 MB download. There is also a hosted streaming API. | [Free to self-host; hosted plans free, $5 and $499/month](https://www.neuphonic.com/pricing) | Partly (NeuTTS-2E and Air are Apache-2.0; NeuTTS Mini 1 needs a paid license above $1M annual revenue) | None found |

### Shut down

| Product | What it is | Price (headline) | Open source | MCP server |
| --- | --- | --- | --- | --- |
| [PlayHT / PlayAI](https://web.archive.org/web/20260106201747id_/https://play.ht/) *(shut down, archive checked December 14, 2026)* | Former text-to-speech API and voice agent platform. The service is shut down. | None (service shut down) | No | None found |
| [LMNT](https://docs.lmnt.com/) *(shut down; site notice appeared between Aug 3 and Sep 1, 2026)* | Former speech generation API. Its website and docs now show only a shutdown message. | None (service shut down) | No | None found |
| [Hume Octave](https://dev.hume.ai/home/support/retired-voice-apis) *(shut down Nov 13, 2026)* | Former text-to-speech API. Hume's retirement page points builders to Pipecat or LiveKit with other speech providers. | None (service shut down) | No | None found |
| [Resemble AI (hosted text-to-speech)](https://www.resemble.ai/resources/why-a-former-voice-ai-company-went-all-in-on-deepfake-detection) *(shut down for new customers, announced Aug 13, 2026)* | Former hosted text-to-speech and voice cloning API. Resemble supports existing customers but takes no new ones, and now sells deepfake detection. | None for new customers | Partly (Chatterbox is MIT; the hosted API is not) | [Docs only](https://github.com/resemble-ai/resemble-mcp) |

## F. Telephony and transport

Phone carriers, SIP trunks and real-time networks that carry the call to your
agent.

### Phone networks and programmable voice

| Product | What it is | Price (headline) | Open source | MCP server |
| --- | --- | --- | --- | --- |
| [Twilio Programmable Voice (with Media Streams)](https://www.twilio.com/docs/voice/media-streams) | Twilio's voice API for phone, SIP and browser calls; Media Streams sends call audio over a WebSocket. | [US local $0.0140/min out, $0.0085/min in; Media Streams $0.0044/min](https://www.twilio.com/en-us/voice/pricing/us) | No | [Docs only](https://www.twilio.com/docs/ai/mcp) |
| [Telnyx Voice API (Call Control and TeXML)](https://developers.telnyx.com/docs/voice/programmable-voice/voice-api-fundamentals) | Telnyx voice API on Telnyx's own carrier network, with WebSocket media streaming. | [$0.002/min Voice API fee plus SIP trunking per-minute fee](https://telnyx.com/pricing/voice-api) | No | [Official, hosted](https://developers.telnyx.com/docs/development/mcp/remote-mcp) |
| [Vonage Voice API (with SIP Trunking)](https://developer.vonage.com/en/voice/voice-api/overview) | Vonage voice API for phone, SIP, WebRTC and WebSocket calls, plus SIP trunking; owned by Ericsson. | [US domestic PSTN $0.00849/min to call, $0.00485/min to receive](https://www.vonage.com/communications-apis/voice/pricing/) | No | [Official, local](https://developer.vonage.com/en/blog/introducing-the-vonage-mcp-tooling-server) |
| [Plivo Voice API (with Audio Streaming)](https://www.plivo.com/docs/voice-agents/audio-streaming/overview) | Plivo voice API with audio streaming over a WebSocket, built for AI voice agents. | [US local $0.0115/min outbound, $0.0055/min inbound; streaming included](https://www.plivo.com/voice/pricing/us/) | No | [Official, hosted](https://www.plivo.com/docs/mcp/overview) |
| [SignalWire Voice API](https://signalwire.com/docs) | SignalWire voice platform for phone, SIP and WebRTC with a Twilio-compatible API, from the FreeSWITCH team. | [US local inbound $0.00660/min, outbound $0.00800/min](https://signalwire.com/pricing) | Partly (SDKs are MIT; hosted platform is not) | [Official, hosted](https://signalwire.com/docs/platform/mcp-server) |
| [SignalWire AI Agents](https://signalwire.com/docs) | Hosted AI agent runtime on SignalWire's phone network: speech, model and orchestration in one price. | [$0.16/min AI agent runtime, plus voice transport](https://signalwire.com/pricing) | Partly (SDK is MIT; hosted runtime is not) | [Official, hosted](https://signalwire.com/docs/platform/mcp-server) |
| [Bandwidth Programmable Voice (BXML)](https://dev.bandwidth.com/docs/voice/programmable-voice/bxml/startStream) | Voice API from a US carrier, with WebSocket media streaming and OpenAI integration guides. | [US local outbound $0.0100/min, inbound $0.0055/min](https://www.bandwidth.com/pricing/) | No | [Official, local](https://github.com/Bandwidth/mcp-server) |
| [Sinch Voice API](https://developers.sinch.com/docs/voice) | Sinch voice API with WebSocket audio streaming and a relay mode, plus Elastic SIP Trunking. | [PSTN receive $0.008/min; make calls from $0.01/min (US)](https://sinch.com/voice/pricing/) | No | [Official, local](https://github.com/sinch/sinch-mcp-server) |
| [Azure Communication Services (Call Automation)](https://learn.microsoft.com/en-us/azure/communication-services/acs-retirement-and-breaking-changes-guide) *(deprecated; retires as a standalone service Sep 30, 2028)* | Azure programmable voice and SIP call control with WebSocket audio streaming. New customers have not been able to get phone numbers since Oct 23, 2026. After Sep 30, 2028 it works only with Teams services. | Usage-based; not for new builds | No | [Official, local](https://github.com/microsoft/mcp) (vendor-wide) |
| [Asterisk (chan_websocket / AudioSocket) and FreeSWITCH](https://docs.asterisk.org/Configuration/Channel-Drivers/WebSocket/) | Open-source PBX, B2BUA and media servers that bridge existing SIP trunks directly to voice agents over WebSocket, AudioSocket or RTP. | Free (open source; self-hosted on your own SIP trunks) | Yes (GPL-2.0 Asterisk; MPL-1.1 FreeSWITCH) | None found |
| [WhatsApp Business Calling API (Meta)](https://developers.facebook.com/documentation/business-messaging/whatsapp/calling) | Voice calls with WhatsApp users through Meta's Cloud API, over WebRTC or SIP. LiveKit, Pipecat, Telnyx and Vonage document it as a channel for agents. | [Calls from users are free; calls you place are billed by country](https://developers.facebook.com/documentation/business-messaging/whatsapp/calling) | No | Not checked |
| [Exotel AgentStream](https://docs.exotel.com/exotel-agentstream) | Indian carrier with two-way WebSocket audio streaming and SIP trunks, and documented links to LiveKit, Pipecat and ElevenLabs. | Unverified (no per-minute price found) | No | [Official, hosted](https://docs.exotel.com/mcp-server/mcp-overview) |

### SIP trunking

| Product | What it is | Price (headline) | Open source | MCP server |
| --- | --- | --- | --- | --- |
| [Twilio Elastic SIP Trunking](https://www.twilio.com/docs/sip-trunking) | Twilio SIP trunking that connects a PBX, SBC or SIP app to the phone network. | [US termination $0.0100/min (48 states); origination local $0.0045/min](https://www.twilio.com/en-us/sip-trunking/pricing/us) | No | [Docs only](https://www.twilio.com/docs/ai/mcp) |
| [Telnyx SIP Trunking (Elastic SIP)](https://developers.telnyx.com/docs/voice/sip-trunking/get-started) | SIP trunks on Telnyx's network, with per-minute rates, inbound channels and numbers. | [Outbound local from $0.005/min; inbound local from $0.0032/min](https://telnyx.com/pricing/elastic-sip) | No | [Official, hosted](https://developers.telnyx.com/docs/development/mcp/remote-mcp) |
| [Plivo Zentrunk (SIP Trunking)](https://plivo.com/docs/sip-trunking/concepts/technical-specifications) | Plivo cloud SIP trunking that connects a PBX or SIP-based agent platform to the phone network. | [US outbound local from $0.0046/min; inbound local $0.0028/min](https://www.plivo.com/sip-trunking/pricing/us/) | No | [Official, hosted](https://www.plivo.com/docs/mcp/overview) |
| [Bandwidth SIP Trunking](https://dev.bandwidth.com/docs/voice/sip-trunking/sip-getting-started) | SIP trunking on Bandwidth's own network, with pricing by quote. | [Sales only](https://www.bandwidth.com/pricing/) | No | [Official, local](https://github.com/Bandwidth/mcp-server) |
| [Amazon Chime SDK SIP Media Application](https://docs.aws.amazon.com/chime-sdk/latest/ag/sip-applications-maintenance-mode.md) *(deprecated; closed to new customers Oct 29, 2026)* | AWS feature for programmable SIP applications, in maintenance mode. Existing customers keep support; AWS points new work to Amazon Connect. | Unverified (AWS pricing page not opened) | No | [Official, hosted](https://github.com/aws/agent-toolkit-for-aws) (vendor-wide) |

### WebRTC and browser transport

| Product | What it is | Price (headline) | Open source | MCP server |
| --- | --- | --- | --- | --- |
| [LiveKit Cloud telephony (SIP and phone numbers)](https://docs.livekit.io/telephony/) | LiveKit Cloud phone numbers and SIP links that bring calls into rooms where agents run. | [US local inbound $0.01/min after included minutes](https://livekit.com/pricing) | Partly (Apache-2.0 server and SIP code; Cloud telephony is hosted) | [Official, hosted](https://livekit.com/blog/introducing-livekit-mcp-and-cli-3-0) |
| [Daily (WebRTC, SIP and PSTN)](https://docs.daily.co/) *(acquired by Deepgram; announced Oct 29, 2026; Deepgram says the deal has closed and gives no date)* | Hosted WebRTC with SIP and phone dial-in and dial-out; Daily also maintains Pipecat. In its [announcement](https://www.daily.co/blog/deepgram-is-acquiring-daily-and-establishing-an-independent-pipecat-foundation) Daily said Deepgram will sell, support and develop its products. | [Audio-only $0.00099 per participant-minute; volume discounts through sales](https://www.daily.co/pricing/video-sdk/) | No | None found |
| [Agora RTC and Signaling](https://docs.agora.io/en/ai) | Agora's global real-time audio and video network, plus signaling and recording. | [RTC from $0.59 per 1,000 minutes; first 10,000 minutes free](https://www.agora.io/en/pricing/) | No | [Docs only](https://docs.agora.io/en/introduction/agora-mcp) |
| [Cloudflare Realtime (SFU, TURN, RealtimeKit)](https://developers.cloudflare.com/realtime/) | Cloudflare WebRTC network for web voice agents; it is not a phone or SIP provider. | [SFU and TURN $0.05 per GB egress; RealtimeKit audio $0.0005/min](https://developers.cloudflare.com/realtime/realtimekit/pricing/) | No | [Official, hosted](https://github.com/cloudflare/mcp) (vendor-wide) |

## G. Turn detection, VAD and noise

Models and tools that decide when someone has started or stopped speaking, and
clean up the audio before it reaches the agent.

### Voice activity detection

| Product | What it is | Price (headline) | Open source | MCP server |
| --- | --- | --- | --- | --- |
| [Silero VAD](https://github.com/snakers4/silero-vad) | Small voice activity detection model that runs on CPU and labels audio chunks as speech or not. | Free (open source) | Yes (MIT) | None found |
| [TEN VAD](https://github.com/TEN-framework/ten-vad) | Small, low-latency VAD from the TEN Framework team, with bindings for several languages. | Free (license conditions apply) | Partly (Apache-2.0 with added conditions) | None found |
| [Picovoice Cobra VAD](https://picovoice.ai/docs/cobra/) | On-device voice activity detection that returns a voice probability per audio frame. | [Sales only for commercial use; free trial](https://picovoice.ai/docs/terms-of-use/) | Partly (wrappers and demos are Apache-2.0; the engine needs an AccessKey) | None found |
| [WebRTC VAD](https://webrtc.googlesource.com/src/+/refs/heads/main/common_audio/vad) | Classic frame-based voice activity detector from the WebRTC source code. | Free (open source) | Yes (BSD-3-Clause; py-webrtcvad is MIT) | Not checked |

### Turn detection

| Product | What it is | Price (headline) | Open source | MCP server |
| --- | --- | --- | --- | --- |
| [LiveKit turn detector](https://docs.livekit.io/agents/logic/turns/turn-detector/) | LiveKit's end-of-turn model. The audio detector v1.1 (Nov 20, 2026) runs on LiveKit Inference, and v1.1-mini is an open-weight version for CPU in 14 languages. An older text model is deprecated. | [Free for agents on LiveKit Cloud; self-hosted agents get 7,500 v1 requests a month per project, then $0.50 per 1,000 on Ship and Scale](https://docs.livekit.io/deploy/admin/quotas-and-limits) | Partly (LiveKit Model License: open weights, for use with LiveKit Agents only) | [Official, hosted](https://livekit.com/blog/introducing-livekit-mcp-and-cli-3-0) |
| [Pipecat Smart Turn](https://docs.pipecat.ai/api-reference/server/utilities/turn-detection/smart-turn-overview) | Open end-of-turn model that reads raw audio once silence is detected; on by default in Pipecat. A separate [open backchannel detector](https://huggingface.co/pipecat-ai/backchannel-detector) (October 2026) tells "mm-hm" from a real interruption. | Free (open source); no hosted fee | Yes (BSD-2-Clause) | [Official, local](https://github.com/pipecat-ai/pipecat-mcp-server) |
| [Deepgram Flux end-of-turn detection](https://developers.deepgram.com/docs/flux/configuration) | Turn detection built into Deepgram Flux speech-to-text, with tunable thresholds. | [Flux English $0.0065/min (regular $0.0077/min)](https://deepgram.com/pricing) | No | [Official, local](https://github.com/deepgram/mcp) |
| [AssemblyAI streaming turn detection](https://www.assemblyai.com/docs/streaming/turn-detection) | End-of-turn detection inside AssemblyAI streaming speech-to-text, with tunable silence windows. It waits when a caller stops partway through a phone number, email or name, and the Agent model also accepts your own turn detector. | [STT-3.7-Realtime-Agent $0.45/hr; STT-3.7-Realtime $0.30/hr (AssemblyAI says it is not tuned for agent turn-taking)](https://www.assemblyai.com/pricing) | No | [Official, hosted](https://www.assemblyai.com/docs/mcp-server) |
| [Speechmatics turn detection](https://docs.speechmatics.com/speech-to-text/agent-stt/turn-detection) | Speechmatics end-of-utterance messages and turn events from the Agent STT API. | [Agent STT (Linden 1) $0.20/hr; Real-time Standard $0.30/hr](https://www.speechmatics.com/pricing) | No | [Docs only](https://docs.speechmatics.com/integrations-and-sdks/ai-tools) |
| [OpenAI Realtime API VAD modes](https://developers.openai.com/api/docs/guides/realtime-vad) | Turn detection settings of the OpenAI Realtime API: silence-based and meaning-based modes. | No separate price; model usage is priced per model (section B) | No | [Docs only](https://developers.openai.com/learn/docs-mcp) |
| [Gemini Live API activity detection](https://aistudio.google.com/docs/live-api/capabilities) | Built-in voice activity detection in the Gemini Live API, on by default and tunable, except on Gemini Live Duplex 1, which handles turns itself. | No separate price found; model usage is priced per model (section B) | No | [Docs only](https://developers.google.com/knowledge/mcp) (vendor-wide) |
| [TEN Turn Detection](https://github.com/TEN-framework/ten-turn-detection) | Text-based turn detection model (Qwen2.5-7B base) with a wait state; English and Chinese. | Free (license conditions apply) | Partly (Apache-2.0 with added conditions) | None found |
| [Namo Turn Detector v1](https://huggingface.co/videosdk-live/Namo-Turn-Detector-v1-Multilingual) *(status unverified; last push Oct 1, 2025)* | Small text-based end-of-turn classifier for 23 languages, run as a quantized ONNX model. | Free (open weights; self-hosted) | Yes (Apache-2.0) | Not checked |
| [Vogent Turn](https://github.com/vogent/vogent-turn) *(status unverified; last push Oct 28, 2025)* | Small end-of-turn model that uses both audio and transcript text. | Free (open code; gated weights with attribution terms) | Partly (Apache-2.0 code; weights under a modified Apache 2.0 license) | None found |
| [Inworld SAVA](https://github.com/inworld-ai/sava) | Open semantic acoustic voice activity model: every 40 ms it returns the probability that the frame holds speech and the probability that the speaker's turn has ended, from 16 kHz mono audio. Inworld's blog index lists the introduction post under Research on Nov 18, 2026; the benchmarks are Inworld's own. | Free (open source; self-host) | Yes (Apache-2.0) | Not checked |
| [Kyutai STT semantic VAD](https://github.com/kyutai-labs/delayed-streams-modeling) *(dormant; no pushes since Jan 26, 2026)* | A semantic VAD built into Kyutai's streaming speech-to-text model, for English and French. | Free (open code and weights; self-hosted) | Partly (MIT and Apache-2.0 code; CC-BY 4.0 weights) | None found |

### Noise suppression and echo cancellation

| Product | What it is | Price (headline) | Open source | MCP server |
| --- | --- | --- | --- | --- |
| [LiveKit Cloud noise cancellation](https://docs.livekit.io/transport/media/noise-cancellation/) | Option in LiveKit Cloud that filters caller audio with Krisp and ai-coustics models. | [Suppression included; voice isolation $0.0012/min after included minutes](https://livekit.com/pricing) | No | [Official, hosted](https://livekit.com/blog/introducing-livekit-mcp-and-cli-3-0) |
| [Krisp VIVA SDK and Voice Isolation API](https://krisp.ai/developers/) | The SDK covers voice isolation, turn prediction, interruption prediction and VAD, and needs a commercial license. A hosted API sells voice isolation alone, self-serve. | [Hosted API $0.18/hr, or $0.12/hr on Growth ($400/month)](https://krisp.ai/developers/voice-isolation/); SDK sales only; via Pipecat Cloud $0.0015/min after 10,000 free minutes | No | None found |
| [ai-coustics SDK](https://docs.ai-coustics.com/) | Licensed SDK with speech enhancement, voice isolation and VAD models that run in your process. | [Startup $135/month billed annually for 100,000 minutes/month](https://ai-coustics.com/pricing) | No (language bindings are Apache-2.0) | [Docs only](https://docs.ai-coustics.com/reference/agents/mcp-server) |
| [Picovoice Koala noise suppression](https://picovoice.ai/docs/koala/) | On-device noise suppression for Linux, macOS, Windows, mobile and browsers. | [Sales only for commercial use; free trial](https://picovoice.ai/docs/terms-of-use/) | Partly (wrappers and demos are Apache-2.0; the engine needs an AccessKey) | None found |
| [RNNoise](https://github.com/xiph/rnnoise) *(status unverified; last commit Feb 22, 2025)* | Small C library for noise suppression using a recurrent neural network. | Free (open source) | Yes (BSD-3-Clause) | None found |
| [Inworld Voice Isolator](https://github.com/inworld-ai/voice-isolator) | Open 48 kHz voice isolation in two checkpoints: an offline model and a realtime model (58M parameters, 0 to 40 ms of look-ahead). Version 1.5 came out on Dec 22, 2026. | Free (open source; self-host) | Yes (Apache-2.0) | Not checked |
| [WebRTC echo cancellation (AEC3)](https://developer.mozilla.org/en-US/docs/Web/API/MediaTrackConstraints/echoCancellation) | Echo cancellation from libwebrtc (AEC3) and the browser echoCancellation setting. | Free (open source) | Yes (BSD-3-Clause) | Not checked |
| [Daily noise cancellation](https://docs.daily.co/reference/daily-js/instance-methods/update-input-settings) | Client-side noise cancellation in Daily's SDK, powered by Krisp. | [$0.0002 per participant minute](https://www.daily.co/pricing/video-sdk) | Unverified | None found |

## H. Testing, evals and observability

Tools that run test calls, score conversations and trace what happened on real
calls.

### Voice agent testing tools

| Product | What it is | Price (headline) | Open source | MCP server |
| --- | --- | --- | --- | --- |
| [Coval](https://docs.coval.ai/welcome) | Hosted platform that simulates callers against agents, scores production calls and routes calls to reviewers. | [Starter $100/mo; Growth $500/mo; Enterprise 'Starting at $4,500/month'](https://www.coval.ai/pricing) | No | [Official, hosted](https://github.com/coval-ai/mcp-server) |
| [Hamming](https://hamming.ai/) | Hosted platform for automated test calls, red teaming and production monitoring of voice agents. | [Sales only](https://hamming.ai/pricing) | No | Not checked |
| [Cekura](https://docs.cekura.ai/documentation/introduction) | Hosted platform that runs simulated calls against agents, scores them and monitors production calls. | [Pay as you go: $0.25 per voice testing minute; Startup $500/month](https://www.cekura.ai/pricing) | No | [Official, hosted](https://docs.cekura.ai/mcp/overview) |
| [Roark](https://docs.roark.ai) | Hosted platform that simulates callers before launch and scores production calls, with alerts and tracing. It now also hosts voice agents. | [Pay as you go: simulation $0.15/min plus provider costs; Team $500/mo](https://roark.ai/pricing) | No | [Official, local](https://github.com/roarkhq/mcp-roark-analytics) |
| [Bluejay](https://docs.getbluejay.ai/) | Hosted platform that tests agents with simulated callers, runs red-team attacks and monitors calls. | [Pay-as-you-go $0/mo plus usage; Growth $500/month; Scale $1,000/month](https://getbluejay.ai/pricing) | No | [Official, hosted](https://docs.getbluejay.ai/mcp/overview) |
| [Okareo](https://okareo.com/) | Hosted simulation, scoring and monitoring for voice and chat agents. | [Pro $199/month (250 voice minutes); Team $799/month (750)](https://okareo.com/pricing) | No | [Official, hosted](https://docs.okareo.com/mcp/introduction) |
| [Tuner](https://usetuner.ai/) | Hosted tool that simulates calls before release and scores live ones. | [300 free credits, then simulation $0.20/min; Builder $39/month; Growth $399/month](https://usetuner.ai/pricing) | No | [Official, hosted](https://docs.usetuner.ai/docs/mcp/setup) |
| [Future AGI (Simulate)](https://docs.futureagi.com/docs/simulation) | Open-source platform for tracing, evals and guardrails; its Simulate feature runs persona-driven voice tests. | [Free plan with $20 of one-time credits; voice simulation $0.25/min, or $0.20 on Business, models included](https://futureagi.com/pricing/) | Yes (Apache-2.0, except ee/ folders) | [Official, hosted](https://docs.futureagi.com/docs/falcon-ai/guides/use-the-mcp-server) |
| [ServiceNow EVA (EVA-Bench)](https://servicenow.github.io/eva/) | Open-source benchmark that runs bot-to-bot spoken conversations against a voice agent and scores them. | No charge (open source); needs your own provider API keys | Yes (MIT) | None found |
| [tau-bench 2.0 (Sierra)](https://github.com/sierra-research/tau2-bench) | Open benchmark that scores realtime voice models on airline, retail and telecom tasks with a simulated caller, in six languages. Useful for comparing speech-to-speech models. | No charge (open source); needs your own model keys | Yes (MIT) | None found |
| [voicetest](https://github.com/voicetestdev/voicetest) | Open-source CLI, TUI, REST API and MCP server that imports Retell, Vapi, LiveKit, Bland or Telnyx agents and runs simulated LLM-judged evals. | No charge (open source); needs your own LLM keys | Yes (Apache-2.0) | [Official, local](https://github.com/voicetestdev/voicetest) |

### Testing built into a platform or framework

| Product | What it is | Price (headline) | Open source | MCP server |
| --- | --- | --- | --- | --- |
| [LiveKit Agents testing and Simulations](https://docs.livekit.io/testing/) | Testing built into LiveKit Agents: unit tests with LLM judges, simulated text and audio callers, and Evals that score production calls. | [Simulations $0.02 per text turn, $0.05 per audio turn; Evals free through Jan 31, 2027, then $0.0045/min](https://livekit.com/pricing) | Partly (Apache-2.0 SDK; simulations run on LiveKit Cloud) | [Official, hosted](https://livekit.com/blog/introducing-livekit-mcp-and-cli-3-0) |
| [Vapi Evals and Simulations](https://docs.vapi.ai/observability/simulations-overview) | Vapi's built-in evals and AI-tester simulations for assistants and squads. | [Evals $0.005 per assistant turn plus model and tool costs](https://docs.vapi.ai/observability/evals-pricing); [a voice simulation bills two normal calls plus grading](https://docs.vapi.ai/observability/simulations-pricing) | No | [Official, hosted](https://github.com/VapiAI/mcp-server) |
| [Retell simulation testing and AI QA](https://docs.retellai.com/test/test-overview) | Retell's built-in simulation tests, batch runs, call tests and AI QA scoring of live calls. | [Testing billed at production rates; AI QA $0.10/min after 100 free min](https://docs.retellai.com/test/testing-pricing) | No | [Official, hosted](https://docs.retellai.com/get-started/mcp-server) |
| [ElevenLabs Agent Testing](https://elevenlabs.io/docs/eleven-agents/customization/agent-testing) | Automated tests for ElevenAgents: simulated users, reply checks and tool-call checks. | Unverified (no separate price found) | No | [Official, hosted](https://elevenlabs.io/mcp) |
| [Pipecat Evals and debugging tools](https://docs.pipecat.ai/pipecat/evals/overview) | Pipecat's built-in evals with simulated callers, plus debugging tools such as Whisker and Tail. | No charge (open source) | Yes (BSD-2-Clause) | [Official, local](https://github.com/pipecat-ai/pipecat-mcp-server) |

### General LLM tracing and evals

| Product | What it is | Price (headline) | Open source | MCP server |
| --- | --- | --- | --- | --- |
| [Langfuse](https://langfuse.com/docs/observability/features/multi-modality) *(acquired by ClickHouse, announced Jan 16, 2026)* | Open-source LLM tracing and evaluation platform that voice teams use through OpenTelemetry. | [Hobby free (50k units/mo); Core $29/month; Pro $199/month](https://langfuse.com/pricing) | Yes (MIT, except ee/ folders) | [Official, hosted](https://langfuse.com/docs/api-and-data-platform/features/mcp-server) |
| [Braintrust](https://www.braintrust.dev/docs/integrations/agent-frameworks/livekit-agents) | Hosted platform for tracing, evals and scoring of LLM apps. Voice teams trace LiveKit or Pipecat into it, and its [voice evals](https://docs.braintrust.dev/evaluate/voice-evals) (public preview) also simulate calls. | [Starter $0/month; Pro $249/month; Enterprise custom](https://www.braintrust.dev/pricing) | No | [Official, hosted](https://www.braintrust.dev/docs/integrations/developer-tools/mcp) |
| [Arize Phoenix (and Arize AX)](https://arize.com/docs/phoenix) *(acquired by Dynatrace; completed Oct 1, 2026)* | Source-available tracing and evaluation app for LLM agents, plus the managed Arize AX platform. [Dynatrace's release](https://www.dynatrace.com/news/press-release/dynatrace-completes-acquisition-of-arize/) says Arize will keep supporting both. | [Phoenix free to self-host; Arize AX Pro $50/month](https://arize.com/pricing/) | Partly (Elastic License 2.0, source-available) | [Official, hosted](https://arize.com/docs/phoenix/integrations/mcp) |
| [LangSmith](https://docs.langchain.com/langsmith/observability) | Hosted tracing, evaluation and deployment platform for LLM agents; no voice-specific simulator. | [Developer $0/seat/month; Plus $39/seat/month](https://www.langchain.com/pricing) | No | [Official, hosted](https://docs.langchain.com/langsmith/langsmith-remote-mcp) |
| [Superlog](https://github.com/superloglabs/skills) | Log monitoring service that posts problems to Slack. Its open skills include OpenTelemetry guidance for LiveKit Agents. | [Pro $100/month; Team $200/month](https://superlog.sh/pricing) | Partly (Apache-2.0 platform and skills; finding problems runs only on its cloud) | [Official, hosted](https://docs.superlog.sh/api-reference/mcp) |

## I. Language models

The models that do the thinking in a cascade, from model makers and fast
inference hosts, priced per million tokens and not per minute.

### Model makers

| Product | What it is | Price (headline) | Open source | MCP server |
| --- | --- | --- | --- | --- |
| [OpenAI GPT-6 family](https://developers.openai.com/api/docs/models) | OpenAI's GPT-6 text models; gpt-6-luna is the lowest-priced tier and gpt-6.3-astra the flagship. | [gpt-6-luna $0.10 in / $0.50 out; gpt-6.2-sol $2.00 / $10.00; gpt-6.3-astra $8.00 / $40.00 per 1M tokens](https://developers.openai.com/api/docs/pricing) | No | [Docs only](https://developers.openai.com/learn/docs-mcp) |
| [OpenAI earlier small tiers](https://developers.openai.com/api/docs/models) | Older and smaller OpenAI text models that voice platforms still list. gpt-5-mini and gpt-5-nano shut down on Dec 11, 2026; gpt-4.1-mini, gpt-4o-mini and gpt-5.4-nano have shutdown dates (see upcoming dates). gpt-5.4-mini and gpt-5.6-luna have none. | [gpt-5.4-nano $0.20 in / $1.25 out; gpt-4.1-mini $0.40 / $1.60 per 1M tokens](https://developers.openai.com/api/docs/pricing) | No | [Docs only](https://developers.openai.com/learn/docs-mcp) |
| [Claude Haiku 5.5](https://platform.claude.com/docs/en/models/haiku-5-5/overview) | Anthropic's lowest-priced current Claude model, launched Oct 7, 2026. Thinking is on by default, sampling parameters must be omitted, and the same text counts as about 30% more tokens than on Haiku 4.5, which is still listed as Active ($1 / $5). | [$0.10 / MTok input, $0.50 / MTok output for prompts up to 100,000 tokens; $0.50 / $2.50 above](https://platform.claude.com/docs/en/about-claude/pricing) | No | None found |
| [Claude Sonnet 5.6](https://platform.claude.com/docs/en/about-claude/models/overview) | Anthropic's mid-tier Claude model, launched Dec 21, 2026 at Sonnet 5.5's price. Its thinking cannot be turned off, so test the delay at low effort before you swap it into live calls ([migration guide](https://platform.claude.com/docs/en/models/sonnet-5-6/migration-guide)). Opus 5.6, from the same day, is $4 / $20. | [Sonnet 5.6 $2 / MTok input, $10 / MTok output; cache hits $0.10](https://platform.claude.com/docs/en/about-claude/pricing) | No | None found |
| [Gemini Flash-Lite](https://aistudio.google.com/docs/models) | Google's low-cost Gemini 3 models for high-volume tasks, with a long context window. | [gemini-3.5-flash-lite $0.30 input / $2.50 output per 1M tokens](https://aistudio.google.com/docs/pricing) | No | [Docs only](https://developers.google.com/knowledge/mcp) (vendor-wide) |
| [Gemini 4 and Gemini 3.x Flash](https://aistudio.google.com/docs/models) | Google's larger Gemini models. gemini-helium (Dec 18, 2026) is the newest; Gemini 4 hydrogen, neon and carbon arrived in November. Google now calls 3.8 Flash previous-generation, and its price doubles on Jan 1, 2027. | [gemini-helium $1.50 in / $7.50 out per 1M tokens; gemini-3.8-flash $0.75 / $3.75 through Dec 31, 2026](https://aistudio.google.com/docs/pricing) | No | [Docs only](https://developers.google.com/knowledge/mcp) (vendor-wide) |
| [Grok text models](https://docs.grok.com/developers/models) | xAI's Grok text models on an OpenAI-compatible API. | [grok-4.3 $1.25 input / $2.50 output per 1M tokens](https://docs.grok.com/developers/pricing) | No | [Docs only](https://docs.grok.com/developers/docs-mcp) |
| [Mistral Small, Mistral 5, Ministral and Large](https://docs.mistral.ai/models) | Mistral text and vision models on a serverless API, several with open weights. Mistral 5 Nano and Flash are in preview since Dec 17, 2026. | [Mistral 5 Nano $0.105 input / $0.30 output; Mistral Small 4 $0.15 / $0.60 per 1M tokens](https://docs.mistral.ai/inference/pricing) | Partly (some models Apache-2.0) | [Official, hosted](https://docs.mistral.ai/resources/mcp) |
| [Meta Muse text models](https://dev.meta.ai/docs/pricing-rate-limits) | Meta's hosted Muse Ember, Spark and Wonder models; Ember is the lowest-priced. Muse Realtime Voice (section B) can hand work to them. | [muse-ember-1.1 $0.07 input / $0.35 output per 1M tokens](https://dev.meta.ai/docs/pricing-rate-limits) | No | Not checked |

### Fast inference hosts

| Product | What it is | Price (headline) | Open source | MCP server |
| --- | --- | --- | --- | --- |
| [GroqCloud](https://console.groq.com/docs/models) | Groq's hosted inference for open-weight models on its own LPU chips. | [gpt-oss-20b $0.17 input / $0.36 output; gpt-oss-120b $0.33 input / $0.71 output per 1M tokens](https://console.groq.com/docs/models) | No | [Official, local](https://github.com/groq/groq-mcp-server) |
| [Cerebras Inference](https://inference-docs.cerebras.ai/models/overview) | Cerebras hosted inference on its own chips; Shared Inference serves two models, plus Inkling 2 Small for evaluation until Jan 13, 2027. | [gpt-oss-120b $0.35 input / $0.75 output per 1M tokens](https://www.cerebras.ai/pricing) | No | None found |
| [Fireworks AI Serverless](https://docs.fireworks.ai/serverless/pricing) | Fireworks serverless per-token inference for open-weight models, with Priority and Fast modes. | [GLM 5.3 Flash $0.15 input / $0.50 output per 1M tokens (Standard); gpt-oss-120b left the serverless API on Nov 20, 2026](https://docs.fireworks.ai/serverless/pricing) | No | [Docs only](https://docs.fireworks.ai/ecosystem/integrations/development-setup) |
| [Together AI Serverless](https://docs.together.ai/docs/serverless/models) | Together AI serverless API for 100+ open-source models, plus dedicated endpoints. | [GLM-5.3-Flash $0.15 input / $0.50 output per 1M tokens; gpt-oss-120b left the serverless API on Dec 9, 2026](https://www.together.ai/pricing) | No | [Docs only](https://docs.together.ai/docs/agent-skills) |
| [SambaNova SambaCloud](https://docs.sambanova.ai/docs/en/models/sambacloud-models) | SambaNova hosted inference for open-weight models on its own RDU chips. SambaNova says all of these models are previews for evaluation, not for production. | [gpt-oss-120b $0.22 input / $0.59 output per 1M tokens](https://cloud.sambanova.ai/plans/pricing) | No | [Official, local](https://github.com/sambanova/sambanova-plugin-cc) |
| [Baseten Model APIs](https://docs.baseten.co/inference/model-apis/pricing-and-limits) | Baseten pay-as-you-go APIs for open-weight models, plus dedicated GPU deployments. | [GPT OSS 120B $0.10 input / $0.50 output per 1M tokens](https://www.baseten.co/pricing) | Partly (Truss is MIT; hosted platform is not) | [Official, hosted](https://docs.baseten.co/agent-setup) |

## Skills for these providers

Many of these vendors also publish agent skills or MCP servers. The MCP column
above shows which ones run an official MCP server: 111 of the 241 products have
one (hosted or local), and 44 more have a server that only searches
documentation. Many of these are vendor-wide rather than specific to one
product. For ready-made skills by provider, see
[More voice skills](more-skills.md) and the [skill catalog](catalog.md).

## How this was researched

- Research started on September 30, 2026. Each product was checked against its own
  pages (pricing, docs, GitHub, changelogs). Every price, status, license and
  date kept a source URL, and anything not seen is marked unverified. Refreshes on
  October 30, November 16, December 7 and December 17 covered the rows that had
  changed.
- The December 23, 2026 refresh checked every row again. It added 32 products and
  removed three: Evalion now sells clinical-trial software, Daily Bots only
  redirects to Pipecat Cloud, and Sesame's consumer app has no developer API (its
  open CSM-1B model keeps its row in section E).
- The December 29, 2026 refresh read most prices, models and dates again and
  corrected 27 rows. Bolna's low rate includes the phone line only for calls in
  India, Dasha replaced its plans, and ten products turned out to have an official
  MCP server that acts on an account. Most open models you host yourself and most
  rows sold only through sales were not read again.
- To check the December 23 findings, the quoted text behind each change was matched against a
  fresh copy of its source page: 165 of 199 matched automatically, and the
  important ones among the rest were read by hand.
- Four things could not be read on December 23: Vonage's US per-minute prices (the
  page fills them in by script behind a bot check), the archive copies cited for
  PlayHT and Mistral, SambaNova's docs (read through a fetch service instead), and
  whether xAI's old api.x.ai host still works.
- The [data file](https://github.com/RobStrayer/voice-agent-skills/blob/main/data/landscape.json)
  holds more detail than this page and keeps the date each price line was read.
  It marks 345 fields across 166 products as unverified. 6 products have a status
  that could not be confirmed, and 14 have pricing behind a sales call or a
  sign-in.
- Something out of date or wrong?
  [Open an issue](https://github.com/RobStrayer/voice-agent-skills/issues/new/choose)
  with a source.
