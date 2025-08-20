from crewai import Task
from tools import yt_tools
from agents import blog_researcher, blog_writer

## Research task
ressearch_task = Task(
    name='Research Task',
    description=(
        "Identify the video {topic}."
        "Get detailed information about the video from the channel."
    ), 
    expected_output="A comprehensive 3 paragraphs long report based on the {topic} of the video content.",
    tools=[yt_tools],
    agent=blog_researcher,

)

## Writing task
writing_task = Task(
    name='Writing Task',
    description=(
        "Write a blog post based on the research findings provided by the researcher agent."
        "The blog post should be engaging and informative, focusing on the topic {topic}."
    ),
    expected_output="A well-structured blog post that narrates compelling tech stories about the video {topic} from the YouTube channel.",
    tools=[yt_tools],
    async_execution=False,
    agent=blog_writer,
    output_file="new_blog_post.md"
)