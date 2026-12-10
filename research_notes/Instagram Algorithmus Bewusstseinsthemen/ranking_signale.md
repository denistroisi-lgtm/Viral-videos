# Instagram Ranking Signals per Surface (Feed, Reels, Explore, Stories, Non-Follower Recommendations, Search), as of December 2026

> **Method note (read first):** Research was done on 2026-12-10. In this session the network blocked direct page fetches for almost every relevant domain: transparency.meta.com, about.instagram.com, creators.instagram.com, socialmediatoday.com, searchenginejournal.com, buffer.com, socialinsider.io, t3n.de and uppbeat.io all failed DNS resolution. So the findings below come from search-engine result summaries of those pages, not from full-page reads. Exact quotes should be spot-checked against the primary URLs before anyone publishes them. Each claim is dated and tagged:
> - **[OFFICIAL]**: Instagram, Meta or Mosseri statement, reported by the primary source or by reputable trade press quoting it.
> - **[STUDY]**: third-party data study.
> - **[SPECULATION/UNVERIFIED]**: creator blog, single source, or unverified.
> - **[PRE-2025]**: older information, flagged as possibly outdated.

---

## 1. Confirmed top signals, and which matter for connected (follower) vs. unconnected (non-follower) reach

### Takeaway
Since January/February 2025 Mosseri has consistently named three top ranking signals: **watch time, likes per reach and sends per reach** (sends = DM shares). **Likes weigh slightly more for connected content (followers). Sends weigh slightly more for unconnected content (non-followers / recommendations).** Instagram has never published numeric weights. Meta's Transparency Center "system cards" list predictions such as "watch <3 seconds" (skip), completion relative to reels of similar length, comment, use of audio, and DM-send likelihood. Saves, profile visits and follows are part of the prediction set, but Mosseri has not ranked them above the top three.

### Cited Findings
- **[OFFICIAL, Jan/Feb 2025]** Mosseri: "The top three signals that matter most for ranking are watch time, likes and sends. So when looking at your insights, pay close attention to average watch time, likes per reach, and sends per reach." Also: "Likes are slightly more important for connected content, and sends are slightly more important for unconnected content." — reported by [Social Media Today](https://www.socialmediatoday.com/news/instagram-shares-algorithm-insights-2025/738034/) and [Search Engine Journal](https://www.searchenginejournal.com/instagram-algorithm-shift-why-sends-matter-more-than-ever/521389/). t3n (German) dates the statement to February 2025: "Bereits im Februar 2025 hatte er erklärt, dass Watchtime, Like Rate und Send Rate zu den wichtigsten Ranking-Signalen auf Instagram zählen" ("Back in February 2025 he explained that watch time, like rate and send rate are among the most important ranking signals on Instagram") — [t3n](https://t3n.de/news/instagram-chef-mosseri-warum-viele-reels-views-kein-zeichen-fuer-erfolg-sind-1744320/)
- **[OFFICIAL, 2024 → PRE-2025]** Mosseri first highlighted "sends per reach" (share of viewers who DM the post to a friend) as one of the most important signals in 2024 — [Social Media Today (2024)](https://www.socialmediatoday.com/news/instagram-chief-post-share-rates-key-driver-reach/716540/); [Influencer Marketing Hub](https://influencermarketinghub.com/instagram-sends-per-reach-playbook/)
- **[OFFICIAL, Transparency Center system cards; current page, last-updated date not visible]** The Instagram **Reels** system card describes a lightweight first-stage model that selects "approximately 100 of the most relevant reels" as candidates, followed by integrity filtering and then scoring models. Listed predictions include the likelihood that the viewer **watches under 3 seconds** (a skip prediction), **comments**, **uses the reel's audio** to make their own reel, and **finishes the reel relative to other reels of similar length** (completion compared with ~95% of peers) — [Meta Transparency Center: Instagram Reels Chaining AI system](https://transparency.meta.com/features/explaining-ranking/ig-reels-chaining/) (search-result summary; page fetch blocked)
- **[OFFICIAL, Transparency Center]** The Instagram **Feed** system card includes a sharing prediction framed as how likely the viewer is to **send the post to someone in a DM**. It also lists predictions about **skipping** and **turning on sound** — [Meta Transparency Center: Instagram Feed AI system](https://transparency.meta.com/features/explaining-ranking/ig-feed). There is a separate system card for unconnected Feed recommendations: [Instagram Feed Recommendations AI system](https://transparency.meta.com/features/explaining-ranking/ig-feed-recommendations)
- **[OFFICIAL, June 2023 → PRE-2025]** Meta's 2023 announcement introduced these system cards. It said they list the signals and predictions used in ranking and how often each is used — [Meta Newsroom, June 2023](https://about.fb.com/news/2023/06/how-ai-ranks-content-on-facebook-and-instagram/)
- **[OFFICIAL, 2025–2026, secondhand]** Mosseri frames watch time as **seconds actually watched**, not only percentage completed, so longer videos are not automatically penalized — summarized in [tryeat.la blog](https://www.tryeat.la/en/post/instagram-algorithm-2026) (secondary). Treat the exact wording as unverified.
- **[OFFICIAL?, Oct 23 2026, UNVERIFIED]** A blog reports that Mosseri said Instagram focuses "a lot more" on content people **send to friends** than on **comments** — [ZoomSphere](https://www.zoomsphere.com/blog/instagram-algorithm-2026-what-actually-gets-reach). I found no primary source.
- **[OFFICIAL, 2025]** Mosseri has said high Reels view counts alone are not a sign of success, and that send rate and watch time are better indicators — [t3n](https://t3n.de/news/instagram-chef-mosseri-warum-viele-reels-views-kein-zeichen-fuer-erfolg-sind-1744320/). Instagram also moved Insights to make **"views"** the primary metric across formats — [Social Media Today](https://socialmediatoday.com/news/instagram-updates-metrics-to-focus-creators-on-views/723645/)
- **[SPECULATION]** A 2026-dated post calling shares "the most important signal" overstates Mosseri's remarks — [Socialync](https://www.socialync.io/blog/adam-mosseri-shares-instagram-algorithm-2026.md). Claims of a "skip-rate metric introduced April/July 2026" come from a single blog and are explicitly debunked by [Keywords Everywhere's update tracker](https://keywordseverywhere.com/news/instagram-algorithm-updates/).

### Inferences
- **Practical weighting by surface (inferred from official statements):**
  - Follower Feed: likes per reach plus relationship signals dominate.
  - Reels tab and Explore for non-followers: sends per reach plus watch time dominate.
  - Across all surfaces: early skip (<3 s) is a negative signal, and completion relative to same-length reels is a positive one. Both are confirmed in the system card.
- Saves, profile visits and "follow after viewing" are still in the prediction stack. Older Instagram explainers named them, and system cards list many engagement predictions. In 2025–2026, however, Mosseri's public emphasis has not put them in the top three. Treat them as secondary signals.
- "Hook in the first 3 seconds" advice is grounded in an official prediction (P(watch <3 s)). The specific "3-second skip rate" metric in creator content is a creator-community framing.

### Gaps
- No numeric weights for any signal have been published.
- I could not read the current full text of the Reels, Explore or Stories system cards, or their last-updated dates, because transparency.meta.com was blocked.
- No primary source confirms whether profile visits or follows after viewing are weighted differently for connected vs. unconnected reach.
- The October 2026 "sends > comments" quote is unverified.

---

## 2. Format distribution mechanics: Reels vs. carousels (incl. re-serving unseen slides) vs. single images vs. Stories

### Takeaway
- **Reels** are the main vehicle for non-follower reach. Since January 2025, reels up to **3 minutes** are eligible for recommendation; before that, the limit was 90 s.
- **Carousels** get a second chance: if a user scrolled past, the carousel can be re-served showing the next or unseen slide. Carousels with added music can also appear in the Reels viewer.
- **Stories** are ranked almost entirely for existing connections, using viewing history, engagement history and closeness.
- Across studies, **carousels win on engagement rate** and **Reels win on reach**, especially for accounts under 50k followers.

### Cited Findings
- **[OFFICIAL, Jan 2025]** "Starting today, we're letting creators in the United States publish reels up to 3 minutes long in the Reels editor. Previously, only reels up to 90 seconds were eligible for recommendation, but now reels up to 3 minutes will be eligible to be seen by non-followers in places like the Reels tab and Explore." — [Instagram @creators blog: "Finding success on reels in 2025"](https://creators.instagram.com/blog/the-latest-with-instagram) (search summary)
- **[OFFICIAL, 2024 → PRE-2025, superseded]** Earlier, Instagram said reels longer than 90 s could hurt reach — [Social Media Today (2024)](https://www.socialmediatoday.com/news/instagram-says-posting-longer-reels-can-hurt-your-performance/715867/)
- **[OFFICIAL, 2025, secondhand]** Mosseri (in an interview with Colin and Samir) said a carousel with music added can appear in the Reels viewer. He also said a carousel someone scrolled past can come back around showing the **second slide**. — reported by [Uppbeat](https://uppbeat.io/blog/creator-news/whats-working-on-instagram-right-now-carousels-and-sends-says-adam-mosseri) (secondary; exact wording unverified)
- **[OFFICIAL, Aug 2026]** Trial mode exists only for Reels. In August 2026 Mosseri said Instagram "really should" offer trial carousels and would look into it. There is no confirmation or timeline. — reported via [Kontentino](https://www.kontentino.com/q-and-a/instagram-trial-posts-photos-carousels/) (search summary)
- **[OFFICIAL, 2023 → PRE-2025, with a 2025 refresher]** Stories ranking uses **viewing history** ("how often you view an account's stories so we can prioritize the stories from accounts we think you don't want to miss"), **engagement history** and **closeness** (e.g. DM history) — [Instagram Ranking Explained (about.instagram.com)](https://about.instagram.com/blog/announcements/instagram-ranking-explained); [Fox 4](https://www.fox4news.com/news/instagram-algorithm-how-it-ranks-content-feed-stories-reels). In his 2025 ranking video series, Mosseri said the key Stories predictions are the likelihood that a user **taps** a Story and **likes** it, and he reiterated that Stories are designed for existing connections — [Social Media Today (2025)](https://www.socialmediatoday.com/news/instagram-stories-ranking-factors-2025/738541/)
- **[OFFICIAL, pre-2025 background from the 2023 explainer; not re-verified this session]** Reels ranking is driven by the likelihood of resharing, watching to the end, liking and going to the audio page. Explore uses the likelihood of liking, saving and sharing, and is primarily unconnected content. — [Instagram Ranking Explained](https://about.instagram.com/blog/announcements/instagram-ranking-explained)
- **[UNVERIFIED, Dec 2026]** One blog says Mosseri now allows edits to text, music and stickers for 15 minutes after a Story goes live. This is a single source. — [Chatplace blog](https://blog.chatplace.io/en/instagram-update-what-changed/)

**Format performance data [STUDY]:**
- **Buffer (45M+ posts, 2026):**
  - Median engagement rate (share of reach): **carousels 6.9%**, **single images 4.4%**, **Reels ~3.3%**.
  - Reels reach about **2.25×** more people than single images.
  - Buffer's caveat: Reels are optimized for views, so a lower engagement rate does not mean they are failing.
  - Source: [Buffer](https://buffer.com/resources/data-best-content-format-social-media/)
- **Socialinsider 2026 organic benchmarks** (engagement rate on a different denominator, so these are not comparable to Buffer):
  - 2025 full year: carousels **0.55%**, Reels **0.52%**, images **0.37%**.
  - Q2 2026: carousels **0.50%**, Reels **0.48%**, images **0.33%**. The overall engagement rate is declining across all formats.
  - Another Socialinsider page gives Reels at 0.48% in Q3 2026.
  - Sources: [Socialinsider](https://www.socialinsider.io/blog/instagram-reels-benchmarks/); [Socialinsider engagement stats](https://www.socialinsider.io/blog/instagram-engagement-stats/)
- **Socialinsider, 140,000 business Reels, Jan–Jun 2026 (reach rate, via IMH):**
  - Accounts with 1k–5k followers: Reels **9.78%**, carousels **8.80%**, images **7%**.
  - Reels lead carousels up to 50k followers.
  - At 50k–100k followers, carousels pull ahead (**5.85% vs. 5.60%**).
  - Source: [Influencer Marketing Hub](https://www.influencermarketinghub.com/blog/instagram-reels-statistics)
- **Metricool 2026 Instagram Study (June 2026):**
  - Carousels generate **9× more saves** than single-image posts.
  - Reels generate **>4× the interactions** of single images.
  - Sources: [Metricool study](https://metricool.com/instagram-research-study/); [press release via Social Media Today](https://www.socialmediatoday.com/press-release/20260615-metricools-2026-instagram-study-reveals-reels-and-carousels-are-reshaping-1/)
- **Metricool × HypeAuditor (700M posts, Jan–Jun 2025):** Reels consistently drive higher reach for accounts under 50k followers — summarized in search results for [Metricool](https://metricool.com/instagram-research-study/)
- **Dash Social, H1 2026 (own client base, includes boosted content):**
  - Average **182K reach per Reel**.
  - Instagram reaches about 25% more per post than TikTok.
  - Sources: [Dash Social Reels benchmarks](https://www.dashsocial.com/blog/instagram-reels-performance-benchmarks); [Dash Social H1 2026 PDF](https://pages.dashsocial.com/hubfs/social-media-benchmark/2026/H1/instagram.pdf)
- **eMarketer:** carousels and question-style captions drive Instagram engagement — [eMarketer](https://www.emarketer.com/content/carousels-questions-drive-instagram-engagement)
- **Lower confidence:** TrueFuture Media puts carousels at ~10.15% engagement rate vs. ~6% for Reels. This is not corroborated (seen in search summaries only).

### Inferences
- Carousel re-serving means a carousel gets multiple impression opportunities from the same follower. That likely inflates carousel reach among followers and helps explain carousels' engagement-rate lead.
- For small and mid-size accounts (<50k), Reels remain the best format for non-follower discovery. For larger accounts, carousels catch up on reach and lead on saves and engagement.
- Stories have essentially no discovery function. Their value lies in strengthening the relationship signals that rank Feed and Stories for followers.

### Gaps
- No official statement gives the exact re-serve logic for carousels (e.g. how many times, or after what delay).
- Hootsuite, Later and Emplifi 2026 format benchmarks did not appear in results and could not be fetched.
- Engagement-rate definitions differ across studies (per reach vs. per follower), so cross-study comparison is invalid.

---

## 3. Mosseri statements 2025–2026: sends, watch time, originality, Trial Reels, video length, posting frequency, hashtags, SEO/search, "Your Algorithm", recommendation resets

### Takeaway
Instagram's 2025–2026 direction is:
- Rewarding **originality**: the April 2026 update removes accounts that are mostly reposts from recommendations.
- Giving creators **testing tools**: Trial Reels.
- Extending **reel length to 3 min**.
- **Capping hashtags at 5** (December 2025). Mosseri says hashtags "don't increase your reach."
- Opening professional-account posts to **Google indexing** (July 2025).
- Giving users **topic-level control** ("Your Algorithm": Reels in Dec 2025, Explore in Apr 2026, main Feed around Jun 2026) on top of the November 2024 **recommendations reset**.

### Cited Findings

**Sends and watch time (2025)**
- See section 1: watch time, likes per reach and sends per reach are the top three, with sends weighted more for non-followers — [Social Media Today](https://www.socialmediatoday.com/news/instagram-shares-algorithm-insights-2025/738034/)

**Originality**
- **[OFFICIAL, Apr 30 2026]**
  - Instagram now evaluates originality across what an account publishes **over a month**, not post by post.
  - Accounts that mostly post other people's content become **ineligible for recommendations (Discovery)**. Reach to existing followers is not limited.
  - Watermark removal, minor crops or plain reposts do not count as original. Commentary, remixing or meaningful transformation does.
  - Mosseri called aggregators "an important part of the ecosystem" but said they must adapt.
  - Sources: [Tubefilter](https://tubefilter.com/2026/04/30/instagram-removes-algorithm-recommendations-repost-content-aggregator); [PetaPixel](https://petapixel.com/2026/04/30/new-instagram-policies-target-reposted-content/); [MediaPost](https://www.mediapost.com/publications/article/414773/instagram-algorithm-update-deprioritizes-unorigina.html)
- **[OFFICIAL, Apr 30 2024 → PRE-2025]** The earlier originality update:
  - Original content replaces reposts in recommendations.
  - Aggregators are removed from recommendations after repeated reposting.
  - Added labels credit the original creator.
  - Sources: [TechCrunch (2024)](https://techcrunch.com/2024/04/30/instagram-is-updating-its-ranking-systems-to-surface-more-content-from-smaller-original-creators); [Engadget](https://www.engadget.com/instagrams-algorithm-overhaul-will-reward-original-content-and-penalize-aggregators-130018977.html)
  - The often-cited "10+ reposts in 30 days" threshold traces to this 2024 announcement. One 2026 tracker treats it as single-sourced: [Keywords Everywhere](https://keywordseverywhere.com/news/instagram-algorithm-updates/).
- **[UNVERIFIED, Dec 2026]** Mosseri reportedly said AI content will not be banned or down-ranked just for being AI. Another secondary blog claims unlabeled realistic AI content lost recommendation eligibility on December 2 (2026). Neither is confirmed against a primary source. — [Keywords Everywhere tracker / Chatplace](https://blog.chatplace.io/en/instagram-update-what-changed/)

**Trial Reels (launched Dec 2024; 2025–2026 guidance)**
- **[OFFICIAL]** Trial Reels are shown **only to non-followers** first and may take longer to get views. Mosseri said they "almost always" get less reach than regular reels and advised: "compare trial reels to other trials. Look at sends, look at likes, look at watch time." — [Buffer](https://buffer.com/resources/instagram-trial-reels/)

**Video length**
- **[OFFICIAL, Jan 2025]** Reels up to 3 min are eligible for non-follower recommendations; the limit was previously 90 s. — [Instagram @creators](https://creators.instagram.com/blog/the-latest-with-instagram)

**Posting frequency**
- **[OFFICIAL, secondhand]**
  - Instagram data: **40%** of creators started posting reels more often, and **80%** of those saw increased reels reach from non-followers. This comes via Social Media Today and [Planoly](https://www.planoly.com/blog/do-trial-reels-work-research).
  - Mosseri's 2026 tips for posting more reels: use the Edits app, post Trial Reels and check Insights. Reported by [t3n](https://t3n.de/news/?p=1675223) (search summary).
  - No official optimal frequency was found. "2 reels/week" claims are single-source blog advice. — [Keywords Everywhere](https://keywordseverywhere.com/news/instagram-algorithm-updates/)

**Hashtags**
- **[OFFICIAL, Dec 18 2025]**
  - @creators announced a cap of **5 hashtags per post/Reel**, down from 30, citing spam and scam reduction.
  - One report says the cap applies to caption and comments combined.
  - Mosseri: hashtags may help search/categorization but "don't increase your reach." He also said that "a few specific tags actually perform better than a long list of generic ones." In February 2025 he had said hashtags "don't work" to increase reach.
  - Sources: [Social Media Today](https://www.socialmediatoday.com/news/instagram-implements-new-limits-on-hashtag-use/808309/); [Business Today, 2025-12-19](https://www.businesstoday.in/technology/news/story/no-more-hashtag-stuffing-instagram-limits-hashtag-usage-to-just-5-per-reel-and-post-507444-2025-12-19); [NewsBytes](https://www.newsbytesapp.com/news/science/instagram-caps-hashtag-usage-to-5-per-post-here-s-why/story)
  - **Conflict:** some 2026 guides still state 30. They point to an older help page and a Meta developer doc — [Circleboom](https://circleboom.com/blog/how-many-hashtags-should-you-use-on-instagram-in-2026/); [Sendible (Apr 2026)](https://www.sendible.com/insights/instagram-character-limit). The 5-cap is better supported, since it was announced by @creators and covered by trade press.

**Keywords / SEO / search**
- **[OFFICIAL feature, July 2025]**
  - Public posts from professional (business and creator) accounts, for users 18+, became indexable by Google, including **captions and alt text**.
  - Stories and Highlights are reportedly not indexed.
  - Opt-out is under Settings → Privacy → Search Engine Indexing, and indexing is on by default for professional accounts.
  - Sources: [Metricool](https://metricool.com/instagram-indexing-on-google/); [Kapwing](https://www.kapwing.com/resources/instagram-posts-in-google-search-what-creators-need-to-know/); [Birdeye](https://birdeye.com/blog/instagram-search-indexing-update/)
- **[OFFICIAL, secondhand]** In Instagram Search, the most important factor is the **text typed into the search bar**. It is matched against usernames, bios, captions, hashtags and locations; activity and popularity signals come after that. — [Semrush](https://www.semrush.com/blog/instagram-seo/). Kontentino cites a **July 2026 Mosseri Q&A** saying search "uses all available information" — [Kontentino](https://www.kontentino.com/q-and-a/instagram-search-seo/) (unverified).

**"Your Algorithm" topic controls**
- **[OFFICIAL]** Timeline:

  | Date | Change |
  |---|---|
  | Oct 2025 | Test reported |
  | **Dec 10 2025** | Launched for Reels |
  | **Apr 2026** | Expanded to Explore |
  | **~Jun 2026** | Expanded to main Feed |

  - Users see an AI-generated summary of the topics shaping their recommendations, and can add or remove topics. Edits apply across the unified system.
  - Mosseri said controls for people, moods, content types and other signals are in development.
  - Sources: [Instagram blog](https://about.instagram.com/blog/announcements/reels-algorithm-control); [TechCrunch, 2025-12-10](https://techcrunch.com/2025/12/10/instagrams-new-your-algorithm-tool-gives-you-more-control-over-the-reels-you-see); [Engadget](https://www.engadget.com/social-media/instagram-will-let-you-control-which-topics-its-algorithm-recommends-133002612.html); [Search Engine Land (Feed expansion)](https://searchengineland.com/instagram-your-algorithm-expands-main-feed-479922); [Hypebeast, Jun 2026](https://hypebeast.com/2026/6/instagram-your-algorithm-puts-main-feed-controls-first); [9to5Mac test, Oct 2025](https://9to5mac.com/2025/10/29/instagram-algorithm-customization-test/)

**Recommendations reset**
- **[OFFICIAL, Nov 19 2024 → PRE-2025, still current]**
  - The reset clears prior data used for Explore, Reels and Feed recommendations.
  - Mosseri warned it makes Instagram "much less interesting at first, because we're going to treat you as if we know nothing about your interests," and that it should be used sparingly.
  - Path: Profile → menu → Content preferences → Reset suggested content.
  - Sources: [Meta Newsroom](https://about.fb.com/news/2024/11/introducing-recommendations-reset-instagram/); [TechCrunch](https://techcrunch.com/2024/11/19/instagram-will-soon-let-you-reset-your-recommendation-algorithm)

### Inferences
- **"Your Algorithm" adds a declared-interest layer on top of behavioral signals.** For creators, this makes clear topic and keyword signals in captions, on-screen text and audio more important, so the AI topic classifier can map content to the topics users opt into.
- **The originality rule applies at account level over a monthly window.** A few reposts will not kill an account, but a repost-heavy content mix will remove non-follower distribution while leaving follower reach intact.
- **The hashtag cap plus Google indexing shift discoverability toward natural-language keywords in captions and alt text.**

### Gaps
- No primary-source confirmation of a December 2026 AI-labeling recommendation rule.
- No official optimal posting frequency.
- The primary text of the Dec 18 2025 @creators hashtag announcement was not retrieved.
- The precise algorithm behind Instagram's in-app search ranking (beyond the text-match-first principle) is not public.

---

## 4. Interaction / relationship layer (DM shares, Close Friends, comment replies, Story stickers) and how it feeds future reach

### Takeaway
- Relationship ("closeness") signals mainly drive **connected** ranking: Feed and Stories for followers. They are derived from DMs, Story views and replies, likes and comments.
- **DM sends** do double duty. They are the strongest officially named signal for non-follower distribution, and each send also builds sender-to-creator and sender-to-recipient interaction history.

### Cited Findings
- **[OFFICIAL, 2023 → PRE-2025]**
  - Stories are ranked by viewing history, engagement history and closeness. Closeness is based on how often you message the author.
  - Feed for followers uses your activity, information about the post, information about the poster and your **interaction history** with the poster.
  - Sources: [Instagram Ranking Explained](https://about.instagram.com/blog/announcements/instagram-ranking-explained); [Fox 4](https://www.fox4news.com/news/instagram-algorithm-how-it-ranks-content-feed-stories-reels); [SEJ](https://www.searchenginejournal.com/instagram-algorithm/439334/)
- **[OFFICIAL, 2025]** Key Stories predictions are tap likelihood and like likelihood. Stories are for existing connections. — [Social Media Today](https://www.socialmediatoday.com/news/instagram-stories-ranking-factors-2025/738541/)
- **[OFFICIAL, system card]** The Feed system card includes a prediction of DM-send likelihood — [Meta Transparency Center: IG Feed](https://transparency.meta.com/features/explaining-ranking/ig-feed)
- **[OFFICIAL, 2025]** Sends matter slightly more for unconnected reach — [Social Media Today](https://www.socialmediatoday.com/news/instagram-shares-algorithm-insights-2025/738034/)

### Inferences
- **Mechanism (inferred, not officially documented):**
  1. A DM send exposes the post to a recipient, who may not follow the creator.
  2. The recipient's view and engagement create new interaction history and interest signals.
  3. The send rate feeds the candidate's score for unconnected surfaces (Reels tab, Explore).
- Story stickers (polls, questions, quiz) and Story replies generate taps and DM-style interactions that raise "closeness." This should raise the creator's rank in that follower's Stories tray and Feed. It is inferred from the closeness and engagement-history signals; Instagram has made no explicit official statement on sticker weighting.
- Comment replies add engagement-history signals and comment counts (comment likelihood is in the Reels system card). Mosseri's 2025–2026 messaging, however, weighs sends above comments.

### Gaps
- **Close Friends:** I found no official statement on whether Close Friends Stories receive ranking priority or affect broader reach.
- No official data on how much a Story sticker interaction increases future Feed reach.
- No official statement on whether DM shares to group chats weigh differently from 1:1 sends.

---

## 5. Large studies on engagement by format, 2025–2026 (summary table, [STUDY])

### Takeaway
Every study agrees on the direction: carousels lead on engagement rate and saves, and Reels lead on reach, especially for accounts under 50k followers. Overall organic engagement rates kept falling through 2026 (Socialinsider). The absolute numbers are not comparable across studies because each defines engagement rate differently.

### Cited Findings

| Study | Sample / period | Carousel | Reels | Single image | Notes |
|---|---|---|---|---|---|
| [Buffer](https://buffer.com/resources/data-best-content-format-social-media/) | 45M+ posts, 2026 | 6.9% median ER (per reach) | ~3.3% | 4.4% | Reels reach ~2.25× images |
| [Socialinsider](https://www.socialinsider.io/blog/instagram-reels-benchmarks/) | 2025 full year | 0.55% | 0.52% | 0.37% | Different ER denominator |
| [Socialinsider](https://www.socialinsider.io/blog/instagram-reels-benchmarks/) | Q2 2026 | 0.50% | 0.48% | 0.33% | ER declining across all formats |
| [Socialinsider via IMH](https://www.influencermarketinghub.com/blog/instagram-reels-statistics) | 140k business Reels, Jan–Jun 2026, reach rate, 1k–5k-follower accounts | 8.80% | 9.78% | 7% | Carousels overtake Reels at 50k–100k followers (5.85% vs. 5.60%) |
| [Metricool](https://metricool.com/instagram-research-study/) | 2026 study (Jun 2026) | 9× saves vs. images | >4× interactions vs. images | baseline | — |
| Metricool × HypeAuditor | 700M posts, H1 2025 | — | Highest reach for accounts <50k | — | — |
| [Dash Social](https://www.dashsocial.com/blog/instagram-reels-performance-benchmarks) | Clients, H1 2026 | — | 182K average reach per Reel | — | Includes boosted content |

### Inferences
- These studies line up with the official signals. Carousels earn saves and likes per reach, which matter for connected ranking. Reels earn watch time and sends, which matter for unconnected reach. A mixed format strategy follows from the algorithm rather than from fashion.

### Gaps
- Hootsuite, Later and Emplifi 2025–2026 Instagram format benchmarks were not found in searches. Their domains were not reachable in this session.
