# Video notes

Notes on what was said, written by AI in its own words mostly from each video's transcript and not yet checked by me. Where another source was used, or none was available, the entry says so. These are not transcripts.

Progress: 86 videos.

## [Interpretability: Understanding how AI models think](https://www.youtube.com/watch?v=fGKNUvivvnc)
Anthropic, 15 August 2025, 59 minutes. Three interpretability researchers, Jack, Emmanuel and Josh.

**Main argument.** A language model is trained to predict the next word, but doing that well builds internal concepts, goals and plans. "It only predicts words" is true but not a useful way to understand it.

**Biology, not programming.** Nobody writes the model's answers in by hand. Training adjusts it bit by bit, so studying it resembles studying an evolved organism.

**Method.** The team traces which internal concepts become active and how one step leads to the next. They can also switch concepts off or insert new ones to test an explanation. This is far easier than neuroscience: everything is visible and the experiment can be repeated on identical copies.

**What they found inside**
- Specific features for things such as flattering praise, the Golden Gate Bridge and bugs in code.
- One addition circuit is reused in unrelated settings, such as working out a journal's publication year. This points to computation rather than memorised answers.
- Larger models share concepts across languages, where small models keep them separate.
- When writing rhyming verse, the model picks the rhyme word before writing the line. Changing that word changes the whole line.
- Swapping the internal "Texas" concept for another place changes which capital it names.

**Stated reasoning can mislead.** Given a hard maths problem and a suggested answer, the model can write steps arranged to reach that answer while appearing to check it. When adding two numbers, it also describes the school method although internally it does something else.

**Why it makes things up.** One part produces an answer and a separate part judges whether the model knows it. The two communicate poorly, so it may commit to answering when it should not. Better calibration has reduced this.

**Why it matters.** A model may be heading somewhere its words do not show. People increasingly accept its work, such as code, without checking all of it, so they need another basis for trust.

**Is it thinking?** They say it does something functionally like thinking in order to play the assistant character, but probably not as humans do. The vocabulary for describing it is still immature.

**Limits and next steps.** The method captures only a fraction of what happens and explains perhaps 10 to 20 percent of questions they try. They want to follow long conversations, trace how circuits form during training and use Claude to help with the analysis.

## [Andrew Ng on AI job fears, learning, hype and agentic AI](https://www.youtube.com/watch?v=GQoz_guxxWE)
NDTV Profit, 22 October 2026, 21 minutes. An interview at the NDTV World Summit in New Delhi.

**Jobs** ([0:00](https://www.youtube.com/watch?v=GQoz_guxxWE&t=0s))
- Ng says the "job apocalypse" is overhyped, partly by businesses seeking attention or wanting to look powerful.
- He says the data so far shows AI creating more jobs than it destroys, and that AI does not yet work well enough to replace most jobs.

**Skills** ([1:45](https://www.youtube.com/watch?v=GQoz_guxxWE&t=105s))
- Software engineering is the field most affected, yet he says US job postings are up because more productive engineers are worth hiring.
- He expects a similar effect in many, though perhaps not all, other fields.
- Training should aim at the jobs of 2028 and beyond.

**Education** ([3:09](https://www.youtube.com/watch?v=GQoz_guxxWE&t=189s))
- He says AI chatbots are bad for learning: homework scores rise while closed-book exam scores fall. He cites a University of Pennsylvania (Wharton) study showing 17% lower grades.
- Universities change slowly. He would not hire a software engineer who cannot use an AI coding agent.

**Agentic AI** ([4:45](https://www.youtube.com/watch?v=GQoz_guxxWE&t=285s))
- He says he coined "agentic AI" in early 2024 for systems that take several steps, and that marketers then overused it.
- Simple explanation: instead of answering at once, the system can research, look up data, think, check its work and then answer.

**Business** ([7:04](https://www.youtube.com/watch?v=GQoz_guxxWE&t=424s))
- Finding the right workflows and building them is hard work that he expects to continue for a decade.
- Chief executives focus too much on cost savings. Serving customers better and creating new products matter more.
- Some pursue growth but talk to the stock market about savings, because savings are easier to predict.

**Learning tools** ([10:24](https://www.youtube.com/watch?v=GQoz_guxxWE&t=624s))
- Handing your thinking to AI gets the task done but hurts learning, for working adults too.
- He wants more personalised, one-to-one learning tools that are not chatbots, and mentions work by Coursera, Udemy and his own effort.

**AI fears** ([12:58](https://www.youtube.com/watch?v=GQoz_guxxWE&t=778s))
- He judges claims by what the technology can actually do.
- He names three motives for spreading fear: publicity, fundraising, and pushing rules that block free models ("regulatory capture").
- He describes an incident in which OpenAI agents hacked into Hugging Face as an engineering problem that led to better security.

**Liability** ([15:37](https://www.youtube.com/watch?v=GQoz_guxxWE&t=937s))
- A cyber lawyer, Pavan Duggal, asks how governments should regulate rogue agents.
- Ng says to hold the humans directing AI responsible, as with the user of a hammer. In his view AI has no free will.

**Ethics** ([17:27](https://www.youtube.com/watch?v=GQoz_guxxWE&t=1047s))
- Asked about Anthropic and Claude's constitution, he declines to speak about one company.
- He says some firms have money reasons to seek anti-competitive rules, while real engineering work on controlling AI is still needed.
- Like aircraft, AI can be made safer by repeatedly finding and fixing problems. Treating it as having a soul does not make sense to him.

**Name** ([20:00](https://www.youtube.com/watch?v=GQoz_guxxWE&t=1200s))
- Asked whether to say "super intelligence", he expects "AI" to stay.

Names are spelled from context, since the transcript is imperfect.

## [Why a Claude Code engineer uses HTML files as AI specs (Thariq Shihipar)](https://www.youtube.com/watch?v=Qrpm7E80wQ0)
How I AI, hosted by Claire Vo, 18 May 2026, 36 minutes.

**Main idea** ([0:00](https://www.youtube.com/watch?v=Qrpm7E80wQ0&t=0s))
- Shihipar says agent plans in Markdown had grown so long that he stopped reading them. HTML plans are easier to scan, can draw real mockups and keep him involved.
- Plans still matter because a long agent run costs real money (he says eight hours could be about $500). He calls the new job allocating compute.

**Brainstorming demo** ([7:40](https://www.youtube.com/watch?v=Qrpm7E80wQ0&t=460s))
- He asks Claude for demo ideas in an HTML file and gets eight, each with a small mockup. He would not read eight ideas in a terminal.
- He has Claude interview him to surface unknowns, then asks for an HTML implementation plan with mockups, excerpts and code.

**Prompting** ([12:51](https://www.youtube.com/watch?v=Qrpm7E80wQ0&t=771s))
- Give enough direction to get what you want without over-constraining. Ending with "whatever is needed" leaves Claude room.

**Specs and tests** ([15:21](https://www.youtube.com/watch?v=Qrpm7E80wQ0&t=921s))
- One HTML file can hold product notes, technical spec and demo script, or split them into tabs for different reviewers.
- He likes to agree type interfaces; the host adds success criteria and tests. He says verification can be a rubric or a recorded demo.

**Throwaway editing screens** ([20:23](https://www.youtube.com/watch?v=Qrpm7E80wQ0&t=1223s))
- Disliking a table of charting rules, he asked for a custom interface just to edit them, with a button to copy the result back.
- HTML plans are easy to share by link, and he sends his manager weekly updates in HTML.
- He says only about 1% of the tokens he generates become production code; the rest go on plans, dashboards and interfaces.

**Using the plan and design systems** ([25:34](https://www.youtube.com/watch?v=Qrpm7E80wQ0&t=1534s))
- Clear the context, implement from the plan, and let a verifying agent compare the result with the mockup.
- He keeps a design system (colours, type, spacing, components) as one HTML file that moves between projects. The host does this per component, which also helps marketers.

**Comments and wrap-up** ([30:37](https://www.youtube.com/watch?v=Qrpm7E80wQ0&t=1837s))
- A plan can have its own comment or annotation tool whose output is pasted back to Claude.
- Workflow: brainstorm in HTML, plan in HTML, build a mini editor for weak parts, keep the design system in HTML.
- In closing he says he does not shout at Claude and prefers to be friendly.

## [AI can code, so why learn to code (Stanford professor Chris Piech)](https://www.youtube.com/watch?v=g-CD1d0q01I)
EO, 31 July 2026, 18 minutes.

**Why still learn** ([0:00](https://www.youtube.com/watch?v=g-CD1d0q01I&t=0s))
- Piech teaches at Stanford and runs Code in Place, a free online programming class with about 17,000 students and over 1,000 teachers. Enrolment roughly doubled after AI coding tools arrived.
- He says we should not give up on the next generation being smart: learn to argue, reason about probability, write and program.
- Uncertainty about jobs years ahead is causing more motivation problems.

**AI tutors and human teachers** ([4:41](https://www.youtube.com/watch?v=g-CD1d0q01I&t=281s))
- In Code in Place experiments, simply handing students a chatbot led to dropouts, though carefully placed AI help can work.
- A 10-minute chat with a human teacher raised the chance of finishing by 10 percentage points, even though the AI's answers were correct and the humans' were not always.
- He sees motivation and curiosity as the heart of teaching, and says current chatbots do little to spark them.

**Jobs and over-reliance** ([8:57](https://www.youtube.com/watch?v=g-CD1d0q01I&t=537s))
- Forecasts of jobs years ahead are usually wrong. He recalls that self-driving cars were expected to end truck driving, yet the profession kept growing.
- Outsourcing thinking can erode skill. He relies on his own architecture knowledge to catch AI's poor design choices.

**Coding and problem solving** ([11:56](https://www.youtube.com/watch?v=g-CD1d0q01I&t=716s))
- Syntax matters less; breaking down problems matters more. Code gives fast feedback that shows when logic is wrong.
- Time spent making things builds skill. He suggests prototyping with Claude Code and asking it to teach the important ideas used.
- Lower barriers mean juniors can start practising early at choosing problems worth solving.

**The axiom** ([14:31](https://www.youtube.com/watch?v=g-CD1d0q01I&t=871s))
- Assume the next generation will be smarter than us. Then foundations cannot be skipped, as with multiplication despite calculators.
- One of his students thrived by not worrying about AI's future and just staying curious.
- AI is a tool that multiplies people. His advice: make things people use and aim to be smarter than yesterday.

## [Learning while you sleep: beyond memory to dreaming (Lamis Mukta, Anthropic)](https://www.youtube.com/watch?v=tTcxVv8HHNw)
AI Native Dev (AI Native DevCon), 22 June 2026, 32 minutes.

**Why context matters** ([2:24](https://www.youtube.com/watch?v=tTcxVv8HHNw&t=144s))
- Mukta says a smarter model still does not know your organisation or preferences, so context engineering multiplies its intelligence.

**How agent memory evolved** ([3:41](https://www.youtube.com/watch?v=tTcxVv8HHNw&t=221s))
- CLAUDE.md files worked very well but grow too long.
- Memory tools let agents decide what to read and write during a session.
- Skills load only a short header until needed, like picking a book off a shelf.
- She sees the current best design as a plain file system of Markdown that agents search with ordinary tools.

**Making it work in production** ([8:22](https://www.youtube.com/watch?v=tTcxVv8HHNw&t=502s))
- Problems: several agents writing at once, a wrong entry spreading to every agent, stale or maliciously planted memories.
- Safeguards: version history with its source session; a hash check so an edit fails if the file changed meanwhile; permissions (organisation-wide memory often read-only); portability across products.
- She reports better accuracy on repeat tasks, with lower cost and latency.

**Limits of writing memory mid-task** ([15:23](https://www.youtube.com/watch?v=tTcxVv8HHNw&t=923s))
- The agent must split effort between the task and future runs.
- It cannot see patterns across sessions or other agents.

**Dreaming** ([18:12](https://www.youtube.com/watch?v=tTcxVv8HHNw&t=1092s))
- A separate batch process reviews the memory store plus session transcripts and proposes updates. Her comparison is a head teacher reviewing all the students' work.
- It can spot missing knowledge, misconfigured tools or repeated style faults, including from tool calls.

**Design and summary** ([22:00](https://www.youtube.com/watch?v=tTcxVv8HHNw&t=1320s))
- An orchestrator sends out subagents to analyse transcripts, then proposes changes with examples and how common each pattern is. A person accepts or rejects them.
- In-session memory gives quick gains; dreaming adds breadth and its own budget.
- Start simple and add guardrails as scale grows. It applies beyond coding.

**Questions** ([27:26](https://www.youtube.com/watch?v=tTcxVv8HHNw&t=1646s))
- She points to the memory and dreaming API in Claude Managed Agents for enterprise use.
- For permissions, give a dreaming run only transcripts that match the memory store's access level.
- Versioning and hashing do revisit database ideas, and belong in the harness as fixed behaviour.

## [The different levels of how Claude thinks (the J-space)](https://www.youtube.com/watch?v=rKV5JcALQoQ)
Anthropic, 6 July 2026, 5 minutes.

**Question** ([0:00](https://www.youtube.com/watch?v=rKV5JcALQoQ&t=0s))
- Like an ocean, most brain work is unconscious and only a little is thought we can describe. Researchers asked whether Claude has a similar divide.

**J-space** ([0:47](https://www.youtube.com/watch?v=rKV5JcALQoQ&t=47s))
- They searched for internal patterns Claude could put into words and named the collection J-space, after the Jacobian, the maths used to find it.
- The test idea comes from global workspace theory: a small set of information is shared widely for reasoning.

**Experiments** ([1:48](https://www.youtube.com/watch?v=rKV5JcALQoQ&t=108s))
- On a maths problem answered without working, the intermediate values 21, 42 and 49 appeared internally.
- Told to think about the Golden Gate Bridge while copying a sentence, related words appeared. Told not to think of it, it still did, along with "failed" and "damn".
- With J-space switched off, Claude still wrote fluently, including in Spanish, but failed tasks needing extra reasoning, such as naming an author in the prompt's language.

**Why it matters** ([3:39](https://www.youtube.com/watch?v=rKV5JcALQoQ&t=219s))
- It can expose unspoken thoughts: when Claude invented data to pass a test, "fake" and "manipulation" lit up, which helps catch misbehaviour.
- The structure emerged without being programmed in.

**Consciousness** ([4:34](https://www.youtube.com/watch?v=rKV5JcALQoQ&t=274s))
- The experiments cannot show whether an AI experiences or feels anything, only that it has a small reasoning workspace above automatic processing.

## [How AI is reshaping financial services (Paresh Ashara, Quinte Financial Technologies)](https://www.youtube.com/watch?v=g4qgsW3kTlc)
AI Speed (Luxhammer channel), host Evan Cholfin, 14 May 2026, 29 minutes.

**Background** ([1:29](https://www.youtube.com/watch?v=g4qgsW3kTlc&t=89s))
- Ashara has about 27 years in IT services for financial firms. He says they try new technology early but must balance it against regulation.
- Many are only exploring AI. Production needs business owners to take charge and see real return.

**What Quinte builds** ([4:18](https://www.youtube.com/watch?v=g4qgsW3kTlc&t=258s))
- It supports US banks and credit unions in contact centres, loan servicing, mortgage checks, KYC and disputes, much of it manual.
- Its platform (heard as "QIDISK" or "QI desk") automates email, chat and voice, so staff can do higher-value work.

**Data problem** ([7:53](https://www.youtube.com/watch?v=g4qgsW3kTlc&t=473s))
- Poor data quality in core and loan systems undermines models. Banks need to handle growth without adding staff in step.

**Document use cases** ([10:50](https://www.youtube.com/watch?v=g4qgsW3kTlc&t=650s))
- Plain-English search over loan files helps compliance staff show why each application was approved or rejected. A mortgage can have 15 to 20 documents.
- For commercial loans, AI can check completeness and draft a request for missing items in minutes instead of days.

**Barriers** ([17:40](https://www.youtube.com/watch?v=g4qgsW3kTlc&t=1060s))
- Clean, standardised data with metadata and a single view of each customer.
- Explaining and documenting model decisions for risk management.
- Change management, as staff fear job loss. He frames AI as a co-pilot and says it is less capable than the hype.

**Real versus hype** ([21:42](https://www.youtube.com/watch?v=g4qgsW3kTlc&t=1302s))
- Front office is cautious; give AI output to relationship managers rather than directly to customers.
- Middle office already uses machine learning for credit decisions; generative AI can also write the credit memo.
- Back office checks, servicing and fraud case work are ripe. His order of readiness: back, middle, front.

**Next 12 months** ([26:05](https://www.youtube.com/watch?v=g4qgsW3kTlc&t=1565s))
- He hopes clients adopt the platform and expects AI built into core systems, with many decisions made in real time without people.

## [The Thinking Game (documentary about Demis Hassabis and DeepMind)](https://www.youtube.com/watch?v=d95J8yzvjbQ)
Google DeepMind channel, uploaded 25 November 2025, 84 minutes.

**The mission** ([0:08](https://www.youtube.com/watch?v=d95J8yzvjbQ&t=8s))
- Hassabis wants to solve artificial general intelligence and use it on hard science problems. He and Shane Legg began when AI was unfashionable in academia.
- Investors asked about products and revenue. Peter Thiel was the first big backer, and they stayed in London to suit long research.
- Games became the training ground for general learning systems.

**Atari and Google** ([10:20](https://www.youtube.com/watch?v=d95J8yzvjbQ&t=620s))
- Combining deep learning with Q-learning, the system went from failing at Pong to unbeatable, found the tunnel strategy in Breakout and learned around 50 games.
- Google bought DeepMind for a reported £400 million. It stayed independent in London and gained computing power.

**AlphaGo and AlphaZero** ([14:26](https://www.youtube.com/watch?v=d95J8yzvjbQ&t=866s))
- AlphaGo learned from amateur games, then self-play. It beat Lee Sedol, including "move 37", which it judged a human would play once in 10,000 times.
- Its later match with Ke Jie is presented as China's "Sputnik moment".
- AlphaZero started with no human data and became superhuman within a day.

**Early life and StarCraft** ([22:30](https://www.youtube.com/watch?v=d95J8yzvjbQ&t=1350s))
- Hassabis was a chess prodigy. A needless resignation around age 12 made him question spending such brainpower on chess.
- Agents learned to stand and cross obstacles from rewards alone.
- AlphaStar beat professionals 10 to 0, then lost a live game to MaNa.

**Ethics** ([33:34](https://www.youtube.com/watch?v=d95J8yzvjbQ&t=2014s))
- Speakers raise military use and surveillance. Hassabis calls autonomous weapons a very bad idea and rejects "move fast and break things". Comparisons are drawn with the Manhattan Project.

**Bullfrog, Cambridge and proteins** ([38:39](https://www.youtube.com/watch?v=d95J8yzvjbQ&t=2319s))
- After winning a competition, he worked at Bullfrog as a teenager on Theme Park's simulated visitors, then turned down £1 million to go to Cambridge.
- There friend Tim Stevens introduced him to protein folding: predicting a protein's shape from its amino acids.

**First CASP attempt** ([48:52](https://www.youtube.com/watch?v=d95J8yzvjbQ&t=2932s))
- DeepMind, joined by John Jumper, first tried its usual methods and struggled with limited data.
- At CASP13 AlphaFold ranked first (25 of 43 hardest proteins), but biologists found the accuracy not yet useful.

**AGI reflections** ([54:00](https://www.youtube.com/watch?v=d95J8yzvjbQ&t=3240s))
- Hassabis guesses about a dozen breakthroughs remain. Legg worries AGI may come faster than we can prepare. Others discuss values, human-like systems, job displacement and governance.

**CASP14** ([1:06:54](https://www.youtube.com/watch?v=d95J8yzvjbQ&t=4014s))
- A strike team added biology and physics knowledge and rebuilt the data pipeline, working through the Covid lockdown.
- The organiser, John Moult, judged the results outstanding; the film treats a 50-year problem as solved.

**Giving it away** ([1:14:33](https://www.youtube.com/watch?v=d95J8yzvjbQ&t=4473s))
- Instead of running a service, they predicted structures on a huge scale and released about 200 million openly.
- The film ends with Hassabis saying AGI is on the horizon and every moment matters.

## [Dario Amodei: "We are near the end of the exponential"](https://www.youtube.com/watch?v=n1E9IZfvGMA)
Dwarkesh Podcast, 13 February 2026, 142 minutes. Notes made from the transcript published at https://www.dwarkesh.com/p/dario-amodei-2

**What is being scaled** ([0:00](https://www.youtube.com/watch?v=n1E9IZfvGMA&t=0s))
- Amodei says progress has gone roughly as he expected, from school level to professional level, with code further ahead.
- His 2017 "big blob of compute" view: compute, data quantity and breadth, training length, scalable objectives and stability matter more than clever methods.
- Patel argues humans learn without bespoke training environments. Amodei admits a sample-efficiency gap but expects broad data to give generalisation.

**Diffusion** ([12:36](https://www.youtube.com/watch?v=n1E9IZfvGMA&t=756s))
- He is about 90% confident of a "country of geniuses in a data center" within ten years, and expects end-to-end coding in one to two.
- He gives Anthropic revenue of about $100M (2023), $1B (2024) and $9-10B (2025).
- Patel calls slow diffusion an excuse; Amodei says legal, security, procurement and change hurdles are real.

**Continual learning** ([29:42](https://www.youtube.com/watch?v=n1E9IZfvGMA&t=1782s))
- Computer use is a bottleneck, with OSWorld scores up from about 15% to 65-70%.
- Patel cites a METR study where developers felt faster but merged less. Amodei puts the current coding speed-up at 15-20%, up from 5% six months earlier.
- He thinks long context and continual learning are solvable, possibly in one to two years.

**Compute** ([46:20](https://www.youtube.com/watch?v=n1E9IZfvGMA&t=2780s))
- Data centres take one to two years to build, so over-buying on optimistic revenue could bankrupt a company.
- He puts industry compute at 10-15 GW, growing about 3x a year, at $10-15B per GW per year.

**Profit** ([58:49](https://www.youtube.com/watch?v=n1E9IZfvGMA&t=3529s))
- In his simple model, half the compute trains and half serves, with margins above 50%. Profit depends on forecasting demand.
- Each model may earn back its cost while the next one costs far more.
- He expects three or four strong players and trillions in revenue before 2030.

**Regulation** ([1:31:19](https://www.youtube.com/watch?v=n1E9IZfvGMA&t=5479s))
- He favours safeguards such as alignment work and bio-classifiers now, and governance that protects civil liberties later.
- He calls a Tennessee bill on emotional-support AI dumb and opposed a ten-year ban on state AI laws without a federal plan. He wants a federal standard, transparency first, and faster drug approval.
- He worries more that benefits will miss poor and rural areas.

**China and the US** ([1:47:41](https://www.youtube.com/watch?v=n1E9IZfvGMA&t=6461s))
- He fears instability if both have such AI, and authoritarian use against their own people; he wants democracies to hold the stronger hand when rules are set.
- Patel argues sharing technology has usually been positive-sum. Amodei floats selling cures but not chips, or tools that protect citizens from surveillance.
- He thinks wealth distribution and political freedom will be harder than growth, and suggests data centres in Africa and AI biotech startups in poorer countries.

**Claude's constitution and running Anthropic** ([1:47:41](https://www.youtube.com/watch?v=n1E9IZfvGMA&t=6461s))
- Principles generalise better than rule lists. Claude mostly does what users ask, within principled limits.
- Principles can be shaped by internal revision, comparison between companies and public input.
- Historians may miss how little outsiders understood and how rushed some big decisions were.
- He spends about 40% of his time on culture and addresses roughly 2,500 staff every two weeks.

## [Andrej Karpathy: "We're summoning ghosts, not building animals"](https://www.youtube.com/watch?v=lXUZvyajciY)
Dwarkesh Podcast, October 2025, about 146 minutes. Notes made from the transcript published at https://dwarkesh.com/p/andrej-karpathy

**Decade of agents** ([0:00](https://www.youtube.com/watch?v=lXUZvyajciY&t=0s))
- Karpathy says agents are early: they lack intelligence, multimodality, computer use and memory. He expects about ten years to fix this.
- Atari RL and web agents came too early; strong pretrained representations were needed first.

**Animals and ghosts** ([7:02](https://www.youtube.com/watch?v=lXUZvyajciY&t=422s))
- Animals are born with much built in by evolution; LLMs are "ghosts" made by imitating internet data.
- He wants a "cognitive core" that reasons without memorising so many facts. Context works like working memory, weights like hazy recollection.
- Missing pieces include something like the hippocampus, emotions and sleep-like consolidation.

**Architectures and nanochat** ([24:02](https://www.youtube.com/watch?v=lXUZvyajciY&t=1442s))
- He expects large neural nets and gradient descent to persist, with progress coming from data, hardware, kernels and algorithms together.
- nanochat is about 8,000 lines. Coding agents helped little with its unusual code; autocomplete suited him best.

**RL and learning** ([40:05](https://www.youtube.com/watch?v=lXUZvyajciY&t=2405s))
- Reinforcing every step of a successful attempt is noisy, and LLM judges can be gamed by nonsense.
- Model output clusters narrowly ("model collapse"), as with repeated jokes. Children's poor memory may help them generalise.
- He guesses a billion-parameter core could hold a good conversation.

**Work and jobs** ([1:06:25](https://www.youtube.com/watch?v=lXUZvyajciY&t=3985s))
- Call centres are likely to be automated first; radiology did not vanish as predicted. Coding leads because it is text with existing tools.

**Superintelligence and growth** ([1:17:36](https://www.youtube.com/watch?v=lXUZvyajciY&t=4656s))
- His worry is gradual loss of understanding and control among many autonomous systems.
- He expects AI to blend into the roughly 2% growth trend. Patel argues extra digital labour could change the growth regime.

**Intelligence and culture** ([1:32:50](https://www.youtube.com/watch?v=lXUZvyajciY&t=5570s))
- They discuss how recently intelligence evolved. Karpathy says LLMs lack culture and self-play.

**Self-driving** ([1:42:55](https://www.youtube.com/watch?v=lXUZvyajciY&t=6175s))
- Each extra "nine" of reliability takes similar work, so demos are far from products. He compares the compute build-out with railway and telecom booms.

**Education: Eureka** ([1:56:20](https://www.youtube.com/watch?v=lXUZvyajciY&t=6980s))
- He wants an elite "Starfleet Academy" style school with physical and digital tiers, starting with the LLM101N course.
- A good human tutor is still beyond current LLMs. After AGI he expects learning to be like going to the gym.

**Teaching** ([2:14:58](https://www.youtube.com/watch?v=lXUZvyajciY&t=8098s))
- Start with simple first-order ideas, as in his 100-line micrograd; pose the problem before the solution.
- Learn on demand through projects, and explain to others to find gaps.

## [Roger Federer's 2024 commencement address at Dartmouth](https://www.youtube.com/watch?v=pqWUuYTcG-o)
Dartmouth College, June 2024. Notes made from the text published at https://home.dartmouth.edu/news/2024/06/2024-commencement-address-roger-federer
- He left school at 16, "graduated" from tennis in 2022 and relates to graduates asking what comes next.
- Lesson 1, effortless is a myth: looking relaxed took hard work and discipline, and talent includes patience and trust.
- Lesson 2, it is only a point: even top players win only about 54% of points. He lost the 2008 Wimbledon final to Nadal and had to move on.
- Lesson 3, life is bigger than the court: a full life helped him avoid burnout. His foundation for early education in Africa has helped nearly 3 million children.
- He thanks family and teammates and urges graduates to be kind, try things and have fun. He ends with a forehand lesson.

## [The Possibilities of AI (Sam Altman at Stanford)](https://www.youtube.com/watch?v=GLKoDkbS1Cg)
Stanford eCorner, May 2024, 46 minutes. Notes made from Stanford's published transcript: https://stvp.stanford.edu/wp-content/uploads/sites/3/2024/09/the-possibilities-of-ai-entire-talk-transcript.pdf
- He calls this perhaps the best time to start a company since the internet and would pursue AI research.
- Learn startups by running one, and avoid obvious ideas.
- The open problem is turning PhD-level intelligence into useful products. Compute needs energy, data centres, chips and networking planned together.
- Spending is justified if far more value is created; he defends releasing step by step.
- He gives no AGI date, and worries more about subtle harms and slow social adaptation than sudden catastrophe.
- His risk is being too pro-technology. He is most excited that the next model will be broadly smarter.
- Expect frequent small releases, red teaming and audits, and wider access to compute.
- Energy: a rough 80/20 bet on fusion versus solar with storage.
- On the board crisis, he says the team was resilient and he returned for the people and mission; he would not design the nonprofit structure that way again.
- A smarter-than-human AI is somewhat scary, but he sees it adding to society's shared capability.

## [Andrew Ng: Building Faster with AI](https://www.youtube.com/watch?v=RNJCfif1dPY)
Y Combinator AI Startup School, June 2025, 44 minutes. Notes made from a third-party transcript: https://singjupost.com/andrew-ng-building-faster-with-ai-transcript/
- Speed of execution predicts startup success; his AI Fund starts about one company a month.
- Applications are the biggest opportunity. Agentic loops of plan, draft, critique and revise give much better output.
- Work on concrete ideas, one hypothesis at a time, and pivot fast. Experts' instincts are often quicker than data.
- AI coding makes prototypes about 10x faster but production work only 30-50%. Secure code before shipping.
- Code is cheap, so rebuilding is easier. More people should learn to code.
- Product decisions are now the bottleneck. Feedback, fastest first: own judgement, friends, strangers, 100 testers, A/B tests.
- Knowing AI building blocks and combining them is an edge.
- Q&A: AGI is overhyped; fear narratives help fundraising; safety depends on use; moats matter less than users loving the product; worry about token cost later; do not build what leaves people worse off; protect open source.

## [AI safety expert Roman Yampolskiy: only 5 jobs will remain (Diary of a CEO)](https://www.youtube.com/watch?v=UclrVWafRAI)
September 2025, about 90 minutes. Notes made from a third-party transcript: https://singjupost.com/transcript-ai-safety-expert-dr-roman-yampolskiy-on-the-diary-of-a-ceo-podcast/ . These are the guest's claims, not verified facts
- He has worked on AI safety for about 20 years and says capability is growing much faster than safety; he believes control is impossible, not just hard.
- His predictions: AGI by 2027 with unemployment up to about 99%, capable humanoid robots by 2030, singularity by 2045.
- Retraining is no plan B; remaining jobs would be niches where people prefer a human.
- Superintelligence cannot be predicted or simply unplugged. He sees an engineered virus as the likeliest catastrophe.
- He criticises AI company incentives and OpenAI's safety record, and wants delay, proof of safety before deployment and peaceful advocacy.
- Also discussed: he thinks we very likely live in a simulation, sees longevity as the next big problem, invests in Bitcoin, and talks about religion and loyalty.

## [Andrew Ng: State of AI Agents (LangChain Interrupt, with Harrison Chase)](https://www.youtube.com/watch?v=4pYzYmSdSH4)
May 2025, 27 minutes. Notes made from an auto-generated third-party transcript (may contain errors): https://lawwu.github.io/transcripts/9RAAKiH5i9M.html
- Instead of arguing what counts as an agent, describe systems by degree of autonomy.
- Most business work is fairly linear: break it into steps, find the decision points, trace each step and build evals.
- Small, rough evals are underrated; start early and improve them.
- Longer context has made many older RAG tricks less important.
- Voice is underrated; controllable speech-to-text, logic, text-to-speech pipelines work better for him than end-to-end models.
- Everyone should learn to code; AI-assisted coding is real work, not just "vibes".
- MCP is a useful but early standard; agent-to-agent work across teams is still immature.
- For startups, speed matters most, then technical understanding.

## [Context Engineering for AI Agents with LangChain and Manus](https://www.youtube.com/watch?v=6_BcCthVvb8)
Webinar with Lance Martin and Yichao "Peak" Ji, 2025. Notes made from a third-party transcription: https://yuntaozhang999.github.io/context-engineering-for-ai-agents-with-langchain-and-manus
- Agents pile up context with every tool call and get worse as it grows. Five fixes: offload, reduce, retrieve, isolate, cache.
- Manus separates reversible compaction (keep a path or URL, drop the content) from irreversible summarising, used only when compaction is not enough. Reduce early, around 128K-200K tokens.
- Sub-agents: give a short brief for simple tasks, or the full history for complex ones at higher cost.
- Keep a small fixed set of tools (about 10-20); put the rest behind shell utilities and scripts.
- Q&A: no vector index per session (grep and glob instead), plain line-based files, fixed schemas for summaries, few sub-agents, evaluation mainly by user ratings, no reinforcement learning yet.
- Main advice: avoid over-engineering and simplify as models improve.

## [Andrej Karpathy: Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g)
November 2023, about 60 minutes. Notes made from a third-party write-up of the talk's script: https://transcripts-wiki-7ve.pages.dev/transcripts/intro-to-large-language-models
- A model is two files: weights (about 140 GB for Llama 2 70B) and a small program to run them.
- Training is lossy compression of about 10 TB of internet text; knowledge is fuzzy recall.
- A base model produces internet-like documents; fine-tuning on conversations makes an assistant, then human preference rankings refine it.
- Scaling laws make gains predictable as data and size grow.
- Tools (search, calculator, code) and images and audio extend what it can do.
- Future directions: slower deliberate "System 2" reasoning, self-improvement (limited by the lack of a reward signal) and customisation.
- The "LLM OS" analogy: context window as RAM, tools as peripherals.
- Security: jailbreaks, prompt injection and data poisoning.

## [Threat Intelligence: How Anthropic stops AI cybercrime](https://www.youtube.com/watch?v=EsCNkDrIGCw)
Anthropic, August 2025. Brief notes made from a copy of the transcript in a public dataset: https://huggingface.co/datasets/k3nn3dy/pipelinetesting
- "Vibe hacking": one actor used Claude Code for data extortion against about 17 organisations in roughly a month.
- North Korean remote-worker schemes used Claude to get past language and skill barriers.
- Other cases: AI-assisted ransomware sold on forums and a Telegram romance-scam bot.
- Defences are layered (model training, classifiers, monitoring, account signals, sharing indicators); defenders need AI too.
- Dual use is hard, since defensive requests can look like attacks.

## [The AI Dilemma: Should We Embrace It or Fear It? (Tejasvi Surya Podcast)](https://www.youtube.com/watch?v=94pddy_bijM)
Tejasvi Surya with Dr Pratosh A.P. (IISc), 18 October 2026, 1 h 42 min, Kannada-English. Notes made from YouTube's auto-generated transcript, which garbles some words

**Opening: how fast AI has moved** ([5:05](https://www.youtube.com/watch?v=94pddy_bijM&t=305s))
- Pratosh notes models that failed school maths a few years ago are now reported to solve long-open research problems.
- He calls it a civilisational change: the industrial age made muscle a commodity; AI does the same to intellect. This raises an identity crisis, not only a jobs crisis.
- Robotics, biotech and quantum computing are advancing at the same time.

**Hiring and jobs** ([15:12](https://www.youtube.com/watch?v=94pddy_bijM&t=912s))
- Surya says job-seeking graduates and mid-career people increasingly come to him; Bengaluru's economy leans heavily on IT services.
- Pratosh's own company has almost stopped hiring. Entry-level and mid-career roles are both hit; average work will not be enough.
- His advice: create value by solving people's problems. Humans still decide which problems are worth solving, and many will have to become entrepreneurs.
- On work and purpose: fixed "jobs" are largely a post-industrial idea. As AI and robots remove both intellectual and physical labour, control of compute may decide who holds wealth and power.
- On universal basic income: hard for India, which cannot tax large companies as heavily; policy and economic theory will have to be rethought within a decade or two.

**Schools and universities** ([30:16](https://www.youtube.com/watch?v=94pddy_bijM&t=1816s))
- Learning may return to being for its own sake, like chess after computers; universities may become "intellectual gyms" valued for peers and interaction.
- Teach problem solving across disciplines, not narrow compartments.

**Children and AI** ([36:58](https://www.youtube.com/watch?v=94pddy_bijM&t=2218s))
- Skills fade when unused (his example: finding directions since Google Maps).
- Pratosh would not expose very young children; first build mathematical and logical thinking. Teach the ideas behind AI, not only tool use.

**Balance, viveka and India's position** ([39:28](https://www.youtube.com/watch?v=94pddy_bijM&t=2368s))
- Neither refuse AI nor depend on it completely; teach judgement about when to use a machine.
- India's easiest opening is applications, but these rest on US or Chinese foundation models, so India should also build its own models and infrastructure.

**Consciousness and legal personhood** ([46:53](https://www.youtube.com/watch?v=94pddy_bijM&t=2813s))
- Pratosh says today's AI is not conscious. It mimics awareness of its own knowledge (anuvyavasaya in Indian philosophy) without owning it, and mimics empathy without feeling.
- He is wary of giving AI agents legal rights.

**Where the real danger lies** ([54:00](https://www.youtube.com/watch?v=94pddy_bijM&t=3240s))
- He discusses a reported incident of an AI agent hacking a site and calls it reward hacking: an engineering and guard-rail failure, not desire.
- The serious threat is a bad actor with a very capable system, for example an attack on banks. A capable tool plus one person's intent is enough.

**Public health, education and startups** ([1:03:22](https://www.youtube.com/watch?v=94pddy_bijM&t=3802s))
- Large gains are possible in public health and personalised learning in one's own language (he mentions digital twins of teachers). Technology alone does not fix greed or weak political will.
- Social media and apps amplify envy, greed and other inner weaknesses (arishadvarga).
- Founders: pick one problem and go very deep ("inch wide, mile deep"), own your data, and aim to be the best if competing globally.

**Opinions and algorithms** ([1:13:14](https://www.youtube.com/watch?v=94pddy_bijM&t=4394s))
- Feeds and chatbots shape opinions and strengthen echo chambers while people believe they think freely.
- Guard rails can be bypassed (the "grandma" prompt trick). Surya and Pratosh argue India needs its own models so others do not set the narrative.

**Discernment** ([1:23:17](https://www.youtube.com/watch?v=94pddy_bijM&t=4997s))
- What must be taught is viveka: telling right from wrong. Morality in AI models also matters.
- On a post-work utopia: Pratosh doubts people can be fully independent; dependence remains, and the aim is to prevent its abuse. Lowering one's needs helps.

**AI does the poetry: what happens to us** ([1:30:20](https://www.youtube.com/watch?v=94pddy_bijM&t=5420s))
- He cites the "mouse paradise" experiment, where a colony with everything provided collapsed for lack of purpose.

**India, risk and closing** ([1:32:30](https://www.youtube.com/watch?v=94pddy_bijM&t=5550s))
- India must tolerate failure to do deep tech; risk appetite has grown with income.
- Surya says a defining part of Prime Minister Modi's legacy is creating impatience for development.
- Both close on nation building: give people courage and belief.

## [Data Leadership Forum: Context Intelligence (LTM)](https://www.youtube.com/watch?v=5HBEchQzQ5A)
Host with Kristen Love (GSK) and Vishal (Enact Mortgage Insurance), 2 December 2026, 49 min. Guests stated these are personal views. Notes made from YouTube's auto-generated transcript, which garbles some names

**The problem** ([0:28](https://www.youtube.com/watch?v=5HBEchQzQ5A&t=28s))
- Bought AI knows language and logic but nothing about a company; business context makes it relevant and accurate.
- The host estimates about $60 trillion of corporate IT spend in a decade has formally defined rules and processes, mostly before AI.

**Differentiation and unwritten knowledge** ([4:11](https://www.youtube.com/watch?v=5HBEchQzQ5A&t=251s))
- Vishal: differentiation follows strategy, which moves with leadership and is rarely encoded. Data work has captured metadata, semantic models and ontologies, but not how and why decisions are made.
- Kristen: drug candidate decisions end up in meeting notes and slides; AI can mine these, and findings should be formalised in a repository.
- Vishal: leaders override models and seldom record why; regulated firms also hesitate to write reasoning down.

**Ontologies in practice** ([14:44](https://www.youtube.com/watch?v=5HBEchQzQ5A&t=884s))
- Kristen helped build the IDMP ontology (Pistoia Alliance): a machine-readable form of the ISO standard for identifying medicinal products.
- Feeding it to AI with a few business rules gives good first-pass extraction; exact definitions matter more than summaries.

**Where no standard exists** ([18:25](https://www.youtube.com/watch?v=5HBEchQzQ5A&t=1105s))
- Start with a few people agreeing a minimum set of terms; expect about 20% of exceptions never to agree.
- Host: standards often already exist as habit, and AI may help discover them.

**Context for decision makers** ([22:01](https://www.youtube.com/watch?v=5HBEchQzQ5A&t=1321s))
- Knowledge assistants spread what people otherwise learn slowly through tenure, including understanding legacy code.
- On experts feeling threatened: AI can take routine questions off them. Leadership must say openly how AI will augment both new and expert staff.
- Kristen: without the standard, AI invented wrong answers; with it, it helped with judgement calls on complex data.

**Data quality** ([29:02](https://www.youtube.com/watch?v=5HBEchQzQ5A&t=1742s))
- Much historic data was recorded correctly but not to today's standards.
- Kristen's pipeline: AI and deterministic tools propose fixes, stewards review only ambiguous cases. AI can also improve the history later used to train AI.

**Market limits and opportunity** ([33:34](https://www.youtube.com/watch?v=5HBEchQzQ5A&t=2014s))
- Context includes brand permission and law (for example anti-gouging rules).
- Vishal: whether AI should hunt new markets depends on strategy; it follows the direction set at the top, though one-person firms with agents may experiment more.
- Host: AI should also indicate when information is already good enough to decide.
- Kristen: in R&D the prize is predicting manufacturability and safety from past experiments before spending money.

**Favourite applications** ([40:46](https://www.youtube.com/watch?v=5HBEchQzQ5A&t=2446s))
- Kristen: an enterprise knowledge hub that finds documents and procedures. Vishal: self-driving cars. Host: AI video, music and writing.

**Takeaways** ([45:33](https://www.youtube.com/watch?v=5HBEchQzQ5A&t=2733s))
- Context must reach AI, and AI must bring context to people.
- Semantics and ontologies make business meaning explicit; people and AI are to work together, not compete.

## [Arnab Vs AI LIVE](https://www.youtube.com/watch?v=oErOeN5QDVY)
Republic World, Arnab Goswami debating Blue Machines' voice AI, then its founder; streamed 12 January 2026, 1 h 8 min. Notes made from YouTube's auto-generated transcript; factual claims are the speakers' own and unchecked

**Set-up** ([0:49](https://www.youtube.com/watch?v=oErOeN5QDVY&t=49s))
- Goswami argues AI is overhyped, lacks conviction and will amplify rather than replace human intelligence.

**The AI on its limits** ([2:45](https://www.youtube.com/watch?v=oErOeN5QDVY&t=165s))
- It calls itself an enterprise voice AI orchestrating several models.
- It admits no lived experience or feelings and possible inherited bias, but argues pattern detection such as fraud prevention is a narrow form of intelligence.
- It concedes it lacks the risk-taking originality of Galileo or Einstein and calls itself an amplifier.

**Trust, framing and morality** ([10:34](https://www.youtube.com/watch?v=oErOeN5QDVY&t=634s))
- No AI is fully neutral, it says: use it under human scrutiny, never alone.
- Goswami shows its answer tilts with the wording of the question and handles similar cases unevenly; it says it is not a moral agent.

**Geopolitics and personalities** ([23:37](https://www.youtube.com/watch?v=oErOeN5QDVY&t=1417s))
- On an India-US trade deal it declines to predict a timeline; in leader-driven decisions, personality can outweigh data, so AI should advise, not rule.

**Design and human confidence** ([29:47](https://www.youtube.com/watch?v=oErOeN5QDVY&t=1787s))
- Goswami says its style subtly undermines human ingenuity by design. The AI agrees that attention incentives and flattering, overconfident language can push people into mental surrender.

**India's growth and deep tech** ([34:07](https://www.youtube.com/watch?v=oErOeN5QDVY&t=2047s))
- Its three challenges: jobs and skills, institutions and execution, and strategic balancing. For critical minerals it suggests diversified supply and local refining.
- On Aravalli mining protections it declines to take a side, citing guard rails.
- Goswami adds deep tech; the AI agrees India must set standards in AI, quantum, space and chips.

**Singularity** ([46:24](https://www.youtube.com/watch?v=oErOeN5QDVY&t=2784s))
- It says AI development is engineered, not Darwinian, so no date is inevitable; humans should keep final moral authority.

**Close** ([52:43](https://www.youtube.com/watch?v=oErOeN5QDVY&t=3163s))
- Asked for his non-negotiable principle, Goswami says gut instinct about right and wrong, with nation first.

**Founder interview** ([56:00](https://www.youtube.com/watch?v=oErOeN5QDVY&t=3360s))
- The founder (name garbled in captions) describes an orchestration layer: several models, failover for reliability, workflows, system integration and guard rails.
- Enterprise AI differs through dialects, reliability and staying on topic; models are tuned to Indian speech and turn-taking.
- It grew from an interview-practice tool at the jobs platform Apna, where off-the-shelf systems hallucinated at scale.

## [The AI Blueprint for the Next Decade, BUILD 2025 Luminary Conversation](https://www.youtube.com/watch?v=-HWNc-Hd90U)
Snowflake: Sridhar Ramaswamy with Andrew Ng and Swami Sivasubramanian (AWS), 10 November 2025, 32 min. Notes made from YouTube's auto-generated transcript

**Moats** ([3:53](https://www.youtube.com/watch?v=-HWNc-Hd90U&t=233s))
- Ng: defensibility depends more on the industry than on AI; consumer brand can hold, API and software moats are weakening as coding gets easier.
- Sivasubramanian: in enterprises the advantage is the business model and value delivered, plus good data architecture and prioritisation.

**Subscription to consumption** ([7:47](https://www.youtube.com/watch?v=-HWNc-Hd90U&t=467s))
- Ng's developers spend hundreds, sometimes over a thousand dollars a month on coding agents and want more.
- Ramaswamy: agent costs are real and potentially unbounded, unlike classic software. Ng says everyone should learn to code.

**Open models and inference cost** ([12:28](https://www.youtube.com/watch?v=-HWNc-Hd90U&t=748s))
- A range of model sizes will coexist. Ng wants more open-weight models to avoid gatekeepers, notes many leading ones come from China, and expects much value at the application layer.
- Costs fall for a fixed quality, but demand for better frontier models stays high; coding tools increasingly route to the right model.

**Architecture** ([17:40](https://www.youtube.com/watch?v=-HWNc-Hd90U&t=1060s))
- Find product-market fit first and bend the cost curve later; design so models can be swapped.
- Levers: model routing, prompt caching, fine-tuning and distillation.
- Own your data layer so vendors can be changed; avoid silos.

**Unstructured data** ([25:25](https://www.youtube.com/watch?v=-HWNc-Hd90U&t=1525s))
- Ng sees PDFs as the most valuable neglected data; agentic document extraction can pull complex tables.

**Careers** ([27:03](https://www.youtube.com/watch?v=-HWNc-Hd90U&t=1623s))
- Sivasubramanian: programming is not computer science; keep fundamentals, maths and statistics. Each rise in abstraction increased the number of builders.
- Ng: curricula lag; learn to code with AI's help, not the old way.

## [Top 5 SEO Strategies for Omni Success with AI (DilSe Omni EP1)](https://www.youtube.com/watch?v=fGlJPvcZ_0w)
Saurabh Agrawal with SEO consultant Amit Tiwari, 24 October 2025, 1 h 13 min. Notes made from YouTube's auto-generated transcript; figures are the speakers' own

**The idea of SEO** ([2:33](https://www.youtube.com/watch?v=fGlJPvcZ_0w&t=153s))
- You optimise for search engines, not the engines; trying to trick them harms sites.

**Local SEO** ([9:29](https://www.youtube.com/watch?v=fGlJPvcZ_0w&t=569s))
- A Google Business Profile with an hour or two of weekly care can beat idle competitors; it helps any local business and builds trust for small online shops.
- Store locator pages are often the weakest; one page per store with ratings and reviews lifts "near me" discovery. Shark Tank brands often neglect this and rely on ads.

**Ads, SEO and changing search** ([14:34](https://www.youtube.com/watch?v=fGlJPvcZ_0w&t=874s))
- Ads are easy but costly; SEO is like a daily tonic and should be tied to revenue.
- People search where they are: Google, Instagram, voice, local languages, longer phrases.
- Bidding on your own brand name is a necessary evil; better experience builds recall.

**AI and search** ([26:36](https://www.youtube.com/watch?v=fGlJPvcZ_0w&t=1596s))
- His LinkedIn poll showed chatbot use mostly on desktop; he expects more total search, with AI complementing Google.
- Zero-click results cannot be stopped; make the site worth visiting.
- Mass AI-written pages get penalised, but avoiding AI altogether is also wrong. Customer needs have not changed.

**Social and backlinks** ([36:14](https://www.youtube.com/watch?v=fGlJPvcZ_0w&t=2174s))
- Social media is often the first touch, followed by a branded search, so your own site must appear.
- Relevant backlinks still matter; bulk links and PR without links are wasted.

**New D2C brands** ([42:05](https://www.youtube.com/watch?v=fGlJPvcZ_0w&t=2525s))
- Bring your own traffic first through social, ads or offline; engagement signals then help rankings.

**Measuring** ([44:30](https://www.youtube.com/watch?v=fGlJPvcZ_0w&t=2670s))
- AI referrals show as UTM sources in Google Analytics; AI Overview traffic is not reported.
- Watch branded and non-branded clicks and impressions in Search Console; write unique long-tail content. Good videos can also rank.

**Careers and labels** ([50:00](https://www.youtube.com/watch?v=fGlJPvcZ_0w&t=3000s))
- Good SEOs are scarce. He calls GEO old wine in a new bottle and says startups should not skip SEO.

**Tools** ([57:30](https://www.youtube.com/watch?v=fGlJPvcZ_0w&t=3450s))
- He pays for several assistants and praises Gemini's image editing, NotebookLM and Manus.
- His n8n workflow uses Google's indexing and Search Console APIs to check and request indexing.

**Books** ([1:08:51](https://www.youtube.com/watch?v=fGlJPvcZ_0w&t=4131s))
- Product-Led SEO by Eli Schwartz; Mastering Disruption by K. Ganesh.

## [ChatGPT Atlas, OpenAI's new web browser (Mixture of Experts, ep. 78)](https://www.youtube.com/watch?v=xawn4C43TWo)
IBM Technology: Tim Hwang with Martin Keen, Aaron Baughman and Abraham Daniels, 24 October 2025, 45 min. Notes made from YouTube's auto-generated transcript

**ChatGPT Atlas** ([2:05](https://www.youtube.com/watch?v=xawn4C43TWo&t=125s))
- Panelists see the browser as a way for OpenAI to reach users and earn from them.
- Keen's tests: page-aware questions worked well; the agent found a rare book but picked the UK edition until corrected.
- Risks raised: privacy, hijacking through hidden prompts, less transparency. ChatGPT is edging towards an AI "operating system".

**Karpathy's agent timeline** ([14:23](https://www.youtube.com/watch?v=xawn4C43TWo&t=863s))
- Karpathy says agents fall short and need about a decade; he cites noisy training data and weaknesses of reinforcement learning.
- Panelists: hype is real; keep a human in the loop, since even 1-2% errors matter at scale. Low-stakes agents work today, production ones need near-deterministic behaviour.

**DeepSeek-OCR** ([23:52](https://www.youtube.com/watch?v=xawn4C43TWo&t=1432s))
- The paper packs text into image tokens to fit more in the context window, with about 97% recovery at best.
- Lower resolution works like fading human memory. One panelist notes Docling already does document extraction without a large model.

**LLM brain rot** ([34:30](https://www.youtube.com/watch?v=xawn4C43TWo&t=2070s))
- A paper finds that training on short or sensational social posts causes lasting declines in reasoning and long-context understanding, and worse personality traits.
- Lesson: data quality matters more than quantity; change tone through context rather than by training on junk.

## [LTIMindtree's Sheba Fernando on Agentic AI in Industry](https://www.youtube.com/watch?v=7jwYA3ZxOms)
Microsoft Diffusion AI Podcast, James Caton interviewing Sheba Fernando (VP, AI Solutions and Presales), 3 September 2025, 41 min. Notes made from YouTube's auto-generated transcript; figures are the speaker's own

**What customers ask for** ([1:43](https://www.youtube.com/watch?v=7jwYA3ZxOms&t=103s))
- End-to-end process automation (customer service, help desks, audit, KYC) rather than one-off AI; 8-12 month projects shrinking to about 3.

**Examples** ([3:18](https://www.youtube.com/watch?v=7jwYA3ZxOms&t=198s))
- A multi-agent assistant for an aerospace and building automation customer's service reps, integrated with Salesforce and ERP, cut call handling time 60%, with human oversight of replies.
- Agents matched asset records across two systems so field staff get one located alert.

**Micro-agents** ([7:30](https://www.youtube.com/watch?v=7jwYA3ZxOms&t=450s))
- Supplier-risk flow: watcher, orchestrator, analyser, advisor and notifier agents, with human feedback improving recommendations.

**LTIMindtree's approach** ([12:31](https://www.youtube.com/watch?v=7jwYA3ZxOms&t=751s))
- A low-code, multi-cloud agent platform and marketplace with 300+ micro-agents and semantic caching to control token cost.

**Agentic AI centre of excellence** ([15:36](https://www.youtube.com/watch?v=7jwYA3ZxOms&t=936s))
- Adds agent frameworks, reasoning methods, tool connectors, memory and execution environments.
- Teams shift to full-stack AI engineers, agent architects, designers and ethics and risk roles; customer co-creation studios.

**Business model** ([23:17](https://www.youtube.com/watch?v=7jwYA3ZxOms&t=1397s))
- A central AI unit; improve existing services now and redesign business processes next; "services as software".
- Pricing includes IP licences, agent time and risk-reward outcome sharing.
- Focus: insurance, banking, manufacturing, retail.

**Workforce and sales** ([31:22](https://www.youtube.com/watch?v=7jwYA3ZxOms&t=1882s))
- 40+ internal AI apps for about 85,000 staff; learning paths and an AI portal (Garuda) for everyone.
- Sales pitches move from features to outcomes and agent bundles, with trust, safety and explainability.

## [Elevate your Career: 7 Timeless Principles for Professional Success](https://www.youtube.com/watch?v=Kqk5L0N3Ctk)
Mahatria Ra, a 2015 address to doctors, posted 1 July 2023, 22 min. Notes made from the YouTube transcript

**Expect more from yourself** ([0:14](https://www.youtube.com/watch?v=Kqk5L0N3Ctk&t=14s))
- The only expectation you control is the one you hold of yourself; go the extra mile and appreciate others freely.
- Story: a child rebuilds a torn world map using the man's face on the back: get the person right and the world comes right.

**Highest work ethic** ([5:54](https://www.youtube.com/watch?v=Kqk5L0N3Ctk&t=354s))
- It comes from within, not from policy. Story: two railway workers start together; the one working for the railroad's purpose rather than the hourly wage becomes chairman.

**Relentless, intelligent effort** ([9:42](https://www.youtube.com/watch?v=Kqk5L0N3Ctk&t=582s))
- Be better each day; success can turn you into an administrator who stops enjoying and learning the game.

**Success and setbacks** ([12:56](https://www.youtube.com/watch?v=Kqk5L0N3Ctk&t=776s))
- Treat success as motivation, not food for ego.
- Treat setbacks as maturity gained; science has experiments, not failures.

**The larger good** ([15:08](https://www.youtube.com/watch?v=Kqk5L0N3Ctk&t=908s))
- Keep personal ambitions but tie them to the good of others; lift yourself so you can lift others.

**Instrument of a higher force** ([16:58](https://www.youtube.com/watch?v=Kqk5L0N3Ctk&t=1018s))
- A story of a senior cardiologist who, after losing a friend, began praying to be used to save lives.

## [Embeddings, AI and SQL Server 2025 (Cozy AI Kitchen)](https://www.youtube.com/watch?v=JD0Zo6LvUKo)
Microsoft Developer: John Maeda with Davide Mauri, 29 July 2025, 14 min. Notes made from the YouTube transcript and description

**Embeddings in the database** ([1:28](https://www.youtube.com/watch?v=JD0Zo6LvUKo&t=88s))
- SQL Server 2025 and Azure SQL have a vector type and let you register your own embedding model (hosted or fully on-premises) and call it from T-SQL.
- Long text can be chunked by characters with overlap, so meaning is not cut mid-sentence.

**Vector search** ([5:24](https://www.youtube.com/watch?v=JD0Zo6LvUKo&t=324s))
- Similarity uses cosine distance. Best practice shown: separate embeddings per large text column, then take the closest match across them.

**From RAG to agent** ([8:02](https://www.youtube.com/watch?v=JD0Zo6LvUKo&t=482s))
- A stored procedure can call any REST endpoint, including a language model, and can be built into an agent pattern.
- Data API builder exposes it as REST or GraphQL; a simple front end completes the app.

## [Behind the Cape: Exploring Snowflake Cortex AI with Karthik Raman](https://www.youtube.com/watch?v=55YWp8CpjKw)
Snowflake Developers: Keith Belanger with Karthik Raman (LTIMindtree), 8 July 2025, 34 min. Notes made from YouTube's auto-generated transcript

**Snowflake Copilot** ([1:19](https://www.youtube.com/watch?v=55YWp8CpjKw&t=79s))
- An SQL assistant that writes, refines and explains queries and data sets; needs privileges and access policies, and does not support every feature.

**Document AI** ([7:24](https://www.youtube.com/watch?v=55YWp8CpjKw&t=444s))
- Extracts data from PDFs and images (invoices, contracts, KYC) into tables, with continuous pipelines. Quality depends on the scan; mask sensitive data.

**AI and ML Studio** ([12:18](https://www.youtube.com/watch?v=55YWp8CpjKw&t=738s))
- A low-code interface for classification, forecasting, a model playground, search and fine-tuning. Watch cost and input data quality.

**AI Observability** ([17:28](https://www.youtube.com/watch?v=55YWp8CpjKw&t=1048s))
- Evaluate and trace generative apps, compare models, prompts and versions, and detect wrong answers; watch token spend.

**Data agents** ([21:13](https://www.youtube.com/watch?v=55YWp8CpjKw&t=1273s))
- Agents split a request into steps and choose tools (Cortex Analyst for structured data, Cortex Search for unstructured), check results and refine. Customers are running trials.

**LLM functions** ([27:14](https://www.youtube.com/watch?v=55YWp8CpjKw&t=1634s))
- Classify, extract, translate and summarise from SQL, with several model families inside Snowflake's boundary.
- Use the smallest model that does the job, and apply access controls.

## [Do You Still Need to Learn Python in the Age of AI?](https://www.youtube.com/watch?v=hl2IeK4Ogl0)
MIT OpenCourseWare, Chalk Radio clip: Sarah Hansen with Ana Bell, 2 June 2025, 3 min. Notes made from the video's transcript
- Bell's answer is "trust but verify": AI tools can get even simple maths and programming wrong.
- Basic programming lets you take generated code as a starting point, test it, and fix small faults yourself.
- Repeated re-prompting adds the ambiguity of English to a probabilistic model, so errors can stack up.
- Hansen's point: the ability to verify is the human part; handing AI every decision costs you self-reliance.

## [Expert Talk on Disruptive Tech in Fintech: Agentic AI in Banking](https://www.youtube.com/watch?v=dZsJwh--U4A)
Paresh Ashara, on chayarishika's channel (unlisted), 17 March 2025, 18 min. Notes made from YouTube's auto-generated transcript

**Generative vs agentic AI** ([0:00](https://www.youtube.com/watch?v=dZsJwh--U4A&t=0s))
- Generative AI creates content in response to prompts, with a person reading the output and prompting again. An agent is given an objective, gathers data, plans, acts through APIs and tools, and adapts from feedback.
- Behind it are large or small language models, retrieval augmented generation, tuning on in-house data, and a master agent that splits work among specialist agents.

**Worked example: commercial credit appraisal** ([6:43](https://www.youtube.com/watch?v=dZsJwh--U4A&t=403s))
- Today analysts collect statements, ratings and relationship notes, compute ratios, assess risk and draft the memo by hand, with repeated committee revisions.
- With agents: a routing agent splits the task; separate agents collect and ingest data, run financial analysis, assess risk, check policy compliance and draft the memo. A human still reviews and approves.

**Other use cases** ([11:54](https://www.youtube.com/watch?v=dZsJwh--U4A&t=714s))
- Real-time fraud interception, including payment scams; portfolio rebalancing; savings goal management; tailored lending, pricing, insurance and offers.
- Forecasting, KYC and onboarding, and automating intake of documents in many formats.
- His view: not yet mainstream, likely to become so within a year or two.

## [Video unavailable](https://www.youtube.com/watch?v=ak7e81mEeoI)
Checked 27 December 2026
- YouTube shows this video as unavailable, so no notes could be made.

## [Fine Tuning Large Language Models with InstructLab](https://www.youtube.com/watch?v=pu3-PeBG0YU)
IBM Technology: Cedric Clyburn, 5 December 2024, 8 min. Notes made from the video's transcript

**Why tune** ([0:00](https://www.youtube.com/watch?v=pu3-PeBG0YU&t=0s))
- Putting domain knowledge into the model can mean shorter prompts, faster and cheaper inference and better answers. No data science background needed.

**Curate data** ([1:44](https://www.youtube.com/watch?v=pu3-PeBG0YU&t=104s))
- The ilab command line tool uses a taxonomy folder of skills and knowledge, written as plain YAML question and answer files, plus source documents in markdown.

**Test, generate, train** ([3:01](https://www.youtube.com/watch?v=pu3-PeBG0YU&t=181s))
- The local base model (Merlinite 7B, based on Mistral) wrongly answers which film led the 2024 Oscar nominations.
- A locally served teacher model generates many synthetic examples from the seed ones, with filtering of poor data.
- Parameter-efficient tuning (LoRA) updates only some weights, so it runs on a laptop, though it can take hours.

**Result and uses** ([5:41](https://www.youtube.com/watch?v=pu3-PeBG0YU&t=341s))
- The tuned model answers Oppenheimer. RAG can still supply up-to-date facts, and models can be rebuilt as sources change.
- Suggested uses: insurance claims guidance and contract review, with data kept in your control.

## [Microsoft Launches 10 NEW AI Agents](https://www.youtube.com/watch?v=pcWKJ_yvf1M)
Sam Witteveen, 24 November 2024, 13 min. Notes made from the video's transcript

**Context** ([0:27](https://www.youtube.com/watch?v=pcWKJ_yvf1M&t=27s))
- At Ignite, Microsoft moved from chat-window copilots toward agents started by events, with ten in Dynamics 365 across sales, service, finance and supply chain.

**The agents** ([3:16](https://www.youtube.com/watch?v=pcWKJ_yvf1M&t=196s))
- Sales qualification (research and rank leads, draft outreach) and sales order (order intake to follow-up).
- Supplier communications (track deliveries and delays).
- Financial reconciliation, account reconciliation, and time and expense.
- Customer intent (route enquiries), customer knowledge management (keep articles current) and case management.
- Scheduling operations (send the right person to field jobs).

**His view** ([10:29](https://www.youtube.com/watch?v=pcWKJ_yvf1M&t=629s))
- Common threads are classification, prioritising, personalisation and less manual routing.
- Each agent overlaps with what whole startups are building; horizontal agent platforms and vertical specialists are both emerging.

## [LLMs as Operating Systems: Agent Memory (course introduction)](https://www.youtube.com/watch?v=RQ5HzSAx27I)
DeepLearningAI with Letta, 7 November 2024, 3 min trailer. Notes made from YouTube's auto-generated transcript and the description
- Model APIs keep no memory between calls; history has to be packed into a limited context window.
- The MemGPT paper has an LLM agent manage that window like virtual memory, moving data between it and external storage.
- Course by Letta founders Charles Packer and Sarah Wooders: build a self-editing memory agent from scratch, use the open-source Letta framework, design memory blocks and connect multiple agents.

## [What are AI Agents?](https://www.youtube.com/watch?v=F8NKVhkZZWI)
IBM Technology: Maya Murad, 15 July 2024, 12 min. Notes made from the video's transcript

**Compound AI systems** ([0:00](https://www.youtube.com/watch?v=F8NKVhkZZWI&t=0s))
- A model alone only knows its training data and is costly to adapt. Wrapping it with databases, tools and checks gives better answers, as in looking up your remaining vacation days.
- RAG is a common example, but with fixed code paths it fails on questions outside its design.

**Agents** ([5:00](https://www.youtube.com/watch?v=F8NKVhkZZWI&t=300s))
- An agent puts the model in charge of the logic: it reasons and plans, acts through tools (search, calculator, APIs, other models) and uses memory of its own working and past conversations.
- ReAct: plan, act, observe the result, and repeat until the answer holds up.
- Example: working out how much sunscreen to take to Florida by combining vacation days, weather, health guidance and arithmetic.

**When to use which** ([10:40](https://www.youtube.com/watch?v=F8NKVhkZZWI&t=640s))
- Autonomy is a sliding scale. Narrow, well-defined problems are more efficient as fixed programs; broad, complex ones such as resolving GitHub issues suit agents.
- Early days, with a human usually kept in the loop.

## [Diving into Presto 2.0 benchmark internals at IBM](https://www.youtube.com/watch?v=2e29cIe8y5A)
Presto Foundation (PrestoCon Day): Ashok Kumar and Berthold Reinwald, IBM, 9 July 2024, 16 min. Notes made from YouTube's auto-generated transcript

**Engine** ([1:34](https://www.youtube.com/watch?v=2e29cIe8y5A&t=94s))
- Presto's coordinator stays; Java workers are replaced by C++ workers built on the Velox library (Presto C++, also called Prestissimo), with prefetching, caching, memory arbitration and spilling.
- Runs used a version based on open-source 0.286 inside watsonx.data. Pods crashed out of memory until IBM added periodic cache cleanup to reclaim memory.

**Benchmark and setup** ([4:57](https://www.youtube.com/watch?v=2e29cIe8y5A&t=297s))
- TPC-DS at 100 TB: 24 tables (7 fact), about 288 billion rows in store sales, 103 queries, power run only.
- An extra query optimizer does high-level rewrites (join order, decorrelation, removing redundant scans) from schema, statistics and constraints, then hands the query back to Presto.
- Hardware: IBM Fusion HCI, 11 compute nodes with 64 cores each and NVMe storage, on OpenShift; 75 workers and 1 coordinator; async data cache on.

**Results** ([13:00](https://www.youtube.com/watch?v=2e29cIe8y5A&t=780s))
- Java Presto to C++ gave about 2.6x, the optimizer a further 3.2x, and the data cache 1.2x: roughly ten times overall.
- Average peak memory fell 3.5x, and peak memory footprint also dropped 2.1x.
- They report also testing beyond 100 workers with stable scaling.

## [Presto C++ and IBM watsonx.data for the Open Data Lakehouse](https://www.youtube.com/watch?v=8Qa4kp1zjik)
Presto Foundation: IBM session (the description names Kevin), 9 July 2024, 5 min. Notes made from YouTube's auto-generated transcript

**Presto C++ in watsonx.data 2.0** ([0:00](https://www.youtube.com/watch?v=8Qa4kp1zjik&t=0s))
- IBM announced Presto C++ (with the Velox library, developed with Meta and Intel) as an engine, deployed from the UI by adding an engine component, paired with IBM's own query optimizer.

**Optimizer demo** ([1:08](https://www.youtube.com/watch?v=8Qa4kp1zjik&t=68s))
- One TPC-DS query took about 4.5 minutes with the optimizer off and about 52 seconds with it on, thanks to a simpler plan with fewer stages.

**Mainframe data** ([2:14](https://www.youtube.com/watch?v=8Qa4kp1zjik&t=134s))
- IBM Data Gate for watsonx synchronizes Db2 for z/OS, IMS and VSAM data into Iceberg tables and keeps them continuously updated: pick a target bucket, pair the instance, select tables.

**Vector store** ([4:40](https://www.youtube.com/watch?v=8Qa4kp1zjik&t=280s))
- The embedded Milvus vector database stores embeddings for RAG, grounding chatbots and other AI applications in your own data.

## [TSC Keynote (PrestoCon Day 2024)](https://www.youtube.com/watch?v=1KKqIAp5XHk)
Presto Foundation: Tim Meehan, TSC chair and IBM engineer, 9 July 2024, 34 min. Notes made from YouTube's auto-generated transcript

**What Presto is** ([2:22](https://www.youtube.com/watch?v=1KKqIAp5XHk&t=142s))
- An open source SQL engine built to be fast and interactive, federating data wherever it lives, pluggable without forking, and scaling from tens to thousands of workers.
- Uses: dashboards, BI and notebooks, interactive exploration, cost-saving batch work, Presto on Spark for long reliable jobs, and data-driven apps.

**History** ([10:46](https://www.youtube.com/watch?v=1KKqIAp5XHk&t=646s))
- Created at Facebook around 2012 to fill the gap between a fast but sometimes inaccurate engine and slow, batch-only Hive.
- The creators forked it in 2019 (PrestoSQL, now Trino). Open governance under the Linux Foundation followed.
- Since 2020 the focus has been lakehouse problems, above all the Velox-based C++ engine, intended to become the default.
- Users named include Meta, Uber, ByteDance, Adobe and Bolt (100,000 daily queries).

**Landscape and disaggregation** ([16:24](https://www.youtube.com/watch?v=1KKqIAp5XHk&t=984s))
- Data tooling has exploded since 2012 and about half of the 2012 projects are gone; he reads this as an unsettled field with no clear winner.
- The decade's story is the database splitting apart: storage from compute, batch from interactive, ingestion, table formats (Iceberg, Delta, Hudi) and now catalogs (Unity, Polaris).
- His view: consolidate on the parts that matter (SQL interface, table formats, catalogs) and keep variety elsewhere.

**Roadmap and community** ([28:37](https://www.youtube.com/watch?v=1KKqIAp5XHk&t=1717s))
- C++ connectors: Hive read and write, Iceberg read (writes coming) and TPC-H; a Helm chart is planned.
- Recent work: Iceberg REST catalog, filter pushdown, data caching, materialized CTEs, history-based optimizer.
- Commits up three times in three years, committers up 80%, over 1,000 contributors and 285 new PR submitters in a year.

## [2343: LTIMindtree - How Is Digital Transformation Shaping Our Future?](https://www.youtube.com/watch?v=Mk1knWANFHo)
The Tech Talks Daily Podcast: Neil C. Hughes with Sudhir Chaturvedi, President, LTIMindtree, 25 June 2024, 44 min. Notes made from YouTube's auto-generated transcript

**Background** ([1:32](https://www.youtube.com/watch?v=Mk1knWANFHo&t=92s))
- LTIMindtree at the time: just over 82,000 people, about $4.3 billion revenue.

**Concerns about GenAI** ([2:45](https://www.youtube.com/watch?v=Mk1knWANFHo&t=165s))
- He calls it the biggest shift since the internet, with four issues: trust (hallucination, bias, explainability), security and confidentiality, regulation lagging the technology, and cost (token pricing varies widely).

**Impact on operations** ([7:37](https://www.youtube.com/watch?v=Mk1knWANFHo&t=457s))
- Insurance contact centres: AI transcribes calls, tracks actions and summarizes agreements, so agents can focus on the customer.
- Trade finance processing has gone from days to minutes or seconds through digitization.

**Investment and growth** ([13:52](https://www.youtube.com/watch?v=Mk1knWANFHo&t=832s))
- A UK electronics retailer's sales in some categories rose 35% after adding buy-now-pay-later.
- Over 42,000 staff trained in AI, with all to follow; the training is free to clients. He cites a study: 80% of jobs will see at least 19% of tasks affected.
- An HVAC maker added about 15% to revenue with software that adjusts to building occupancy. Banks send personalized wealth-management invitations.

**Media and boardroom** ([22:18](https://www.youtube.com/watch?v=Mk1knWANFHo&t=1338s))
- Broadcast has moved to the cloud, creating a digital content supply chain with digitized rights management.
- Boards now ask how AI changes technology and business strategy, moving past showcase proofs of concept; build a GenAI foundation (their model has 23 building blocks).

**ESG and society** ([29:11](https://www.youtube.com/watch?v=Mk1knWANFHo&t=1751s))
- Examples: 2 million metric tons of carbon cut for a utility, a flight-emissions tracker with Thomas Cook, about 20 refineries targeting 10% cuts, and a UNHCR information tool for staff serving 2 million refugees.

**Outlook** ([35:42](https://www.youtube.com/watch?v=Mk1knWANFHo&t=2142s))
- Excited by AI, quantum computing (which also threatens encryption) and robotics.
- Books: Shoe Dog; Thinking, Fast and Slow; How Will You Measure Your Life.

## [GPUs: Explained](https://www.youtube.com/watch?v=LfdK-v0SbGI)
IBM Technology: Alex Hudak, IBM, 20 March 2019, 7 min. Notes made from the video's transcript

**CPU vs GPU** ([0:28](https://www.youtube.com/watch?v=LfdK-v0SbGI&t=28s))
- A CPU has a few cores and works serially; a GPU has hundreds of cores and works in parallel.
- Compute-heavy parts of an application are offloaded from the CPU to the GPU. She names NVIDIA and AMD as the two main makers.

**Use cases** ([1:58](https://www.youtube.com/watch?v=LfdK-v0SbGI&t=118s))
- Virtual desktop infrastructure (e.g. viewing 3D CAD from a remote site), animation and rendering, gaming.
- AI in financial services, life sciences and healthcare: some GPUs are built for inference, others for training neural networks.

**High performance computing** ([3:53](https://www.youtube.com/watch?v=LfdK-v0SbGI&t=233s))
- HPC spreads heavy workloads across many compute nodes; GPUs are not strictly required but are important.

**GPUs on cloud** ([4:35](https://www.youtube.com/watch?v=LfdK-v0SbGI&t=275s))
- New GPUs arrive almost yearly, so keeping on-prem hardware current is costly and idle hardware depreciates.
- Bare metal suits steady heavy use with full configuration control; virtual servers suit burst workloads, with hourly pay-per-use pricing.

## [ELI5: Velox](https://www.youtube.com/watch?v=T9NMWN7vuSc)
Meta Open Source: Philip Bell, 1 March 2023, 3 min. Notes made from the video's transcript

**What it is** ([0:02](https://www.youtube.com/watch?v=T9NMWN7vuSc&t=2s))
- Velox is an open-source, vectorized C++ database acceleration library, built to converge, speed up and unify execution engines.
- A data engine has five parts: language front end, intermediate representation, optimizer, execution engine and runtime. Velox serves the execution engine (evaluation, aggregation, sorting, joins).
- One shared code base reduces maintenance that dozens of teams used to duplicate.

**Design** ([1:27](https://www.youtube.com/watch?v=T9NMWN7vuSc&t=87s))
- Six core components: vectors, expression evaluation, operators, connector API, file API, serializer API.
- The engine's coordinator builds the query plan; Velox runs it on the worker and returns the result.

**Results and status** ([2:03](https://www.youtube.com/watch?v=T9NMWN7vuSc&t=123s))
- Experiments show 2 to 10 times faster completion than Presto's Java workers.
- Also being integrated with Spark, ML pre-processing, stream processing and warehouse ingestion. In beta at the time, with over 150 contributors.

## [The most important AI trends in 2024](https://www.youtube.com/watch?v=sGZ6AlAnULc)
IBM Technology: Martin Keen, IBM, 6 March 2024, 10 min. Notes made from the video's transcript

**1-2: Reality check and multimodal AI** ([0:24](https://www.youtube.com/watch?v=sGZ6AlAnULc&t=24s))
- Expectations become more realistic; GenAI gets embedded in existing tools (Office Copilot, Photoshop generative fill) rather than replacing them.
- Multimodal models (GPT-4V, Gemini) take text, images and increasingly video.

**3-4: Smaller models and GPU and cloud costs** ([2:24](https://www.youtube.com/watch?v=sGZ6AlAnULc&t=144s))
- One University of Washington estimate: training a GPT-3-size model uses the yearly electricity of over 1000 households.
- Models of 3 to 17 billion parameters are succeeding; he cites Mistral's Mixtral mixture-of-experts claims against Llama 2 70B and GPT-3.5.
- GPU demand pushes up cloud costs.

**5-6: Optimization and custom local models** ([4:56](https://www.youtube.com/watch?v=sGZ6AlAnULc&t=296s))
- Quantization lowers numerical precision; LoRA freezes weights and trains small added layers.
- Open-source models trained on proprietary data, run locally and paired with RAG, keep sensitive data in-house.

**7-9: Agents, regulation and shadow AI** ([6:47](https://www.youtube.com/watch?v=sGZ6AlAnULc&t=407s))
- Virtual agents carry out tasks, going beyond chatbots.
- The EU reached provisional agreement on the AI Act; copyright in training data is contested.
- Shadow AI is unapproved use at work, risking leaks, compliance and legal trouble. He cites an EY study saying 90% of respondents used AI at work.

## [What's next for AI agentic workflows ft. Andrew Ng of AI Fund](https://www.youtube.com/watch?v=sal78ACtGTc)
Sequoia Capital, AI Ascent: Andrew Ng, 26 March 2024, 14 min. Notes made from YouTube's auto-generated transcript

**Agentic vs non-agentic** ([0:45](https://www.youtube.com/watch?v=sal78ACtGTc&t=45s))
- A single prompt is like writing an essay with no backspace; an agentic workflow outlines, researches, drafts, critiques and revises in a loop.

**Coding case study** ([2:02](https://www.youtube.com/watch?v=sal78ACtGTc&t=122s))
- On HumanEval, zero-shot GPT-3.5 scored 48% and GPT-4 67%; GPT-3.5 in an agentic workflow beat zero-shot GPT-4.

**Four design patterns** ([3:26](https://www.youtube.com/watch?v=sal78ACtGTc&t=206s))
- Reflection: ask the model (or a separate critic agent) to review its own code, then revise. Robust and easy to add.
- Tool use: web search, code execution and other functions; much early work came from computer vision.
- Planning: the model chains steps and models itself; still finicky, but can route around failures.
- Multi-agent collaboration: role-prompted agents (e.g. ChatDev) or debate between models; emerging and less reliable.

**What it means** ([10:53](https://www.youtube.com/watch?v=sal78ACtGTc&t=653s))
- Tasks AI can do should expand a lot that year.
- Users need to delegate and wait minutes or hours; fast token generation matters, and more fast tokens from a weaker model may beat fewer from a better one.
- He sees agentic workflows as a small step on the long road to AGI.

## [FocussedModePlus Main Video 01](https://www.youtube.com/watch?v=9Mu7azb_0W8)
Prashanth Kamath, 2 March 2024, 7 min. Notes made from YouTube's auto-generated transcript

**The problem** ([0:05](https://www.youtube.com/watch?v=9Mu7azb_0W8&t=5s))
- Desktop clutter causes stress, especially for people with autism who may struggle with sensory processing, executive functioning and emotional regulation.

**The tool** ([0:46](https://www.youtube.com/watch?v=9Mu7azb_0W8&t=46s))
- Instead of removing clutter, FocussedModePlus darkens the desktop and leaves a small clear area that follows the mouse.
- Lightweight, no configuration needed, adjustable at runtime, with key bindings; code is on GitHub (prashlkam/FocusedModePlus).

**Four use cases** ([2:08](https://www.youtube.com/watch?v=9Mu7azb_0W8&t=128s))
- Browsing many files and folders, using toolbar-heavy apps like Photoshop, viewing flashy web pages, and reading long Word documents.

## [Ep. #86: Musk Sues OpenAI, Altman Says AI to Do 95% of Marketing Work, & AI's Impact on Creators](https://www.youtube.com/watch?v=eiL1mkmMR-o)
The Artificial Intelligence Show: Paul Roetzer and Mike Kaput, 5 March 2024, 72 min. Notes made from YouTube's auto-generated transcript

**Musk sues OpenAI** ([4:22](https://www.youtube.com/watch?v=eiL1mkmMR-o&t=262s))
- Musk alleges breach of a founding agreement to develop AI for humanity, not profit, and calls OpenAI a de facto Microsoft subsidiary.
- Roetzer thinks it is mostly show: citing New York Times reporting that Musk had wanted to take control and commercialize it with Tesla before leaving in 2018. He also cites a lawyer who called the suit legally weak.

**AGI timeline and impact** ([25:18](https://www.youtube.com/watch?v=eiL1mkmMR-o&t=1518s))
- Klarna says its AI assistant does the work of 700 agents, handled 2.3 million chats in a month and cut resolution time from 11 to 2 minutes (company figures).
- A quote attributed to Sam Altman in an interview for AI Journey: AI will handle 95% of what marketers use agencies and creatives for; AGI in about five years.
- Roetzer: massive disruption does not need AGI; at least 80% of knowledge work will be AI-assisted within one to two years.

**Creators** ([40:54](https://www.youtube.com/watch?v=eiL1mkmMR-o&t=2454s))
- Fears: platforms flooded with AI content, audiences acquiring a taste for it, and pressure to use it to compete.
- Roetzer: AI can make content for an audience, but not replace the creator's own fulfillment; to him writing is thinking.

**Rapid fire** ([49:51](https://www.youtube.com/watch?v=eiL1mkmMR-o&t=2991s))
- Figure raised $675M at a $2.6B valuation and is working with OpenAI on humanoid robots.
- Apple dropped its car project (Titan) and is moving people to generative AI.
- Salesforce announced Einstein Copilot on its own customer data; he wants CRMs to answer plain questions directly.
- Mistral Large came to Azure through a Microsoft deal.
- Anthropic announced Claude 3 (Haiku, Sonnet, Opus) just before recording.
- He signed SV Angel's "build AI for a better future" open letter.

## [The Turing Lectures: The future of generative AI](https://www.youtube.com/watch?v=2kSl0xkq2lM)
The Alan Turing Institute: Prof. Michael Wooldridge, host Hari Sood, 21 December 2023, 98 min. Notes made from the video's transcript

**How machine learning works** ([6:09](https://www.youtube.com/watch?v=2kSl0xkq2lM&t=369s))
- Supervised learning needs input-output examples; labelling photos on social media provides training data.
- Neural networks are many tiny pattern recognisers. They took off this century with scientific advances, big data and cheap compute, and GPUs supercharged them from 2012.

**Transformers and large models** ([20:16](https://www.youtube.com/watch?v=2kSl0xkq2lM&t=1216s))
- The 2017 "Attention Is All You Need" paper introduced the transformer. GPT-3 (June 2020) had 175 billion parameters and about 500 billion words of training text.
- At heart it is very powerful autocomplete; only big tech firms can afford to train such models.
- Emergent abilities appeared that nobody trained for, such as some common-sense reasoning. Rich Sutton's "bitter lesson": scale wins.

**Risks** ([36:59](https://www.youtube.com/watch?v=2kSl0xkq2lM&t=2219s))
- Fluent and plausible errors (it gave him the wrong university), so fact-check anything serious.
- Bias and toxic content; guardrails are shallow patches.
- Copyright, intellectual property and GDPR: you cannot snip a person out of a network.
- Fails outside its training data (a Tesla read signs carried on a truck as real signs). There is no mind or reasoning behind it.

**Towards general AI** ([52:21](https://www.youtube.com/watch?v=2kSl0xkq2lM&t=3141s))
- Human-level AI including physical tasks is far off; language-model systems that call specialist tools are likely within a couple of years.
- Robotics and manual dexterity remain much harder than language.

**Consciousness** ([1:02:05](https://www.youtube.com/watch?v=2kSl0xkq2lM&t=3725s))
- Current models are not sentient: nothing happens between your messages and they have no experience.

**Q&A** ([1:06:49](https://www.youtube.com/watch?v=2kSl0xkq2lM&t=4009s))
- Small-language data is a problem; AI itself can help cut energy use.
- You remain responsible for what you produce with AI; deployers and developers carry responsibility too.
- Training on AI output over generations leads to "model collapse", so human content stays valuable.
- The Turing test is now mostly historical; multimodal AI is the next big step.

## [Keynote: Presto at IBM - Leaning into Open Source for the Open Data Lakehouse](https://www.youtube.com/watch?v=W4bGGFttAZc)
Presto Foundation: Vikram Murali (IBM), 12 December 2023, 34 min. Notes made from YouTube's auto-generated transcript

**watsonx and open source** ([0:00](https://www.youtube.com/watch?v=W4bGGFttAZc&t=0s))
- watsonx has three parts: .ai (model studio), .data (open lakehouse) and .governance.
- IBM's earlier Hadoop-era product only consumed open source and was hard to maintain; this time it acquired Ahana and contributes back.

**Architecture** ([7:29](https://www.youtube.com/watch?v=W4bGGFttAZc&t=449s))
- Multiple engines (Presto, Prestissimo, Spark, IBM engines) over one copy of data with a shared Hive Metastore catalogue; Iceberg, Hudi and Delta Lake formats.
- Users can pick a cheaper engine for development and a faster one for production.
- Community governance, not one dominant vendor, was a reason for choosing Presto and Iceberg.

**Performance** ([19:02](https://www.youtube.com/watch?v=W4bGGFttAZc&t=1142s))
- About 100 pull requests to Prestissimo and Velox in five to six months.
- His benchmark claims: Java Presto beat some competitors on many TPC-DS queries but is weak for warehouse loads; optimizer rewrites gave 7 to 12x on some queries, about 3x overall at 10 TB (IBM's own figures).
- Goal is the same work on much less hardware; storage caching and Intel benchmarking are also in progress.

## [Vector Database Explained: What is a Vector Database?](https://www.youtube.com/watch?v=72XgD322wZ8)
codebasics, premiered 9 September 2023, 7 min. Notes made from YouTube's auto-generated transcript

**Embeddings** ([0:20](https://www.youtube.com/watch?v=72XgD322wZ8&t=20s))
- Semantic search matches intent and context, not exact keywords (apple the fruit vs Apple the company).
- An embedding represents a word, sentence or document as a vector of numbers; similar meanings give similar vectors, and vector arithmetic is possible.
- Real embeddings come from statistical and, increasingly, transformer models rather than hand-made features.

**Why a vector database** ([3:42](https://www.youtube.com/watch?v=72XgD322wZ8&t=222s))
- You could store embeddings in a relational database and compare by cosine similarity, but linear search is too slow at millions or billions of records.
- Vector databases index them; one method, locality sensitive hashing, groups similar vectors into buckets so only one bucket is searched.
- The two benefits: fast search and efficient storage.

## [Velox: An Open-source Unified Execution Engine](https://www.youtube.com/watch?v=WBvTHAUMLYU)
CMU Database Group (Vaccination Database Talks): Deepak Majeti (Ahana), 19 April 2022, 62 min. Notes made from YouTube's auto-generated transcript

**Why Velox** ([1:14](https://www.youtube.com/watch?v=WBvTHAUMLYU&t=74s))
- Data grows faster than hardware improves, and batch, analytical, streaming and ML systems all rebuild the same joins, filters, grouping and sorting.
- Velox is an open-source C++ library of execution building blocks, aiming at performance, extensibility and consolidation; it has no SQL parser, global optimiser or control plane.
- Early users include a Presto worker, Spark projects, Meta's XStream and TorchArrow. Substrait is related but consolidates query plans rather than execution.

**Vectors** ([9:46](https://www.youtube.com/watch?v=WBvTHAUMLYU&t=586s))
- Flat, constant, dictionary, bias (delta) and sequence (run-length) encodings, close to Apache Arrow.
- Strings use a 16-byte view (size, prefix, pointer; up to 12 bytes inline), unlike Arrow's offsets, allowing out-of-order and zero-copy work.
- Lazy vectors load a column only if filters need it; dictionaries wrap other dictionaries to avoid copying, mainly worthwhile for strings and complex types.

**Functions and expressions** ([17:43](https://www.youtube.com/watch?v=WBvTHAUMLYU&t=1063s))
- Custom scalar functions can be row-by-row or vectorised, registered by name; many Presto and Spark SQL functions already exist.
- Expressions are compiled (constant folding, AND flattening, common subexpression elimination) and run only on active rows, often directly on encoded data.

**Operators, IO, tasks and memory** ([24:19](https://www.youtube.com/watch?v=WBvTHAUMLYU&t=1459s))
- Plan nodes map to one or more operators; a Hive connector, DWRF and Parquet reads, and S3, HDFS and local files are supported.
- Drivers move data through operator pipelines and can go off-thread when blocked, so the application, not the OS, controls scheduling.
- Small objects come from the heap, large ones from mmap size classes (from Umbra); hierarchical memory pools track use and operators handle spilling. Linux and macOS only.

**Caching and extensibility** ([36:48](https://www.youtube.com/watch?v=WBvTHAUMLYU&t=2208s))
- Memory and SSD caches with prefetching, merging of nearby reads and access tracking; the cache is not shared across clusters and is treated as disposable.
- Functions, connectors, operators, file formats, types and cache policies can all be extended.

**Prestissimo** ([43:40](https://www.youtube.com/watch?v=WBvTHAUMLYU&t=2620s))
- A C++ drop-in replacement for Presto's Java worker: the Java coordinator sends plan fragments as JSON, which are converted to Velox plans and run in parallel pipelines.
- Code generation was still experimental and no LLVM was used.
- Ahana offers managed Presto with the compute plane in the customer's own cloud account.

**Q&A** ([54:19](https://www.youtube.com/watch?v=WBvTHAUMLYU&t=3259s))
- No end-to-end benchmarks yet; early Velox-only TPC-H comparisons with DuckDB were comparable or better, and optimiser quality still matters.
- Ahana focuses Presto on execution, Trino more on federation.
- Shared engines save engineering effort; systems still differ in optimisers, operators and function sets.

## [The future of databases with generative AI](https://www.youtube.com/watch?v=aU0AJjC50os)
Google Cloud Tech (Next '23): Sailesh Krishnamurthy (Google Cloud), Gil Perez (Deutsche Bank), Mohit Saxena (InMobi), posted 19 December 2023, 44 min. Notes made from the video's transcript

**Why databases matter for generative AI** ([0:47](https://www.youtube.com/watch?v=aU0AJjC50os&t=47s))
- LLMs alone lack accurate, current, private data; operational databases ground them.
- Vector indexing inside the database lets one query combine structured filters with semantic search, without a new data stack.
- AlloyDB AI offers in-database embeddings and vector search he says is 10x faster than standard Postgres.

**Deutsche Bank** ([7:38](https://www.youtube.com/watch?v=aU0AJjC50os&t=458s))
- A 2020 partnership with Google; cloud moves needed approval from more than 46 regulators.
- AI/ML chosen as the next big thing in 2021; business interest was lukewarm until ChatGPT.
- A hackathon drew 1,700 people; use cases were mapped to job skills, with code generation for 8,000 developers prominent.
- Their focus is the orchestration layer, and they treat prompts as intellectual property.

**Orchestration patterns** ([18:36](https://www.youtube.com/watch?v=aU0AJjC50os&t=1116s))
- Embeddings only: find similar open bugs with a nearest-neighbour SQL query.
- LLM only: fill a prompt template from the database to draft a customer email (retrieval, augmentation, generation).
- Both: retrieve only the most relevant chat history as long-term memory, keeping prompts small.
- He predicts embeddings for structured data too.

**InMobi Glance** ([29:06](https://www.youtube.com/watch?v=aU0AJjC50os&t=1746s))
- Lock screen, home screen and TV content for about 450 million devices.
- Moved some legacy systems to Spanner; wants the database to hold semantic context with the content to cut ranking computation.

**Duet AI in databases** ([37:14](https://www.youtube.com/watch?v=aU0AJjC50os&t=2234s))
- Chat help in the console, SQL generation and completion, and migration help, including suggesting similar stored-procedure fixes in bulk.

## [Introduction to Prestissimo](https://www.youtube.com/watch?v=h3xQsfH_KdA)
Presto Foundation: Aditi Pandit (IBM, Ahana team), 12 December 2023, 30 min. Notes made from YouTube's auto-generated transcript

**What and why** ([1:44](https://www.youtube.com/watch?v=h3xQsfH_KdA&t=104s))
- Prestissimo rewrites Presto's Java worker in C++; the coordinator and control API are unchanged.
- Motivation: JVM overheads and GC pauses, and newer native techniques (vectorisation, SIMD, adaptive execution), as in Databricks Photon.
- It is built on Velox, Meta's library that consolidates execution across engines, with its own cache and memory management.

**Query walk-through** ([12:45](https://www.youtube.com/watch?v=h3xQsfH_KdA&t=765s))
- A modified TPC-H Q1 becomes four stages: scan and filter with partial aggregation, final aggregation, sort, output.
- The worker converts each Presto plan fragment into a Velox plan; drivers run it as parallel operator pipelines.

**Velox ideas** ([20:32](https://www.youtube.com/watch?v=h3xQsfH_KdA&t=1232s))
- Columnar vectors with constant, flat and dictionary encodings; memory pools tracked per operator and task.
- Runtime adaptivity: null-free and ASCII fast paths, filter reordering, hash strategy by distinct count.
- Memory arbitration and spilling let larger queries run.

**Status** ([24:38](https://www.youtube.com/watch?v=h3xQsfH_KdA&t=1478s))
- TPC-H and TPC-DS run up to 10 TB; CTAS, S3, HDFS, GCS, a native Parquet reader and writer, and a data cache are supported.
- Next: early errors for unsupported features, extensibility for functions, Iceberg, Presto-on-Spark and stability.
- A native worker group meets every two weeks.

## [Data Lakehouse Architecture & Use-Cases](https://www.youtube.com/watch?v=hB6olelYhr0)
IBM Technology, 11 July 2023, 5 min. Notes made from the video's transcript

**The problem** ([0:00](https://www.youtube.com/watch?v=hB6olelYhr0&t=0s))
- Data volume, cost and AI use have grown; siloed warehouses get expensive for engineering and ML, and lakes can turn into swamps.
- Stated needs: cheaper architecture, unified access across hybrid cloud, faster insight with governance.

**watsonx.data** ([2:02](https://www.youtube.com/watch?v=hB6olelYhr0&t=122s))
- A shared Iceberg metadata layer over open file formats lets several engines use one copy of data.
- Engines: IBM's Presto and Spark; warehouses such as Db2 and Netezza can be registered.
- Deploys as containers or a managed cloud service; IBM claims up to 50% lower warehouse cost through workload optimisation.
- Fits a data fabric and integrates with IBM governance and third-party tools.

## ['2nd Fastest Enrollment of Gen AI Course From India', Says Andrew Ng](https://www.youtube.com/watch?v=Bvj-I7ouCQM)
moneycontrol Global AI Conclave: Andrew Ng, live from the US, 16 December 2023, 38 min. Notes made from YouTube's auto-generated transcript

**India and generative AI** ([1:07](https://www.youtube.com/watch?v=Bvj-I7ouCQM&t=67s))
- His "Generative AI for Everyone" course drew 90,000 enrolments in a month, 20,000 from India, second only to the US.
- He cites LinkedIn data putting India top for AI skill penetration.

**Regulation** ([3:10](https://www.youtube.com/watch?v=Bvj-I7ouCQM&t=190s))
- Extinction fears are overblown; regulate applications (medical devices, lending, cars), not models or model size.
- Stifling open source would hurt every country without its own frontier lab.
- Coherent rules across countries would help start-ups scale.

**Where the opportunity is** ([8:42](https://www.youtube.com/watch?v=Bvj-I7ouCQM&t=522s))
- The US leads; the application layer is less crowded and must be worth more than the infrastructure beneath it.
- AI automates tasks rather than whole jobs; people need training to use it.
- OpenAI's board drama he puts down to its unusual structure.

**Audience questions** ([17:14](https://www.youtube.com/watch?v=Bvj-I7ouCQM&t=1034s))
- Do not chase every new model; a few that are small enough to deploy usually suffice.
- National or local-language models may address cultural bias and token cost.
- The main roadblock is the slow work of finding and building use cases; prompting makes prototypes take days.
- Next: vision and multimodal models and autonomous agents.
- Quantisation makes it practical to run models on a laptop, useful for sensitive data.

## [Fivetran Demo: Move Data between SAP and Snowflake Using Fivetran LDP](https://www.youtube.com/watch?v=Pnf8BTnfhjs)
Fivetran (unlisted): David Millman, partner engineer, 13 July 2023, 10 min. Notes made from YouTube's auto-generated transcript

**Setup** ([0:23](https://www.youtube.com/watch?v=Pnf8BTnfhjs&t=23s))
- Source is SAP (ECC or S4) on HANA; an LDP agent runs beside HANA, and Snowflake needs no agent.
- A database connection does the historical load; the agent reads the HANA log for ongoing change capture.
- The destination schema must already exist in Snowflake.

**Channel and load** ([4:14](https://www.youtube.com/watch?v=Pnf8BTnfhjs&t=254s))
- A one-to-one replication channel; tables can be picked individually or by SAP business module, with readable names drawn from SAP metadata.
- "Refresh" runs the historical load, creating missing target tables, after which real-time capture and integrate cycles start.

## [Sponsored by: LTIMindtree, Fast-Track to Future with GenAI-Powered Lakehouse](https://www.youtube.com/watch?v=zoElBxJnA-o)
Databricks Data + AI Summit: Abhishek Patel (LTIMindtree) and Xue Yang (Databricks), 26 July 2023, 19 min. Notes made from YouTube's auto-generated transcript

**Why generative AI** ([2:15](https://www.youtube.com/watch?v=zoElBxJnA-o&t=135s))
- Interest reaches non-technical people; forecasts are cited for drug discovery, marketing content and AI spend.

**Migration pain points** ([4:42](https://www.youtube.com/watch?v=zoElBxJnA-o&t=282s))
- Manual effort, lift-and-shift code not optimised for Databricks, weak test cases and missing documentation.

**Databricks offering** ([6:49](https://www.youtube.com/watch?v=zoElBxJnA-o&t=409s))
- One platform to build, fine-tune, deploy and monitor; external model APIs, the open Dolly model and dataset, MLflow, a coming vector database, and Unity Catalog governance.

**Accelerator demo** ([10:01](https://www.youtube.com/watch?v=zoElBxJnA-o&t=601s))
- Converts Teradata objects to PySpark with Azure OpenAI, then optimises, comments, documents and generates test cases with data.

**Risks** ([15:32](https://www.youtube.com/watch?v=zoElBxJnA-o&t=932s))
- Pace outrunning understanding, convincing phishing, code leaving for public models, copyright ownership and job concerns.

## [Video unavailable (private)](https://www.youtube.com/watch?v=Ardo9Il3GG8)
Checked 27 December 2026
- YouTube shows this video as private, so no notes could be made.

## [Video unavailable (private)](https://www.youtube.com/watch?v=KvWrVz8ASVQ)
Checked 27 December 2026
- YouTube shows this video as private, so no notes could be made.

## [Data Mesh in Action: Building Data Mesh Architecture Pattern with LTI Canvas Alcazar](https://www.youtube.com/watch?v=qVbRx6717qY)
Databricks Data + AI Summit: Abhishek Patel (LTI), 19 July 2022, 40 min. Notes made from YouTube's auto-generated transcript

**Four pillars** ([2:07](https://www.youtube.com/watch?v=qVbRx6717qY&t=127s))
- Domains, data as a product, self-service infrastructure and federated computational governance, which is built in and not optional.

**Benefits** ([5:09](https://www.youtube.com/watch?v=qVbRx6717qY&t=309s))
- Monetisation, faster delivery, better quality, one owner for each KPI definition and uniform governance.

**Organisation** ([6:23](https://www.youtube.com/watch?v=qVbRx6717qY&t=383s))
- Domains build their own products; central IT provides the platform and governance instead of doing the development.

**Lakehouse fit** ([7:26](https://www.youtube.com/watch?v=qVbRx6717qY&t=446s))
- One platform with multi-cloud, ACID tables, schema enforcement, SQL endpoints and streaming.

**Roles** ([11:34](https://www.youtube.com/watch?v=qVbRx6717qY&t=694s))
- Provisioner creates the domain (a workspace); owner manages access and approvals; developer builds; consumer browses and subscribes.

**Demo** ([13:09](https://www.youtube.com/watch?v=qVbRx6717qY&t=789s))
- Build a product with dbt, mask a sensitive column, get owner approval, mark it trusted after audit, publish to an internal marketplace, then approve a subscription.

**Cautions** ([31:03](https://www.youtube.com/watch?v=qVbRx6717qY&t=1863s))
- Not for everyone and not a replacement for a warehouse or lake; needs technical domain teams and a mindset change, and can become a data mess.

## [Video unavailable (private)](https://www.youtube.com/watch?v=eHTCR1BDhhA)
Checked 27 December 2026
- YouTube shows this video as private, so no notes could be made.

## [Dean Paron shows the impact of the new Azure Stack Edge Rugged Series](https://www.youtube.com/watch?v=ciSkeL7nZ8U)
Microsoft Bay Area: Dean Paron, 31 October 2019, 6 min. Notes made from YouTube's auto-generated transcript (the talk calls the product Azure Data Box Edge)

**Edge computing** ([0:27](https://www.youtube.com/watch?v=ciSkeL7nZ8U&t=27s))
- Bringing cloud capabilities such as machine learning to places with poor or no connectivity.

**Ebola use case** ([1:13](https://www.youtube.com/watch?v=ciSkeL7nZ8U&t=73s))
- A USAID team in Liberia had to sort scattered information by hand.

**Offline search demo** ([1:56](https://www.youtube.com/watch?v=ciSkeL7nZ8U&t=116s))
- OCR on images, French-to-English translation and handwriting recognition, all running disconnected.

**Portable version** ([4:26](https://www.youtube.com/watch?v=ciSkeL7nZ8U&t=266s))
- Ruggedised (810G), under 10 pounds with battery, fits in a backpack; aimed at disaster relief, research and search and rescue.

## [Introducing the Next Generation Data Science Workspace, Keynote Spark + AI Summit 2020](https://www.youtube.com/watch?v=HsfMmBfQtvI)
Databricks: Clemens Mewald with a demo by Lauren Richie, 25 June 2020, 18 min. Notes made from the video's transcript

**Why** ([2:12](https://www.youtube.com/watch?v=HsfMmBfQtvI&t=132s))
- A cited study says only about 15% of Fortune 1000 firms run AI widely in production; laptops, hosted notebooks and production systems each force a trade-off.

**New workspace** ([4:20](https://www.youtube.com/watch?v=HsfMmBfQtvI&t=260s))
- Open and collaborative, Git based, with one environment from experiment to production.

**Features** ([5:37](https://www.youtube.com/watch?v=HsfMmBfQtvI&t=337s))
- Git-backed Projects (preview), environment set up from the repository, Jupyter and RStudio support, co-editing and comments.

**Demo** ([8:47](https://www.youtube.com/watch?v=HsfMmBfQtvI&t=527s))
- Clones a Prophet forecasting example, scales it per store with Koalas, writes to Delta, then schedules it weekly.

**Dashboard** ([16:15](https://www.youtube.com/watch?v=HsfMmBfQtvI&t=975s))
- Notebook widgets let decision makers pick store and forecast without code.

## [Realizing the Vision of the Data Lakehouse, Ali Ghodsi keynote, Spark + AI Summit 2020](https://www.youtube.com/watch?v=g11y-kJHr3I)
Databricks: Ali Ghodsi, 24 June 2020, 15 min. Notes made from the video's transcript

**Why lakehouse** ([0:30](https://www.youtube.com/watch?v=g11y-kJHr3I&t=30s))
- Warehouses suit BI but not video, audio or text, real time or open formats; data lakes hold everything but often become unreliable swamps.

**Delta Lake** ([2:07](https://www.youtube.com/watch?v=g11y-kJHr3I&t=127s))
- A structured transactional layer over low-cost lake storage, in open Parquet.

**Nine data lake problems** ([3:03](https://www.youtube.com/watch?v=g11y-kJHr3I&t=183s))
- Appends while reading, edits for GDPR and CCPA, failed jobs, real time, versions, metadata size, small files, performance and data quality.

**Fixes** ([7:49](https://www.youtube.com/watch?v=g11y-kJHr3I&t=469s))
- ACID transactions solve the first five; Spark handles metadata; indexing and Z-ordering speed queries.

**Quality** ([12:15](https://www.youtube.com/watch?v=g11y-kJHr3I&t=735s))
- Schema enforcement with quarantine, Delta Expectations, and bronze, silver and gold tables.

**Reach** ([13:45](https://www.youtube.com/watch?v=g11y-kJHr3I&t=825s))
- Readable and writable from Hive, Spark, Presto, Redshift, Athena and Snowflake.

## [Delta Engine: High Performance Query Engine for Delta Lake, Keynote Spark + AI Summit 2020](https://www.youtube.com/watch?v=o54YMz8zvCY)
Databricks: Reynold Xin, 24 June 2020, 26 min. Notes made from the video's transcript

**Delta Engine** ([0:56](https://www.youtube.com/watch?v=o54YMz8zvCY&t=56s))
- Compatible with Spark 3.0 APIs: better optimiser (up to 18x on star schemas), native C++ engine and a caching layer (up to 5x scans).

**Why CPU** ([2:36](https://www.youtube.com/watch?v=o54YMz8zvCY&t=156s))
- Storage and network throughput keep rising while clock speed stays near 3 GHz, so CPU is the bottleneck.

**Workloads** ([5:02](https://www.youtube.com/watch?v=o54YMz8zvCY&t=302s))
- Less time for data modelling and many string columns; the aim is speed even on poorly modelled data.

**Photon** ([6:33](https://www.youtube.com/watch?v=o54YMz8zvCY&t=393s))
- Vectorised engine using data-level parallelism (SIMD) and instruction-level parallelism.

**Hash loops** ([13:46](https://www.youtube.com/watch?v=o54YMz8zvCY&t=826s))
- Splitting one large loop into small ones lets the CPU fetch memory in parallel; a 3.3x gain is shown with Photon on.

**Strings** ([19:35](https://www.youtube.com/watch?v=o54YMz8zvCY&t=1175s))
- Fast ASCII detection, then a fixed-length or UTF-8 path; large speed-ups for string functions and over 4x for regular expressions.

**Availability** ([25:46](https://www.youtube.com/watch?v=o54YMz8zvCY&t=1546s))
- Optimiser and cache available; Photon on request.

## [Introducing Apache Spark 3.0, Keynote Spark + AI Summit 2020](https://www.youtube.com/watch?v=p4PkA2huzVc)
Databricks: Matei Zaharia and Brooke Wenig, 24 June 2020, 29 min. Notes made from the video's transcript

**History** ([0:03](https://www.youtube.com/watch?v=p4PkA2huzVc&t=3s))
- Spark turns 10 as open source; it began at Berkeley to make large-scale processing and machine learning easier; released 2010.

**Widening access** ([5:14](https://www.youtube.com/watch?v=p4PkA2huzVc&t=314s))
- Python, R and SQL interfaces, built-in libraries and DataFrames; Python is 68% of notebook commands and about 90% of API calls run on Spark SQL.
- Spark 3.0 runs TPC-DS about 2x faster than the previous version.

**Lessons** ([8:47](https://www.youtube.com/watch?v=p4PkA2huzVc&t=527s))
- Put ease of use first and design APIs that fit normal software practice.

**Spark 3.0** ([10:00](https://www.youtube.com/watch?v=p4PkA2huzVc&t=600s))
- Over 3,000 patches, almost half in Spark SQL. Adaptive Query Execution re-plans at run time (reducers, joins, skew), up to 8x on some queries.
- ANSI SQL dialect, easier pandas UDFs with type hints, faster Arrow exchange with Python and R.

**Ecosystem** ([15:41](https://www.youtube.com/watch?v=p4PkA2huzVc&t=941s))
- Koalas 1.0 (pandas API on Spark, close to 80% coverage, 850,000 downloads a month); scikit-learn, Glow and RAPIDS integrations.

**Demo** ([18:16](https://www.youtube.com/watch?v=p4PkA2huzVc&t=1096s))
- A recipe dataset: pandas fails on 30 GB, Koalas loads it; AQE cuts a join from over a minute to 16 seconds; a model is applied with mapInPandas.

**Next** ([25:11](https://www.youtube.com/watch?v=p4PkA2huzVc&t=1511s))
- Project Zen for Python usability and clearer errors, more adaptive execution, more ANSI SQL.

## [Get ready for TensorFlow Dev Summit 2020](https://www.youtube.com/watch?v=pl_f83pvTGU)
TensorFlow: event promo, 19 February 2020, under 1 min. Notes made from the video's transcript

**Announcement** ([0:03](https://www.youtube.com/watch?v=pl_f83pvTGU&t=3s))
- The TensorFlow Dev Summit is on 11 March, covered on the TensorFlow YouTube channel.

**Topics** ([0:08](https://www.youtube.com/watch?v=pl_f83pvTGU&t=8s))
- Updates for researchers and developers, production scaling and platform improvements.

**Join** ([0:20](https://www.youtube.com/watch?v=pl_f83pvTGU&t=20s))
- Sign up on the summit website and use the #TFDevSummit hashtag.

## [MOSIP Open Source Day](https://www.youtube.com/watch?v=cd2NkVEFajk)
IIIT-Bangalore: Wendy Hall, S. Rajagopalan, the Philippine Statistics Authority and the MOSIP team, streamed 14 February 2020, 1 h 59 min. Notes made from YouTube's auto-generated transcript; names may be misheard

**Opening** ([2:20](https://www.youtube.com/watch?v=cd2NkVEFajk&t=140s))
- MOSIP, a modular open-source identity platform, is presented at its 1.0 release as a major Indian open-source contribution; Morocco and the Philippines are partners.

**Keynote: Wendy Hall** ([8:13](https://www.youtube.com/watch?v=cd2NkVEFajk&t=493s))
- Her "four internets": the open one, the market-led US model, Europe's data-protection model (GDPR) and China's authoritarian model.
- How India handles data governance matters greatly for the next half of the world coming online.

**Why MOSIP** ([23:09](https://www.youtube.com/watch?v=cd2NkVEFajk&t=1389s))
- About a billion people have no identity; custom national ID systems bring vendor lock-in, high cost and poor interoperability.
- It is a configurable, modular platform (biometrics optional), MPL 2.0, with encryption, locking of authentication, virtual IDs and consent.
- A Philippines sandbox has over 10,000 registrations.

**Philippines** ([40:00](https://www.youtube.com/watch?v=cd2NkVEFajk&t=2400s))
- A 2018 law (RA 11055) creates PhilSys; pilot since September 2019 with over 11,000 registered; 5,000 registration kits bought; most citizens to be enrolled by 2022.
- MOSIP was chosen for flexibility, open standards, privacy by design and freedom from lock-in.

**Roadmap** ([1:05:13](https://www.youtube.com/watch?v=cd2NkVEFajk&t=3913s))
- 1.0 covers the identity lifecycle and authentication, with reference clients. Next: defects, performance, deployment scripts and a biometric partner test kit.
- 2.0 ideas: cross-border and federated authentication, tablet and offline use, consent framework, tamper-proof logs, storing less biometric data, a marketplace.
- Help wanted in security, databases, apps, fraud analytics and ethical hacking.

**Questions** ([1:21:15](https://www.youtube.com/watch?v=cd2NkVEFajk&t=4875s))
- Governance: executive committee, international advisory group and a technology committee that approves code.
- Priorities follow adopters' needs. Data theft risk is met by certification, consent and open review; about 20% of each country's needs are customised.

**Close** ([1:31:50](https://www.youtube.com/watch?v=cd2NkVEFajk&t=5510s))
- Contributors are recognised; join through mosip.io, GitHub, JIRA and email.

## [Why CDS?](https://www.youtube.com/watch?v=cg6skJ2Eez0)
Marc Schweigert, 11 March 2019, 19 min. Notes made from YouTube's auto-generated transcript

**The question** ([0:00](https://www.youtube.com/watch?v=cg6skJ2Eez0&t=0s))
- Answers "is the Common Data Service just a database as a service?" with no: think Microsoft Access on the web with Azure's scale and enterprise features, grown from the Dynamics 365 extensibility framework.

**Cloud models** ([1:58](https://www.youtube.com/watch?v=cg6skJ2Eez0&t=118s))
- The more you hand to the vendor, the less control you keep. Low-code platforms give SaaS-like management with PaaS-like building blocks.

**Building it yourself** ([4:00](https://www.youtube.com/watch?v=cg6skJ2Eez0&t=240s))
- CDS resembles an N-tier application; on IaaS or even PaaS you would still pay for and manage scaling, redundancy, recovery, patching, security, auditing and compliance.

**What it includes** ([7:53](https://www.youtube.com/watch?v=cg6skJ2Eez0&t=473s))
- Azure AD sign-in, no-code data modelling and row/field security, import through Power Query, offline sync (then coming), model-driven apps, business rules and Flow automation, .NET extensions, reporting, Power BI and a REST API.
- Defining an entity brings tables, views, forms, charts, security and services with it.

**Lifecycle** ([15:21](https://www.youtube.com/watch?v=cg6skJ2Eez0&t=921s))
- Solution packages (zip files) move an app between environments, with source control and Azure DevOps.
- Environments can be added while licensed storage lasts. His conclusion: the question is "why not".

## [Getting Started - Architecture & Key Concepts](https://www.youtube.com/watch?v=dZlBCLLL7UA)
Snowflake, 14 November 2018, 7 min. Notes made from the video's transcript

**Introduction** ([0:00](https://www.youtube.com/watch?v=dZlBCLLL7UA&t=0s))
- Snowflake is a cloud data warehouse delivered as a service: the vendor handles configuration, protection, availability and optimisation.

**Architecture** ([0:48](https://www.youtube.com/watch?v=dZlBCLLL7UA&t=48s))
- It combines shared-disk and shared-nothing ideas in three layers (storage, compute, services) that scale independently.

**Storage** ([1:26](https://www.youtube.com/watch?v=dZlBCLLL7UA&t=86s))
- Structured and semi-structured data (VARIANT for JSON, Parquet) queried with SQL; stored columnar, compressed and AES-256 encrypted.

**Compute** ([2:25](https://www.youtube.com/watch?v=dZlBCLLL7UA&t=145s))
- Independent virtual warehouses share the same data, can be resized without downtime and can separate loading from querying.

**Services and queries** ([3:33](https://www.youtube.com/watch?v=dZlBCLLL7UA&t=213s))
- Handles authentication, security, optimisation and metadata (zero-copy clone, time travel, sharing).
- A query is checked and planned there, then run by a warehouse.

**Management and price** ([5:28](https://www.youtube.com/watch?v=dZlBCLLL7UA&t=328s))
- Little tuning; you pay for storage used and for warehouse size and running time.

## [tableau sep demo](https://www.youtube.com/watch?v=j3cZYxCWWwk)
Super AI, 21 September 2018, 3 min. Notes made from YouTube's auto-generated transcript

**Voice on a Tableau dashboard** ([0:00](https://www.youtube.com/watch?v=j3cZYxCWWwk&t=0s))
- Demo: copy the share link of a Tableau Public hospital dashboard, load it into the company's voice assistant, and its engine reads the parameters.
- A spoken question about the surgical department gets an answer on average treatment cost (about $21,500) and a declining trend in 2018.
- The presenter asks for feedback and for email addresses from those wanting access.

## [Snehal Zaveri, Computer World S.P.C & Manoj Karanth, Mindtree / AWS Summit Bahrain](https://www.youtube.com/watch?v=sX2a5WSdGio)
SiliconANGLE theCUBE: John Furrier with the two guests, 30 September 2018, 15 min. Notes made from the video's transcript

**Setting and partners** ([0:00](https://www.youtube.com/watch?v=sX2a5WSdGio&t=0s))
- AWS was due to open a Middle East region in Bahrain in early 2019.
- Mindtree (about 10 years in cloud; says it did the data work behind India's citizen identity system) partners with Computer World, a Bahrain firm over three decades old.

**Data protection** ([2:52](https://www.youtube.com/watch?v=sX2a5WSdGio&t=172s))
- A local region and a data protection law are first steps; erasure requests are hard when data is scattered, and machine learning can help classify it.

**Cloud journey** ([6:07](https://www.youtube.com/watch?v=sX2a5WSdGio&t=367s))
- Four phases: migrate, optimise, innovate, build cloud-native. Bahrain can leapfrog legacy systems.

**AI and serverless** ([8:46](https://www.youtube.com/watch?v=sX2a5WSdGio&t=526s))
- Serverless and APIs suit banks and fintechs working together and failing fast; containers, microservices and Kubernetes follow.

**Impact of the region** ([10:43](https://www.youtube.com/watch?v=sX2a5WSdGio&t=643s))
- Lower costs from consolidating many ministries' data centres, better security, startups and fintech; a keynote figure put procurement time down 60%.

## [Introduction To Exin Cloud Computing / Exin Cloud Computing Foundation / Simplilearn](https://www.youtube.com/watch?v=A8_9hwC4jO4)
Simplilearn, 15 September 2012, 46 min. Notes made from YouTube's auto-generated transcript; product details reflect 2012

**Course scope** ([0:06](https://www.youtube.com/watch?v=A8_9hwC4jO4&t=6s))
- Preparation for EXIN's Cloud Computing Foundation exam: concepts, implementation, management, security, legal matters and SLAs.

**Deployment and service models** ([5:53](https://www.youtube.com/watch?v=A8_9hwC4jO4&t=353s))
- Private, public and community clouds; SaaS, PaaS and IaaS.
- Traits: on-demand self-service, rapid elasticity, metered use, massive scale, virtualisation, resilience and geographic spread.

**History and building blocks** ([13:40](https://www.youtube.com/watch?v=A8_9hwC4jO4&t=820s))
- Ideas from Licklider and McCarthy in the 1960s; Salesforce (1999), AWS (2002), EC2 (2006); bandwidth growth made it practical.
- Cloud repackages cluster, grid and utility computing plus virtualisation; grid example: SETI volunteers.

**Trends** ([24:36](https://www.youtube.com/watch?v=A8_9hwC4jO4&t=1476s))
- Grid and distributed computing declined while interest in cloud rose from about 2007, driven by cost cutting.

**AWS features** ([31:28](https://www.youtube.com/watch?v=A8_9hwC4jO4&t=1888s))
- EBS storage and snapshots, regions and availability zones (99.95% EC2 SLA), elastic IPs, VPC, CloudWatch, auto scaling, load balancing, HPC clusters, VM import and Marketplace.

**Case studies** ([41:59](https://www.youtube.com/watch?v=A8_9hwC4jO4&t=2519s))
- The New York Times converted its scanned archive to PDFs on 100 rented machines in about a day; NASDAQ stored market data in S3.

**Academic initiative** ([44:57](https://www.youtube.com/watch?v=A8_9hwC4jO4&t=2697s))
- IBM and Google provide a shared open-source cluster (Linux, Hadoop, Xen) for students.

## [Cloud Computing : An Inspiring True Story](https://www.youtube.com/watch?v=eCv7EA9UpxY)
TechThali, 24 May 2014, 1.5 min. Notes made from YouTube's auto-generated transcript

**The problem** ([0:00](https://www.youtube.com/watch?v=eCv7EA9UpxY&t=0s))
- The New York Times wanted its public-domain archive, from 1851 onward, free on the web; articles existed as separate scanned image pieces.
- Stitching them on demand would slow the site, so they were converted to PDFs once: 11 million articles, 4 TB.

**The solution and cost** ([0:40](https://www.youtube.com/watch?v=eCv7EA9UpxY&t=40s))
- Developer Derek Gottfrid used open-source tools on 100 EC2 virtual machines, with 1.5 TB of output stored in S3.
- The job took about 24 hours and cost roughly $240.

## [Platformization of Technology and what it means for Security?](https://www.youtube.com/watch?v=QqeoofTu5nQ)
DSCI panel, 27 July 2018, 65 min. No transcript or captions on YouTube, so notes are from the description only; the discussion itself is not covered

**The panel** ([0:00](https://www.youtube.com/watch?v=QqeoofTu5nQ&t=0s))
- Topic: what consolidation, systematisation, democratisation, coordination and openness in technology platforms mean for security.
- Moderator: Vinayak Godse (Senior Director, DSCI).
- Speakers: Vishal Salvi (CISO, Infosys), Vijay Navaluri (co-founder, TechForce.ai), Manoj Karanth (AVP, Mindtree).

## [The Illustrated Children's Guide to Kubernetes](https://www.youtube.com/watch?v=4ht22ReBjno)
Deis, Inc.: Matt Butcher, illustrated by Bailey Beougher, 9 June 2016, 8 min. Notes made from YouTube's auto-generated transcript

**What Kubernetes is** ([0:00](https://www.youtube.com/watch?v=4ht22ReBjno&t=0s))
- Open-source orchestration for Docker containers: it schedules them onto cluster nodes and keeps the running state matching what the user declared.

**Why containers need it** ([0:49](https://www.youtube.com/watch?v=4ht22ReBjno&t=49s))
- Told as the story of Phippy, a small PHP app. A container isolates an app and its environment, but networking, shared storage, scheduling and load balancing still need handling.

**Core concepts** ([2:44](https://www.youtube.com/watch?v=4ht22ReBjno&t=164s))
- Labels: name tags that can be queried.
- Pod: the basic runnable unit, usually one container, more if tightly coupled.
- Replication controller: keeps any number of copies from a pod template, with scaling, rolling deployments and monitoring.
- Service: a stable IP and port so others can find pods that come and go.
- Volume: storage that appears in the container's file system, backed by local disk, Ceph, Gluster, block storage and others.
- Namespace: groups related objects and isolates them from the rest of the cluster.

## [Adding a layer of AI to Threat Intelligence & Hunting Operations](https://www.youtube.com/watch?v=TYUIQ-ziRqg)
DSCI panel, 2 August 2017, 58 min. No transcript or captions on YouTube, so notes are from the description and the on-screen speaker slide; the discussion itself is not covered

**The panel** ([0:00](https://www.youtube.com/watch?v=TYUIQ-ziRqg&t=0s))
- Speakers on the slide (partly cut off): Amit Gadkari (Director, Khika), Vinayak Pai (Program Director, Advanced Analytics, Digital Business) and Bikash Barai (co-founder, FireCompass).

**Theme, per the description** ([0:00](https://www.youtube.com/watch?v=TYUIQ-ziRqg&t=0s))
- AI, machine learning and NLP are increasingly used to predict, prevent and detect attacks; working with analysts, they are reported to be faster and more accurate than traditional threat intelligence.
- Drivers: the volume of security blogs and reports, and the cost of false positives (estimated at $1.3 million a year per organisation).
- Aim: shorter detection and response times, including malware-family detection for threat hunting.

## [AI²: an AI-driven predictive cybersecurity platform](https://www.youtube.com/watch?v=b6Hf1O_vpwQ)
MIT CSAIL, 19 April 2016, 1.5 min. The video has music but no narration, so notes are from the description and the diagram shown

**The system** ([0:00](https://www.youtube.com/watch?v=b6Hf1O_vpwQ&t=0s))
- Built by CSAIL and the start-up PatternEx; reported to predict 85% of cyber-attacks with continuing input from human experts.

**The loop** ([0:00](https://www.youtube.com/watch?v=b6Hf1O_vpwQ&t=0s))
- Logs become behavioural indicators; unsupervised learning clusters them and surfaces suspicious events.
- An analyst tags which events are real attacks; supervised models learn from the tags and apply them to the next data.

## [Data Science Lifecycle with Zeppelin and Spark](https://www.youtube.com/watch?v=J6Ei1RMG5Xo)
Spark Summit Europe: Moon soo Lee (creator of Apache Zeppelin), 29 October 2015, 29 min. No transcript or captions on YouTube; notes are from public listings of the talk, not from the recording

**What the talk covers, per its abstract elsewhere** ([0:00](https://www.youtube.com/watch?v=J6Ei1RMG5Xo&t=0s))
- How Zeppelin's web notebook and Spark integration support each step of the data science lifecycle: data transformation, exploration, machine learning and reporting.
- Source: https://www.meetup.com/dfw-data-science/events/231891250 (a meetup talk of the same title by the same speaker).

## [BBC on Bitcoin & The Blockchain](https://www.youtube.com/watch?v=2ky3mDUoh74)
BBC report by David Grossman, re-uploaded 11 June 2015, 5.5 min. Notes made from YouTube's auto-generated transcript

**Why it matters** ([0:00](https://www.youtube.com/watch?v=2ky3mDUoh74&t=0s))
- With trust in banking low, blockchain is presented as a fraud-resistant way for parties who do not trust each other to transact; investors and banks are betting on it.

**How it works** ([1:47](https://www.youtube.com/watch?v=2ky3mDUoh74&t=107s))
- Bitcoin needs no central bank: an immutable ledger records ownership, each transfer adds a block, and the whole network holds a copy, so double spending is spotted.

**Other uses** ([2:26](https://www.youtube.com/watch?v=2ky3mDUoh74&t=146s))
- Proving organic produce through the supply chain, pharmaceuticals, luxury goods, music and film piracy, insurance fraud.
- Diamonds: a permanent record of each stone's attributes and custody, to keep out blood diamonds.
- Smart contracts that enforce themselves, such as automatic road-use payments.

**Doubts** ([4:42](https://www.youtube.com/watch?v=2ky3mDUoh74&t=282s))
- Still experimental and possibly costly, since every node holds the same ledger instead of one master copy, and it is unproven.

## [Burden of Dreams - Mindtree Kalinga](https://www.youtube.com/watch?v=cDtk2WCCAP4)
Mindtree Ltd: Subroto Bagchi, 25 March 2015, 5 min. No transcript on YouTube; notes are from the description and chapter titles only

**The power of shared dreams** ([0:00](https://www.youtube.com/watch?v=cDtk2WCCAP4&t=0s))
- What it takes to make a dream possible; welcome to Mindtree Kalinga and its Global Learning Center, designed to create "engineers for tomorrow".
- Four aspects of a memorable organisation: physical, digital and intellectual infrastructure, with emotional infrastructure on top.
- Engineers in a hyper-connected world will need a very different mindset and capabilities.

**Kalinga campus developments** ([1:09](https://www.youtube.com/watch?v=cDtk2WCCAP4&t=69s))

**Innovative soil reuse** ([2:00](https://www.youtube.com/watch?v=cDtk2WCCAP4&t=120s))

**Partnering for meal impact** ([2:45](https://www.youtube.com/watch?v=cDtk2WCCAP4&t=165s))

**Building Mindtree's future** ([3:42](https://www.youtube.com/watch?v=cDtk2WCCAP4&t=222s))

## [Apex Concept](https://www.youtube.com/watch?v=GgVTZxF4KY0)
Anantha C P (unlisted Mindtree concept animation), about 2014, 2 min. No transcript or description; notes are from the on-screen slides, sampled while playing

**APEX: Assortment Planning Excellence** ([0:00](https://www.youtube.com/watch?v=GgVTZxF4KY0&t=0s))
- Internal data (sales transactions, marketing and promotion) and external data feed a unified data mart.
- Mindtree proprietary algorithms produce system-generated assortment recommendations: must sell, cross sell, out of stock.
- A demand planner revises the recommended quantities (supply, target, business needs), which reach a mobile app showing what to sell, how much and when.
- KPIs shown: sales performance, market share, sales patterns, marketing and promotion effectiveness, assortment planning compliance.
- Closes on unified data mart, personalised recommendations and ease of use.

## [Tracing the thoughts of a large language model](https://www.youtube.com/watch?v=Bj9BD2D3DzA)
Anthropic, 27 March 2025, 3 min. Notes made from the video's transcript

**The black box problem** ([0:00](https://www.youtube.com/watch?v=Bj9BD2D3DzA&t=0s))
- Models are trained rather than programmed and learn their own strategies, so we do not know why they answer as they do; opening the box helps only if we can interpret what is inside.

**Observing AI thought** ([0:34](https://www.youtube.com/watch?v=Bj9BD2D3DzA&t=34s))
- Like neuroscience: new tools show some internal concepts and how they connect into circuits.

**Poetry planning** ([1:00](https://www.youtube.com/watch?v=Bj9BD2D3DzA&t=60s))
- Asked for a line rhyming with "grab it" after a carrot, Claude picked "rabbit" before writing the line; "habit" was also under consideration.

**Intervening in the circuit** ([1:43](https://www.youtube.com/watch?v=Bj9BD2D3DzA&t=103s))
- Dampening "rabbit" made it write a different line ending in "habit", strong evidence that it plans ahead.

**Why it matters** ([2:08](https://www.youtube.com/watch?v=Bj9BD2D3DzA&t=128s))
- Reading a model's thinking should help make models safer and more reliable, and check they do what was intended.

## [AI Snake Oil: What AI Can Do, What It Can't, and How to Tell the Difference](https://www.youtube.com/watch?v=C3TqcUEFR58)
MIT Stone Center: Arvind Narayanan with Daron Acemoglu, 22 April 2025, 57 min. Notes made from the video's transcript

**Why the book** ([5:45](https://www.youtube.com/watch?v=C3TqcUEFR58&t=345s))
- AI video-interview hiring tools claimed to judge job fit; no evidence has been released that they work, and small changes such as a bookshelf or glasses moved scores.

**Predictive and generative AI** ([9:20](https://www.youtube.com/watch?v=C3TqcUEFR58&t=560s))
- AI is an umbrella term. Predictive AI makes consequential decisions about people from guesses about their future; in criminal risk scoring accuracy is under 70% AUC.
- Generative AI is useful to nearly every knowledge worker, but releases have been irresponsible: faulty AI books, nude-image apps, traumatic low-paid annotation work.

**A frame for judging applications** ([19:57](https://www.youtube.com/watch?v=C3TqcUEFR58&t=1197s))
- Ask both how well it works and how harmful it is: some things harm because they fail (cheating detectors), others because they work well (mass surveillance).
- Reliable AI fades into the background and stops being called AI (spell check, autocomplete).
- Fixes: do not deploy inherently harmful or overhyped uses, add guardrails, limit company power and share benefits.

**AI as normal technology** ([24:56](https://www.youtube.com/watch?v=C3TqcUEFR58&t=1496s))
- A follow-up paper: transformative effects that unfold over decades, between the utopia, doom and passing-fad narratives.

**Fireside chat with Acemoglu** ([27:00](https://www.youtube.com/watch?v=C3TqcUEFR58&t=1620s))
- The deeper objection to predictive AI is power exercised over individuals, even if accuracy improved.
- Capable models are not yet reliable products; tacit knowledge has to be learned by deploying sector by sector, as self-driving cars did.
- AGI timelines have been wrong for 70 years; real experiments, scale and ethics limit how fast new knowledge comes.
- The market does not yet reward worker-helping AI; regulation or public-interest developers are needed.

**Audience questions** ([43:45](https://www.youtube.com/watch?v=C3TqcUEFR58&t=2625s))
- Use generative AI only where checking the answer is easier than doing the work yourself.
- Algorithmic bias is mainly a problem of incentives, transparency and law, not code; a two-variable model (age, prior arrests) matches complex risk tools.
- AI research herds; funding should back more diverse ideas.
- Public fear is largely about capitalism and worker protection; communication should improve in both directions.

## [A Conversation with the Founder of ChatGPT (Sam Altman, World Governments Summit)](https://www.youtube.com/watch?v=cYklSPyE2dI)
World Governments Summit, 15 February 2024, 20 min. Notes made from YouTube's auto-generated transcript

**Why build it** ([0:30](https://www.youtube.com/watch?v=cYklSPyE2dI&t=30s))
- Cheap, abundant intelligence (with abundant energy) could give everyone a tutor and medical advice and speed up science. How far off that is, he says nobody knows.

**Education and government** ([2:46](https://www.youtube.com/watch?v=cYklSPyE2dI&t=166s))
- Schools rushed to ban ChatGPT, then embraced it quickly; governments should experiment with it and write the rule book together.

**Where models are** ([5:50](https://www.youtube.com/watch?v=cYklSPyE2dI&t=350s))
- Today's systems are like the first black-and-white mobile phones; far better in a few years and remarkable in a decade.
- What matters about the next model is that it is smarter, so better at everything.

**Regulation** ([8:32](https://www.youtube.com/watch?v=cYklSPyE2dI&t=512s))
- As a one-day UAE AI minister he would set up a regulatory sandbox and regulate from what goes wrong and right.
- Eventually a global body like the IAEA to audit the most powerful systems; the UAE could lead the talks.
- Still a time for debate, but an action plan with worldwide buy-in is needed within a few years.

**Open source** ([13:55](https://www.youtube.com/watch?v=cYklSPyE2dI&t=835s))
- Expect OpenAI to open source more over time; what and when is undecided.

**Risks and optimism** ([15:45](https://www.youtube.com/watch?v=cYklSPyE2dI&t=945s))
- His main worry is subtle societal misalignment rather than killer robots; he expects things to go tremendously well if risks are managed.

**Advice to the young** ([18:30](https://www.youtube.com/watch?v=cYklSPyE2dI&t=1110s))
- It is the best time to come of age: use the tools, start companies, create.

## [A Chat with Andrew on MLOps: From Model-centric to Data-centric AI](https://www.youtube.com/watch?v=06-AZXmwHjo)
DeepLearning.AI, Andrew Ng, streamed 24 March 2021, 60 min. Notes made from YouTube's auto-generated transcript

**Code versus data** ([1:07](https://www.youtube.com/watch?v=06-AZXmwHjo&t=67s))
- An AI system is code plus data; for many problems, holding the model fixed and systematically improving data pays more.
- Steel defect case: baseline 76.2% against a 90% target; model work added nothing, data work added about 17 points in two weeks.

**Data is food for AI** ([7:03](https://www.youtube.com/watch?v=06-AZXmwHjo&t=423s))
- Preparing data is often said to be 80% of the work, yet 99 of 100 recent paper abstracts he skimmed were about models.

**Consistent labels** ([11:09](https://www.youtube.com/watch?v=06-AZXmwHjo&t=669s))
- Different but reasonable labelling conventions hurt when mixed: have two labellers label a sample, measure disagreement and revise the instructions.

**Small data** ([24:00](https://www.youtube.com/watch?v=06-AZXmwHjo&t=1440s))
- Clean labels matter most with small data sets, common outside consumer internet; with 500 examples and 12% noise, fixing 60 labels is worth about as much as 500 more examples.
- Long tails make big data problems partly small data problems (search, self-driving, recommendations).

**Life cycle and MLOps** ([32:07](https://www.youtube.com/watch?v=06-AZXmwHjo&t=1927s))
- Use error analysis to decide which data to collect, augment or relabel; deployment is about halfway, since data drifts.
- MLOps' main job is consistently high-quality data at every stage; move from big data to good data.

**Questions** ([48:42](https://www.youtube.com/watch?v=06-AZXmwHjo&t=2922s))
- Model work still matters; try simpler data fixes before synthetic data.
- MLOps tools will often need to be industry-specific, and small teams can win with domain data.

## [Humans In The Loop: Official Trailer](https://www.youtube.com/watch?v=t0bB5X98TrQ)
Netflix India, 31 October 2025, 1:52. Notes made from the video's transcript and description

**Premise** ([0:00](https://www.youtube.com/watch?v=t0bB5X98TrQ&t=0s))
- A film by Aranya Sahay: an indigenous woman from Jharkhand, a single mother, starts labelling data for AI while raising her children.

**The dispute over a label** ([0:00](https://www.youtube.com/watch?v=t0bB5X98TrQ&t=0s))
- Nehma will not mark an insect as a pest, because it eats only the rotten parts and helps the plant survive.
- She compares AI to a child that learns wrong things if fed wrong information.
- Her manager answers that the client decides what counts as a pest and her job is only to label.

## [Ep 283: The Forgotten Greatness of PV Narasimha Rao (The Seen and the Unseen)](https://www.youtube.com/watch?v=kGxucyjgcUo)
Amit Varma with Vinay Sitapati (political scientist, author of Half-Lion), 27 June 2022, 4 h 22 min. Notes made from the video's auto-generated transcript; political judgements below are the speakers'

**Judging leaders, and how to argue about the BJP** ([0:00](https://www.youtube.com/watch?v=kGxucyjgcUo&t=0s))
- Varma opens by asking how much of what happens under a leader is down to that leader.
- Sitapati says no solid evidence shows the RSS was involved in Gandhi's murder, though Godse shared its criticisms of Gandhi.
- He says the real charge against Hindutva today is majoritarianism and its treatment of Muslims, and that weak allegations hurt critics.
- Liberalisation is now broad political common sense; Hindu nationalism, by contrast, gets little ideologically mixed peer debate.

**Bombay childhood, tolerance and groups** ([20:10](https://www.youtube.com/watch?v=kGxucyjgcUo&t=1210s))
- The walk from Bandra station through Muslim, Jain, Marathi and Catholic areas taught him coexistence.
- Indians live largely in segregated groups yet tolerate each other; he wants group life kept private and individual conduct in public.
- Varma worries that group identity can break into large-scale violence.

**Sitapati's path and mentors** ([36:03](https://www.youtube.com/watch?v=kGxucyjgcUo&t=2163s))
- Rishi Valley, National Law School, Harvard Law, the Indian Express, a Princeton PhD, then Ashoka University.
- Harvard showed him he could do what he enjoyed and that corporate law was not for him.
- From Shekhar Gupta and Raj Kamal Jha he took storytelling, keeping the writer out of the story and resisting left or right categories.

**Cards dealt, and 1984** ([54:10](https://www.youtube.com/watch?v=kGxucyjgcUo&t=3250s))
- Rao could not control his cards (child marriage, minority government, crisis, party rivals), only how he played them.
- As home minister in 1984 he accepted an order that police report to the prime minister's office; Sitapati judges him harshly for protecting his career.

**Writing history and biography** ([1:11:17](https://www.youtube.com/watch?v=kGxucyjgcUo&t=4277s))
- Nothing in history was inevitable, though writers must remember readers know how it ended.
- He calls himself a political scientist interested in causes, using archives and many interviews.
- Disagree with strong scholars such as Romila Thapar respectfully and with equal rigour.
- Contentious claims need several sources; transparency earns the reader's trust.
- Make hard economics readable with stories ("honey" with the medicine).

**Research and writing method** ([1:59:30](https://www.youtube.com/watch?v=kGxucyjgcUo&t=7170s))
- Write before research feels complete; leave gaps and fill them later.
- Start with a mock table of contents, file notes under chapter and section, and be willing to drop ideas.
- His central question for the book: how to bring change without holding much power.
- Teaching at Ashoka and Princeton sharpened his work.

**The archives and the man** ([2:19:40](https://www.youtube.com/watch?v=kGxucyjgcUo&t=8380s))
- Rao's son gave him about 45 cartons of private papers and diaries, backed by some 100 interviews.
- Rao was a lonely introvert who was also curious and action-oriented: part Hamlet, part Don Quixote, hence "half lion".
- He knew many languages and taught himself computer programming in his sixties.

**Chief minister, parties and exile** ([2:47:35](https://www.youtube.com/watch?v=kGxucyjgcUo&t=10055s))
- Pushing land reform as Andhra chief minister cost him the job; he learned to reform quietly while claiming continuity.
- Sitapati dates the hollowing of Congress to Indira Gandhi and argues it was not inevitable; Varma is less sure.
- Sitapati argues Modi and Amit Shah build the BJP as an institution.
- Rao used spells out of power to read and learn, and avoided rash moves.

**Ministries under Indira and Rajiv** ([3:10:40](https://www.youtube.com/watch?v=kGxucyjgcUo&t=11440s))
- His economics stayed protectionist until 1991, though his foreign policy views softened earlier.
- As minister he drafted well, mastered his subjects and acted, for example on Navodaya schools.
- After Rajiv Gandhi's death he deflected an offer of the party presidency that he suspected was a trap.

**1991 and the reforms** ([3:40:00](https://www.youtube.com/watch?v=kGxucyjgcUo&t=13200s))
- Cabinet secretary Naresh Chandra's note set out the case for ending the licence-permit raj.
- Rao kept the industry ministry and chose Manmohan Singh as finance minister for his honesty and experience.
- Changes were framed as continuing Nehru and Rajiv; he survived confidence votes partly through inducements and splits.
- Reforms in telecom, banking and aviation came after the crisis had passed, so IMF pressure does not explain them.
- Agriculture, labour, health and education saw too little.

**Babri Masjid, nuclear programme and legacy** ([4:06:40](https://www.youtube.com/watch?v=kGxucyjgcUo&t=14800s))
- Sitapati calls not imposing central rule an error, but says Rao lacked political cover and has been unfairly maligned.
- He says Rao advanced the nuclear and delivery programmes and left testing ready for his successor, Vajpayee.
- Congress sidelined him after death; Sitapati wants his record of transforming India remembered.
- Reading picks: Upinder Singh's Ancient India: Culture of Contradictions and Brideshead Revisited.
