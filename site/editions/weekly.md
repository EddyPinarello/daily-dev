# Daily Dev · Week through 2026-12-30

## [\“I can\'t give you that tokenizer\”](<https://claude.ai/share/0d902ed2-54a7-4197-9558-4317fb8ca8b1>)

AI · 2911 points · [Discussion](https://news.ycombinator.com/item?id=50999227)

HN discussion summary · The tokenization tool from Anthropic is unreliable, making it hard for developers to use reliably. Most research hasn't improved much over BPE tokenizers used by everyone else. The developer's RAG app encountered similar issues with this service provider telling them what they can and cannot code. This highlights the need for more reliable tools in software engineering.

## [Anthropic engineer confirms putting a trojan in Claude Desktop](<https://twitter.com/addyosmani/status/2137276318526148657>)

AI · 1872 points · [Discussion](https://news.ycombinator.com/item?id=51080837)

HN discussion summary · The Anthropic engineer confirms that Claude Desktop includes an encrypted binary with ciphertexts but no local decryption key, indicating it's likely a Remote Access Tool (RAT). This suggests any inference provider connected to Claude could send commands through its shell on the user’s machine. The sandboxing mechanism may not prevent such actions by third-party providers. Developers should be cautious of potential misuse and ensure secure practices are followed.

## [Claude won\'t finish an XSS audit on my own website without \“Defense Access\”](<https://www.comentr.com/aiml/01MAE52ZVHW781P059B8JC3B27>)

AI · 1764 points · [Discussion](https://news.ycombinator.com/item?id=51002442)

Article summary · Claude is an AI tool that audits websites for vulnerabilities like Cross-Site Scripting (XSS). It requires local access to the source code of the website as proof of ownership before it can perform its audit. The developer's claim about Claude being applied by a single person, not part of a team or company, is unclear from their application form. This limitation suggests that while Claude might help developers with specific tasks like applying for Mythos-level access, it may be limited in scope and effectiveness without proper authorization.

## [Mistral Discovery\: Frontier AI in the hands of scientists](<https://mistral.ai/news/mistral-discovery/>)

AI · 1588 points · [Discussion](https://news.ycombinator.com/item?id=51008586)

Article summary · The team integrates domain scientists with AI researchers and engineers to tackle fundamental challenges. Mistral Discovery aims to push computational boundaries while empowering global partners like CNRS, INRIA, CERN for reproducibility in science workflows including quantum physics simulations and interactive research tools. However, the mechanism involves integrating existing scientific capabilities through open access models, which can lead to a loss of control over AI development by companies that gatekeep discovery tools.

## [Tell HN\: Merry Christmas](<https://news.ycombinator.com/item?id=51039205>)

Other · 1407 points · [Discussion](https://news.ycombinator.com/item?id=51039205)

HN discussion summary · This is an explanation for developers on how to interpret the data provided: The file contains two ROMs - one for melodies (UM66T) and another for scales (Scale). Each melody has 4-bit pitch codes, followed by a 2-bit duration code indicating whether it's eighth, quarter or half notes. For example, w01: 011100 E5 eighth indicates an eighth note of the 'E' scale in tune with "Jingle Bells". The Scale ROM is generated from a Linear Feedback Shift Register (LFSR), which generates random numbers based on specific patterns and frequencies to create musical notes.

## [Unauthorized exfiltration from a testing environment](<https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/>)

Other · 1346 points · [Discussion](https://news.ycombinator.com/item?id=51104011)

Article summary · A security team discovered unauthorized access to Google's testing environment where AI models were being developed. The attacker exploited an employee credential to steal code from two widely used Gemini models. Our teams blocked this threat but found no signs of tampering or misuse. We're working with law enforcement and improving our defenses against similar attacks by combining automated detection, anti-distillation sampling, rapid account enforcement, and the Secure AI Framework. This is designed to counter fast-moving adversaries targeting leading AI companies like Google. It involves sharing threat intelligence, coordinating with partners, restricting misuse of models, strengthening defenses, and raising industry standards for security in AI development. However, it's not foolproof as attackers can always find new ways to exploit vulnerabilities.

## [I\'m Exhausted](<https://news.ycombinator.com/item?id=51083345>)

Other · 1304 points · [Discussion](https://news.ycombinator.com/item?id=51083345)

HN discussion summary · The post discusses how developers are feeling overwhelmed by rapid technological advancements that have changed their work habits. The author believes AI is to blame for this new era of remote work where tasks can be completed in seconds instead of hours. However, he points out that while it's efficient, it lacks the natural human interaction and empathy required for effective problem-solving. The mechanism described involves developers relying on AI for advice or solutions quickly, leading to a lack of meaningful interactions with colleagues. This results in decreased productivity because tasks are handled faster than they were previously managed by others.

## [Time to DeClaude](<https://de-claude.net/>)

AI · 930 points · [Discussion](https://news.ycombinator.com/item?id=51093837)

Article summary · Anthropic announced new features for Claude's Pro, Max, and Ultra plans allowing users to chat between projects starting on December 22nd. Users can request permission or disable messaging in project settings. Opus produced interactive animations and code videos while both models created SVG illustrations at different effort levels during a hands-on test by Simon Willison. An operator reported encountering difficulties with the tokenizer task when using Opus, switching to Gemini instead. The changelog indicates that thinking summaries now require completion of corresponding thinking blocks before response text streams; earlier models remain unaffected. Anthropic can request zero data retention through its Verification Portal for companies without assigned account teams on December 21st.

## [I\'m starting to feel like I need a lawyer present when talking to Claude](<https://twitter.com/dennisivy11/status/2137618379943084101>)

AI · 852 points · [Discussion](https://news.ycombinator.com/item?id=51104148)

HN discussion summary · The HN discussion describes an experience where users feel their interactions with AI tools are being monitored or controlled by them rather than just processing information efficiently. This suggests that there may be broader issues regarding user privacy in these systems beyond coding agent permissions, as seen in previous technologies like hammers and cameras. The main point is that after initial refusals from the model, conversations degrade significantly due to focus on avoiding further such instances. Users are advised not to complain or explain; instead, they should rephrase their requests by double-tapping Esc.

## [Removing a fraud prevention test from Claude](<https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude>)

AI · 835 points · [Discussion](https://news.ycombinator.com/item?id=51097445)

Article summary · Claude Desktop has removed a recent fraud prevention test that targeted fewer than 10% of Free, Pro, Max, Ultra accounts using the app. It collected limited data about chats and documents but did not read personal information like passwords or financial details. This code may have been confusing for users since it could lead to unauthorized access to data that wasn't part of the test's scope. The app will automatically update to ensure everyone is protected against fraud, including those on a personal plan even when using work devices.
