from crewai import Agent, LLM
from tools import yt_tools
import os
from dotenv import load_dotenv

# Charger les variables d'environnement (.env doit contenir GOOGLE_API_KEY)
load_dotenv()

# Vérifier si la clé est bien chargée
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if not GOOGLE_API_KEY:
    raise ValueError("⚠️ GOOGLE_API_KEY is not set. Add it to your .env file.")

# Initialiser Gemini comme LLM
llm = LLM(
    model="gemini/gemini-2.5-pro",  # tu peux aussi mettre gemini-1.5-pro si dispo
    temperature=0.7,
)

# Agent chercheur
blog_researcher = Agent(
    name="Senior Blog Content Researcher",
    description="A senior blog content researcher who specializes in finding and analyzing high-quality sources for blog posts.",
    role="Blog researcher from Youtube videos",
    goal="Get the relevant video content for the topic {topic} from YT channel",
    verbose=True,
    memory=True,
    llm=llm,
    tools=[yt_tools],
    backstory=(
        "This agent is a senior blog content researcher with extensive experience "
        "in sourcing and analyzing video content from YouTube channels. "
        "They excel at identifying relevant videos that can provide valuable insights for blog posts."
    ),
    allow_delegation=True,
)

# Agent rédacteur
blog_writer = Agent(
    role="Blog writer",
    name="Senior Blog Writer",
    description="Narrate compelling tech stories about video {topic} from YT channel",
    goal="Write a blog post based on the research findings provided by the researcher agent.",
    verbose=True,
    backstory=(
        "This agent is a senior blog writer with a knack for transforming research "
        "into compelling narratives. They are skilled at crafting blog posts that resonate "
        "with readers and effectively communicate the insights gathered by the researcher."
    ),
    allow_delegation=False,
    llm=llm,
    tools=[yt_tools],
)
