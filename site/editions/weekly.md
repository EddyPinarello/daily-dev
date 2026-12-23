# Daily Dev · Week through 2026-12-23

## [Tell HN\: Claude Is Stopping My Everything](<https://news.ycombinator.com/item?id=51019938>)

AI · 952 points · [Discussion](https://news.ycombinator.com/item?id=51019938)

HN discussion summary · A hardware developer says Claude repeatedly refused to help test a protocol the developer designed for their own board. The experience has pushed a previously satisfied customer toward models with downloadable weights. One response argues that the real risk is building a workflow around a service whose rules can change overnight. Other commenters describe similar refusals on unrelated tasks, suggesting that switching providers can solve an immediate problem without settling the dependency question.

## [Linux on Apple Silicon M1\-M6](<https://aurorasilicon.org/>)

Infrastructure · 850 points · [Discussion](https://news.ycombinator.com/item?id=51006486)

Article summary · Aurora Silicon is building Linux installers and adapting drivers for Apple Silicon Macs. Its work covers everyday hardware such as the display, speakers and Wi-Fi, with Omarchy presented as the flagship distribution. The project also describes a separate effort to develop drivers for running Windows directly on the hardware. The distinction is important for anyone assessing the project today, since the Windows work is described as ongoing.

## [Cloudflare\'s Responsible AI page stops saying they don\'t train LLMs on your data](<https://news.ycombinator.com/item?id=51016411>)

AI · 701 points · [Discussion](https://news.ycombinator.com/item?id=51016411)

HN discussion summary · The submitter compared two December snapshots of Cloudflare’s Responsible AI page and noticed that a statement about customer data and model training had disappeared. The earlier wording tied the assurance to Cloudflare’s position that it did not train large language models itself. Commenters wanted to know whether the underlying policy had changed or the wording had simply been revised. The screenshots establish an editorial change but do not establish how customer data is being used.

## [The Blood programming language](<https://github.com/anomalyco/blood>)

Open source · 560 points · [Discussion](https://news.ycombinator.com/item?id=51013015)

Article summary · Blood is an experimental systems language that targets both native executables and WebAssembly. Its compiler reuses earlier checks, and its test runner skips tests whose results should be unaffected by an edit. The maintainers report checking a one-line compiler change in about 0.2 seconds in their own codebase. They also flag gaps in the ownership checker and warn that compatibility can change before the language reaches version 1.0.

## [Bosch launches official heat pump APIs for local and remote access](<https://developer.bosch-homecomfortgroup.com/>)

Programming · 491 points · [Discussion](https://news.ycombinator.com/item?id=51005157)

HN discussion summary · Bosch’s announcement of local and remote heat pump APIs prompted a discussion about what it actually costs to connect heating equipment to a home automation system. One prospective buyer said a contractor had quoted €250 for the Wi-Fi module alone. Others compared the official approach with community-built interfaces for competing equipment. For someone choosing a heat pump, hardware requirements and continued access to local controls can matter as much as the API documentation.

## [New York governor vetoes threat to the open web](<https://www.eff.org/deeplinks/2026/12/victory-ny-gov-hochul-vetoes-threat-open-web>)

Programming · 478 points · [Discussion](https://news.ycombinator.com/item?id=50998293)

Article summary · The Electronic Frontier Foundation reports that New York Governor Kathy Hochul vetoed a proposal to require automated web crawlers to disclose who was operating them and why. EFF and other civil rights groups had opposed the measure. Their concern was that a broad disclosure rule would also affect people collecting public information for legitimate research or advocacy. The article explains the veto from the perspective of the organizations that campaigned for it.

## [Ask HN\: Will \"AI Safety and Guardrails\" ultimately lead us to a dystopia\?](<https://news.ycombinator.com/item?id=51020354>)

AI · 340 points · [Discussion](https://news.ycombinator.com/item?id=51020354)

HN discussion summary · The author imagines a future in which a single AI interface handles tasks that now require separate apps, from sending messages to managing payments. In that scenario, the model’s rules could determine which actions a person can take across many parts of daily life. The thread asks how much power that would give the people who set those rules. The argument depends on a still uncertain premise that most software will eventually sit behind one interface.

## [Moonshot Kimi 3\.2 Flash](<https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart>)

AI · 294 points · [Discussion](https://news.ycombinator.com/item?id=51019176)

Article summary · Moonshot’s quickstart presents Kimi K3.2 Flash as a model for high-volume tasks such as document processing and multiple coding agents running in parallel. The API supports images, streamed responses, tool calls and a context window of up to a million tokens. Developers can also adjust the reasoning effort. That gives teams a way to test how much extra processing a task needs before committing to the same settings for every request.

## [UTM 5 brings snapshots and disposable VMs to Apple Virtualization](<https://github.com/utmapp/UTM/releases/tag/v5.0.8>)

Open source · 283 points · [Discussion](https://news.ycombinator.com/item?id=51018472)

Article summary · UTM 5 adds two ways to experiment without permanently changing a virtual machine. Snapshots let users return to a saved state, while disposable sessions discard changes when the machine stops. The precise combination depends on the virtualization backend and host OS. The release notes list snapshot support for QEMU on macOS and iOS 26, with Apple Virtualization snapshots and disposable sessions available on macOS 27.

## [Ruby 4\.1 is the most memory efficient version of Ruby](<https://railsatscale.com/2026-12-19-ruby-4-1-is-the-most-memory-efficient-version-of-ruby/>)

Programming · 219 points · [Discussion](https://news.ycombinator.com/item?id=50975459)

Article summary · Ruby’s developers measured a footprint of 96 MB for Ruby 4.1 preview 2 on railsbench, a saving of 18.4 MB compared with Ruby 4.0 in their test. The article breaks that difference down into changes inside the runtime, including more finely sized slots for garbage-collected objects and changes to hashes. For teams running many Ruby workers, the useful comparison is how those savings carry over to their own application’s allocation patterns.
