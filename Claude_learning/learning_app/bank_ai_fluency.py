"""
Module 1 Question Bank: AI Fluency Framework & Foundations (60 Revalidated Questions).
All questions, options, explanations, and citations are strictly validated against the
15 official course files in `Claude_learning/AI Fluency Framework & Foundations/`.
"""

from typing import List, Dict, Any


def get_ai_fluency_questions() -> List[Dict[str, Any]]:
    """Return all 60 revalidated Module 1 questions with verbatim citations."""
    return [
        # --- OFFICIAL COURSE EXAM QUESTIONS (1-10 from AI Fluency questions and answers.docx) ---
        {
            "id": "AIF-EXAM-01",
            "module": "AI Fluency Framework & Foundations",
            "topic": "4D Framework Overview",
            "source_file": "AI Fluency questions and answers.docx",
            "citation_file": "Lesson_2B_The_4D_Framework__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 1 & 2B: Introduction & 4D Framework",
            "difficulty": "Foundational",
            "is_exam_question": True,
            "question": "According to the AI Fluency Framework, what does AI Fluency mean?",
            "options": [
                "Becoming a technical expert in AI development",
                "Memorizing the best prompts for different AI tools",
                "Using AI to automate all possible tasks",
                "The ability to work with AI effectively, efficiently, ethically, and safely"
            ],
            "correct_index": 3,
            "explanation": "AI fluency is defined as developing practical skills, knowledge, insights, and values that help you interact and collaborate with AI systems effectively, efficiently, ethically, and safely—not memorizing trending prompts or becoming a technical specialist.",
            "citation": "To recap, AI fluency means developing practical skills, knowledge, insights, and values that help you use AI effectively, efficiently, ethically, and safely."
        },
        {
            "id": "AIF-EXAM-02",
            "module": "AI Fluency Framework & Foundations",
            "topic": "4D Framework Overview",
            "source_file": "AI Fluency questions and answers.docx",
            "citation_file": "Lesson_2B_The_4D_Framework__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 2B: The 4D Framework",
            "difficulty": "Foundational",
            "is_exam_question": True,
            "question": "The four core competencies in the AI Fluency Framework are known as 'The 4 Ds.' Which of the following lists all four correctly?",
            "options": [
                "Data, Delegation, Discernment, Documentation",
                "Design, Description, Development, Deployment",
                "Direction, Description, Decision-making, Diligence",
                "Delegation, Description, Discernment, Diligence"
            ],
            "correct_index": 3,
            "explanation": "The 4 Ds of the AI Fluency Framework are Delegation (deciding when and how to work with AI), Description (communicating clearly with AI), Discernment (evaluating AI outputs, processes, and interactions), and Diligence (using AI responsibly and ethically).",
            "citation": "No matter how you're working with AI, whether through automation, augmentation, or agency, there are four essential competencies that make all the difference. We call them the four Ds: delegation, description, discernment, and diligence."
        },
        {
            "id": "AIF-EXAM-03",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Delegation",
            "source_file": "AI Fluency questions and answers.docx",
            "citation_file": "Lesson_4_A_closer_look_at_Delegation__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 4: A closer look at Delegation",
            "difficulty": "Foundational",
            "is_exam_question": True,
            "question": "Which competency focuses primarily on deciding what work should be done by AI versus what should be handled by humans?",
            "options": [
                "Discernment",
                "Delegation",
                "Diligence",
                "Description"
            ],
            "correct_index": 1,
            "explanation": "Delegation focuses on deciding what work needs to be done, what you should handle yourself, and what work is better suited to AI through automation, augmentation, or agency.",
            "citation": "At its core, delegation is about deciding what work is to be done, what work you should do yourself, and what work might be better suited to AI."
        },
        {
            "id": "AIF-EXAM-04",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Diligence",
            "source_file": "AI Fluency questions and answers.docx",
            "citation_file": "Lesson_10_A_closer_look_at_Diligence__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 10: A closer look at Diligence",
            "difficulty": "Foundational",
            "is_exam_question": True,
            "question": "According to the framework, what is the primary focus of the Diligence competency?",
            "options": [
                "Responsible AI use, transparency, and accountability",
                "Writing better prompts for AI systems",
                "Making AI work faster and more efficiently",
                "Evaluating the quality of AI outputs"
            ],
            "correct_index": 0,
            "explanation": "While Delegation, Description, and Discernment primarily address effectiveness and efficiency, Diligence focuses on the ethical and safety aspects: responsible tool selection, transparency, and accountability.",
            "citation": "While the other three competencies primarily address effectiveness and efficiency, diligence focuses mostly on the ethical and safety aspects that are just as crucial for successful AI collaboration. At its heart, diligence is about taking responsibility for your AI interactions."
        },
        {
            "id": "AIF-EXAM-05",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Delegation",
            "source_file": "AI Fluency questions and answers.docx",
            "citation_file": "Lesson_4_A_closer_look_at_Delegation__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 4: A closer look at Delegation",
            "difficulty": "Intermediate",
            "is_exam_question": True,
            "question": "Which of the following best describes 'Problem Awareness' within the Delegation competency?",
            "options": [
                "Clearly defining your goals and understanding what work is needed before involving AI",
                "Knowing how to write effective prompts",
                "Evaluating the quality of AI outputs",
                "Understanding which AI platform to use"
            ],
            "correct_index": 0,
            "explanation": "Problem awareness is the cornerstone of delegation: understanding your goals, vision, and required thinking before bringing AI into the picture.",
            "citation": "We call this first concept problem awareness. the ability to clearly define your goals and understand what work is needed before bringing AI into the picture."
        },
        {
            "id": "AIF-EXAM-06",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Description",
            "source_file": "AI Fluency questions and answers.docx",
            "citation_file": "Lesson_7_Effective_prompting_techniques_(Deep_Dive)__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 6 & 7: Description & Prompting",
            "difficulty": "Intermediate",
            "is_exam_question": True,
            "question": "Which competency focuses on communicating clearly with AI systems about what you want, how you want it done, and how you want to interact?",
            "options": [
                "Description",
                "Diligence",
                "Discernment",
                "Delegation"
            ],
            "correct_index": 0,
            "explanation": "Description is about communicating clearly with AI systems across three dimensions: what you want (Product), how you want it approached (Process), and how you want the AI to interact with you (Performance).",
            "citation": "Prompting is simply how we apply this course's description competency in practice. clearly communicating what we want, how we want it done, and how we want to interact with our AI assistant throughout the entire process."
        },
        {
            "id": "AIF-EXAM-07",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Description",
            "source_file": "AI Fluency questions and answers.docx",
            "citation_file": "Lesson_6_A_closer_look_at_Description__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 6: A closer look at Description",
            "difficulty": "Intermediate",
            "is_exam_question": True,
            "question": "Which of the following best describes 'Product Description' within the Description competency?",
            "options": [
                "Clearly defining what you want the AI to create or provide",
                "Taking responsibility for AI-generated content accuracy",
                "Evaluating whether AI outputs meet your requirements",
                "Explaining which AI platform to use for a task"
            ],
            "correct_index": 0,
            "explanation": "Product description means setting explicit requirements for the deliverable—context, exact task, output format, target audience, and style—so the AI never has to guess.",
            "citation": "Don't make AI guess what you're thinking. Set explicit requirements and give the AI the information it needs to deliver what you're actually looking for. We call this first concept product description. The ability to clearly define what you want the AI to create or provide."
        },
        {
            "id": "AIF-EXAM-08",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Discernment",
            "source_file": "AI Fluency questions and answers.docx",
            "citation_file": "Lesson_8_A_closer_look_at_Discernment__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 8: A closer look at Discernment",
            "difficulty": "Intermediate",
            "is_exam_question": True,
            "question": "Which competency involves critically evaluating AI outputs, processes, and behaviors to ensure quality and appropriateness?",
            "options": [
                "Diligence",
                "Delegation",
                "Discernment",
                "Description"
            ],
            "correct_index": 2,
            "explanation": "Discernment is your quality control system for AI collaboration—critically evaluating what AI produces (Product), how it produces it (Process), and how it interacts/behaves (Performance).",
            "citation": "Discernment is specifically about evaluating AI outputs, processes, and behaviors. essentially your quality control system for AI collaboration."
        },
        {
            "id": "AIF-EXAM-09",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Discernment",
            "source_file": "AI Fluency questions and answers.docx",
            "citation_file": "Lesson_8_A_closer_look_at_Discernment__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 8: A closer look at Discernment",
            "difficulty": "Intermediate",
            "is_exam_question": True,
            "question": "Which of the following best describes 'Process Discernment' within the Discernment competency?",
            "options": [
                "Judging the final quality of AI-generated content",
                "Assessing whether the AI's reasoning process and problem solving approach is effective",
                "Ensuring transparency about AI involvement in your work",
                "Deciding which AI system to use for a task"
            ],
            "correct_index": 1,
            "explanation": "Process discernment evaluates how the AI arrived at its output—spotting logical errors, lapses in attention, circular reasoning, or rejected ideas creeping back in.",
            "citation": "We call this kind of recognition process discernment, the ability to judge the quality and effectiveness of the AI's process. It's needed to ensure you and the AI are thinking in sync throughout the process, guiding the AI towards your vision for success."
        },
        {
            "id": "AIF-EXAM-10",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Diligence",
            "source_file": "AI Fluency questions and answers.docx",
            "citation_file": "Lesson_10_A_closer_look_at_Diligence__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 10: A closer look at Diligence",
            "difficulty": "Intermediate",
            "is_exam_question": True,
            "question": "Which of the following best describes 'Transparency Diligence' within the Diligence competency?",
            "options": [
                "Making AI work as fast as possible",
                "Ensuring AI outputs are technically accurate",
                "Choosing the most advanced AI system available",
                "Being open and honest about AI's role in your work with those who need to know"
            ],
            "correct_index": 3,
            "explanation": "Transparency diligence means understanding disclosure expectations across academic, creative, and professional settings and being forthright about AI's role with stakeholders.",
            "citation": "We call this transparency diligence. It's the ability to be open and accurate about AI interaction with everyone who needs to know."
        },

        # --- SECTION: 4D FRAMEWORK & OVERVIEW (11-18) ---
        {
            "id": "AIF-FOUND-11",
            "module": "AI Fluency Framework & Foundations",
            "topic": "4D Framework Overview",
            "source_file": "Lesson_2A_Why_do_we_need_AI_Fluency__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 2A: Why do we need AI Fluency?",
            "difficulty": "Foundational",
            "is_exam_question": False,
            "question": "What are the three main ways people engage with AI discussed in Lesson 2A?",
            "options": [
                "Input, Processing, and Output",
                "Automation, Augmentation, and Agency",
                "Supervised, Unsupervised, and Reinforcement",
                "Creation, Evaluation, and Optimization"
            ],
            "correct_index": 1,
            "explanation": "People collaborate with AI in three modes: Automation (AI executes a defined task), Augmentation (human and AI collaborate as thinking partners), and Agency (AI acts independently under user-established knowledge and behavior patterns).",
            "citation": "The first way we interact with AI is through automation, where an AI assistant completes a specific task based on your instructions... The second approach is augmentation where you and the AI assistant collaborate and complete a task together... The third mode is agency, where AI works independently on your behalf."
        },
        {
            "id": "AIF-FOUND-12",
            "module": "AI Fluency Framework & Foundations",
            "topic": "4D Framework Overview",
            "source_file": "Lesson_2B_The_4D_Framework__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 2B: The 4D Framework",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "Why is the 4D Framework designed around competencies rather than specific AI tools or prompt tricks?",
            "options": [
                "Because specific AI tools never receive updates",
                "Because specific AI tools and techniques evolve rapidly and become outdated, whereas core competencies help you adapt and grow",
                "Because AI models no longer accept text prompts",
                "Because learning tools is reserved exclusively for software engineers"
            ],
            "correct_index": 1,
            "explanation": "Tools, UI features, and tactical prompt tricks change constantly; the 4 Ds represent enduring human-AI collaboration competencies that remain relevant across technology generations.",
            "citation": "What makes these competencies so valuable is that they aren't tied to specific AI tools or techniques that might become outdated. Instead, they're fundamental skills that will help you adapt and grow alongside this rapidly evolving technology."
        },
        {
            "id": "AIF-FOUND-13",
            "module": "AI Fluency Framework & Foundations",
            "topic": "4D Framework Overview",
            "source_file": "Lesson_1_Introduction_to_AI_Fluency__AI_Fluency_Framework_&_Foundations_Course_.txt",
            "lesson_ref": "Lesson 1: Introduction to AI Fluency",
            "difficulty": "Foundational",
            "is_exam_question": False,
            "question": "What are the four core criteria that define AI Fluency across the entire course?",
            "options": [
                "Speed, Accuracy, Scale, and Cost",
                "Effective, Efficient, Ethical, and Safe",
                "Design, Development, Testing, and Deployment",
                "Memory, Processing, Reasoning, and Output"
            ],
            "correct_index": 1,
            "explanation": "Throughout the AI Fluency Framework, fluency is consistently defined as engaging with AI systems in ways that are effective, efficient, ethical, and safe.",
            "citation": "In this course, we explore AI fluency, our ability to engage with AI systems in ways that are effective, efficient, ethical, and safe."
        },
        {
            "id": "AIF-FOUND-14",
            "module": "AI Fluency Framework & Foundations",
            "topic": "4D Framework Overview",
            "source_file": "Lesson_2A_Why_do_we_need_AI_Fluency__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 2A: Why do we need AI Fluency?",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "In the 'Agency' mode of human-AI collaboration, how does the human's role differ from 'Automation'?",
            "options": [
                "In Agency, the human writes exact step-by-step scripts for every single action",
                "In Agency, rather than defining specific actions, you establish the AI's knowledge and behavior patterns like a director setting a vision",
                "In Agency, the human is prohibited from reviewing any AI outputs",
                "In Agency, AI can only categorize spam emails"
            ],
            "correct_index": 1,
            "explanation": "In Automation you specify a discrete task to execute; in Agency you configure knowledge, guardrails, and behavior patterns so the AI operates independently on your behalf.",
            "citation": "The key idea is that rather than defining specific actions, you're establishing the AI's knowledge and behavior patterns. You become less like a script writer giving exact directions and more like a director setting a vision."
        },
        {
            "id": "AIF-FOUND-15",
            "module": "AI Fluency Framework & Foundations",
            "topic": "4D Framework Overview",
            "source_file": "Lesson_2B_The_4D_Framework__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 2B: The 4D Framework",
            "difficulty": "Advanced",
            "is_exam_question": False,
            "question": "In everyday human-AI interaction, which two competencies operate together in continuous iterative loops?",
            "options": [
                "Delegation and Diligence",
                "Description and Discernment",
                "Pre-training and Fine-tuning",
                "Creation and Deployment"
            ],
            "correct_index": 1,
            "explanation": "Most day-to-day AI collaboration consists of small loops of Description (stating what you need) and Discernment (evaluating the response and refining instructions).",
            "citation": "Most of our interactions with AI involve small loops of description and discernment, describing what we need, evaluating what we get, refining our request, and so on."
        },
        {
            "id": "AIF-FOUND-16",
            "module": "AI Fluency Framework & Foundations",
            "topic": "4D Framework Overview",
            "source_file": "Lesson_11_Conclusion__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 11: Conclusion",
            "difficulty": "Foundational",
            "is_exam_question": False,
            "question": "What does the course emphasize about the goal of human-AI collaboration as expressed in the Conclusion?",
            "options": [
                "Treating AI as a silver bullet that solves every problem without human expertise",
                "Achieving outcomes through iterative collaboration that neither you nor the AI could achieve alone",
                "Replacing domain expertise with memorized prompt templates",
                "Automating every human judgment call"
            ],
            "correct_index": 1,
            "explanation": "The framework stresses that AI systems are not silver bullets; the highest leverage comes when humans and AI build on each other's strengths.",
            "citation": "The most powerful outcomes often emerge when you can identify opportunities where you and AI can build on each other's strengths through iterative collaboration, creating outcomes neither could achieve alone."
        },
        {
            "id": "AIF-FOUND-17",
            "module": "AI Fluency Framework & Foundations",
            "topic": "4D Framework Overview",
            "source_file": "Lesson_13_Activity_additional.docx",
            "lesson_ref": "Lesson 13: Personal AI Fluency Plan",
            "difficulty": "Foundational",
            "is_exam_question": False,
            "question": "In the Lesson 13 Personal AI Fluency Plan activity, what are the three proficiency ratings used to self-assess across the 4 Ds?",
            "options": [
                "Novice, Developing, and Confident",
                "Beginner, Intermediate, and Expert",
                "Bronze, Silver, and Gold",
                "Alpha, Beta, and Production"
            ],
            "correct_index": 0,
            "explanation": "The self-assessment exercise asks learners to rate their current proficiency across each of the 4D competencies as novice, developing, or confident.",
            "citation": "For each of the 4D competencies, rate your current level of proficiency (novice, developing, confident)"
        },
        {
            "id": "AIF-FOUND-18",
            "module": "AI Fluency Framework & Foundations",
            "topic": "4D Framework Overview",
            "source_file": "Lesson_2A_Why_do_we_need_AI_Fluency__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 2A: Why do we need AI Fluency?",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "According to Lesson 2A, how does modern AI shift its role compared to traditional software tools?",
            "options": [
                "It acts strictly as a deterministic spellchecker",
                "It can act not only as a tool, but also as a medium, partner, or co-creator",
                "It removes all need for human direction",
                "It operates only as a static relational database"
            ],
            "correct_index": 1,
            "explanation": "Understanding Automation, Augmentation, and Agency reveals that AI is not just a passive tool—it can function as a tool, a medium, a thinking partner, or a co-creator.",
            "citation": "Understanding these differences helps us recognize that AI isn't just a tool. It's a technology that can act as a tool, but also as a medium or as a partner or co-creator."
        },

        # --- SECTION: GENERATIVE AI DEEP DIVE (19-22) ---
        {
            "id": "AIF-GENAI-19",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Generative AI Foundations",
            "source_file": "Lesson_3A_What_is_generative_AI_(Deep_Dive)__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 3A: What is generative AI (Deep Dive)",
            "difficulty": "Foundational",
            "is_exam_question": False,
            "question": "How does Generative AI fundamentally differ from traditional AI systems such as spam filters?",
            "options": [
                "Traditional AI creates new content while Generative AI only deletes data",
                "Traditional AI analyzes and categorizes existing data, whereas Generative AI creates new content that did not exist before",
                "Generative AI retrieves pre-written answers verbatim from an internal SQL database",
                "Traditional AI requires transformers while Generative AI uses fixed if-else rules"
            ],
            "correct_index": 1,
            "explanation": "Traditional AI classifies or categorizes existing inputs (e.g., spam vs. not spam), while Generative AI generates novel text, code, or media by predicting statistical continuations.",
            "citation": "For example, while traditional AI might classify emails as spam or not spam based on patterns, generative AI can write a completely new email for you. The first approach analyzes and categorizes. The second creates something new that didn't exist before."
        },
        {
            "id": "AIF-GENAI-20",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Generative AI Foundations",
            "source_file": "Lesson_3A_What_is_generative_AI_(Deep_Dive)__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 3A: What is generative AI (Deep Dive)",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "Which three crucial developments came together to make modern Generative AI and LLMs like Claude possible?",
            "options": [
                "Blockchain ledgers, 5G antennas, and CSS frameworks",
                "The 2017 Transformer architecture, the explosion of digital training data, and massive increases in GPU/TPU compute",
                "Quantum computers, SQL databases, and desktop spreadsheets",
                "Hard-coded grammar dictionaries, CRT monitors, and dial-up networks"
            ],
            "correct_index": 1,
            "explanation": "Lesson 3A highlights three converging breakthroughs: algorithmic/architectural advances (the 2017 Transformer), abundant digital data, and specialized compute clusters (GPUs and TPUs).",
            "citation": "While neural networks have been around conceptually for decades, the development of the transformer architecture in 2017 was a gamecher. This architecture excels at processing sequences of text while maintaining relationships between words across long passages, which is critical for understanding language in context. Second, the explosion of digital data provided the essential raw material for training... And third, massive increases in computational power made it possible to train these complex models on all that data."
        },
        {
            "id": "AIF-GENAI-21",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Generative AI Foundations",
            "source_file": "Lesson_3A_What_is_generative_AI_(Deep_Dive)__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 3A: What is generative AI (Deep Dive)",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "In LLM development, what is the distinction between 'pre-training' and 'fine-tuning'?",
            "options": [
                "Pre-training tests the UI layout, while fine-tuning sets the subscription price",
                "Pre-training learns language patterns via next-token prediction over billions of texts, while fine-tuning uses human feedback and reinforcement learning to make the model helpful, honest, and harmless",
                "Pre-training deletes old data, while fine-tuning connects the model to Wi-Fi",
                "Pre-training runs after deployment, while fine-tuning happens only in user prompts"
            ],
            "correct_index": 1,
            "explanation": "During pre-training, the LLM builds a statistical map of language by predicting next tokens; during post-pretraining fine-tuning (including RLHF), it learns to follow instructions safely and helpfully.",
            "citation": "After pre-training, models undergo additional training called fine-tuning, where they learn to follow instructions, provide helpful responses, and importantly, avoid generating harmful content. This often involves human feedback to improve the model's performance, as well as reinforcement learning, which uses rewards and penalties to shape the model's behavior toward being more helpful, honest, and harmless."
        },
        {
            "id": "AIF-GENAI-22",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Generative AI Foundations",
            "source_file": "Lesson_3A_What_is_generative_AI_(Deep_Dive)__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 3A: What is generative AI (Deep Dive)",
            "difficulty": "Advanced",
            "is_exam_question": False,
            "question": "What does 'in-context learning' refer to in modern LLMs?",
            "options": [
                "The model permanently rewriting its neural weights after every chat message",
                "The model's ability to adapt to new tasks using instructions or examples placed directly in the prompt without additional training",
                "Compiling source code inside a browser extension",
                "Downloading new GPU drivers automatically"
            ],
            "correct_index": 1,
            "explanation": "In-context learning lets an LLM adapt on the fly to instructions, schemas, and few-shot examples supplied inside the current context window without weight updates.",
            "citation": "Second, its incontext learning ability. LLMs can adapt to new tasks based on instructions or examples in your prompt without requiring additional training."
        },

        # --- SECTION: CAPABILITIES & LIMITATIONS (23-28) ---
        {
            "id": "AIF-CAP-23",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Capabilities & Limitations",
            "source_file": "Lesson_3B_Capabilities_&_limitations__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 3B: Capabilities & Limitations",
            "difficulty": "Foundational",
            "is_exam_question": False,
            "question": "Which set of tasks best represents what LLMs like Claude do remarkably well?",
            "options": [
                "Guaranteed real-time stock price lookup without external tools",
                "Crafting voice-matched emails, condensing lengthy reports into summaries, translating languages, and explaining complex topics across domains",
                "Verifying every training fact against an immutable live oracle",
                "Eliminating all human ethical oversight in high-stakes decisions"
            ],
            "correct_index": 1,
            "explanation": "LLMs excel at versatile language generation, summarization, translation, cross-domain explanation, and maintaining conversational threads without task-specific retraining.",
            "citation": "Crafting emails that capture your voice, condensing lengthy reports into clear summaries, translating between languages, and explaining complex topics across countless fields from microbiology to marketing strategy."
        },
        {
            "id": "AIF-CAP-24",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Capabilities & Limitations",
            "source_file": "Lesson_3B_Capabilities_&_limitations__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 3B: Capabilities & Limitations",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "Why do LLMs sometimes produce 'hallucinations'?",
            "options": [
                "Because their server hard drives run out of space",
                "Because unlike search engines that retrieve existing documents, LLMs generate responses from statistical patterns and can confidently state plausible-sounding falsehoods",
                "Because users forget to turn on dark mode",
                "Because the context window is infinite"
            ],
            "correct_index": 1,
            "explanation": "Training does not fact-check every claim, and probabilistic next-token generation can stitch together fluent, authoritative text that is factually incorrect.",
            "citation": "This leads to what is often called a hallucination. AI confidently stating something that sounds plausible but is actually incorrect. Unlike search engines that simply retrieve existing documents, LLMs generate responses based on statistical patterns, sometimes producing hallucinations."
        },
        {
            "id": "AIF-CAP-25",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Capabilities & Limitations",
            "source_file": "Lesson_3B_Capabilities_&_limitations__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 3B: Capabilities & Limitations",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "What happens when a conversation or document exceeds an LLM's context window limit?",
            "options": [
                "The model automatically buys extra RAM from the user's computer",
                "The AI won't be able to remember information that falls outside the window, usually on a first-in, first-out basis",
                "The model permanently erases its pre-training weights",
                "The response becomes 100% deterministic"
            ],
            "correct_index": 1,
            "explanation": "Every LLM has a finite context window (working memory). Once exceeded, earlier information outside the window is dropped (typically first-in, first-out).",
            "citation": "Every LLM has a maximum limit to how much information it can consider during a single interaction. If this limit is exceeded, the AI won't be able to remember information that falls outside the window, usually on a first in first out basis."
        },
        {
            "id": "AIF-CAP-26",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Capabilities & Limitations",
            "source_file": "Lesson_3B_Capabilities_&_limitations__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 3B: Capabilities & Limitations",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "What does it mean that LLMs are 'non-deterministic' by default, and what setting helps control this variability?",
            "options": [
                "They always return the exact same output; controlled by bandwidth",
                "Asking the same question twice can yield slightly different probabilistic responses; controlled via the 'temperature' setting",
                "They refuse to answer math questions; controlled by screen brightness",
                "They only run on Tuesdays; controlled by system clock"
            ],
            "correct_index": 1,
            "explanation": "Because LLMs sample tokens probabilistically, identical prompts can produce varied replies. Lowering the temperature setting reduces randomness when consistency is critical.",
            "citation": "Ask the same question twice and you might get slightly different responses each time. This variability stems from the nature of how these models generate text... Some LLM interfaces also offer settings to control this randomness when needed. This setting is often referred to as temperature."
        },
        {
            "id": "AIF-CAP-27",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Capabilities & Limitations",
            "source_file": "Lesson_3B_Capabilities_&_limitations__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 3B: Capabilities & Limitations",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "How does Retrieval-Augmented Generation (RAG) address a core LLM limitation?",
            "options": [
                "It increases the model's temperature to maximum",
                "It connects models to external knowledge and data sources so they can answer using current or private information beyond their training cutoff",
                "It removes the need for prompts altogether",
                "It forces the model to memorize passwords"
            ],
            "correct_index": 1,
            "explanation": "Models are bounded by their knowledge cutoff date and lack private internal databases; RAG connects the model to up-to-date external knowledge and data sources.",
            "citation": "Researchers are working to address current limitations through techniques like retrieval augmented generation which connects models to external knowledge and data sources as well as expanding their ability to use tools and improving their reasoning capabilities."
        },
        {
            "id": "AIF-CAP-28",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Capabilities & Limitations",
            "source_file": "Lesson_3B_Capabilities_&_limitations__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 3B: Capabilities & Limitations",
            "difficulty": "Foundational",
            "is_exam_question": False,
            "question": "According to Lesson 3B, what complementary strengths do humans and AI bring together in effective applications?",
            "options": [
                "Humans bring speed and scale, while AI brings ethical oversight",
                "Humans bring critical thinking, judgment, creativity, and ethical oversight, while AI offers speed, scale, pattern recognition, and processing vast information",
                "Both humans and AI have identical strengths and weaknesses",
                "AI handles all moral accountability while humans handle raw token arithmetic"
            ],
            "correct_index": 1,
            "explanation": "The best workflows pair human judgment, creativity, and ethical oversight with AI's speed, scale, and pattern recognition.",
            "citation": "We bring critical thinking, judgment, creativity, and ethical oversight that AI may struggle to replicate. While AI offers speed, scale, pattern recognition, and the ability to process vast amounts of information."
        },

        # --- SECTION: DELEGATION COMPETENCY (29-35) ---
        {
            "id": "AIF-DELEG-29",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Delegation",
            "source_file": "Lesson_4_A_closer_look_at_Delegation__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 4: A closer look at Delegation",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "What are the three key elements of the Delegation competency taught in Lesson 4?",
            "options": [
                "Problem awareness, Platform awareness, and Task delegation",
                "Prompting, Tuning, and Deployment",
                "Speed, Memory, and Storage",
                "Reading, Writing, and Publishing"
            ],
            "correct_index": 0,
            "explanation": "Lesson 4 breaks Delegation into three elements: Problem awareness (understanding your goals and work needed), Platform awareness (knowing available AI systems' capabilities/limits), and Task delegation (strategically dividing work between humans and AI).",
            "citation": "To recap, delegation involves three key elements. Problem awareness, understanding your goals and the problem to be solved. Platform awareness, understanding AI capabilities and limitations. And task delegation, strategically dividing the work."
        },
        {
            "id": "AIF-DELEG-30",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Delegation",
            "source_file": "Lesson_4_A_closer_look_at_Delegation__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 4: A closer look at Delegation",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "What does 'Platform Awareness' mean in the Delegation competency?",
            "options": [
                "Knowing how to assemble server racks in a data center",
                "A working knowledge of available AI systems and their specific capabilities and limitations",
                "Using only a single AI model for every possible task",
                "Building your own operating system from scratch"
            ],
            "correct_index": 1,
            "explanation": "Different AI models trade off speed, depth, accuracy, and creativity; platform awareness means experimenting hands-on to know which system fits which kind of work.",
            "citation": "We call this second concept platform awareness. A working knowledge of available AI systems and their specific capabilities and limitations."
        },
        {
            "id": "AIF-DELEG-31",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Delegation",
            "source_file": "Lesson_4_A_closer_look_at_Delegation__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 4: A closer look at Delegation",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "Why does Lesson 4 state that 'the cornerstone of good delegation isn't actually about AI at all'?",
            "options": [
                "Because AI systems require no human goals",
                "Because without domain expertise and a clear understanding of your own goals and work involved, even the most advanced AI won't get you where you need to go",
                "Because delegation means doing all work manually",
                "Because AI only works for software developers"
            ],
            "correct_index": 1,
            "explanation": "Effective collaborators are experts in their problem domain first and AI delegators second; clear goals and judgment are required to direct AI and know when to intervene.",
            "citation": "The cornerstone of good delegation isn't actually about AI at all. It's about your own expertise and your own understanding of what you're trying to accomplish... The most effective AI collaborators are experts in their fields first and AI delegators second."
        },
        {
            "id": "AIF-DELEG-32",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Delegation",
            "source_file": "Lesson_4_A_closer_look_at_Delegation__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 4: A closer look at Delegation",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "In 'Task Delegation', how should a practitioner divide work between humans and AI for a complex project?",
            "options": [
                "Hand over the wheel completely and never review outputs",
                "Identify which tasks fit automation, which benefit from human-AI augmentation, which can be handled by AI agents, and which critical judgment areas must remain exclusively human",
                "Avoid using AI for time-consuming synthesis",
                "Assign critical ethical judgment exclusively to AI"
            ],
            "correct_index": 1,
            "explanation": "Task delegation strategically matches each piece of work to automation, augmentation, agency, or exclusively human execution based on strengths and risk.",
            "citation": "With a clear understanding of both your problem and available AI systems, you can make informed decisions about which aspects of work should be automated by AI or completed through human AI collaboration or reserved exclusively for human execution or handled by AI agents acting on your behalf. We call this third concept task delegation."
        },
        {
            "id": "AIF-DELEG-33",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Delegation",
            "source_file": "Lesson_2B_The_4D_Framework__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 2B & 4: Delegation in Practice",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "In a research project workflow described in Lesson 2B, what is a strong example of balanced Delegation?",
            "options": [
                "Having AI invent fake citations while you format the cover page",
                "Having the AI assistant review lengthy documents and data, discussing implications together, while reserving critical analysis and final conclusions for yourself",
                "Refusing to let AI read lengthy documents",
                "Letting AI publish final conclusions without reading the source data"
            ],
            "correct_index": 1,
            "explanation": "Strategic delegation uses AI's speed on lengthy synthesis and brainstorming while keeping critical analysis and final conclusions under human ownership.",
            "citation": "You might decide to have your AI assistant review lengthy documents and data, then engage in a thoughtful discussion about the implications and findings, but reserve the critical analysis and final conclusions for yourself."
        },
        {
            "id": "AIF-DELEG-34",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Delegation",
            "source_file": "Lesson_4_A_closer_look_at_Delegation__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 4: A closer look at Delegation",
            "difficulty": "Foundational",
            "is_exam_question": False,
            "question": "Which two pillars of AI Fluency is Delegation primarily focused on?",
            "options": [
                "Ethics and Safety",
                "Effectiveness and Efficiency",
                "Hardware and Networking",
                "Compliance and Legal Auditing"
            ],
            "correct_index": 1,
            "explanation": "Delegation primarily advances effectiveness (achieving goals) and efficiency (saving time and effort) by matching work to the right collaborator.",
            "citation": "Remember that AI fluency is about working with AI in ways that are effective, efficient, ethical, and safe. Delegation is primarily focused on the first two of these. Helping you work effectively and efficiently with AI assistance."
        },
        {
            "id": "AIF-DELEG-35",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Delegation",
            "source_file": "Lesson_4_A_closer_look_at_Delegation__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 4: A closer look at Delegation",
            "difficulty": "Advanced",
            "is_exam_question": False,
            "question": "Before involving AI in a project, what diagnostic questions should you ask as part of Problem Awareness?",
            "options": [
                "Only which font size the final report should use",
                "What you are trying to create or solve, what success looks like, and where there are simple/time-consuming tasks, areas of uncertainty, data gaps, or areas requiring critical judgment",
                "Only the GPU clock speed of the provider's servers",
                "How to disable all follow-up questions"
            ],
            "correct_index": 1,
            "explanation": "Problem awareness dissects the work itself—separating tedious work, uncertainty where a thinking partner helps, data needs, and high-judgment areas.",
            "citation": "Are there areas that are simple but timeconuming? Areas of uncertainty where you could use a trusted thinking partner? Areas of ignorance where what you need is more data or areas requiring critical judgment."
        },

        # --- SECTION: DESCRIPTION COMPETENCY (36-40) ---
        {
            "id": "AIF-DESC-36",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Description",
            "source_file": "Lesson_6_A_closer_look_at_Description__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 6: A closer look at Description",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "What are the three core concepts that combine to form the Description competency?",
            "options": [
                "Product description, Process description, and Performance description",
                "Syntax, Grammar, and Punctuation",
                "Speed, Temperature, and Top-P",
                "Creation, Transparency, and Deployment"
            ],
            "correct_index": 0,
            "explanation": "Lesson 6 explicitly organizes Description into three concepts: Product description (what to create), Process description (how to approach it), and Performance description (how to behave/interact).",
            "citation": "You should now have a better sense of how product description, process description, and performance description combine to form the description competency."
        },
        {
            "id": "AIF-DESC-37",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Description",
            "source_file": "Lesson_6_A_closer_look_at_Description__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 6: A closer look at Description",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "What does 'Process Description' mean within the Description competency?",
            "options": [
                "The ability to guide how the AI assistant approaches your request—such as specific steps, data to draw on, order of analysis, or demonstrations",
                "Signing a legal disclosure after finishing work",
                "Evaluating whether the final output is factually accurate",
                "Setting the maximum token billing cap in the API console"
            ],
            "correct_index": 0,
            "explanation": "Process description specifies *how* the AI should work through the task—using manual-like guidance, cookbook-style step-by-step instructions, or examples.",
            "citation": "You might provide general guidance like a manual, step-by-step instructions like a cookbook, or even a demonstration through examples... We call this second concept process description. The ability to guide how the AI assistant approaches your request."
        },
        {
            "id": "AIF-DESC-38",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Description",
            "source_file": "Lesson_6_A_closer_look_at_Description__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 6: A closer look at Description",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "What does 'Performance Description' define when collaborating with an AI system?",
            "options": [
                "Server latency and GPU throughput benchmarks",
                "The behavioral aspects of an AI interaction—such as exploring vs. narrowing down, challenging assumptions vs. following your lead, or concise vs. expansive detail",
                "The binary machine code of the model",
                "The copyright license of the training corpus"
            ],
            "correct_index": 1,
            "explanation": "Performance description treats AI as an interactive partner rather than a vending machine, explicitly setting how it should behave and converse with you.",
            "citation": "Do you want the AI to challenge your assumptions or simply follow your lead? to provide expensive detail or keep things concise to explain why it's answering in a certain way or just give you the answer. We call this third concept performance description. The ability to define the behavioral aspects of an AI interaction."
        },
        {
            "id": "AIF-DESC-39",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Description",
            "source_file": "Lesson_2B_The_4D_Framework__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 2B: The 4D Framework",
            "difficulty": "Foundational",
            "is_exam_question": False,
            "question": "Which example from Lesson 2B best illustrates moving from a vague request to effective Description?",
            "options": [
                "Saying 'Make me a logo' instead of giving brand details",
                "Moving from 'Make me a logo' to specifying company values, target audience, preferred colors, and style references",
                "Typing the same two-word prompt repeatedly",
                "Withholding context so the AI has to guess your audience"
            ],
            "correct_index": 1,
            "explanation": "Effective Description replaces guesswork with explicit context, audience, constraints, and style references.",
            "citation": "Consider the difference between vaguely stating, \"Make me a logo.\" versus describing your company's values, target audience, preferred colors, style references, and so on."
        },
        {
            "id": "AIF-DESC-40",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Description",
            "source_file": "Lesson_6_A_closer_look_at_Description__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 6: A closer look at Description",
            "difficulty": "Foundational",
            "is_exam_question": False,
            "question": "Why does Lesson 6 emphasize that AI tools are 'not databases or vending machines'?",
            "options": [
                "Because they cannot output JSON or structured tables",
                "Because they are interactive systems that behave differently in different contexts, so you must explain how you want them to behave",
                "Because they store no statistical weights",
                "Because they only work offline"
            ],
            "correct_index": 1,
            "explanation": "Treating AI like a static vending machine misses its interactive adaptability; explicit Performance Description tunes the AI into a tailored thinking partner.",
            "citation": "AI tools are not databases or vending machines. They are interactive systems that can behave differently in different contexts much like people might. You need to explain how you want the AI to behave to get the best results."
        },

        # --- SECTION: EFFECTIVE PROMPTING TECHNIQUES (41-48) ---
        {
            "id": "AIF-PROMPT-41",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Effective Prompting",
            "source_file": "Lesson_7_Effective_prompting_techniques_(Deep_Dive)__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 7: Effective Prompting Techniques",
            "difficulty": "Foundational",
            "is_exam_question": False,
            "question": "Which six foundational prompting tips are explicitly covered in Lesson 7?",
            "options": [
                "Use all-caps, omit context, avoid examples, skip constraints, never reset, and demand instant answers",
                "Give Claude context, show examples of what good looks like, specify output constraints, break complex tasks into steps, ask Claude to think first, and define Claude's role, style, or tone",
                "Hardcode API keys, maximize temperature, skip verification, disable system prompts, use single-word queries, and avoid iteration",
                "Write prompts in assembly, encrypt outputs, block multi-turn history, and restrict to 5 tokens"
            ],
            "correct_index": 1,
            "explanation": "Lesson 7 teaches six core prompting practices that apply the Description competency: context, examples (few-shot), output constraints, step-by-step decomposition (CoT), thinking first, and role/style/tone.",
            "citation": "They are give Claude context, show examples of what good looks like, specify output constraints, break complex tasks into steps, ask Claude to think first, and define Claude's role, style, or tone."
        },
        {
            "id": "AIF-PROMPT-42",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Effective Prompting",
            "source_file": "Lesson_7_Effective_prompting_techniques_(Deep_Dive)__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 7: Effective Prompting Techniques",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "When providing few-shot (or n-shot) examples in a prompt, what guideline does Lesson 7 recommend?",
            "options": [
                "Always provide 100 identical examples of the exact same edge case",
                "Aim to cover the full diversity of possible inputs, cases, or styles so Claude understands the broad pattern",
                "Never use examples until after the final answer is generated",
                "Use examples only for poetry"
            ],
            "correct_index": 1,
            "explanation": "Few-shot prompting works best when examples span diverse cases and styles, helping the model generalize the exact pattern rather than overfitting a single sample.",
            "citation": "When providing examples, aim to cover the full diversity of possible prompts, such as examples that cover different cases or styles. This helps Claude better understand the broad range of the pattern you want it to follow."
        },
        {
            "id": "AIF-PROMPT-43",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Effective Prompting",
            "source_file": "Lesson_7_Effective_prompting_techniques_(Deep_Dive)__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 7: Effective Prompting Techniques",
            "difficulty": "Advanced",
            "is_exam_question": False,
            "question": "When asking an AI assistant to 'think first' on a tough problem, why is timing critical according to Lesson 7?",
            "options": [
                "Thinking after giving the answer is faster and equally accurate",
                "You must give the AI space to think BEFORE doing its task, not explain its thinking afterwards, so the reasoning improves the actual output",
                "Thinking afterwards reduces input token usage",
                "Models cannot output explanations before answers"
            ],
            "correct_index": 1,
            "explanation": "Because LLMs generate sequentially, reasoning tokens generated *before* the answer inform the final output, whereas post-hoc rationalization happens after the answer is already committed.",
            "citation": "I want to note the importance of giving the AI assistant space to think before doing its task, not after. If you want that thinking to increase the quality of the AI's work, just like how having space to think before you act is different than acting first, then being asked to explain your thinking afterwards."
        },
        {
            "id": "AIF-PROMPT-44",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Effective Prompting",
            "source_file": "Lesson_7_Effective_prompting_techniques_(Deep_Dive)__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 7: Effective Prompting Techniques",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "What does Lesson 7 describe as 'perhaps the most powerful technique' when you are unsure how to phrase a prompt?",
            "options": [
                "Switching to a non-generative spellchecker",
                "Describing your goal or situation to Claude and asking Claude to help improve or craft an effective prompt for you",
                "Repeating the vague prompt five times in one message",
                "Removing all constraints and background context"
            ],
            "correct_index": 1,
            "explanation": "Meta-prompting—explaining your goal to Claude and asking it to craft or refine the prompt—is highlighted in Lesson 7 as a secret weapon.",
            "citation": "Perhaps the most powerful technique is asking Claude to help improve your prompt. When you're not sure how to ask for something or how to improve your prompt, describe to Claude your issue or situation and ask it to make your prompt better or write your prompt for you."
        },
        {
            "id": "AIF-PROMPT-45",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Effective Prompting",
            "source_file": "Lesson_7_Effective_prompting_techniques_(Deep_Dive)__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 7: Effective Prompting Techniques",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "According to Lesson 7, why should you enrich a factual prompt with who you are, why you're asking, and how you'll use the answer?",
            "options": [
                "It unlocks hidden administrative API endpoints",
                "It tailors the depth, vocabulary, and examples to your exact background and real-world use case instead of forcing Claude to guess",
                "It permanently saves your biography into Anthropic's pretraining set",
                "It disables safety checks"
            ],
            "correct_index": 1,
            "explanation": "Context about your background, knowledge level, and intended use (like preparing for a specific interview) allows Claude to calibrate complexity and relevance.",
            "citation": "All this added context helps tailor Claude's response to your specific situation and knowledge level. This kind of background information is something we naturally provide in human conversations, but might forget to include when talking with Claude."
        },
        {
            "id": "AIF-PROMPT-46",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Effective Prompting",
            "source_file": "Lesson_7_Effective_prompting_techniques_(Deep_Dive)__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 7: Effective Prompting Techniques",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "When a long multi-turn conversation with Claude has gone off track, what recovery tactic does Lesson 7 explicitly recommend?",
            "options": [
                "Continue arguing in the same thread indefinitely",
                "Reset the conversation entirely, because starting fresh often yields better results than trying to correct an off-track thread",
                "Lower max_tokens to 5",
                "Delete your API key"
            ],
            "correct_index": 1,
            "explanation": "Because earlier off-track turns stay in the context window and bias future tokens, resetting to a clean conversation with a refined prompt often works much better.",
            "citation": "You can also reset the conversation entirely. Sometimes starting a fresh conversation gives better results than trying to correct the conversation that's gone off track."
        },
        {
            "id": "AIF-PROMPT-47",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Effective Prompting",
            "source_file": "Lesson_7_Effective_prompting_techniques_(Deep_Dive)__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 7: Effective Prompting Techniques",
            "difficulty": "Foundational",
            "is_exam_question": False,
            "question": "Which common prompting mistakes does Lesson 7 advise avoiding?",
            "options": [
                "Providing format specifications and examples",
                "Assuming Claude can read your mind, overloading one prompt with multiple unrelated tasks, being vague about success, and not giving feedback on previous responses",
                "Breaking complex tasks into sequential steps",
                "Asking Claude how confident it is about a factual answer"
            ],
            "correct_index": 1,
            "explanation": "Lesson 7 recaps four key anti-patterns: expecting mind-reading, stuffing unrelated tasks into one prompt, vague success criteria, and failing to iterate with feedback.",
            "citation": "common mistakes to avoid are assuming that Claude can read your mind, or overloading a single prompt or conversation with multiple unrelated tasks, being too vague about what success looks like, and not providing feedback on previous responses."
        },
        {
            "id": "AIF-PROMPT-48",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Effective Prompting",
            "source_file": "Lesson_7_Effective_prompting_techniques_(Deep_Dive)__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 7: Effective Prompting Techniques",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "How does specifying a role or persona (e.g., 'UX design expert' or 'science teacher speaking to a bright 10-year-old') improve Claude's output?",
            "options": [
                "It forces Claude to run on a dedicated GPU cluster",
                "It guides the expected level of expertise, perspective, tone, and communication style for both the interaction and final deliverable",
                "It reduces the context window size by half",
                "It transfers legal liability to the persona"
            ],
            "correct_index": 1,
            "explanation": "Defining Claude's role, style, or tone aligns its perspective, depth of expertise, and communication framing with your audience and task.",
            "citation": "By specifying the level of expected expertise, the perspective you want it to take, or its communication style, you can guide both Claude's interaction with you and the final result of what it produces."
        },

        # --- SECTION: DISCERNMENT COMPETENCY (49-54) ---
        {
            "id": "AIF-DISC-49",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Discernment",
            "source_file": "Lesson_8_A_closer_look_at_Discernment__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 8: A closer look at Discernment",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "What are the three types of evaluation that combine to form the Discernment competency in Lesson 8?",
            "options": [
                "Product discernment, Process discernment, and Performance discernment",
                "Spelling, Grammar, and Punctuation",
                "Speed, Latency, and Token Cost",
                "Creation, Transparency, and Deployment"
            ],
            "correct_index": 0,
            "explanation": "Lesson 8 defines three parallel facets of Discernment: Product discernment (judging the output), Process discernment (judging how the AI worked through the task), and Performance discernment (judging the quality of the human-AI interaction).",
            "citation": "To recap, product process and performance discernment combine to form the discernment competency."
        },
        {
            "id": "AIF-DISC-50",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Discernment",
            "source_file": "Lesson_8_A_closer_look_at_Discernment__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 8: A closer look at Discernment",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "What is 'Performance Discernment' in Lesson 8, and how does it differ from 'Process Discernment'?",
            "options": [
                "Performance discernment measures GPU speed, while Process measures RAM",
                "Process discernment evaluates the work/reasoning the AI is doing, whereas Performance discernment evaluates how well the AI is interacting and communicating with you while doing the work",
                "Performance discernment only applies to robotics",
                "There is no difference between Process and Performance discernment"
            ],
            "correct_index": 1,
            "explanation": "Process discernment watches the AI's reasoning steps and logic; Performance discernment evaluates the collaboration dynamic (e.g., asking too many questions, being overly brief, or responding well to feedback).",
            "citation": "You can think of process as the work the AI is doing, while performance is how well it is interacting with you while it does the work... We call this performance discernment, the ability to judge the quality of the human AI interaction, which helps you shape more productive working engagement with the AI systems."
        },
        {
            "id": "AIF-DISC-51",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Discernment",
            "source_file": "Lesson_8_A_closer_look_at_Discernment__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 8: A closer look at Discernment",
            "difficulty": "Advanced",
            "is_exam_question": False,
            "question": "Why are BOTH domain expertise and an understanding of AI system shortcomings required for effective Discernment?",
            "options": [
                "So you can type faster in the terminal",
                "Because you need domain knowledge to judge substantive quality, plus awareness of typical AI failure modes like reasoning errors, factual mistakes, and attention lapses",
                "So you can bypass reviewing outputs altogether",
                "Because AI models only respond to academic citations"
            ],
            "correct_index": 1,
            "explanation": "Without domain expertise you cannot spot subtle factual or architectural errors; without AI literacy you miss probabilistic hallucinations and attention lapses.",
            "citation": "Doing this well requires both domain expertise, in other words, knowing enough to judge quality, and an understanding of how AI systems work, including their typical shortcomings. Remember, even the most advanced AI systems can make reasoning errors, produce factual mistakes, or act in unexpected ways."
        },
        {
            "id": "AIF-DISC-52",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Discernment",
            "source_file": "Lesson_9_Activity_description-discernment loops.docx",
            "lesson_ref": "Lesson 9: Description-Discernment Loops",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "In a Description-Discernment loop (Lesson 9), what should you do after evaluating an AI output that needs refinement?",
            "options": [
                "Accept the flawed draft verbatim",
                "Provide feedback on what worked and what didn't, clarify or adjust your Description (Product, Process, or Performance), and iterate while integrating your own expertise",
                "Repeat the exact same initial prompt without changes",
                "Abandon all human judgment"
            ],
            "correct_index": 1,
            "explanation": "Productive Description-Discernment loops use specific evaluation feedback to refine Product, Process, or Performance descriptions across iterations until human domain judgment approves the final work.",
            "citation": "Refine based on your discernment: Provide feedback on what worked and what didn't Clarify or adjust your description as needed Request iterations until you're satisfied with the result Integrate your own expertise and judgment:"
        },
        {
            "id": "AIF-DISC-53",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Discernment",
            "source_file": "Lesson_8_A_closer_look_at_Discernment__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 8: A closer look at Discernment",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "When Discernment flags a persistent issue in an AI collaboration, what two follow-up actions does Lesson 8 highlight?",
            "options": [
                "Either improve your Description with concrete feedback and revised instructions, or rethink your Delegation decisions (wrong tool or approach)",
                "Always increase temperature and ignore the problem",
                "Delete the prompt and copy the raw output anyway",
                "Disable all output constraints"
            ],
            "correct_index": 0,
            "explanation": "Often better Description fixes a discernment gap; other times the root cause is Delegation—you chose the wrong AI system or structured the workflow poorly.",
            "citation": "In other words, when discernment flags a problem, better description is often the solution. But this isn't always the case. Sometimes you may need to rethink your delegation decisions because you might be using the wrong tool or approaching the problem in entirely the wrong way."
        },
        {
            "id": "AIF-DISC-54",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Discernment",
            "source_file": "Lesson_8_A_closer_look_at_Discernment__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 8: A closer look at Discernment",
            "difficulty": "Foundational",
            "is_exam_question": False,
            "question": "Which failure signs does Lesson 8 tell practitioners to watch for during Process Discernment?",
            "options": [
                "Only font color and margin spacing",
                "Logical errors, lapses in attention, taking inappropriate steps, getting stuck on one interpretation, circular reasoning, or reinserting previously rejected ideas",
                "Only server electricity bills",
                "Whether the model responds in under 10 milliseconds"
            ],
            "correct_index": 1,
            "explanation": "Process discernment actively checks for logical flaws, narrow fixation, circular reasoning, and context drift where rejected ideas sneak back in.",
            "citation": "Some things to look out for include logical errors, lapses in the AI's attention, taking inappropriate steps, getting stuck on one small detail or interpretation and being unable to consider any alternatives, or getting trapped in circular reasoning."
        },

        # --- SECTION: DILIGENCE COMPETENCY (55-60) ---
        {
            "id": "AIF-DIL-55",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Diligence",
            "source_file": "Lesson_10_A_closer_look_at_Diligence__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 10: A closer look at Diligence",
            "difficulty": "Foundational",
            "is_exam_question": False,
            "question": "What are the three core concepts that make up the Diligence competency in Lesson 10?",
            "options": [
                "Creation diligence, Transparency diligence, and Deployment diligence",
                "Speed, Efficiency, and Automation",
                "Tokenization, Embedding, and Generation",
                "Product, Process, and Performance"
            ],
            "correct_index": 0,
            "explanation": "Lesson 10 defines Diligence through three concepts: Creation diligence (intentional choice and safe/ethical use of AI systems), Transparency diligence (disclosing AI's role), and Deployment diligence (taking responsibility and verifying outputs before sharing).",
            "citation": "To recap, creation, transparency, and deployment diligence work together to form the complete diligence competency."
        },
        {
            "id": "AIF-DIL-56",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Diligence",
            "source_file": "Lesson_10_A_closer_look_at_Diligence__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 10: A closer look at Diligence",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "Before pasting sensitive company data into an AI assistant, what does 'Creation Diligence' require you to verify?",
            "options": [
                "Whether the assistant supports dark mode",
                "How the system was built, who owns or can access the inputted data, whether appropriate data protection policies are in place, and whether your organization permits sharing",
                "Whether the model has the largest parameter count on the market",
                "Whether the prompt contains fewer than 10 words"
            ],
            "correct_index": 1,
            "explanation": "Creation diligence means being critical and intentional about which AI systems you use and how you protect privacy, security, and organizational compliance before collaborating.",
            "citation": "For example, before sharing sensitive company information with an AI assistant, it's important to first check whether the service has appropriate data protection policies in place or if your organization permits such sharing. We call this type of diligence creation diligence. It is your ability to be critical and intentional about which AI systems you choose to work with and how you work with them."
        },
        {
            "id": "AIF-DIL-57",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Diligence",
            "source_file": "Lesson_10_A_closer_look_at_Diligence__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 10: A closer look at Diligence",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "Who bears ultimate responsibility for the accuracy and appropriateness of AI-assisted work shared externally?",
            "options": [
                "The AI model itself",
                "The human user/author who reviewed, verified, and deployed the work",
                "The anonymous authors of public web pages",
                "Nobody, because AI is probabilistic"
            ],
            "correct_index": 1,
            "explanation": "Deployment diligence means you—not the AI—are accountable for verifying facts, checking biases, confirming usage rights, and standing behind what you share.",
            "citation": "When you share AI generated content with the world, you not the AI are ultimately responsible for its accuracy and appropriateness... We call this deployment diligence. It's the ability to take informed responsibility for the outputs that you use or share after they've been created with AI assistance."
        },
        {
            "id": "AIF-DIL-58",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Diligence",
            "source_file": "Lesson_10_A_closer_look_at_Diligence__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 10: A closer look at Diligence",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "Why does Lesson 10 emphasize that Transparency Diligence goes beyond merely following rules and regulations?",
            "options": [
                "Because it guarantees faster API latency",
                "Because it maintains trust and respect and acknowledges people's right to know when AI played a significant role in content creation or decisions affecting them",
                "Because it reduces the number of tokens generated",
                "Because it automatically corrects factual hallucinations"
            ],
            "correct_index": 1,
            "explanation": "Transparency diligence fosters honest collaboration and stakeholder trust whenever AI significantly shapes content or decisions.",
            "citation": "Meeting expectations for transparency, in other words, being forthright and honest, isn't just about following rules and regulations. It's about maintaining trust and respect in your relationships. It acknowledges that people have the right to know when AI has played a significant role in content creation or in decisions that affect them."
        },
        {
            "id": "AIF-DIL-59",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Diligence",
            "source_file": "Lesson_10_A_closer_look_at_Diligence__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 10: A closer look at Diligence",
            "difficulty": "Advanced",
            "is_exam_question": False,
            "question": "In the journalist example from Lesson 10, what does 'Deployment Diligence' require before publishing an AI-assisted article?",
            "options": [
                "Publishing immediately if the grammar looks polished",
                "Verifying every fact and source, checking for biases, ensuring usage rights, and holding the piece to the exact same journalistic standards as if written entirely by hand",
                "Adding a footnote claiming the AI is legally liable",
                "Deleting all citations from the draft"
            ],
            "correct_index": 1,
            "explanation": "Deployment diligence requires applying full professional standards—fact-checking, bias auditing, and rights verification—to AI-assisted outputs before release.",
            "citation": "Consider a journalist who uses AI to help draft an article. Before publishing, they would need to verify every fact and source. Ensure that the final piece meets every journalistic standard, the same standards that would apply had they written it entirely themselves."
        },
        {
            "id": "AIF-DIL-60",
            "module": "AI Fluency Framework & Foundations",
            "topic": "Diligence",
            "source_file": "Lesson_2B_The_4D_Framework__AI_Fluency_Framework_&_Foundations_Course.txt",
            "lesson_ref": "Lesson 2B & 10: Fairness & Diligence",
            "difficulty": "Intermediate",
            "is_exam_question": False,
            "question": "When using AI to help write job descriptions or review applications, what diligence concerns must you actively address?",
            "options": [
                "Only whether the text is under 50 words",
                "Ensuring fairness, controlling for potential biases, verifying accuracy, protecting sensitive data, and being transparent and accountable",
                "Only choosing the newest font family",
                "Letting the AI automatically reject candidates without criteria"
            ],
            "correct_index": 1,
            "explanation": "High-stakes HR and application workflows demand fairness and bias controls alongside privacy protection, fact verification, transparency, and human accountability.",
            "citation": "For example, if you are using AI to help write job descriptions or review applications, how are you ensuring fairness and controlling for potential biases? When making important decisions with AI assistance, how are you verifying the accuracy of the information presented to you? Are you protecting sensitive data?"
        }
    ]
