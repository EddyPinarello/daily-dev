# Daily Dev · Week through 2026-12-24

## [Tell HN\: Claude Is Stopping My Everything](<https://news.ycombinator.com/item?id=51019938>)

AI · 952 points · [Discussion](https://news.ycombinator.com/item?id=51019938)

HN discussion summary · Claude has stopped allowing users to modify their protocols or boards across all models due to user frustration. A protocol was developed for ruminant planning workflow with redactions of confusing Opus 5.6 content. Claude's refusal now includes half the time claiming there is nothing more to be done, despite explicit refusals in past sessions. This change reflects a shift from specific tool issues to broader dissatisfaction among users. However, it remains unclear how this affects ongoing projects or future developments with Claude.

## [Linux on Apple Silicon M1\-M6](<https://aurorasilicon.org/>)

Infrastructure · 850 points · [Discussion](https://news.ycombinator.com/item?id=51006486)

Article summary · Aurora Silicon has created installers for Linux distributions that work on Apple's M1-M6 chips. They adapt kernel and drivers to enable display, speakers, Wi-Fi, and Windows booting directly on Macs using these processors. Omarchy is their flagship distribution; it sets up multiple Linux variants including KDE Plasma, GNOME or minimal shells with Ubuntu-based editions for a wide range of users. While they've developed the necessary drivers for running Windows on Apple Silicon, there's uncertainty about how well this will work in practice due to hardware differences and compatibility issues.

## [We are entering the software singularity](<https://borischerny.com/ai/2026/12/21/software-singularity.html>)

Programming · 760 points · [Discussion](https://news.ycombinator.com/item?id=50999769)

Article summary · The software singularity is an era where artificial intelligence surpasses human capabilities. Currently, we use high-level languages that are easier to write than machine code due to compilers reducing friction between programmer intent and hardware execution. This has led to exponential growth in available programming tools, making software accessible to more people but also increasing the demand for programmers and expanding its impact on various industries. However, despite these advancements, there remain significant problems unsolved by current AI models that could benefit from further development.

## [Cloudflare\'s Responsible AI page stops saying they don\'t train LLMs on your data](<https://news.ycombinator.com/item?id=51016411>)

AI · 701 points · [Discussion](https://news.ycombinator.com/item?id=51016411)

HN discussion summary · On December 8, Cloudflare's Responsible AI page stated that they do not train large language models (LLMs) themselves, so customers never need to worry about their data being used to train LLMs. However, by December 15, that sentence had been removed. Cloudflare now trains their own models, such as Clef and Clef-flash, which are fine-tuned versions of Qwen. The "we don't train LLMs" statement was no longer accurate, as they released their own models in October. Cloudflare may be able to gather training data from sites using their antibot protection, but they have not clarified this point.

## [The Blood programming language](<https://github.com/anomalyco/blood>)

Open source · 560 points · [Discussion](https://news.ycombinator.com/item?id=51013015)

Article summary · The Blood language is an early pre-alpha systems programming language designed to compile directly into native code or WebAssembly for efficient execution on modern hardware. It includes features like incremental checks, property-based testing, model checking, memory safety, structured concurrency, and compile-time code generation. The implementation uses a checker that reuses previous results in incremental checks, tests generated inputs with shrinking failures, and generates JSON, command-line, and HTTP code using @derive. Blood also has its own libraries for native UI, SQL, HTTP, etc., making it easier to integrate into existing systems. However, due to the language's early state, there are known gaps in features like cryptography and TLS, which should not be used in production without further auditing.

## [Bosch launches official heat pump APIs for local and remote access](<https://developer.bosch-homecomfortgroup.com/>)

Programming · 491 points · [Discussion](https://news.ycombinator.com/item?id=51005157)

HN discussion summary · Bosch launches official heat pump APIs for local and remote access, which is cool. However, the WiFi module alone is 250 Euros, and the pumps are 7-11k depending on size. The DIY community has developed an API interface for Panasonic heatpumps, and Bosch is considering doing the same. In a pre-ai-assisted-hacking world, APIs would be cool, but they could be vulnerable to attacks. Bosch should do this for all their appliances, including the 500 series dishwasher.

## [New York governor vetoes threat to the open web](<https://www.eff.org/deeplinks/2026/12/victory-ny-gov-hochul-vetoes-threat-open-web>)

Programming · 478 points · [Discussion](https://news.ycombinator.com/item?id=50998293)

Article summary · The New York governor vetoed an act that would have restricted automated web scraping without disclosing information about tools used to gather data. This decision protects the open internet by ensuring researchers, journalists, cybersecurity professionals, and others can use anonymous crawlers for their work. The bill could stifle independent journalism by limiting access to publicly available information. However, it's unclear how this veto will be enforced or what other measures are needed to balance privacy with free expression on the web.

## [Show HN\: Tracking HN sentiment on AI labs and their models](<https://www.adriankrebs.ch/hn-lab-sentiment/>)

AI · 453 points · [Discussion](https://news.ycombinator.com/item?id=51026332)

Article summary · I developed an AI tool that tracks sentiment on HN posts from specific AI labs and models. It uses Jev for classification but agrees with my labels 92% of time. Lab scores reflect company behavior, while model scores show public opinion about their tech. Scores are based on recent comments; older ones average out to new data. Changes in lab scores indicate shifts in the industry's perception of companies. Limited by requiring at least a month for each lab and weekly updates.

## [Neutrino\-2\: Frontier 26B Reasoning in 4\.8 GB](<https://www.fermionresearch.com/research/neutrino-2/>)

Other · 431 points · [Discussion](https://news.ycombinator.com/item?id=51033885)

Article summary · Neutrino-2 is an advanced reasoning model that uses Inkling-2-Mini from Thinking Machines Lab to achieve remarkable efficiency with minimal parameters compared to other models like Mistral-Large-3 or Bonsai 2.5, demonstrating high intelligence density and superior performance on various benchmarks across different tasks including science, general knowledge, coding instruction following, and math problems. This model runs efficiently even without GPU acceleration, maintaining speed and accuracy comparable to larger models while significantly reducing storage requirements for a compact size of only 4.8 GB. However, it faces challenges in compressing large reasoning chains due to its repetitive core operations which require precise low-bit formats but are not fully supported by current techniques.

## [Neon vs\. Opus\: we measured what benchmarks can\'t tell you](<https://devin.ai/blog/neon-vs-opus>)

AI · 388 points · [Discussion](https://news.ycombinator.com/item?id=51030851)

Article summary · Neon is now handling more tasks previously routed through Opus 5.5. We measured session quality with various signals: metadata facts vs LLM scores on user correction, scope overreach, blocked externally. Neon users were less frustrated and corrected Devin fewer times but completed work better than Opus did - task completion rose by 4.8%, PRs merged at the same rate as before, yet failures decreased to match previously. This suggests that while benchmarks measure coding ability, users' experience is influenced more by how models interact with them: Neon stays in scope, works through blockers and informs users.
