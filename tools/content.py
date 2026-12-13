# Lesson content for every page.
# Paragraphs are the author's text with American spelling and the light fixes the reviewer asked for.
# Everything else (examples, diagrams, activities, answer explanations) was added on top.
# In-text citations use MLA style and match entries in citations.py.

LESSONS = {}

def L(num, **kw):
    LESSONS[num] = kw

# ------------------------------------------------------------------ 1.1
L("1.1",
  paragraphs=[
    "Many computer programs are based on a set of instructions, which are written by a ‘programmer’. Computers then perform these instructions in exactly the same way each time. Problems can occur if something happens that wasn’t anticipated by the programmer, as computers are unable to solve problems for themselves.",
    "Artificial Intelligence (AI) does things differently. Machines use AI to perform activities that would usually require people to use their minds: for example, analyzing speech, identifying faces in pictures, and suggesting new videos to watch. Alongside setting out specific rules (as with conventional computer programs), advanced AI analyzes vast amounts of information (known as data) to recognize trends and make intelligent assumptions. According to Stanford’s AI Index Report, AI has made significant advances in recent years, helped by computers becoming much quicker and having access to vastly increased volumes of data to analyze.",
  ],
  examples=[
    ("AI is everywhere, but opinions differ", "Stanford’s 2025 AI Index surveyed people in many countries about AI. In Indonesia, 80% of people said AI products do more good than harm. In the United States, only 39% said the same (<em>2025 AI Index Report</em>)."),
    ("One definition, many uses", "IBM describes AI as technology that lets computers “simulate human learning, comprehension, problem solving, decision making, creativity and autonomy” (“What Is Artificial Intelligence”). That one idea covers face unlock, video recommendations and voice assistants."),
  ],
  diagram="rules_vs_ai",
  caption="A regular program follows rules a person wrote. An AI system learns patterns from data and uses them to make predictions.",
  activity=dict(type="sort",
    intro="Is each one a regular program following fixed rules, or AI learning from data? Pick an answer for each. You’ll see right away if you got it.",
    options=["Fixed rules", "AI"],
    items=[
      ("A calculator adding 2 + 2", "Fixed rules", "It runs the same exact steps every time. Nothing is learned.", "Does a calculator ever learn from examples?"),
      ("A phone unlocking when it sees your face", "AI", "Face unlock learned what faces look like from huge numbers of examples.", "Could anyone write a rule for every possible face?"),
      ("A microwave timer counting down", "Fixed rules", "A timer just follows its instructions. It never changes how it works.", "Does the timer get better over time?"),
      ("A video app suggesting what to watch next", "AI", "It spots patterns in what you and similar viewers have watched.", "Where do the suggestions come from?"),
      ("A spam filter that improves as people mark junk email", "AI", "Each email marked as spam is new data it learns from.", "Notice the word “improves”."),
    ]),
  quiz=[
    dict(q="How is AI different from a regular computer program?", answer="B", options=[
      ("Regular programs follow rules, and AI never uses any rules at all", "Not quite. The lesson says AI works “alongside setting out specific rules”, so AI still uses rules. It adds learning from data."),
      ("AI learns patterns from examples instead of only following strict, step-by-step rules", "Right. Regular programs only do what they were told. AI also finds patterns in data."),
      ("AI can work without any data", "No. Data is what AI learns from. Without data there is nothing to find patterns in."),
      ("Regular programs can solve problems their programmer never planned for", "That’s the opposite. The lesson says regular programs get stuck when something unexpected happens."),
    ]),
    dict(q="Which of these is an everyday example of AI?", answer="B", options=[
      ("Turning on a lamp with a smart plug timer", "A timer just follows a schedule someone set. It doesn’t learn anything."),
      ("Your phone unlocking when it recognizes your face", "Right. Identifying faces is one of the examples in the lesson."),
      ("A digital alarm clock going off at 7:00", "An alarm follows one fixed rule: ring at 7:00. That isn’t AI."),
      ("A spreadsheet adding up a column of numbers", "Adding numbers is a fixed rule. The spreadsheet isn’t learning patterns."),
    ]),
    dict(q="According to Stanford’s AI research, why has AI improved so quickly?", answer="A", options=[
      ("Computers are faster and have huge amounts of data to learn from", "Right. The lesson names both reasons: quicker computers and much more data."),
      ("Programmers now write a rule for every possible situation", "No. Writing every rule by hand is the old approach, and it doesn’t scale."),
      ("Phones now have bigger screens", "Screen size doesn’t change how well AI learns."),
      ("AI programs no longer need data", "It’s the reverse. More data is one of the main reasons AI improved."),
    ]),
    dict(type="tf", q="True or False: AI is just one single app on a smartphone.", answer="F",
      why_true="Not quite. AI isn’t one app. It’s a whole field of computer science.",
      why_false="Right. AI is a whole branch of computer science that powers many different apps and tools."),
  ])

# ------------------------------------------------------------------ 1.2
L("1.2",
  paragraphs=[
    "How can we train computers to recognize (for example) a golden retriever versus a blueberry muffin? Rather than analyzing each pixel manually, which would be impractical, scientists use Machine Learning: a subset of artificial intelligence that allows computers to teach themselves new skills using data.",
    "There are three types of Machine Learning. Supervised learning involves providing an AI with numerous ‘examples’, pre-tagged with correct information (such as images tagged as either ‘Dog’ or ‘Muffin’), so that the AI can analyze and work out for itself what defines each category. Unsupervised learning sees machines analyzing large sets of unlabeled data and then organizing items into groups based on similarities (for instance, identifying which pieces of music share common rhythms, without being given information about music types). Finally, reinforcement learning works like rewarding a dog for performing behaviors correctly (or playing computer games to progress through levels). Points are awarded to the AI for correctly performing tasks, while points are deducted for incorrect actions. Eventually the AI identifies the best approach to a task. Once it is trained, engineers check how well an AI has performed by presenting it with completely new (unseen) examples, to confirm that it has learned, rather than simply memorized, how to perform a task.",
  ],
  examples=[
    ("Labels are the key to supervised learning", "Google Cloud explains that supervised learning uses labeled training data to connect a feature to a label, like a photo to the word “dog”. The more good examples a model sees, the better it tends to get (“What Is Machine Learning”)."),
    ("Bad data in, bad results out", "Google Cloud also warns that a model’s results depend on the data it learns from. If the training data is biased, the results will be biased too (“What Is Machine Learning”). You’ll see this again in Lesson 3.2."),
  ],
  diagram="three_learning",
  caption="The three types of machine learning, side by side.",
  activity=dict(type="sort",
    intro="Which type of machine learning is each example using?",
    options=["Supervised", "Unsupervised", "Reinforcement"],
    items=[
      ("Learning to spot cats from 10,000 photos labeled “cat” or “not cat”", "Supervised", "Every photo came with the right answer attached.", "Look at the word “labeled”."),
      ("A robot vacuum earning points when it cleans without bumping into things", "Reinforcement", "Rewards for good actions and penalties for bad ones are reinforcement learning.", "What happens when it does well?"),
      ("A store grouping shoppers with similar habits, with no groups given ahead of time", "Unsupervised", "Nobody told it what the groups were. It found them on its own.", "Was the AI told what the groups were?"),
      ("An AI learning a racing game by getting a higher score for faster laps", "Reinforcement", "The score works like a reward, so it’s learning by trial and error.", "Think about the points."),
      ("Sorting songs into playlists by rhythm without knowing their genres", "Unsupervised", "This is the music example from the lesson: grouping without labels.", "Were the songs labeled with genres?"),
    ]),
  quiz=[
    dict(q="Which type of learning is most like studying with labeled flashcards?", answer="A", options=[
      ("Supervised learning", "Right. Each flashcard has the answer on the back, just like labeled training examples."),
      ("Unsupervised learning", "Unsupervised learning uses data with no labels, so it’s like flashcards with no answers."),
      ("Reinforcement learning", "Reinforcement learning uses rewards for actions, not answer keys."),
      ("Reactive memory", "Reactive describes a type of AI that doesn’t store past information. It isn’t a way of learning."),
    ]),
    dict(q="An AI learning how to win a video game by earning points for good moves is using:", answer="C", options=[
      ("Supervised learning", "Supervised learning needs labeled examples. Here the AI learns from points."),
      ("Unsupervised learning", "Unsupervised learning groups unlabeled data. It doesn’t use rewards."),
      ("Reinforcement learning", "Right. Points for good moves and deductions for bad ones is reinforcement learning."),
      ("Limited memory AI", "Limited memory describes how much information an AI keeps (Lesson 1.3). It isn’t a type of learning."),
    ]),
    dict(q="What happens during unsupervised learning?", answer="B", options=[
      ("A human labels every example before the AI starts", "That describes supervised learning."),
      ("The AI groups similar items together from data that has no labels", "Right. Like the music example: it finds groups without being told the categories."),
      ("The AI earns points for correct moves", "That’s reinforcement learning."),
      ("The AI memorizes answers without finding any patterns", "The lesson says the goal is to learn, not just to memorize."),
    ]),
    dict(type="tf", q="True or False: Machine learning allows a computer to get better at a task through practice with data.", answer="T",
      why_true="Right. That’s the core idea of machine learning: improving from data instead of being given every rule.",
      why_false="Not quite. Machine learning is exactly how computers improve at a task by learning from data."),
  ])

# ------------------------------------------------------------------ 1.3
L("1.3",
  paragraphs=[
    "In films and computer games, robots are able to ‘chat’, experience feelings and control spacecraft, while also solving problems. However, real-life AI doesn’t work this way. Specialists recognize two key types of AI. First, there is Narrow AI (or Weak AI), which has been designed to perform one particular task (or a small number of tasks) extremely well. All current AI, such as virtual assistants, computerized chess players and email filtering programs, falls into this category. While a chess-playing AI can beat the world’s most skilled players at chess, it cannot, for instance, drive a vehicle or write a school essay. Artificial General Intelligence (AGI) is a proposed form of future AI that would be able to learn and adapt to perform any task, just as humans can. To date, scientists have not created AGI. It remains purely theoretical and appears mostly in fiction.",
    "Separately, experts look at how much information an AI can store. Reactive AI only analyzes information at a given moment, for instance a basic computer game program that responds to your last action without storing any previous information. Limited memory AI analyzes both past and current information to help make more informed decisions. For instance, self-driving vehicles analyze the speeds of surrounding vehicles over a short period of time. Similarly, chat programs can recall information from two messages ago.",
  ],
  examples=[
    ("A famous reactive machine", "IBM gives its chess computer Deep Blue, which beat world champion Garry Kasparov, as an example of a reactive machine. It looked only at the board in front of it and kept no memory of past games (“Understanding the Different Types”)."),
    ("Narrow AI you’ve already used", "IBM lists Siri, Amazon’s Alexa and IBM Watson as examples of Narrow AI. Each is very good at a limited set of tasks (“Understanding the Different Types”)."),
  ],
  diagram="ai_types",
  caption="Two ways to sort AI: by what it can do, and by how much it remembers.",
  activity=dict(type="sort",
    intro="Sort each description. Is it Narrow AI that exists today, or AGI that is still theoretical?",
    options=["Narrow AI (exists)", "AGI (theoretical)"],
    items=[
      ("A chess program that beats grandmasters but can’t do anything else", "Narrow AI (exists)", "Brilliant at one task and nothing else: that’s Narrow AI.", "Can it do any task other than chess?"),
      ("A machine that could learn any job a person can do", "AGI (theoretical)", "Learning any task like a human is the definition of AGI, which doesn’t exist yet.", "Does this exist today?"),
      ("A voice assistant that sets timers and answers questions", "Narrow AI (exists)", "IBM lists voice assistants like Siri and Alexa as Narrow AI.", "Is it doing a limited set of tasks?"),
      ("A movie robot that has real feelings and flies a spaceship", "AGI (theoretical)", "The lesson says this kind of AI only exists in fiction.", "Where does the lesson say robots like this appear?"),
      ("A self-driving car that tracks nearby cars’ speeds", "Narrow AI (exists)", "It’s built for one job, driving. It also uses limited memory.", "Could the same car also write your essay?"),
    ]),
  quiz=[
    dict(q="Every real-world AI app and tool used today belongs to which category?", answer="A", options=[
      ("Narrow AI", "Right. The lesson says all current AI is Narrow AI."),
      ("Artificial General Intelligence (AGI)", "AGI hasn’t been created yet. It’s still theoretical."),
      ("Super AI", "Super AI would go beyond human thinking. It’s even more theoretical than AGI."),
      ("Self-aware AI", "No AI today is self-aware. That idea belongs to fiction."),
    ]),
    dict(q="Why can’t a world-champion chess AI also drive a school bus?", answer="A", options=[
      ("Because it is Narrow AI built for one specific task", "Right. Narrow AI is excellent at its task but can’t switch to a different one."),
      ("Because it hasn’t practiced driving yet, but it could learn quickly", "A Narrow AI can’t just pick up a new skill. Learning any task would make it AGI."),
      ("Because it is a reactive machine, and reactive machines can only play games", "Reactive machines can do other jobs too. The problem is that this AI is built only for chess."),
      ("Because chess AI is less powerful than a phone", "Chess AI can beat the best human players. Power isn’t the issue."),
    ]),
    dict(q="Which statement about Artificial General Intelligence (AGI) is true?", answer="B", options=[
      ("It already powers today’s voice assistants", "Voice assistants are Narrow AI. AGI doesn’t exist yet."),
      ("It is a theoretical future goal that does not exist yet", "Right. The lesson says scientists have not created AGI."),
      ("It is another name for limited memory AI", "Limited memory is about storing information. AGI is about doing any task."),
      ("It was first created to play chess", "Chess AI is a classic example of Narrow AI, not AGI."),
    ]),
    dict(q="How is “limited memory” AI different from a “reactive machine”?", answer="A", options=[
      ("Limited memory AI uses recent context or past data to guide its choices", "Right. Like a self-driving car tracking other cars’ speeds over a few seconds."),
      ("Reactive machines remember everything forever", "It’s the opposite. Reactive machines store no previous information."),
      ("Limited memory AI is a type of AGI", "Both reactive and limited memory AI exist today, so both are Narrow AI."),
      ("Reactive machines are newer and more advanced", "Reactive machines are the simplest kind, like Deep Blue."),
    ]),
  ])

# ------------------------------------------------------------------ 1.4
L("1.4",
  paragraphs=[
    "Apart from mobile phones and computer games, AI is also being used to support many adults’ jobs. In health care, for example, the National Institutes of Health (NIH) describes how AI supports doctors and researchers, working as a smart ‘computer assistant’. It can analyze medical data (for example, X-rays) to spot early signs of illness. AI also helps researchers test new medicines quickly. Beyond health care, AI is used in many other industries. Farmers use AI to recognize weeds in large fields, so they can water or treat only the sections of land that need it. Transportation and delivery companies use AI to analyze traffic flow and find the best routes, which cuts travel time and saves fuel. Banks use AI to analyze customers’ spending patterns. If a bank spots anything that looks unusual, it can quickly block the card to protect the customer. In each case, humans still manage these processes. Because AI can only analyze data (to recognize patterns), it can sometimes misunderstand information, which leads to incorrect conclusions. That’s why doctors, drivers and other staff always double-check AI results before making important decisions.",
  ],
  examples=[
    ("AI in medical devices is growing fast", "The U.S. Food and Drug Administration approved 223 AI-enabled medical devices in 2023, up from just six in 2015 (<em>2025 AI Index Report</em>)."),
    ("A real research example", "NIH’s bioengineering institute funds researchers who use wearable sensors and AI to help people manage their blood sugar. It also warns that some AI models are a “black box” that doesn’t show how it reached a result, which is one more reason people need to check the output (“Artificial Intelligence (AI)”)."),
  ],
  diagram="industries",
  caption="AI supports many industries, but a person checks the result before an important decision.",
  activity=dict(type="sort",
    intro="Match each job to how it uses AI.",
    options=["Health care", "Farming", "Transportation", "Banking"],
    items=[
      ("Spotting early signs of illness in X-rays", "Health care", "Scanning medical images is the NIH example from the lesson.", "Who looks at X-rays?"),
      ("Finding weeds so only some parts of a field get treated", "Farming", "This saves water and chemicals by treating only what needs it.", "Where do weeds grow?"),
      ("Picking delivery routes that avoid traffic", "Transportation", "Analyzing traffic flow saves time and fuel.", "Who cares about traffic?"),
      ("Blocking a card after an unusual purchase", "Banking", "Banks look for spending that doesn’t fit your usual pattern.", "Who issues cards?"),
    ]),
  quiz=[
    dict(q="According to the NIH, how does AI help doctors in hospitals?", answer="B", options=[
      ("By making the final diagnosis so doctors don’t have to", "The lesson says doctors always double-check AI results before deciding."),
      ("By helping scan medical images and spot clues of illness early", "Right. AI analyzes data like X-rays to find early signs of illness."),
      ("By replacing medical tests with guesses", "AI analyzes real medical data. It doesn’t replace tests."),
      ("By scheduling every appointment without any staff", "That’s not the NIH example. The lesson is about analyzing medical data."),
    ]),
    dict(q="How do delivery companies use AI in the real world?", answer="A", options=[
      ("To predict traffic and find faster driving routes", "Right. Analyzing traffic flow saves time and fuel."),
      ("To check customers’ spending for unusual purchases", "That’s how banks use AI."),
      ("To spot weeds in large fields", "That’s the farming example."),
      ("To read X-rays", "That’s the health care example."),
    ]),
    dict(q="Why must humans always stay in charge when using AI at work?", answer="A", options=[
      ("Because AI can make mistakes or misunderstand unusual situations", "Right. AI only finds patterns in data, so it can reach the wrong conclusion."),
      ("Because AI is slower than people at analyzing data", "AI is usually much faster. Speed isn’t the reason."),
      ("Because laws ban AI from every workplace", "AI is used in many workplaces. The reason is that it can get things wrong."),
      ("Because AI can only work during business hours", "AI can run at any time. The concern is accuracy."),
    ]),
    dict(type="tf", q="True or False: Once a hospital uses AI, doctors no longer need to check the results.", answer="F",
      why_true="Not quite. AI can misunderstand information, so doctors still check its results.",
      why_false="Right. Doctors always review AI findings before making medical decisions."),
  ])

# ------------------------------------------------------------------ 2.1
L("2.1",
  paragraphs=[
    "Traditionally, AI has been able to analyze information and make predictions. A more recent innovation is Generative AI, which can create new content (such as text, images, audio and software). Rather than pulling out ‘pre-cooked’ answers (as if from a big storage cupboard), generative AI builds its answer step by step, predicting what should come next (for example, the next word in a sentence or the next part of an image) using patterns it learned from analyzing vast amounts of information.",
    "Many AIs can also handle multiple types of information, which is called ‘multimodal’. For example, you could show an AI an image (of, say, a math problem or some plants in a garden) and then speak to it to ask a question. The AI can then give a text reply to answer that question. Multimodal AI greatly expands the ways AI can support us in everyday life.",
  ],
  examples=[
    ("Still a prediction machine", "Writing in <em>Harvard Business Review</em>, three economists argue that even when generative AI writes or draws, it is still doing prediction, and it still needs good data and human judgment to be used well (Agrawal et al.)."),
    ("From cookies to a recipe", "Google Cloud describes a multimodal model that can look at a photo of a plate of cookies and write the recipe for them, or go the other way and turn a written recipe into a picture (“Multimodal AI”)."),
  ],
  diagram="next_word",
  caption="Generative AI picks a likely next word, adds it, and repeats. The percentages here are made up to show the idea.",
  activity=dict(type="sort",
    intro="Is each request multimodal (mixing types like images, audio and text) or text only?",
    options=["Multimodal", "Text only"],
    items=[
      ("Uploading a photo of a plant and typing “What is this?”", "Multimodal", "An image goes in and text comes out, so it mixes types.", "How many kinds of information are involved?"),
      ("Typing “Give me 3 synonyms for happy”", "Text only", "Text in and text out uses just one type.", "Is there any image or sound?"),
      ("Speaking a question out loud and getting a written answer", "Multimodal", "Audio goes in and text comes out.", "What form is your question in?"),
      ("Pasting a paragraph and asking for a shorter version", "Text only", "Both the input and the output are text.", "Is anything other than text involved?"),
      ("Taking a picture of a math problem and asking for a hint", "Multimodal", "This is the math example from the lesson: an image plus a question.", "Look at the lesson’s example."),
    ]),
  quiz=[
    dict(q="What makes generative AI different from older AI tools that only sort or recommend things?", answer="A", options=[
      ("Generative AI can create brand-new text, images, audio, or code", "Right. Older AI analyzes and predicts. Generative AI makes new content."),
      ("Generative AI doesn’t need any training data", "Generative AI learns from vast amounts of data."),
      ("Older AI tools could already write full essays", "Writing new content is what’s new about generative AI."),
      ("Generative AI only works with images", "It can create text, images, audio and software."),
    ]),
    dict(q="How does a generative text AI write a response?", answer="B", options=[
      ("By copying full pages from a stored encyclopedia", "The lesson says it doesn’t pull out ‘pre-cooked’ answers from a cupboard."),
      ("By predicting the most likely next word or piece of text based on patterns it learned", "Right. It builds the answer step by step."),
      ("By searching the web and pasting the top result", "Generation is prediction, not copy and paste."),
      ("By choosing a random word each time", "The choices aren’t random. They’re based on learned patterns."),
    ]),
    dict(q="What does it mean when an AI model is “multimodal”?", answer="B", options=[
      ("It runs on several devices at once", "Multimodal is about types of information, not devices."),
      ("It can understand and work with multiple types of input, like text, images, and audio", "Right. Like showing it a picture and asking a question out loud."),
      ("It can answer in several languages", "Languages are still one type: text. Multimodal means mixing types."),
      ("It uses several AI models to check each other", "That isn’t what multimodal means."),
    ]),
    dict(type="tf", q="True or False: Generative AI stores every possible answer inside a giant filing cabinet and just copies them out word for word.", answer="F",
      why_true="Not quite. The lesson says it doesn’t pull out stored answers. It builds new ones step by step.",
      why_false="Right. It generates new responses piece by piece, based on what it learned during training."),
  ])

# ------------------------------------------------------------------ 2.2
L("2.2",
  paragraphs=[
    "A prompt is the text (or speech) that you enter into an AI system to request information or ask questions. Prompt engineers know how to write good prompts so they get exactly the help they need from an AI. Often, if you give a generic prompt (for example: ‘tell me about space’), the AI will produce a long (and often very dull) list of random facts as it tries to guess what you need.",
    "Well-constructed prompts usually say who the information is for, what information is needed and any limits (for example, a maximum number of words, a suitable age group, or sample information). For example: ‘Please explain in 2 short paragraphs how black holes are created. Provide an everyday analogy. This information should be suitable for 7th grade science students.’ If needed, prompt engineering also means going back to the AI to refine its response (for example, asking for more or less detail) until the answer meets your needs.",
  ],
  examples=[
    ("Advice from the people who build the AI", "OpenAI’s own guide to prompting suggests writing clear instructions, giving the model reference text to work from, and splitting a complex task into smaller steps (“Prompt Engineering”)."),
    ("Context makes the difference", "Google Cloud calls prompt engineering “the art and science of designing and optimizing prompts” and says that giving the model context and examples helps it understand what you want (“Prompt Engineering: Overview and Guide”)."),
  ],
  diagram="prompt_parts",
  caption="The parts of the black hole prompt from the lesson.",
  activity=dict(type="prompt",
    intro="Rewrite this weak prompt so an AI would give a useful answer: “tell me about space”. The checklist updates as you type. Hit 3 of the 4 parts to finish the activity.",
    weak="tell me about space"),
  quiz=[
    dict(q="What is “prompt engineering”?", answer="B", options=[
      ("Writing the computer code that runs an AI model", "That’s software engineering. Prompt engineering is about what you type into the AI."),
      ("Crafting clear, specific instructions so an AI gives better, more useful answers", "Right. Saying who it’s for, what you need and any limits."),
      ("Making prompts as short as possible", "Short prompts are often vague. Detail usually helps."),
      ("Asking the same question again until the AI agrees with you", "Refining a prompt means making it clearer, not fishing for an answer you want."),
    ]),
    dict(q="Why does a vague prompt like “Write about dogs” often produce a mediocre answer?", answer="A", options=[
      ("Because the AI does not know what length, style, or specific details you want", "Right. Without details, the AI has to guess, so you get a long, dull list."),
      ("Because AI tools don’t know anything about dogs", "AI has learned plenty about dogs. The problem is that the prompt doesn’t say what you need."),
      ("Because the prompt is missing a question mark", "Punctuation isn’t the issue. Missing details are."),
      ("Because AI tools refuse to answer short prompts", "AI will answer. The answer just won’t fit what you needed."),
    ]),
    dict(q="Which of these is the strongest, clearest prompt?", answer="C", options=[
      ("“Tell me about the American Revolution”", "It gives a topic but no audience, length or format."),
      ("“American Revolution causes, please”", "It names a topic, but there’s still no audience or format."),
      ("“Summarize the causes of the American Revolution in 5 bullet points for a 7th grader.”", "Right. It has the task, the format (5 bullets) and the audience (7th grade)."),
      ("“Write a lot about the American Revolution and make it good”", "“A lot” and “good” are vague, so the AI still has to guess."),
    ]),
    dict(type="tf", q="True or False: Adding details like reading level, format, or length helps AI give a better response.", answer="T",
      why_true="Right. Those details are exactly what the lesson says a good prompt includes.",
      why_false="Not quite. Details like these are what make a prompt strong."),
  ])

# ------------------------------------------------------------------ 2.3
L("2.3",
  paragraphs=[
    "AI can act as a ‘virtual’ teaching assistant, always on hand to help students understand difficult material. Rather than letting AI do your work for you, you learn far more by using AI tools to help you understand complex information (in plain language), test yourself with practice questions and develop ideas for assignments. According to education experts at Stanford University, real learning happens when students do the mental work and create their own work.",
    "Copying AI-produced answers (for example, essays or homework) takes away your brain’s chance to practice and build new skills. You may then struggle on tests, when AI isn’t there to help. A good general rule is to use AI as a coach, not a shortcut: ask it to explain how to work through a math problem or to suggest ways to improve your wording, but always do the work and solve the problems yourself.",
  ],
  examples=[
    ("Schools are teaching this too", "Common Sense Education offers short AI literacy lessons for grades 6–12, most of them 20 minutes or less. They cover how AI works, AI bias, chatbots, and how to check information (“AI Literacy Lessons for Grades 6–12”)."),
    ("Researchers are studying it", "Stanford’s Accelerator for Learning runs an AI and education program that studies how generative AI can improve learning instead of just copying old ways of teaching (“AI + Education”)."),
  ],
  diagram="coach_vs_shortcut",
  caption="Coach or shortcut? It depends on who does the thinking.",
  activity=dict(type="sort",
    intro="Is each one using AI as a coach or as a shortcut?",
    options=["Coach", "Shortcut"],
    items=[
      ("Asking AI to quiz you on vocabulary before a test", "Coach", "You’re still the one remembering the answers.", "Who does the remembering?"),
      ("Pasting the homework questions in and copying the answers", "Shortcut", "Your brain skips the practice it needs.", "Who is doing the thinking?"),
      ("Asking “Can you explain photosynthesis in simpler words?”", "Coach", "You get a clearer explanation and still do the learning.", "Does this help you understand?"),
      ("Having AI write your essay and changing a few words", "Shortcut", "It’s still the AI’s work, and you didn’t practice writing.", "Whose ideas are in the essay?"),
      ("Asking for feedback on a paragraph you wrote yourself", "Coach", "You wrote it, and AI helps you improve it.", "Who wrote the paragraph?"),
    ]),
  quiz=[
    dict(q="Which of these is a smart, helpful way to use AI for school?", answer="B", options=[
      ("Having AI write your essay, then changing a few words", "That’s still the AI’s work. You skip the practice."),
      ("Asking AI to quiz you on vocabulary words before a test", "Right. Testing yourself is one of the uses the lesson recommends."),
      ("Letting AI finish your math worksheet so you have time to study", "Doing the worksheet is the studying. That’s a shortcut."),
      ("Copying AI answers but reading them first", "Reading isn’t the same as doing the work yourself."),
    ]),
    dict(q="According to education research, why is copying AI homework harmful to students?", answer="A", options=[
      ("It skips the brain practice you need to actually learn the material", "Right. Stanford experts say real learning comes from doing the mental work."),
      ("AI answers are always wrong", "AI answers can be right. The harm is that you don’t learn."),
      ("Teachers can always detect AI writing", "Detection isn’t the point the lesson makes. Learning is."),
      ("It takes longer than doing the work yourself", "It’s usually faster, which is why it’s tempting. You just don’t learn."),
    ]),
    dict(q="What does “using AI as a coach, not a shortcut” mean?", answer="B", options=[
      ("Only using AI for P.E. and sports", "“Coach” here is a comparison, not about sports."),
      ("Using AI for hints, explanations, and practice while doing the actual work yourself", "Right. AI supports you, and you do the thinking."),
      ("Letting AI decide which assignments are worth doing", "A coach helps you improve. It doesn’t make your choices for you."),
      ("Using AI only after the assignment is due", "Timing isn’t the point. Who does the work is."),
    ]),
    dict(type="tf", q="True or False: Asking AI to explain a tricky science concept in simpler words is a good way to study.", answer="T",
      why_true="Right. Getting complex ideas in plain language is a coaching use.",
      why_false="Not quite. The lesson lists this as a helpful way to use AI."),
  ])

# ------------------------------------------------------------------ 2.4
L("2.4",
  paragraphs=[
    "Even ‘smart’ AI can make up its own information. These made-up answers are known as AI hallucinations. Rather than checking information against up-to-date sources, the AI simply predicts which words will make a convincing piece of text.",
    "To help people avoid being fooled by made-up information, researchers at Stanford University developed a technique called lateral reading. Instead of trusting one answer, you open a new browser tab (on a computer or phone) and look up the same information in trusted sources (for example, books, well-known news sites and established reference pages). You can then use these sources to double-check key information (for instance, important facts, dates and figures). This way, you stay in control of which verified information you use, and AI becomes one tool in your research rather than the final word.",
  ],
  examples=[
    ("It doesn’t take long to learn", "In a 2022 Stanford study, about 500 high school students took six 50-minute lessons that taught lateral reading. By the end of the semester, they did twice as well at spotting unreliable websites as they had before (“It Doesn’t Take Long”)."),
    ("Check against expert sources", "MIT Sloan’s guide to AI hallucinations advises checking AI output against reliable sources, and it reminds readers that AI systems can’t think or form beliefs the way people do (“When AI Gets It Wrong”)."),
  ],
  diagram="lateral_reading",
  caption="Lateral reading: leave the page and check the claim somewhere you trust.",
  activity=dict(type="sort",
    intro="Is each step part of lateral reading, or not?",
    options=["Lateral reading", "Not lateral reading"],
    items=[
      ("Opening a new tab to see what an encyclopedia says about the claim", "Lateral reading", "Checking a trusted outside source is exactly what lateral reading means.", "Are you leaving the original answer?"),
      ("Trusting the answer because it sounds confident and formal", "Not lateral reading", "Confidence isn’t evidence. AI can sound sure and still be wrong.", "Did you check anything?"),
      ("Searching for a quote to see if the person really said it", "Lateral reading", "Made-up quotes are a common hallucination, so check them.", "Are you checking somewhere else?"),
      ("Asking the same AI “Are you sure?”", "Not lateral reading", "The AI is checking itself. Lateral reading uses other sources.", "Is this an outside source?"),
      ("Comparing a date with two reputable sources", "Lateral reading", "Two independent sources that agree are a good sign.", "Where is the information coming from?"),
    ]),
  quiz=[
    dict(q="What is an “AI hallucination”?", answer="B", options=[
      ("When an AI refuses to answer a question", "A refusal isn’t a hallucination. A hallucination is made-up information."),
      ("When an AI confidently states false facts, fake quotes, or made-up sources", "Right. It invents information and presents it as true."),
      ("When an AI gives an answer that is out of date but was once true", "That’s outdated information. A hallucination is invented from the start."),
      ("When an AI misunderstands a typo in your prompt", "That’s a misunderstanding. A hallucination is made-up content."),
    ]),
    dict(q="Why do AI hallucinations happen?", answer="A", options=[
      ("Because AI predicts words that sound plausible rather than checking facts like a researcher", "Right. The lesson says it predicts convincing text instead of checking sources."),
      ("Because AI is trying to trick you on purpose", "AI has no intentions. It’s predicting text."),
      ("Because the AI read too few websites", "Even AI trained on huge amounts of data hallucinates. The cause is how it predicts text."),
      ("Because you didn’t say please in your prompt", "Politeness doesn’t cause or prevent hallucinations."),
    ]),
    dict(q="What is “lateral reading”?", answer="B", options=[
      ("Reading an article very carefully from top to bottom", "Staying on one page is called vertical reading. Lateral reading means leaving it."),
      ("Opening new tabs to check reliable outside sources to verify if an AI claim is true", "Right. That’s the Stanford technique from the lesson."),
      ("Asking the AI for its sources and trusting the list", "AI can make up sources too, so you still need to check them yourself."),
      ("Reading only the summary at the top of an article", "Skimming one page doesn’t verify anything."),
    ]),
    dict(type="tf", q="True or False: If an AI writes in a confident, formal tone, its facts are guaranteed to be 100% accurate.", answer="F",
      why_true="Not quite. Hallucinations often sound just as confident as true answers.",
      why_false="Right. AI can sound very confident even when it’s completely wrong."),
  ])

# ------------------------------------------------------------------ 3.1
L("3.1",
  paragraphs=[
    "Academic integrity (also called academic honesty) means doing your schoolwork, in and out of school, in a truthful way. Teachers expect students to hand in work that shows their own thinking. Falsely claiming that AI-produced work (either text or images) is entirely your own is considered unethical, just like copying another student’s work or copying text from books such as encyclopedias without crediting the source.",
    "When your teacher allows you to use AI to help with brainstorming, checking spelling or researching, you should honestly explain how you used it. Groups such as the MLA Style Center publish guidelines on how to cite AI. A citation includes the prompt you typed, the name of the AI tool, the company that made it, and the date you used it. Before using AI for schoolwork, always check with your teacher what is allowed, and acknowledge any help AI gave you on school projects.",
  ],
  examples=[
    ("Six values, not just one rule", "The International Center for Academic Integrity defines academic integrity as a commitment to six values: honesty, trust, fairness, respect, responsibility and courage (<em>Fundamental Values</em>)."),
    ("What an AI citation looks like", "Following the MLA Style Center’s template, a Works Cited entry for AI looks like this: “Describe how plants make food” prompt. <em>ChatGPT</em>, version, OpenAI, date you used it (“How Do I Cite Generative AI”)."),
  ],
  diagram="disclosure_flow",
  caption="Three steps to using AI honestly on schoolwork.",
  activity=dict(type="sort",
    intro="Is each choice honest or dishonest?",
    options=["Honest", "Dishonest"],
    items=[
      ("Adding a note: “I used ChatGPT to brainstorm topic ideas”", "Honest", "Telling your teacher how you used AI is exactly what the lesson asks.", "Are you being open about the help?"),
      ("Turning in an AI-written poem with your name on it", "Dishonest", "This claims AI’s work as your own.", "Who really wrote it?"),
      ("Asking your teacher whether AI is allowed before you start", "Honest", "Checking the rules first is the first step.", "Are you following the rules?"),
      ("Using AI when the assignment says “no AI” and not telling anyone", "Dishonest", "This breaks the teacher’s rules and hides it.", "Did the teacher allow it?"),
      ("Citing the AI tool, the prompt and the date in MLA format", "Honest", "This is the MLA Style Center’s advice.", "Is the AI’s help credited?"),
    ]),
  quiz=[
    dict(q="What does “academic integrity” mean when using AI for school?", answer="B", options=[
      ("Never using AI for anything", "Teachers may allow AI for some tasks. Integrity is about honesty."),
      ("Being honest, fair, and transparent about your own work and any AI help you used", "Right. Show your own thinking and disclose any AI help."),
      ("Using AI only if no one can tell", "Hiding AI use is the opposite of integrity."),
      ("Rewording AI text so it doesn’t need a citation", "Reworded AI ideas still need to be credited."),
    ]),
    dict(q="Why is turning in an AI-written essay as your own work a problem?", answer="A", options=[
      ("It misrepresents AI’s work as your own thinking and breaks trust", "Right. Teachers expect the work to show your own thoughts."),
      ("AI essays are always too short", "Length isn’t the issue. Honesty is."),
      ("It’s only a problem if the essay gets a bad grade", "It’s dishonest whatever grade it gets."),
      ("It’s fine as long as you fix the spelling", "Fixing spelling doesn’t make AI’s work yours."),
    ]),
    dict(q="According to the MLA Style Center, what should you include when citing generative AI?", answer="B", options=[
      ("Only the website address of the AI tool", "A URL alone isn’t enough. MLA asks for more details."),
      ("Details like the prompt used, the AI tool’s name, its creator, and the date", "Right. These are the parts listed in the lesson."),
      ("The AI tool listed as the author", "MLA says not to list the AI tool as an author."),
      ("Nothing, because AI isn’t a real source", "If AI helped, you should credit it."),
    ]),
    dict(type="tf", q="True or False: If your teacher allows AI for brainstorming, you should still be honest about how you used it.", answer="T",
      why_true="Right. Even when AI is allowed, you should say how you used it.",
      why_false="Not quite. The lesson says to acknowledge any AI help, even when it’s allowed."),
  ])

# ------------------------------------------------------------------ 3.2
L("3.2",
  paragraphs=[
    "Although computers are often thought to be perfectly fair (since they use math to make decisions), AI can learn to discriminate. This is known as AI bias. If AI is trained on data produced by people, and this data leaves out certain groups in society or includes unfair information, then the AI will copy these biases. For instance, researchers at the Algorithmic Justice League found that some face recognition software recognized light-skinned faces well but made far more mistakes with dark-skinned faces. This was because of unbalanced training data.",
    "AI bias can also come from the way people develop, test and use AI. Standards organizations such as NIST (the National Institute of Standards and Technology) help people detect AI bias. They recommend testing AI systems with a wide range of people, using more representative data for AI training, and keeping people involved to spot and prevent unfair decisions made by AI. Recognizing AI bias encourages us to question AI outputs, rather than assuming that computers always give fair results.",
  ],
  examples=[
    ("Gender Shades", "In the “Gender Shades” study, the Algorithmic Justice League tested face analysis software from companies including IBM and Microsoft. The software was least accurate for women with darker skin (<em>Algorithmic Justice League</em>)."),
    ("Bias isn’t only about data", "NIST’s report on AI bias argues that bias also comes from the human and social context an AI is used in, not just from its algorithms and training data (Schwartz et al.)."),
  ],
  diagram="bias_pipeline",
  caption="Bias can enter at every stage of building an AI system, and people can catch it at every stage too.",
  activity=dict(type="sort",
    intro="Where did the bias come from in each case?",
    options=["Training data", "Testing", "No bias here"],
    items=[
      ("A face scanner trained mostly on photos of light-skinned adults", "Training data", "The data left out many groups, so the AI learned unevenly.", "What did it learn from?"),
      ("A voice assistant that was only tried out by its young engineering team", "Testing", "Testing with a narrow group means problems for others go unnoticed.", "Who tried it before release?"),
      ("A hiring tool that learned from 10 years of resumes, mostly from men", "Training data", "Past unfair patterns in the data get copied.", "What were the examples like?"),
      ("A spell-checker tested with writers of many ages, accents and backgrounds", "No bias here", "Testing with a wide range of people is what NIST recommends.", "Was the testing broad?"),
    ]),
  quiz=[
    dict(q="Where does AI bias usually come from?", answer="A", options=[
      ("Unbalanced training data or unfair patterns created by humans", "Right. AI copies the patterns in the data people give it."),
      ("The AI deciding on its own to dislike certain groups", "AI doesn’t have opinions. It repeats patterns from its data."),
      ("Using too much data", "The problem is unbalanced data, not too much data."),
      ("Slow computers making rushed decisions", "Speed isn’t the cause. Data and design are."),
    ]),
    dict(q="What did researchers at the Algorithmic Justice League discover about some facial-recognition systems?", answer="B", options=[
      ("They worked equally well on every face", "The research found big differences in accuracy."),
      ("They made more mistakes on darker-skinned faces because the training data lacked diversity", "Right. The Gender Shades study found the worst accuracy for darker-skinned women."),
      ("They worked better on darker-skinned faces", "It was the other way around."),
      ("They were biased only because the cameras were low quality", "The lesson points to unbalanced training data, not cameras."),
    ]),
    dict(q="How can engineers reduce bias in AI systems, according to NIST guidelines?", answer="B", options=[
      ("By removing people from the process so the AI is neutral", "NIST recommends keeping people involved to spot unfair decisions."),
      ("By using balanced, representative data and testing AI carefully across diverse groups", "Right. These are the steps in the lesson."),
      ("By training on more data from the same group", "More of the same data keeps the imbalance."),
      ("By testing only with the engineers who built it", "A narrow test group misses problems for everyone else."),
    ]),
    dict(type="tf", q="True or False: Because AI uses math and code, it is impossible for AI to ever be biased.", answer="F",
      why_true="Not quite. Math doesn’t stop bias, because AI learns from human data.",
      why_false="Right. AI learns from human data and choices, so it can repeat human biases."),
  ])

# ------------------------------------------------------------------ 3.3
L("3.3",
  paragraphs=[
    "Each time you type text, upload images or speak into an AI service, your data is sent somewhere, and it may be stored. Many AI services then analyze this data to help build new AI systems. That’s why you should never share sensitive information (including your address, phone number, passwords, class schedule or photos) with public AI services.",
    "Also, dishonest people can use AI technology to scam people. For example, the Federal Trade Commission (FTC) has warned that scammers can use AI to make realistic-sounding fake phone calls. They need only a short clip of a person’s voice (taken from, say, a social media post) to convince that person’s family that they’re in trouble and need money. To protect yourself, keep your social media settings private and think carefully before posting audio or video online. Agree on a secret ‘family code word’ that can be used to confirm when a real emergency happens.",
  ],
  examples=[
    ("What the FTC says to do", "The FTC advises: don’t trust the voice. Hang up and call the person back on a number you know is theirs. Scammers often ask for money by wire transfer, cryptocurrency or gift cards, because that money is hard to get back (Puig)."),
    ("Privacy advocates agree", "The Electronic Frontier Foundation argues that companies shouldn’t violate people’s privacy to build AI, and it calls for privacy laws that limit how much personal data companies can collect and keep (“AI and Privacy”)."),
  ],
  diagram="data_path",
  caption="What you type into a public AI tool can be stored and reused.",
  activity=dict(type="sort",
    intro="Is each one safe to type into a public AI chatbot?",
    options=["Safe to share", "Keep private"],
    items=[
      ("“How does photosynthesis work?”", "Safe to share", "A general question doesn’t reveal anything about you.", "Does it say anything about you?"),
      ("Your home address, so it can plan your route to school", "Keep private", "Your address is sensitive and could be stored.", "Would you post this publicly?"),
      ("Your school login password", "Keep private", "Never share passwords with any AI service.", "What could someone do with it?"),
      ("“Give me 5 ideas for a science fair project”", "Safe to share", "Brainstorming ideas is a safe use.", "Is any personal data in it?"),
      ("A photo of your class schedule with your name on it", "Keep private", "It shows where you’ll be and when.", "What does the photo reveal?"),
    ]),
  quiz=[
    dict(q="Which type of information should you NEVER type into a public AI chatbot?", answer="B", options=[
      ("A question about how photosynthesis works", "General questions are safe. They don’t reveal anything about you."),
      ("Your home address, passwords, or private personal details", "Right. This data could be stored and reused."),
      ("A request for study tips", "That’s safe. It contains no personal data."),
      ("Ideas for a science fair project", "Brainstorming is a safe use."),
    ]),
    dict(q="How do AI voice cloning scams work, according to the FTC?", answer="A", options=[
      ("Scammers use short audio clips to copy someone’s voice and fake an emergency call", "Right. A short clip from social media can be enough."),
      ("Scammers need hours of recordings from a professional studio", "The FTC warns that a short clip is enough."),
      ("Scammers hack your phone to make it call your family", "The trick is a fake voice, not a hacked phone."),
      ("Scammers send emails with voice attachments that steal passwords", "The FTC’s warning is about phone calls with cloned voices."),
    ]),
    dict(q="What is a smart way families can protect themselves against fake emergency voice calls?", answer="B", options=[
      ("Sending the money quickly so the emergency is solved", "That’s exactly what scammers want. Verify first."),
      ("Agreeing on a private family code word to verify real emergencies", "Right. A scammer won’t know your code word."),
      ("Trusting the call if the voice sounds exactly right", "Cloned voices can sound exactly right. That’s the danger."),
      ("Posting more videos so family members recognize your voice", "More public audio gives scammers more to copy."),
    ]),
    dict(type="tf", q="True or False: Anything you type into a public AI chatbot disappears forever the second you close the tab.", answer="F",
      why_true="Not quite. The lesson says your data is sent somewhere and may be stored.",
      why_false="Right. Many services log or store prompts on their servers."),
  ])

# ------------------------------------------------------------------ 3.4
L("3.4",
  paragraphs=[
    "As AI becomes a bigger part of society, people are studying how to reduce its environmental footprint and make sure it is available fairly. Data centers, buildings full of computers, are used to train and run AI. According to the International Energy Agency (IEA), these centers use huge amounts of electricity (and water to keep them cool). To address this, companies and countries are looking for ways to use ‘green’ energy and build more efficient computer equipment.",
    "At the same time, organizations including UNESCO have written worldwide guidelines to make sure AI helps people rather than harms them. These guidelines call for protecting people’s rights, being open about how AI is used, protecting our planet, and making sure that people (not AI) are accountable for key decisions. There is no fixed destination for AI, but careful, informed decisions made by many people, including scientists and members of the public like you, are helping to shape its future.",
  ],
  examples=[
    ("Electricity use could double", "The IEA estimates that data centers used about 415 terawatt-hours of electricity in 2024, around 1.5% of the world’s total. It expects that to more than double, to about 945 terawatt-hours, by 2030 (<em>Energy and AI</em>)."),
    ("A worldwide agreement", "UNESCO’s Recommendation on the Ethics of Artificial Intelligence was adopted in November 2021 by all 193 of its member states. It was the first global standard on AI ethics (<em>Recommendation</em>)."),
  ],
  diagram="energy_chart",
  caption="Data center electricity use, in terawatt-hours (TWh). Source: IEA, <em>Energy and AI</em>.",
  activity=dict(type="sort",
    intro="Match each action to the UNESCO principle it supports.",
    options=["Human rights", "Transparency", "Planet", "Human accountability"],
    items=[
      ("A judge makes the final ruling even when AI suggests a sentence", "Human accountability", "People, not AI, stay responsible for big decisions.", "Who decides in the end?"),
      ("An app tells you when you’re chatting with a bot instead of a person", "Transparency", "Being open about when AI is used is transparency.", "Is someone being open?"),
      ("A data center switches to solar and wind power", "Planet", "Green energy cuts AI’s environmental footprint.", "What does it protect?"),
      ("A face recognition system is banned from tracking peaceful protesters", "Human rights", "This protects people’s freedom and privacy.", "Whose freedoms are at stake?"),
    ]),
  quiz=[
    dict(q="Why do AI data centers use so much electricity, according to the International Energy Agency (IEA)?", answer="B", options=[
      ("Because their lights and screens are always on", "Lighting is a tiny part of it. The computers themselves use the power."),
      ("Because training and running large AI models requires thousands of powerful computers working constantly", "Right. That computing takes huge amounts of electricity."),
      ("Because every AI user’s phone is plugged into the data center", "Phones connect over the internet. They don’t draw power from the data center."),
      ("Because data centers store paper records", "Data centers are full of computers, not paper."),
    ]),
    dict(q="Besides electricity, what else do large AI data centers often need to keep computers from overheating?", answer="A", options=[
      ("Water for cooling systems", "Right. The lesson mentions water used for temperature control."),
      ("Extra computers to share the heat", "More computers would make more heat, not less."),
      ("Solar panels on the roof", "Solar panels make electricity. They don’t cool the computers."),
      ("Faster internet connections", "Internet speed doesn’t affect heat."),
    ]),
    dict(q="What is the main goal of UNESCO’s Recommendation on the Ethics of Artificial Intelligence?", answer="B", options=[
      ("To ban AI in schools", "UNESCO’s goal is to guide AI, not ban it."),
      ("To guide countries in keeping AI safe, fair, transparent, and respectful of human rights", "Right. These are the principles in the lesson."),
      ("To make AI companies share their profits", "The Recommendation is about ethics, not profits."),
      ("To let AI make key decisions so people don’t have to", "It says people, not AI, stay accountable."),
    ]),
    dict(type="tf", q="True or False: Humans remain responsible for the decisions made with AI tools.", answer="T",
      why_true="Right. UNESCO’s guidelines say people, not AI, are accountable for key decisions.",
      why_false="Not quite. The lesson says people stay accountable, not AI."),
  ])
