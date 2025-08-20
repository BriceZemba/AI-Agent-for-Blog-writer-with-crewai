from crewai import Crew, Process
from agents import blog_researcher, blog_writer
from tools import yt_tools
from tasks import ressearch_task, writing_task

# Initialize the Crew
crew = Crew(
    name="Blog Content Creation Crew",
    description="A crew dedicated to creating high-quality blog content based on YouTube video research.",
    agents=[blog_researcher, blog_writer],
    tools=[yt_tools],
    tasks=[ressearch_task, writing_task],
    verbose=True,
    process=Process.sequential,
    memory=True,
    allow_delegation=True,
    max_rpm=100,
    share_crew=True
)

# Start the Crew
result = crew.kickoff(
    inputs={'topic': "Python Programming"}
)

print("Crew execution result:", result)
