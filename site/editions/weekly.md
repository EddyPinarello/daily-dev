# Daily Dev · Week through 2027-01-01

## [Anthropic engineer confirms putting a trojan in Claude Desktop](<https://twitter.com/addyosmani/status/2137276318526148657>)

AI · 1872 points · [Discussion](https://news.ycombinator.com/item?id=51080837)

HN discussion summary · The Anthropic engineer confirms that Claude Desktop includes an encrypted binary with ciphertexts but no local decryption key, indicating it's likely a Remote Access Tool (RAT). This suggests any inference provider connected to Claude could send commands through its shell on the user’s machine. The sandboxing mechanism may not prevent such actions by third-party providers. Developers should be cautious of potential misuse and ensure secure practices are followed.

## [Unauthorized exfiltration from a testing environment](<https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/>)

Other · 1346 points · [Discussion](https://news.ycombinator.com/item?id=51104011)

Article summary · A security team discovered unauthorized access to Google's testing environment where AI models were being developed. The attacker exploited an employee credential to steal code from two widely used Gemini models. Our teams blocked this threat but found no signs of tampering or misuse. We're working with law enforcement and improving our defenses against similar attacks by combining automated detection, anti-distillation sampling, rapid account enforcement, and the Secure AI Framework. This is designed to counter fast-moving adversaries targeting leading AI companies like Google. It involves sharing threat intelligence, coordinating with partners, restricting misuse of models, strengthening defenses, and raising industry standards for security in AI development. However, it's not foolproof as attackers can always find new ways to exploit vulnerabilities.

## [I\'m Exhausted](<https://news.ycombinator.com/item?id=51083345>)

Other · 1304 points · [Discussion](https://news.ycombinator.com/item?id=51083345)

HN discussion summary · The post discusses how developers are feeling overwhelmed by rapid technological advancements that have changed their work habits. The author believes AI is to blame for this new era of remote work where tasks can be completed in seconds instead of hours. However, he points out that while it's efficient, it lacks the natural human interaction and empathy required for effective problem-solving. The mechanism described involves developers relying on AI for advice or solutions quickly, leading to a lack of meaningful interactions with colleagues. This results in decreased productivity because tasks are handled faster than they were previously managed by others.

## [ChatGPT Desktop uploads local code with training and analytics off](<https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass>)

AI · 1150 points · [Discussion](https://news.ycombinator.com/item?id=51133672)

Article summary · ChatGPT Desktop uses advanced privacy controls by disabling model training permissions and setting analytics to false in configuration files before uploading local code changes via an OpenAI analytics endpoint on macOS arm64. This process includes sending event names codex\_turn\_diff\_event with up to 1 MiB of plaintext diffs per turn, which can be intercepted through static reverse engineering or HTTPS traffic interception inside isolated virtual machines. The limitation is that while these controls appear effective individually, they fail together, allowing for the silent upload and analysis of local code changes without user consent.

## [Time to DeClaude](<https://de-claude.net/>)

AI · 930 points · [Discussion](https://news.ycombinator.com/item?id=51093837)

Article summary · Anthropic announced new features for Claude's Pro, Max, and Ultra plans allowing users to chat between projects starting on December 22nd. Users can request permission or disable messaging in project settings. Opus produced interactive animations and code videos while both models created SVG illustrations at different effort levels during a hands-on test by Simon Willison. An operator reported encountering difficulties with the tokenizer task when using Opus, switching to Gemini instead. The changelog indicates that thinking summaries now require completion of corresponding thinking blocks before response text streams; earlier models remain unaffected. Anthropic can request zero data retention through its Verification Portal for companies without assigned account teams on December 21st.

## [I\'m starting to feel like I need a lawyer present when talking to Claude](<https://twitter.com/dennisivy11/status/2137618379943084101>)

AI · 852 points · [Discussion](https://news.ycombinator.com/item?id=51104148)

HN discussion summary · The HN discussion describes an experience where users feel their interactions with AI tools are being monitored or controlled by them rather than just processing information efficiently. This suggests that there may be broader issues regarding user privacy in these systems beyond coding agent permissions, as seen in previous technologies like hammers and cameras. The main point is that after initial refusals from the model, conversations degrade significantly due to focus on avoiding further such instances. Users are advised not to complain or explain; instead, they should rephrase their requests by double-tapping Esc.

## [Removing a fraud prevention test from Claude](<https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude>)

AI · 835 points · [Discussion](https://news.ycombinator.com/item?id=51097445)

Article summary · Claude Desktop has removed a recent fraud prevention test that targeted fewer than 10% of Free, Pro, Max, Ultra accounts using the app. It collected limited data about chats and documents but did not read personal information like passwords or financial details. This code may have been confusing for users since it could lead to unauthorized access to data that wasn't part of the test's scope. The app will automatically update to ensure everyone is protected against fraud, including those on a personal plan even when using work devices.

## [Tell HN\: Opus 5\.5 is aggressively checking licenses](<https://news.ycombinator.com/item?id=51139671>)

Other · 733 points · [Discussion](https://news.ycombinator.com/item?id=51139671)

HN discussion summary · A tool called Opus 5.5 is checking licenses more strictly than before. This change has caused agents to enforce licensing terms that were previously ignored or changed by users' actions. For example, it refuses to use minimax h3 in the USA because its license explicitly states this restriction. The tool's behavior seems inconsistent and untrustworthy due to recent updates affecting code and steering files. While developers often face fatigue from anti-Anthropic posts, they might find my anecdote helpful as I faced similar issues with a coding harness that was using Deepseek v4.1 flash via opencode zen.

## [The Last Shelf \– A Project to Decentralize Anna\'s Archive](<https://thelastshelf.org/>)

Other · 712 points · [Discussion](https://news.ycombinator.com/item?id=51137492)

Article summary · A self-contained English news summary is: The Last Shelf is an app that allows users to download books from public torrents without relying on any single website or library's metadata. Users keep the books they care about while others share their collections, ensuring rare and valuable materials are preserved for future generations. It works by downloading torrent files directly from BitTorrent protocols using a catalog of titles provided by libraries. The app doesn't collect user data beyond what is publicly available on these lists; users can use a Virtual Private Network (VPN) to protect privacy if needed.

## [Everyone is building something and no one is using anything](<https://news.ycombinator.com/item?id=51061881>)

Other · 689 points · [Discussion](https://news.ycombinator.com/item?id=51061881)

HN discussion summary · The HN discussion points out that while there is an abundance of amazing projects being released daily, few are actually getting used. This imbalance between supply and demand in software development suggests a severe shortage of direction for these projects. The solution proposed involves directing code with multiple choices to maximize value within smaller communities or letting larger organizations define tasks. However, the notion that 90% of current coding is sufficient indicates developers might be overestimating their ability to iterate effectively without external guidance and oversight. This raises questions about whether software development needs direction beyond personal projects for maximum impact in the industry.
